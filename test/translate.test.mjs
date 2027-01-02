import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { collectSegments, applySegments, checkTranslation, numbersZh, numbersEn, translateArticle, sourceHash, parseMap } from "../scripts/lib/translate.mjs";
import { translationProblems } from "../scripts/ci/automerge-check.mjs";

const zh = {
  slug: "demo", category: "product", publisher: "Google", date: "2026-11-18", title: "Gemini 发布：100 万 token 上下文，输入每百万 token 3 美元",
  summary: "11 月 18 日上线。", ai_summary: "总结", brief: ["约 101 万", "排第 3"], status: "published", verified: false, pipeline: { tier: "official" },
  sections: [{ h: "这是什么", blocks: [{ p: "参数 3 万亿，增长 50%–80%。" }, { fig: { type: "kpi", title: "数字", items: [{ value: 1, unit: "百万 token", label: "上下文" }] } },
    { fig: { type: "quote", text: "We are excited.", zh: "我们很兴奋。", who: "CEO", source_url: "https://x" } }] }],
  sources: { main: { title: "Intro", url: "https://g.dev/x", date: "2026-11-18", publisher: "Google" }, note: "数据来自官方。" },
  claims: [{ text: "上下文 100 万 token", value: "1M", source_url: "https://g.dev/x", quote: "1M tokens", as_written: "100 万" }]
};

test("翻译：只拆要翻的中文字段，数值、链接、原文引语不进模型", () => {
  const segs = collectSegments(zh);
  const paths = segs.map(s => s.path.join("."));
  assert.ok(paths.includes("title") && paths.includes("sections.0.blocks.1.fig.items.0.unit") && paths.includes("claims.0.as_written"));
  assert.ok(!paths.some(p => /value|url|quote|\.zh$|pipeline|date/.test(p)), paths.join(" "));
  assert.equal(segs.find(s => s.path.join(".") === "title").where, "headline");
});

test("翻译：中文数量级和英文写法按数值对上", () => {
  assert.deepEqual(numbersZh("100 万、3 万亿、1,195 亿、8B、约 101 万"), ["1000000", "3000000000000", "119500000000", "8000000000", "1010000"]);
  const en = numbersEn("1M tokens, 3 trillion, $119.5 billion, 8B, about 1.01 million, Nov. 18, ranked third");
  for (const n of ["1000000", "3000000000000", "119500000000", "8000000000", "1010000", "11", "18", "3"]) assert.ok(en.has(n), n);
});

test("翻译：漏数字、残留中文、缺片段都会被找出来", () => {
  const segs = collectSegments(zh);
  const good = Object.fromEntries(segs.map(s => [s.id, `x ${numbersZh(s.text).join(" ")}`]));
  assert.deepEqual(checkTranslation(segs, good), []);
  const t = segs.find(s => s.path.join(".") === "title").id;
  const bad = { ...good, [t]: "Gemini launches with a 1M-token context", s2: "上线了" };
  delete bad[segs.at(-1).id];
  const p = checkTranslation(segs, bad).map(x => `${x.id} ${x.msg}`).join("\n");
  assert.match(p, new RegExp(`${t} numbers missing or changed: 3`));
  assert.match(p, /s2 still contains Chinese/);
  assert.match(p, /missing translation/);
});

test("翻译：填回结构、去掉引语的中文译文、记下中文稿指纹；数字错时让模型修一次", async () => {
  let fixed = 0;
  const mock = (stage, segs) => {
    if (stage === "fix") { fixed++; return Object.fromEntries(segs.map(s => [s.id, `fixed ${numbersZh(s.text).join(" ")}`])); }
    return Object.fromEntries(segs.map(s => [s.id, s.path[0] === "title" ? "Gemini launches" : `${stage} ${numbersZh(s.text).join(" ")}`]));
  };
  const r = await translateArticle(zh, { mock });
  assert.ok(r.article, JSON.stringify(r.problems));
  assert.ok(fixed >= 1);
  const en = r.article;
  assert.equal(en.lang, "en");
  assert.equal(en.translated_from, sourceHash(zh));
  assert.equal(en.sections[0].blocks[1].fig.items[0].value, 1);
  assert.equal(en.sections[0].blocks[2].fig.zh, undefined);
  assert.equal(en.sections[0].blocks[2].fig.text, "We are excited.");
  assert.equal(en.claims[0].value, "1M");
  assert.equal(en.pipeline, undefined);
  assert.equal(zh.title.startsWith("Gemini 发布"), true, "不改原稿");
  assert.equal(sourceHash({ ...zh, verified: true, _pub: "x" }), sourceHash(zh), "改核对标记不算改稿");
});

