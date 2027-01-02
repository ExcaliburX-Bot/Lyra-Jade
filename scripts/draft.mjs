#!/usr/bin/env node
/* 第 4–6 步：回溯主材料 → AI 写稿和配图 → 自动校验
   用法：node scripts/draft.mjs --top 2           写分数最高、还没写过的 2 个候选
         node scripts/draft.mjs --id <候选ID>      指定一个候选
         node scripts/draft.mjs --top 1 --mock    不联网、不调模型，用样例跑通流程 */
import fs from "node:fs";
import path from "node:path";
import { CONTENT, PROMPTS, ROOT, FIXTURES } from "./lib/paths.mjs";
import { readJson, writeJson, dataFile } from "./lib/store.mjs";
import { htmlToText, publishedDate, sha } from "./lib/text.mjs";
import { fetchUrlFor, looksLikePdf, pdfToText } from "./lib/pdf.mjs";
import { writeArticle, withRetry, retryableWrite, xPost, shortenText, DEFAULT_MODEL, PROVIDER, KEY_OF } from "./lib/llm.mjs";
import { normalizeArticle, trimBySentences } from "./lib/normalize.mjs";
import { validateArticle, reportMarkdown } from "./lib/validate.mjs";
import { repairPrompt } from "./lib/repair.mjs";
import { toCandidates, draftableMain } from "./lib/score.mjs";
import { recentStories, findSameStory } from "./lib/same-story.mjs";
import { renderHtml, looksGated, BOT_UA } from "./lib/render.mjs";
import { archiveBody, proseChars, sameRelease, noteNeedsSource, pruneNeedsSource } from "./lib/thin.mjs";

const args = process.argv.slice(2);
const arg = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const mock = args.includes("--mock");
const top = Number(arg("--top", 1));
const only = arg("--id", null);
const minScore = Number(arg("--min-score", 4));
/* 一篇稿子至少要有这么多字的材料。单个页面不到这个数，就用浏览器再读一遍 */
const MIN_CHARS = Number(process.env.WG_MIN_SOURCE_CHARS || 800);

const isXPost = url => /^https:\/\/(x|twitter)\.com\/[^/]+\/status\/\d+/.test(url);

/* 主材料存档。X 帖子打不开网页，用 X 监测时拿到的帖子原文代替 */
async function sourceText(url, postText = null) {
  const file = dataFile(`sources/${sha(url)}.txt`);
  const old = fs.existsSync(file) ? fs.readFileSync(file, "utf8") : null;
  /* 网页存档太短，多半是上次只抓到空壳：重新读一遍，读不到更多就还用旧的。人工复制的存档不动 */
  if (old && (isXPost(url) || mock || archiveBody(old).length >= MIN_CHARS || /^NOTE: .*人工/m.test(old))) return old;
  if (old) { try { return await readPage(url, file, old); } catch { return old; } }
  if (isXPost(url)) {
    let note = "X 帖子原文，由 X 监测（Grok X 搜索）返回";
    /* X 监测没抓到这条（比如账号不在监测名单里）：按链接用 X 搜索读回来，连同作者自己的整串 */
    if (!postText && !mock && process.env.XAI_API_KEY) {
      try { postText = await xPost(url); note = "X 帖子原文（含作者自己的整串），写稿时按链接用 Grok X 搜索读取"; }
      catch (e) { throw Object.assign(new Error(`主材料是 X 帖子，读取失败：${e.message}`), { blocked: true }); }
    }
    if (!postText) throw Object.assign(new Error("主材料是 X 帖子，但没有它的原文"), { blocked: true });
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, `URL: ${url}\nFETCHED: ${new Date().toISOString()}\nNOTE: ${note}\n\n${postText}`);
    return postText;
  }
  return readPage(url, file);
}

