#!/usr/bin/env node
/* 灵感引擎每日流水线（在 Mac Studio 上由 launchd 每天跑一次，见 studio/README.md）
   线索 → 去重 → 本地模型初筛 → 回原始出处读原文并存档 → 写稿模型按格式写条目 → 校验（不过就带着问题重写一次）
   → 下载转码画面、上传 R2 → 推 data 分支 → 开 ideas/<日期> 分支和 PR

   用法：
     node scripts/ideas-daily.mjs --doctor        检查环境（命令、密钥、本地模型、仓库）
     node scripts/ideas-daily.mjs --leads         只收线索、初筛，打印排序，不写稿
     node scripts/ideas-daily.mjs --dry-run       写稿、校验、存文件，但不推送、不开 PR
     node scripts/ideas-daily.mjs                 完整运行
   其他参数：--max N（最多写几件；不写或 0 表示不限，合格的都写）--no-media（不处理画面）
   配置全部来自环境变量（studio/run.sh 从配置文件和钥匙串读好再传进来） */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { ROOT, DATA, PROMPTS } from "./lib/paths.mjs";
import { sha } from "./lib/text.mjs";
import { writeArticle, xPost, PROVIDER, KEY_OF, DEFAULT_MODEL } from "./lib/llm.mjs";
import { collectLeads, canonicalUrl, balanceOrder } from "./lib/idea-leads.mjs";
import { readSource } from "./lib/idea-source.mjs";
import { screenLeads, localReady } from "./lib/local-llm.mjs";
import { prepareCover, listMedia, pickMedia, r2Ready } from "./lib/idea-media.mjs";
import { IDEA_SCHEMA, normalizeIdea } from "./lib/idea-schema.mjs";
import { validateIdea } from "./lib/validate-idea.mjs";
import { pushData } from "./lib/push-data.mjs";

const argv = process.argv.slice(2);
const flag = f => argv.includes(f);
const opt = (f, d) => { const i = argv.indexOf(f); return i >= 0 && argv[i + 1] ? argv[i + 1] : d; };
const env = process.env;
const UNSCREENED_CAP = 10; // 没有初筛时的保护上限
const CFG = {
  repo: env.IDEAS_REPO || "ExcaliburX-Bot/Lyra-Jade",
  max: Number(opt("--max", env.IDEAS_MAX || 0)) || Infinity, // 0 或不填 = 不限件数
  minScore: Number(env.IDEAS_MIN_SCORE || 7),
  sinceDays: Number(env.IDEAS_SINCE_DAYS || 2),
  sources: (env.IDEAS_SOURCES || "github,hn,papers").split(",").map(s => s.trim()).filter(Boolean),
  local: { url: env.LOCAL_LLM_URL || "http://localhost:11434", model: env.LOCAL_LLM_MODEL || "qwen4:35b-a3b" },
  r2: { accountId: env.R2_ACCOUNT_ID, accessKey: env.R2_ACCESS_KEY_ID, secretKey: env.R2_SECRET_ACCESS_KEY, bucket: env.R2_BUCKET, publicBase: env.R2_PUBLIC_BASE },
  ghToken: env.GH_TOKEN || "",
  cookies: env.YTDLP_COOKIES_BROWSER || "",
  media: !flag("--no-media") && env.IDEAS_MEDIA !== "off"
};
const IDEAS = path.join(ROOT, "content/ideas");
/* 离线演练（测试用）：IDEAS_FIXTURE 目录里放 leads.json、sources.json（按链接索引的原文对象）、idea.json（模型输出） */
const FIX = env.IDEAS_FIXTURE ? (f => JSON.parse(fs.readFileSync(path.join(env.IDEAS_FIXTURE, f), "utf8"))) : null;
const getLeads = opts => FIX ? Promise.resolve(FIX("leads.json")) : collectLeads(opts);
const getSource = (lead, opts) => FIX ? Promise.resolve(FIX("sources.json")[lead.url]) : readSource(lead, opts);
const write = req => FIX ? Promise.resolve(FIX("idea.json")) : writeArticle(req);
const log = (...a) => console.log(...a);
const bjDay = (offsetDays = 0) => new Date(Date.now() + 8 * 3600e3 - offsetDays * 864e5).toISOString().slice(0, 10);
const git = (args, cwd = ROOT) => execFileSync("git", args, { cwd, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] }).trim();
const has = cmd => { try { execFileSync("/bin/sh", ["-c", `command -v ${cmd}`], { stdio: "ignore" }); return true; } catch { return false; } };