test("翻译：模型回复里的 JSON 能拆出来", () => {
  assert.deepEqual(parseMap('好的\n```json\n{"s1": "A",\n"s2": "B",}\n```'), { s1: "A", s2: "B" });
  assert.deepEqual(parseMap('{"segments": {"s1": "A"}}'), { s1: "A" });
});

test("自动合并：英文版 PR 只能改 content/en，不能有中文", () => {
  const pr = { headRefName: "translate/20261124", labels: [{ name: "auto-publish" }], files: [{ path: "content/en/demo.json" }] };
  const ok = { lang: "en", translated_from: "abc", title: "Gemini launches", sections: [{ blocks: [{ fig: { type: "quote", text: "x" } }] }] };
  assert.deepEqual(translationProblems(pr, { "content/en/demo.json": ok }, { label: "auto-publish" }), []);
  assert.match(translationProblems(pr, { "content/en/demo.json": { ...ok, summary: "还有中文" } }, { label: "auto-publish" }).join(), /还有 1 处中文/);
  assert.match(translationProblems({ ...pr, files: [{ path: "content/articles/demo.json" }] }, {}, { label: "auto-publish" }).join(), /不是英文版文件/);
  assert.match(translationProblems({ ...pr, headRefName: "draft/x" }, { "content/en/demo.json": ok }, { label: "auto-publish" }).join(), /不是翻译流水线/);
});

test("构建：有译文的文章生成 en/ 页面，互相链接；中文稿改过后旧译文不上线", async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "lj-en-"));
  const content = path.join(tmp, "articles"), contentEn = path.join(tmp, "en"), dist = path.join(tmp, "dist");
  fs.mkdirSync(content); fs.mkdirSync(contentEn);
  const zh2 = { ...zh, slug: "other", title: "另一篇：没有译文" };
  fs.writeFileSync(path.join(content, "demo.json"), JSON.stringify(zh));
  fs.writeFileSync(path.join(content, "other.json"), JSON.stringify(zh2));
  const { article } = await translateArticle(zh, { mock: (stage, segs) => Object.fromEntries(segs.map(s => [s.id, `${s.path[0] === "title" ? "Gemini launches" : "en"} ${numbersZh(s.text).join(" ")}`])) });
  fs.writeFileSync(path.join(contentEn, "demo.json"), JSON.stringify(article));
  fs.writeFileSync(path.join(contentEn, "other.json"), JSON.stringify({ ...article, slug: "other", translated_from: "old" }));
  const env = { ...process.env, WG_CONTENT: content, WG_CONTENT_EN: contentEn, WG_DIST: dist, WG_SITE_URL: "https://lyra.example" };
  execFileSync("node", ["scripts/build.mjs"], { env, stdio: "pipe" });
  const enPage = fs.readFileSync(path.join(dist, "en/a/demo.html"), "utf8");
  assert.match(enPage, /<html lang="en"/);
  assert.match(enPage, /Gemini launches 1000000 3/);
  assert.match(enPage, /href="\.\.\/\.\.\/a\/demo\.html"[^>]*>中文/);
  assert.match(enPage, /hreflang="zh-CN" href="https:\/\/lyra\.example\/a\/demo\.html"/);
  assert.match(enPage, /In one minute|Key points/);   /* 速览框用英文界面文字 */
  assert.ok(!fs.existsSync(path.join(dist, "en/a/other.html")), "中文稿改过的旧译文不应上线");
  assert.match(fs.readFileSync(path.join(dist, "a/other.html"), "utf8"), /href="\.\.\/en\/index\.html"[^>]*>EN/);
  assert.match(fs.readFileSync(path.join(dist, "a/demo.html"), "utf8"), /href="\.\.\/en\/a\/demo\.html"[^>]*>EN/);
  assert.match(fs.readFileSync(path.join(dist, "en/rss.xml"), "utf8"), /https:\/\/lyra\.example\/en\/a\/demo\.html/);
  assert.match(fs.readFileSync(path.join(dist, "sitemap.xml"), "utf8"), /\/en\/a\/demo\.html/);
  assert.ok(!/\{\{\w+\}\}/.test(enPage), "模板占位符都要替换掉");
  fs.rmSync(tmp, { recursive: true, force: true });
});