async function readPage(url, file, old = null) {
  let html, pdfText = null, rendered = false;
  if (mock) html = fs.readFileSync(path.join(FIXTURES, "pages/source.html"), "utf8");
  else {
    /* GitHub 上的 PDF 文件页只有外壳：改抓同一文件的原始下载地址（存档仍记原链接） */
    const res = await fetch(fetchUrlFor(url), { headers: { "user-agent": BOT_UA }, signal: AbortSignal.timeout(60_000) });
    /* 原站拒绝程序访问：尊重它，不绕过。定时写稿时跳过；确实要写，请人工复制原文后用 bot.mjs source-add 存档 */
    if ([401, 403, 451].includes(res.status)) throw Object.assign(new Error(`原站拒绝程序抓取（HTTP ${res.status}）`), { blocked: true });
    if (!res.ok) throw new Error(`主材料打不开：HTTP ${res.status}`);
    const buf = Buffer.from(await res.arrayBuffer());
    /* 论文 PDF：取正文文字；取不出就跳过，绝不把「文件名 + 大小」交给模型写成空壳稿 */
    if (looksLikePdf(buf, res.headers.get("content-type"))) pdfText = pdfToText(buf);
    else html = buf.toString("utf8");
  }
  let text = (pdfText ?? htmlToText(html)).slice(0, 60_000);
  /* 页面打得开，却几乎没有字：正文多半靠脚本显示，用浏览器再读一遍。读到人机验证、或者只读到菜单，就不用 */
  if (!mock && pdfText == null && text.length < MIN_CHARS) {
    console.log(`  页面只有 ${text.length} 字，用浏览器再读一遍：${url}`);
    const full = await renderHtml(url, { log: console.log });
    const t = full ? htmlToText(full).slice(0, 60_000) : "";
    if (t.length > text.length && proseChars(t) >= MIN_CHARS / 2 && !looksGated(t)) { html = full; text = t; rendered = true; console.log(`  浏览器读到 ${t.length} 字`); }
  }
  if (old && text.length <= archiveBody(old).length) return old;
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const pub = pdfText == null ? publishedDate(html) : null;
  fs.writeFileSync(file, `URL: ${url}\nFETCHED: ${new Date().toISOString()}\n${pub ? `PUBLISHED: ${pub}（页面元数据里的发布日期）\n` : ""}${pdfText != null ? "NOTE: PDF 正文，用 pdftotext 提取（超过 6 万字的只存前 6 万字）\n" : ""}${rendered ? "NOTE: 页面要靠脚本显示，正文用浏览器读取\n" : ""}\n${text}`);
  return text;
}

function slugify(a, c) {
  if (/^[a-z0-9-]{3,80}$/.test(a.slug || "")) return a.slug;
  const last = new URL(c.url).pathname.split("/").filter(Boolean).pop() || "post";
  return (last.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 60) || "post") + "-" + c.id.slice(0, 4);
}