/* ---------- 检查环境 ---------- */
async function doctor() {
  const rows = [];
  const ok = (name, good, note = "") => rows.push(`${good ? "✓" : "✗"} ${name}${note ? `：${note}` : ""}`);
  ok("Node 22 以上", Number(process.versions.node.split(".")[0]) >= 22, process.versions.node);
  for (const c of ["git", "ffmpeg", "ffprobe", "yt-dlp"]) ok(c, has(c));
  ok("rclone（上传 R2）", !r2Ready(CFG.r2) || has("rclone"), r2Ready(CFG.r2) ? "" : "没配 R2，视频会跳过，图片引用原地址");
  ok(`本地模型 ${CFG.local.model}`, await localReady(CFG.local), CFG.local.url);
  ok(`写稿模型密钥 ${KEY_OF[PROVIDER]}`, !!env[KEY_OF[PROVIDER]], `${PROVIDER} / ${DEFAULT_MODEL}`);
  ok("GitHub 令牌 GH_TOKEN", !!CFG.ghToken);
  if (CFG.ghToken) {
    try {
      const r = await fetch(`https://api.github.com/repos/${CFG.repo}`, { headers: { authorization: `Bearer ${CFG.ghToken}`, "user-agent": "Lyra-Jade-ideas" } });
      const j = await r.json();
      ok(`仓库 ${CFG.repo} 可推送`, r.ok && j.permissions?.push, r.ok ? "" : `接口返回 ${r.status}`);
    } catch (e) { ok(`仓库 ${CFG.repo}`, false, e.message); }
  }
  ok("data 分支检出（data/）", fs.existsSync(path.join(DATA, "sources")), DATA);
  try { ok("工作区干净", git(["status", "--porcelain", "content/ideas"]) === ""); } catch (e) { ok("git 仓库", false, e.message); }
  log(rows.join("\n"));
  return rows.every(r => r.startsWith("✓"));
}

/* ---------- 去重记录：data/ideas/seen.json ---------- */
const SEEN = path.join(DATA, "ideas/seen.json");
const loadSeen = () => { try { return JSON.parse(fs.readFileSync(SEEN, "utf8")); } catch { return {}; } };
const saveSeen = s => { fs.mkdirSync(path.dirname(SEEN), { recursive: true }); fs.writeFileSync(SEEN, JSON.stringify(s, null, 1) + "\n"); };
function existingUrls() {
  const set = new Set();
  if (!fs.existsSync(IDEAS)) return set;
  for (const f of fs.readdirSync(IDEAS).filter(f => f.endsWith(".json"))) {
    try {
      const it = JSON.parse(fs.readFileSync(path.join(IDEAS, f), "utf8"));
      [it.source?.url, it.cover?.credit?.url, ...(it.links || []).map(l => l.url)].filter(Boolean).forEach(u => set.add(canonicalUrl(u)));
    } catch { /* 坏文件交给校验去报 */ }
  }
  return set;
}