test("翻译：连字符写法算对，长串数字要改成 trillion / billion", () => {
  assert.deepEqual(checkTranslation([{ id: "s1", text: "后训练 3 万亿参数的模型" }], { s1: "post-training a 3-trillion-parameter model" }), []);
  /* 1,200 万像素 = 12 MP / 12-megapixel（Google 智能眼镜那篇因此卡住过） */
  for (const en of ["a 12 MP camera", "a 12MP camera", "a 12-megapixel camera", "12 megapixels"])
    assert.deepEqual(checkTranslation([{ id: "s1", text: "内置 1,200 万像素相机" }], { s1: en }), [], en);
  assert.equal(checkTranslation([{ id: "s1", text: "内置 1,200 万像素相机" }], { s1: "a 13 MP camera" }).length, 1);
  assert.match(checkTranslation([{ id: "s1", text: "3 万亿参数" }], { s1: "3,000,000,000,000 parameters" })[0].msg, /long digit strings/);
  assert.deepEqual(checkTranslation([{ id: "s1", text: "16,843 美元" }], { s1: "$16,843" }), []);
});

test("翻译：图里写成中文的数值和状态（「数千」「未公布价格」）也要翻", () => {
  const segs = collectSegments({ title: "t", sections: [{ blocks: [{ fig: { type: "columns", items: [{ label: "步数", value: "数千" }, { label: "价格", status: "未公布价格", value: 3 }] } }] }], status: "published" });
  const paths = segs.map(s => s.path.join("."));
  assert.ok(paths.includes("sections.0.blocks.0.fig.items.0.value") && paths.includes("sections.0.blocks.0.fig.items.1.status"), paths.join(" "));
});