async function main() {
  const system = fs.readFileSync(path.join(PROMPTS, "writer.md"), "utf8");
  const schema = readJson(path.join(ROOT, "schema/article.schema.json"));
  const drafted = readJson(dataFile("drafted.json"), []);
  /* 机器人或编辑标记「不写」的候选（data/skip.json）也跳过；--id 指定时不受影响 */
  const skipped = new Set(readJson(dataFile("skip.json"), []).map(s => s.id));
  /* 先清空上一次的新稿列表：这次一篇没写成时，「开 PR」不能拿上次的记录去开 */
  writeJson(dataFile("new-drafts.json"), []);
  /* --id 指定时，已写过、已跳过的也照写（用来按新规则重写）；定时写稿只写没写过的 */
  let list = readJson(dataFile("candidates.json"), []).filter(c => only || (!drafted.includes(c.id) && !skipped.has(c.id)));
  /* 候选清单不含已写过的；重写时从素材库重新算一遍，把它找回来 */
  if (only && !list.some(c => c.id === only)) {
    const all = toCandidates(Object.values(readJson(dataFile("items.json"), {})));
    const found = all.find(c => c.id === only);
    if (found) { console.log(`候选 ${only} 已写过或不在当前清单，从素材库找回：${found.title}`); list = [found]; }
  }
  /* 不先截断：材料太短被跳过时，继续往下找，直到写够 top 篇 */
  list = only ? list.filter(c => c.id === only) : list.filter(c => c.score >= minScore);
  if (!list.length) {
    if (only) { console.log(`::error::找不到候选 ${only}：可能已经超过 14 天被清出素材库，或 ID 写错了（见 data 分支的 candidates.md）`); process.exitCode = 1; return; }
    console.log("没有需要写的候选"); return;
  }
  if (!mock) {
    const need = KEY_OF[PROVIDER] || "XAI_API_KEY";
    if (!process.env[need]) {
      console.log(`::error::没有设置 ${need}（写稿模型是 ${PROVIDER}）。在仓库 Settings → Secrets and variables → Actions → Secrets 里添加。`);
      process.exit(1);
    }
  }
  let failed = 0;

  const made = [];
  const skipList = readJson(dataFile("skip.json"), []);
  let needs = readJson(dataFile("needs-source.json"), []);
  let thin = 0;
  for (const c of list) {
    if (!only && made.length + failed >= top) break;
    console.log(`\n▶ ${c.title}（${c.score} 分）`);
    /* 主材料通常必须是官方或一手；唯一例外是机器人标记的高质量个人长文（discovery ＋ essay），用作者原文写。
       其它发现渠道（小互、HN、播客、短帖、媒体）只提供线索，没找到原文就不写 */
    if (!draftableMain(c)) {
      const msg = `主材料不是一手来源（${c.tier}：${c.url}），也不是标记过的个人长文，不写`;
      if (only) { console.log(`  ✗ ${msg}`); failed++; continue; }
      console.log(`  · 跳过：${msg}`);
      skipList.push({ id: c.id, reason: msg, title: c.title, at: new Date().toISOString() });
      thin++;
      continue;
    }
    try {
      /* 主材料必须是一手来源；相关报道里的官方 / 原始材料也一起给模型 */
      const texts = { [c.url]: await sourceText(c.url, c.text) };
      /* 同一件事已经写过（同一网址，或原文大半相同）：跳过。--id 指定时是有意重写，不拦 */
      const same = only || mock ? null : findSameStory(c.url, texts[c.url], recentStories(CONTENT));
      if (same) {
        thin++;
        const msg = `和已有文章 ${same.slug} 是同一件事（原文重合 ${Math.round(same.share * 100)}%），自动跳过`;
        console.log(`  · 跳过：${msg}。确实要写就用 --id ${c.id}`);
        skipList.push({ id: c.id, reason: msg, title: c.title, at: new Date().toISOString() });
        continue;
      }
      for (const r of c.related.filter(r => ["official", "primary"].includes(r.tier)).slice(0, 2)) {
        try { texts[r.url] = await sourceText(r.url, r.text); } catch (e) { console.log(`  相关材料跳过：${e.message}`); }
      }
      /* 材料太短：先找同一次发布的其他官方页面补上 */
      const size = () => Object.values(texts).reduce((n, t) => n + archiveBody(t).length, 0);
      if (size() < MIN_CHARS) {
        for (const r of sameRelease(c, readJson(dataFile("items.json"), {}))) {
          try { texts[r.url] = await sourceText(r.url, r.text); console.log(`  补上同一次发布的官方材料：${r.url}`); } catch (e) { console.log(`  补充材料跳过：${e.message}`); }
          if (size() >= MIN_CHARS) break;
        }
      }
      /* 还是太短，写不出解读，定时写稿时跳过；手动指定 --id 时照写。
         短帖子（X）记进不写清单；网页记进「缺原文」清单，下次再试，重要的会开 Issue 提醒人 */
      const chars = size();
      if (!only && chars < MIN_CHARS) {
        const post = isXPost(c.url);
        console.log(`  · 跳过：材料只有 ${chars} 字，少于 ${MIN_CHARS} 字，写不出解读。已记进 ${post ? "skip.json" : "needs-source.json，下次再试"}；确实要写就用 --id 指定`);
        if (post) { thin++; skipList.push({ id: c.id, reason: `材料太短（${chars} 字），自动跳过`, title: c.title, at: new Date().toISOString() }); }
        else needs = noteNeedsSource(needs, c, { chars, reason: `官方页面只读到 ${chars} 字` });
        continue;
      }
      const user = [
        `今天日期：${new Date().toISOString().slice(0, 10)}`,
        /* 由发现渠道找到的选题，不把对方的标题交给模型，标题按原文自拟 */
        c.discovered_by ? "选题：见主材料（标题请根据主材料自拟，不要参考任何二手标题）" : `选题：${c.title}`,
        `主材料：${c.url}（${c.publisher}，${c.published}）`,
        c.category_hint ? `栏目建议：${c.category_hint}` : "",
        c.essay ? `体裁：个人长文（作者观点）。主材料是 ${c.publisher} 的个人文章，不是厂商发布。按系统提示里「个人长文」一节写。` : "",
        ...Object.entries(texts).map(([u, t]) => `\n<source url="${u}">\n${t}\n</source>`)
      ].filter(Boolean).join("\n");

      /* 写稿后的整理：定 slug、补日期和来源、记流水线、自动修格式、精简 AI 总结。自修后的稿子也走一遍 */
      const prepare = async (a, slug = null) => {
        a.slug = slug || slugify(a, c);
        /* 不覆盖已有文章：撞名时加候选 ID 后缀 */
        if (!slug && fs.existsSync(path.join(CONTENT, `${a.slug}.json`))) a.slug = `${a.slug.slice(0, 70)}-${c.id.slice(0, 6)}`;
        a.date ||= (c.published || new Date().toISOString()).slice(0, 10);
        a.status = "published";        // 合并进 main 即发布；审核在合并请求里完成
        a.verified = false;            // 编辑核对后改成 true，页面才显示「已核对」
        a.publisher ||= c.publisher;
        a.sources ||= {};
        a.sources.main ||= { title: c.title, publisher: c.publisher, date: (c.published || "").slice(0, 10), url: c.url };
        a.pipeline = { origin: mock ? "mock" : "auto", candidate: c.id, tier: c.tier, ...(c.essay ? { essay: true } : {}), via: c.via || null, provider: mock ? "mock" : PROVIDER, model: mock ? "mock" : DEFAULT_MODEL, generated_at: new Date().toISOString() };
        /* 个人长文：文章页标「作者观点」，文末说明观点属于原作者 */
        if (c.essay) a.essay = true; else delete a.essay;

        /* 自动修正格式小问题：图里写成文字的数值转成数字 */
        const fixes = normalizeArticle(a);
        if (fixes.length) console.log(`  自动修正 ${fixes.length} 处格式：${fixes.slice(0, 3).join("；")}${fixes.length > 3 ? "……" : ""}`);
        /* AI 总结超过 300 字：让模型精简一次；还不行就按句子截短 */
        const aiLen = t => [...String(t || "").replace(/\s/g, "")].length;
        if (aiLen(a.ai_summary) > 300) {
          const before = aiLen(a.ai_summary);
          try { const short = await shortenText({ text: a.ai_summary, max: 280, mock }); if (aiLen(short) >= 100 && aiLen(short) <= 300) a.ai_summary = short; } catch (e) { console.log(`  精简 AI 总结失败：${e.message}`); }
          if (aiLen(a.ai_summary) > 300) a.ai_summary = trimBySentences(a.ai_summary, 300);
          console.log(`  AI 总结 ${before} 字 → ${aiLen(a.ai_summary)} 字`);
        }
        return a;
      };

      let a = await prepare(await withRetry(() => writeArticle({ system, user, schema, mock }), { retryable: { test: m => retryableWrite().test(m) }, onRetry: e => console.log(`  ↻ ${e.message.slice(0, 100)}，重写一次`) }));
      let r = validateArticle(a, { sourceTexts: texts });

      /* 自修一轮：有「必须修改」时，把校验结果交回写稿模型改一次，再校验。
         错误变少才用改过的版本；仍有错就照旧标「需修改」交给初审。WG_SELF_REPAIR=0 可关掉 */
      if (r.errors.length && (!mock || process.env.WG_SELF_REPAIR === "force") && process.env.WG_SELF_REPAIR !== "0") {
        const firstErrors = r.errors.length;
        console.log(`  校验有 ${firstErrors} 处必须修改，交回模型自修一轮`);
        try {
          const { pipeline, ...draft } = a;
          const fixUser = [user, "", repairPrompt(draft, r.errors)].join("\n");
          const b = await prepare(await writeArticle({ system, user: fixUser, schema, mock }), a.slug);
          const r2 = validateArticle(b, { sourceTexts: texts });
          console.log(`  自修后：${r2.errors.length} 处必须修改（原来 ${firstErrors} 处）`);
          if (r2.errors.length < firstErrors) { a = b; r = r2; }
          a.pipeline.self_repair = { before: firstErrors, after: r.errors.length };
        } catch (e) { console.log(`  自修失败，用第一版：${e.message.slice(0, 160)}`); }
      }

      const file = path.join(CONTENT, `${a.slug}.json`);
      writeJson(file, a);
      fs.mkdirSync(dataFile("reports"), { recursive: true });
      fs.writeFileSync(dataFile(`reports/${a.slug}.md`), reportMarkdown(a, r));
      if (!drafted.includes(c.id)) drafted.push(c.id);
      made.push({ slug: a.slug, title: a.title, file: path.relative(ROOT, file), errors: r.errors.length, warnings: r.warnings.length, provider: a.pipeline.provider, model: a.pipeline.model });
      console.log(`  已写入 ${path.relative(ROOT, file)}：${r.errors.length} 个必须修改，${r.warnings.length} 个待确认`);
    } catch (e) {
      if (e.blocked && !only) {
        thin++;
        console.log(`  · 跳过：${e.message}。已记进 skip.json。确实要写：在浏览器里复制原文，运行 node scripts/bot.mjs source-add --url ${c.url} --file 原文.txt，再用 --id ${c.id} 写稿`);
        skipList.push({ id: c.id, reason: `${e.message}，自动跳过`, title: c.title, at: new Date().toISOString() });
        if (!isXPost(c.url)) needs = noteNeedsSource(needs, c, { reason: e.message, blocked: true });
        continue;
      }
      if (e.blocked) console.log(`  需要人工补原文：在浏览器里复制原文，运行 node scripts/bot.mjs source-add --url ${c.url} --file 原文.txt`);
      failed++;
      console.log(`  ✗ 失败：${e.message}`);
      if (process.env.GITHUB_ACTIONS) console.log(`::warning::写稿失败（${c.title.slice(0, 60)}）：${e.message.slice(0, 300)}`);
    }
  }
  writeJson(dataFile("drafted.json"), drafted);
  writeJson(dataFile("new-drafts.json"), made);
  if (thin) writeJson(dataFile("skip.json"), skipList.slice(-500));
  writeJson(dataFile("needs-source.json"), pruneNeedsSource(needs, { drafted, skipped: skipList.map(x => x.id) }));
  /* 一篇都没写成就让工作流变红，免得「绿了但什么都没发生」 */
  if (failed && !made.length) { console.log(`::error::${failed} 篇全部写稿失败，见上面的日志`); process.exitCode = 1; }
}

main().catch(e => { console.error(e); process.exit(1); });