/* ---------- 写一件 ---------- */
async function writeOne(lead, today, { dry }) {
  const src = await getSource(lead, { token: CFG.ghToken, cookiesFromBrowser: CFG.cookies, xPost: env.XAI_API_KEY ? xPost : null, log });
  if (existingUrls().has(canonicalUrl(src.sourceUrl))) return { skip: "已经收录过同一个原始出处" };
  if (src.text.length < 300) return { skip: "原文太短，写不出可靠的条目" };

  /* 存档原文：校验用它回查数字 */
  const arch = path.join(DATA, `sources/${sha(src.sourceUrl)}.txt`);
  fs.mkdirSync(path.dirname(arch), { recursive: true });
  fs.writeFileSync(arch, src.text);

  const system = fs.readFileSync(path.join(PROMPTS, "idea.md"), "utf8");
  const user = `今天是 ${today}（北京时间）。初筛判断：离读者 ${lead.screen?.band || "未判断"}，理由：${lead.screen?.why || "无"}。\n\n<source url="${src.sourceUrl}">\n${src.text}\n</source>${src.media?.length ? `\n\n<media>\n${listMedia(src.media)}\n</media>` : ""}`;
  let raw = await write({ system, user, schema: IDEA_SCHEMA });
  const build = r => normalizeIdea(r, { date: today, source: src, cover: { type: "none" }, via: lead.via, ideasDir: IDEAS });
  let it = build(raw);
  let res = validateIdea(it, { sourceTexts: { [src.sourceUrl]: src.text } });
  if (res.errors.length) {
    log(`    第一次校验没过（${res.errors.length} 处），带着问题重写一次`);
    raw = await write({ system, user: `${user}\n\n你上一次提交的条目没通过校验，问题如下，请全部改好后重新提交：\n${res.errors.map(e => `- ${e}`).join("\n")}\n\n上一次的条目：\n${JSON.stringify(raw)}`, schema: IDEA_SCHEMA });
    it = build(raw);
    res = validateIdea(it, { sourceTexts: { [src.sourceUrl]: src.text } });
  }
  if (res.errors.length) return { fail: `校验没过：${res.errors.slice(0, 3).join("；")}` };
  /* 文字过了再处理画面：按最终 id 存放，处理不了就用字卡 */
  const media = pickMedia(src.media, raw.covers, raw.cover_alt);
  if (CFG.media && !dry && media.length) {
    const cover = await prepareCover(it.id, media, { r2: CFG.r2, workdir: os.tmpdir(), cookiesFromBrowser: CFG.cookies, log });
    const withCover = { ...it, cover };
    if (!validateIdea(withCover, { sourceTexts: { [src.sourceUrl]: src.text } }).errors.length) it = withCover;
  }
  fs.mkdirSync(IDEAS, { recursive: true });
  return { it, warnings: res.warnings };
}

/* ---------- 推送和开 PR ---------- */
async function openPr(branch, title, body) {
  const r = await fetch(`https://api.github.com/repos/${CFG.repo}/pulls`, {
    method: "POST", headers: { authorization: `Bearer ${CFG.ghToken}`, "content-type": "application/json", "user-agent": "Lyra-Jade-ideas", accept: "application/vnd.github+json" },
    body: JSON.stringify({ title, head: branch, base: "main", body })
  });
  const j = await r.json();
  if (!r.ok) throw new Error(`开 PR 失败：${r.status} ${j.message || ""}`);
  return j.html_url;
}