test("分享：文章页有分享按钮、X 链接和二维码；开了 WG_OG 每篇用自己的分享图", async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "lj-og-"));
  const content = path.join(tmp, "articles"), dist = path.join(tmp, "dist");
  fs.mkdirSync(content);
  fs.writeFileSync(path.join(content, "demo.json"), JSON.stringify(zh));
  execFileSync("node", ["scripts/build.mjs"], { env: { ...process.env, WG_CONTENT: content, WG_CONTENT_EN: path.join(tmp, "none"), WG_DIST: dist, WG_SITE_URL: "https://lyra.example", WG_OG: "1" }, stdio: "pipe" });
  const page = fs.readFileSync(path.join(dist, "a/demo.html"), "utf8");
  assert.match(page, /og:image" content="https:\/\/lyra\.example\/og\/demo\.png"/);
  assert.match(page, /data-share-open/);
  assert.match(page, /https:\/\/x\.com\/intent\/tweet\?text=Gemini[^"]*&amp;url=https%3A%2F%2Flyra\.example%2Fa%2Fdemo\.html/);
  assert.match(page, /<svg class="qr"/);
  assert.ok(fs.existsSync(path.join(dist, "og/_src/demo.html")));
  assert.match(fs.readFileSync(path.join(dist, "og/_src/demo.html"), "utf8"), /width:1200px;height:630px/);
  fs.rmSync(tmp, { recursive: true, force: true });
});

test("二维码：版本随网址长度变化，太长会报错", async () => {
  const { qrMatrix } = await import("../scripts/lib/qr.mjs");
  assert.equal(qrMatrix("https://x.co/a").length, 21);
  assert.equal(qrMatrix("https://excaliburx-bot.github.io/Lyra-Jade/en/a/openai-computer-use-healthcare-agents.html").length, 41);
  assert.throws(() => qrMatrix("x".repeat(300)), /太长/);
});

test("翻译：引语卡片的头衔（role）是中文时也要翻", () => {
  const segs = collectSegments({ title: "t", sections: [{ blocks: [{ fig: { type: "quote", text: "Hi.", who: "Greg", role: "OpenAI 总裁", source_url: "https://x" } }] }] });
  assert.ok(segs.some(s => s.path.at(-1) === "role"));
});

test("翻译：长文分批，每批都带全文和已翻好的部分", async () => {
  const { batches, translateUser } = await import("../scripts/lib/translate.mjs");
  const segs = Array.from({ length: 10 }, (_, i) => ({ id: `s${i + 1}`, where: "p", text: "字".repeat(1000) }));
  const bs = batches(segs, 3000);
  assert.deepEqual(bs.map(b => b.length), [3, 3, 3, 1]);
  const u = translateUser({ title: "t" }, segs, "", { only: bs[1], done: { s1: "A" } });
  assert.match(u, /do NOT translate this part/);
  assert.match(u, /Already translated[\s\S]*s1 A/);
  assert.match(u, /\(s4…s6, 3 in total\)/);
  let calls = 0;
  const r = await translateArticle(zh, { mock: (stage, ss, user) => { calls++; return Object.fromEntries(ss.map(s => [s.id, `${s.path[0] === "title" ? "Gemini launches" : "en"} ${numbersZh(s.text).join(" ")}`])); } });
  assert.ok(r.article && calls >= 2);
});

test("翻译：千瓦时、千米里的「千」是单位，不是数量级", () => {
  assert.deepEqual(numbersZh("耗电大约 0.4 千瓦时，跑了 5 千米"), ["0.4", "5"]);
  assert.deepEqual(numbersZh("3 千人"), ["3000"]);
});

test("翻译：「100 多亿」「50 余万」按数量级算，英文写 over 10 billion 也能对上", () => {
  assert.deepEqual(numbersZh("7000 万到 160 多亿参数，50 余万条"), ["70000000", "16000000000", "500000"]);
  const segs = [{ id: "s1", text: "模型从 7000 万到 100 多亿参数" }];
  assert.deepEqual(checkTranslation(segs, { s1: "Models ranged from 70 million to over 10 billion parameters" }), []);
});

test("翻译：代码本身不翻，只翻中文注释和引号里的中文字符串，填回时其他行原样保留", () => {
  const code = "# 默认示例（更快）\n--updates 50 --teams 128\nrun() // 运行一次\nprint('你好')\nmsg = {\"content\": \"读一下这份长文档\"}  # 发给模型";
  const a = { title: "标题", sections: [{ blocks: [{ type: "code", code }] }], status: "published" };
  const segs = collectSegments(a);
  const cs = segs.filter(s => s.line !== undefined);
  assert.deepEqual(cs.map(s => [s.line, s.text]), [[0, "默认示例（更快）"], [2, "运行一次"], [3, "你好"], [4, "发给模型"], [4, "读一下这份长文档"]]);
  const EN = { "默认示例（更快）": "Default example (faster)", "运行一次": "run once", "你好": "hello", "发给模型": "send to the model", "读一下这份长文档": "Read this long document", "标题": "Title" };
  const map = Object.fromEntries(segs.map(s => [s.id, EN[s.text]]));
  const en = applySegments(a, segs, map);
  assert.equal(en.sections[0].blocks[0].code, "# Default example (faster)\n--updates 50 --teams 128\nrun() // run once\nprint('hello')\nmsg = {\"content\": \"Read this long document\"}  # send to the model");
});

test("翻译：示例提示词（lang 为 text、markdown）整行翻，保留缩进和行首标记；引号外还有中文的代码行也整行翻", () => {
  const a = { title: "标题", status: "published", sections: [{ blocks: [
    { fig: { type: "code", lang: "text", code: "主标题：“秋日咖啡市集”，放在上方\n\n  - 不要任何其他文字" } },
    { fig: { type: "code", lang: "bash", code: "echo 你好 > out.txt" } }] }] };
  const segs = collectSegments(a).filter(s => s.line !== undefined);
  assert.deepEqual(segs.map(s => [s.line, s.pre, s.text]), [[0, "", "主标题：“秋日咖啡市集”，放在上方"], [2, "  - ", "不要任何其他文字"], [0, "", "echo 你好 > out.txt"]]);
  const en = applySegments(a, segs, { [segs[0].id]: "Main title: “Autumn Coffee Market”, at the top", [segs[1].id]: "No other text", [segs[2].id]: "echo hello > out.txt" });
  assert.equal(en.sections[0].blocks[0].fig.code, "Main title: “Autumn Coffee Market”, at the top\n\n  - No other text");
  assert.equal(en.sections[0].blocks[1].fig.code, "echo hello > out.txt");
});

test("英文版检查：中文官网的链接（url、source_url）和原文引语不算残留中文", async () => {
  const { translationProblems } = await import("../scripts/ci/automerge-check.mjs");
  const pr = { headRefName: "translate/x", labels: [{ name: "auto-publish" }], files: [{ path: "content/en/x.json" }] };
  const u = "https://seed.bytedance.com/zh/blog/细节更清晰";
  const ok = { lang: "en", translated_from: "abc", title: "Seed3D 3.0", sources: { main: { url: u } }, claims: [{ source_url: u, quote: "支持最高 4K" }] };
  assert.deepEqual(translationProblems(pr, { "content/en/x.json": ok }, { label: "auto-publish" }), []);
  const bad = { ...ok, title: "Seed3D 3.0 正式发布" };
  assert.ok(translationProblems(pr, { "content/en/x.json": bad }, { label: "auto-publish" }).some(m => m.includes("还有 1 处中文")));
});

test("数字核对：区间只在后一个数后写数量级（240–340 万、2.4–3.4 million）", () => {
  assert.deepEqual(numbersZh("约 240–340 万卢布（约 29,000–41,500 美元）"), ["2400000", "3400000", "29000", "41500"]);
  assert.deepEqual(numbersZh("2~3 亿"), ["200000000", "300000000"]);
  assert.deepEqual(numbersZh("第 3-5 章"), ["3", "5"]);
  const en = numbersEn("about 2.4–3.4 million rubles (about $29,000–$41,500), or $1 to 2 billion");
  for (const k of ["2400000", "3400000", "29000", "41500", "1000000000", "2000000000"]) assert.ok(en.has(k), k);
});

test("数字核对：折扣按「便宜百分之几」对，写反要拦下；分数可以写成单词", async () => {
  const { checkTranslation } = await import("../scripts/lib/translate.mjs");
  const bad = (zh, en) => checkTranslation([{ id: "s1", text: zh }], { s1: en }).length;
  assert.equal(bad("文本低至 5 折", "text models up to 50% off"), 0);
  assert.equal(bad("5 折", "Half price"), 0);
  assert.equal(bad("DeepSeek 减 50%（即 5 折），Gemma 减 15%", "DeepSeek is 50% off and Gemma is 15% off"), 0);
  assert.equal(bad("打 8 折", "20% off"), 0);
  assert.equal(bad("打 8 折", "you pay 80% of the list price"), 0);
  assert.equal(bad("打 8.5 折", "15% off"), 0);
  assert.equal(bad("打 95 折", "5% off"), 0);
  assert.equal(bad("打 95 折", "95% off"), 1, "方向写反");
  assert.equal(bad("打 8 折", "80% off"), 1, "方向写反");
  assert.equal(bad("文本低至 5 折", "text models are discounted"), 1, "漏了折扣");
  assert.equal(bad("成本约 1/3", "at roughly a third of the cost"), 0);
  assert.equal(bad("成本约 1/3", "about one-third the cost"), 0);
  assert.equal(bad("占 2/3", "two-thirds of the total"), 0);
  assert.equal(bad("成本约 1/3", "about a quarter of the cost"), 1);
  assert.equal(bad("快 5 倍", "50% faster"), 1, "不是折扣的数字照旧核对");
});

test("数字核对：句首的 Fifty-eight 就是 58，写成别的数仍会拦下", () => {
  assert.ok(numbersEn("Fifty-eight sounds scary").has("58"));
  assert.ok(numbersEn("about twenty two tasks").has("22"));
  assert.ok(numbersEn("ninety-one of them").has("91"));
  assert.ok(numbersEn("Sixty people").has("60"));
  const segs = [{ id: "s1", text: "58 种听起来吓人" }];
  assert.deepEqual(checkTranslation(segs, { s1: "Fifty-eight sounds like a lot." }), []);
  assert.equal(checkTranslation(segs, { s1: "Fifty-nine sounds like a lot." }).length, 1);
});

/* ---------- 照抄、留着的中文、示例断行（scripts/lib/en-examples.mjs） ---------- */
const poem = {
  slug: "poem", title: "让它写诗", summary: "先输入「举头望明」。", status: "published", pipeline: { keep_zh: ["举头望明", "月"] },
  sections: [{ h: "动手", blocks: [
    { p: "运行 `python tiny_poet.py START=明月`，它接着「举头望明」往下写，猜出「月」。" },
    { p: "配置写成 KEY=你的密钥，第 1 月先别改 config.json。" }
  ] }], sources: { main: { title: "x" } }
};
const poemEn = { ...Object.fromEntries(collectSegments(poem).map(s => [s.id, "x"])) };
const idOf = p => collectSegments(poem).find(s => s.path.join(".") === p).id;
poemEn[idOf("sections.0.blocks.0.p")] = "Run `python tiny_poet.py START=明月` (明月 means “bright moon”). It continues 举头望明 (“I raise my head to look at the bright”) and guesses “月” (moon).";
poemEn[idOf("sections.0.blocks.1.p")] = "Write KEY=your key, and leave config.json alone in month 1.";
poemEn[idOf("summary")] = "Start with a line of a Tang poem.";

test("翻译：命令和文件名要照抄，诗句要留中文，都写在段落标签里给模型看", async () => {
  const { translateUser } = await import("../scripts/lib/translate.mjs");
  const segs = collectSegments(poem), a = segs.find(s => s.id === idOf("sections.0.blocks.0.p")), b = segs.find(s => s.id === idOf("sections.0.blocks.1.p"));
  assert.ok(a.copy.includes("START=明月") && a.copy.includes("tiny_poet.py"));
  assert.deepEqual(a.keep, ["举头望明", "月"]);
  assert.deepEqual(b.copy, ["KEY=", "config.json"]);   /* 「你的密钥」是请读者填的，要翻；「1 月」不是诗里的「月」 */
  assert.equal(b.keep, undefined);
  const u = translateUser(poem, segs);
  assert.match(u, /copy exactly: START=明月/);
  assert.match(u, /never pinyin: 举头望明 , 月/);
});

test("翻译：命令被翻掉、诗句写成拼音、漏了意思、多出别的中文，都会被拦下", () => {
  const segs = collectSegments(poem), p = idOf("sections.0.blocks.0.p");
  const msgs = en => checkTranslation(segs, { ...poemEn, [p]: en }).map(x => x.msg).join("\n");
  assert.deepEqual(checkTranslation(segs, poemEn), []);
  assert.match(msgs(poemEn[p].replace("START=明月", "START=bright moon")), /copy this exactly.*START=明月/);
  assert.match(msgs(poemEn[p].replace("举头望明", "ju tou wang ming")), /keep 「举头望明」 in Chinese/);
  const only = { ...poem, sections: [{ h: "动手", blocks: [{ p: "「举头望明」" }] }] }, os1 = collectSegments(only), id = os1.find(s => s.path.join(".") === "sections.0.blocks.0.p").id;
  assert.match(checkTranslation(os1, { ...Object.fromEntries(os1.map(s => [s.id, "x"])), [id]: "“举头望明”" }).map(x => x.msg).join(), /add the English meaning/);
  assert.match(msgs(poemEn[p] + " 然后"), /still contains Chinese.*然后/);
  /* 没写 keep_zh 的文章，一个中文字都不能留 */
  const plain = { ...poem, pipeline: {} }, ps = collectSegments(plain);
  assert.match(checkTranslation(ps, poemEn).map(x => x.msg).join("\n"), /still contains Chinese/);
});

test("自动合并：英文版里的中文，只认主分支中文稿列出来的，译文自己加名单不算", () => {
  const f = "content/en/poem.json", pr = { headRefName: "translate/poem", labels: [{ name: "auto-publish" }], files: [{ path: f }] };
  const en = { slug: "poem", lang: "en", translated_from: "h", summary: poemEn[idOf("sections.0.blocks.0.p")] };
  assert.deepEqual(translationProblems(pr, { [f]: en }, { label: "auto-publish", zhDocs: { [f]: poem } }), []);
  assert.match(translationProblems(pr, { [f]: en }, { label: "auto-publish" }).join(), /处中文/);
  assert.match(translationProblems(pr, { [f]: { ...en, pipeline: { keep_zh: ["随便"] }, summary: "随便 something" } }, { label: "auto-publish", zhDocs: { [f]: poem } }).join(), /处中文/);
});

test("翻译：示例提示词翻长了，按手机宽度重新断行", async () => {
  const { fitExample, fitExamples, textWidth } = await import("../scripts/lib/en-examples.mjs");
  const zh = ["✅ 你要什么", "写一份春游通知，", "发到三年级家长群。", "", "- 二百字以内", "- 时间地点放最前面"].join("\n");
  const en = ["✅ What you want", "Write a spring outing notice,", "to post in the third-grade parents group this evening.", "", "- under 200 words", "- put the time and the place at the very top of the notice"].join("\n");
  const out = fitExample(zh, en), L = out.split("\n");
  assert.ok(L.every(l => textWidth(l) <= 34), out);
  assert.equal(out.replace(/\s+/g, " "), en.replace(/\s+/g, " "));   /* 一个字都没改，只换了断行 */
  assert.equal(L[0], "✅ What you want");                              /* 小标题不和下一行连起来 */
  assert.ok(L.includes("") && L.some(l => l.startsWith("- put")) && L.at(-1).startsWith("  "));
  assert.equal(fitExample(zh, "one\ntwo"), "one\ntwo");               /* 行数对不上，不动 */
  const wide = "这一行中文本来就比手机屏幕要宽很多，所以不是照着手机写的示例";
  assert.equal(fitExample(wide, en.split("\n")[2]), en.split("\n")[2]);
  const doc = code => ({ sections: [{ blocks: [{ fig: { type: "code", lang: "python", code } }] }] });
  const long = "print('a very long line of real code that must not be wrapped')";
  assert.equal(fitExamples(doc("print('短')"), doc(long), new Set(["text", ""])).sections[0].blocks[0].fig.code, long);
});

test("数字核对：「5 万 4 千」是一个数，「20 世纪 60 年代」是 1960s", () => {
  assert.deepEqual(numbersZh("中位数 5 万 4 千词，最长 200 万词"), ["54000", "2000000"]);
  assert.deepEqual(numbersZh("超过 12 万 8 千字块"), ["128000"]);
  assert.deepEqual(numbersZh("一共 5 万 3 千 2 百小时"), ["53200"]);
  assert.deepEqual(numbersZh("1 亿 2,000 万人，3 千瓦时，5 万 3 千米"), ["120000000", "3", "50000", "3"]);   /* 千瓦、千米的「千」是单位 */
  assert.deepEqual(numbersZh("20 世纪 60 年代"), ["1960"]);
  assert.deepEqual(numbersZh("用了 5 万 2 次"), ["50000", "2"]);   /* 后一个数没有单位，还是两个数 */
  const en = numbersEn("a median of 54,000 words, the 1960s, 90s style, back in the 1990s");
  for (const n of ["54000", "1960", "60", "90"]) assert.ok(en.has(n), n);
  const seg = [{ id: "s1", path: ["sections", 0, "blocks", 0, "p"], where: "paragraph", text: "资料长度中位数是 5 万 4 千词。" }];
  assert.deepEqual(checkTranslation(seg, { s1: "The median document runs 54,000 words." }), []);
  assert.match(checkTranslation(seg, { s1: "The median document runs 50,000 words." })[0].msg, /54000/);   /* 翻错了照样拦 */
});