async function main() {
  if (flag("--doctor")) process.exit((await doctor()) ? 0 : 1);
  const dry = flag("--dry-run"), leadsOnly = flag("--leads");
  if (!leadsOnly && !fs.existsSync(path.join(DATA, ".git"))) throw new Error(`找不到 data 分支的检出（${DATA}）：先按 studio/README.md 运行 studio/install.sh`);
  const today = bjDay(), since = bjDay(CFG.sinceDays);
  log(`灵感引擎 · ${today}（线索从 ${since} 起，${CFG.max === Infinity ? "不限件数" : `最多写 ${CFG.max} 件`}，写稿模型 ${PROVIDER}/${DEFAULT_MODEL}${dry ? "，试运行" : ""}）`);

  /* 1. 线索 + 去重 */
  const seen = loadSeen(), have = existingUrls();
  let leads = (await getLeads({ sinceDate: since, sources: CFG.sources, log })).filter(l => !seen[l.url] && !have.has(l.url));
  log(`  去重后 ${leads.length} 条`);

  /* 2. 初筛 */
  const scores = await screenLeads(leads, { ...CFG.local, log });
  leads = leads.map((l, i) => ({ ...l, screen: scores?.[i] || null }));
  const ranked = scores
    ? balanceOrder(leads.filter(l => l.screen && l.screen.score >= CFG.minScore).sort((a, b) => b.screen.score - a.screen.score || (b.signal || 0) - (a.signal || 0)))
    // 本地模型不可用时没有初筛，不能“合格的都写”：最多取 UNSCREENED_CAP 条，免得把整张趋势榜都写一遍
    : leads.sort((a, b) => (b.srcs?.length || 1) - (a.srcs?.length || 1) || (b.signal || 0) - (a.signal || 0)).slice(0, Math.min(CFG.max, UNSCREENED_CAP) * 3);
  if (!scores) log(`  ⚠ 没有初筛（本地模型不可用），今天最多写 ${Math.min(CFG.max, UNSCREENED_CAP)} 件`);
  if (scores) leads.filter(l => l.screen && l.screen.score < CFG.minScore).forEach(l => { seen[l.url] = { date: today, status: "low", score: l.screen.score }; });
  log(`  初筛留下 ${ranked.length} 条：`);
  ranked.slice(0, 20).forEach(l => log(`    ${l.screen ? `[${l.screen.score} ${l.screen.band}]` : "[-]"} ${l.title} ${l.url}${l.screen?.why ? ` —— ${l.screen.why}` : ""}`));
  if (leadsOnly) return;

  /* 3. 逐条写，直到写够 */
  const written = [], notes = [];
  const cap = scores ? CFG.max : Math.min(CFG.max, UNSCREENED_CAP);
  for (const lead of (cap === Infinity ? ranked : ranked.slice(0, cap * 3))) {
    if (written.length >= cap) break;
    log(`  ▶ ${lead.title}（${lead.url}）`);
    try {
      const r = await writeOne(lead, today, { dry });
      if (r.it) {
        r.it.pos = written.length + 1;
        fs.writeFileSync(path.join(IDEAS, `${r.it.id}.json`), JSON.stringify(r.it, null, 1) + "\n");
        written.push(r.it); seen[lead.url] = { date: today, status: "written", id: r.it.id };
        notes.push(`- **${r.it.title}**（${r.it.band} · ${r.it.cover.type}）· [原始出处](${r.it.source.url})${lead.screen ? ` · 初筛 ${lead.screen.score} 分` : ""}${r.warnings.length ? `\n  - 待人工确认：${r.warnings.slice(0, 3).join("；")}` : ""}`);
        log(`    ✓ ${r.it.id}`);
      } else {
        seen[lead.url] = { date: today, status: r.skip ? "skip" : "failed", reason: r.skip || r.fail };
        log(`    – ${r.skip || r.fail}`);
      }
    } catch (e) {
      seen[lead.url] = { date: today, status: "failed", reason: String(e.message).slice(0, 200) };
      log(`    ✗ ${String(e.message).split("\n")[0]}`);
    }
  }
  saveSeen(seen);
  log(`  写好 ${written.length} 件`);
  if (dry) { log("  试运行：文件已写到 content/ideas 和 data/，没有推送"); return; }

  /* 4. 推 data（原文存档和去重记录）*/
  /* 推不上去也照样开 PR：稿子已经写好了，不能因为存档没推成就丢掉 */
  let dataNote = "";
  try { pushData(DATA, `ideas: ${today} 线索记录和原文存档`, ["sources", "ideas/seen.json"]); }
  catch (e) { log(`  ⚠ ${e.message}`); dataNote = "\n\n⚠ 原文存档没能推到 data 分支，这次的数字没法自动回查，合并前请人工核对。"; }
  if (!written.length) { log("  今天没有写出合格的条目，不开 PR"); return; }

  /* 5. 条目开分支和 PR */
  const branch = `ideas/${today}-${Date.now().toString(36).slice(-4)}`;
  git(["checkout", "-q", "-b", branch]);
  git(["add", ...written.map(it => `content/ideas/${it.id}.json`)]);
  git(["commit", "-q", "-m", `灵感引擎：${today} 收录 ${written.length} 件`]);
  git(["push", "-q", "-u", "origin", branch]);
  const url = await openPr(branch, `灵感引擎：${today} 收录 ${written.length} 件`,
    `Mac Studio 上的灵感引擎流水线自动生成。每件都回到原始出处写成，数字已对照存档原文。\n\n${notes.join("\n")}${dataNote}\n\n合并后自动上线。不想要哪件，在这个分支里删掉对应的 JSON 再合并。`);
  git(["checkout", "-q", "main"]);
  log(`  PR：${url}`);
}

main().catch(e => { console.error(`出错：${e.stack || e.message}`); process.exit(1); });
