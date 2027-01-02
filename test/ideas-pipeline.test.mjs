/* 灵感引擎流水线：线索解析、README 画面、初筛解析、条目整理 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { parseTrending, parseShowHN, parseHfPapers, balanceOrder, mergeLeads, canonicalUrl, collectLeads } from "../scripts/lib/idea-leads.mjs";
import { readmeMedia, githubIn, repoOf } from "../scripts/lib/idea-source.mjs";
import { quoteFound } from "../scripts/lib/text.mjs";
import { parseScreen, screenPrompt } from "../scripts/lib/local-llm.mjs";
import { videoArgs, rcloneEnv, r2Ready, listMedia, pickMedia, prepareCover } from "../scripts/lib/idea-media.mjs";
import { normalizeIdea, slug, IDEA_SCHEMA } from "../scripts/lib/idea-schema.mjs";

test("链接统一：GitHub 只到仓库，X 只到帖子", () => {
  assert.equal(canonicalUrl("https://github.com/a/b/tree/main/docs?x=1"), "https://github.com/a/b");
  assert.equal(canonicalUrl("https://twitter.com/foo/status/123?s=20"), "https://x.com/foo/status/123");
  assert.equal(canonicalUrl("https://github.com/topics/ai"), "https://github.com/topics/ai");
  assert.equal(repoOf("https://github.com/a/b.git"), "a/b");
});

test("GitHub 趋势榜 HTML", () => {
  const html = `<article class="Box-row"><h2 class="h3"><a href="/jundot/omlx" class="Link">jundot / omlx</a></h2>
    <p class="col-9 color-fg-muted">LLM inference, optimized for your Mac &amp; more</p><span class="d-inline-block float-sm-right">1,234 stars today</span></article>
    <article class="Box-row"><h2><a href="/a/b">a/b</a></h2></article>`;
  const r = parseTrending(html);
  assert.equal(r.length, 2);
  assert.deepEqual([r[0].url, r[0].desc, r[0].signal], ["https://github.com/jundot/omlx", "LLM inference, optimized for your Mac & more", 1234]);
});

test("Show HN 解析和线索合并", () => {
  const hn = parseShowHN({ hits: [{ title: "Show HN: Mcpmount – mount MCP", url: "https://github.com/Xopoko/mcpmount", points: 40, objectID: "9", created_at: "2026-12-07T01:00:00Z" }, { title: "no url" }] });
  assert.equal(hn.length, 1);
  assert.equal(hn[0].title, "Mcpmount – mount MCP");
  const m = mergeLeads([[{ src: "github-trending", url: "https://github.com/Xopoko/mcpmount", signal: 10 }], hn]);
  assert.equal(m.length, 1);
  assert.deepEqual(m[0].srcs, ["github-trending", "show-hn"]);
  assert.equal(m[0].signal, 40);
});

test("小互来源已停用：旧配置里的 xiaohu 只提示、不发请求", async () => {
  const logs = [];
  const realFetch = globalThis.fetch;
  let calls = 0;
  globalThis.fetch = async () => { calls++; throw new Error("不该发请求"); };
  try {
    const r = await collectLeads({ sinceDate: "2026-12-01", sources: ["xiaohu"], log: m => logs.push(m) });
    assert.deepEqual(r, []);
    assert.equal(calls, 0);
    assert.match(logs.join("\n"), /已停用/);
  } finally { globalThis.fetch = realFetch; }
});

test("README 里的演示画面：视频优先，跳过徽章，相对路径换 raw 地址", () => {
  const md = `![badge](https://img.shields.io/x.svg)\n![demo](docs/demo.gif)\n<img src="./assets/shot.png">\nhttps://github.com/user-attachments/assets/0123abcd-0123-4567-89ab-0123456789ab\n![logo](logo.png)`;
  const r = readmeMedia(md, "a/b", "main");
  assert.deepEqual(r.map(x => x.kind), ["video", "gif", "image"]);
  assert.equal(r[1].url, "https://raw.githubusercontent.com/a/b/main/docs/demo.gif");
  assert.equal(githubIn("看这里 https://github.com/a/b/blob/main/x 很好"), "https://github.com/a/b");
});

test("挑封面：记下图片说明和所在小节，按模型给的编号取，别的版本的动图不会自动当封面", () => {
  const md = `<img src="assets/new/cover.png" alt="Tool 5.5 demo" width="800">\n<img src="assets/banner.png">\n\`\`\`bash\n# 这是注释\n\`\`\`\n## Tool-V 4.7\n<a href="#"><img src="./assets/old/speed.gif" alt="Tool-V 4.7 **speed**"></a>`;
  const m = readmeMedia(md, "a/b", "main");
  assert.deepEqual(m.map(x => [x.kind, x.alt, x.under]), [["gif", "Tool-V 4.7 speed", "Tool-V 4.7"], ["image", "Tool 5.5 demo", undefined]]);
  assert.match(listMedia(m), /^1\. 动图：Tool-V 4\.7 speed（在「Tool-V 4\.7」一节） old\/speed\.gif\n2\. 图片：Tool 5\.5 demo new\/cover\.png$/);
  assert.deepEqual(pickMedia(m, [2, 2, 9, "x"], " 新版演示 ").map(x => [x.url.split("/").at(-1), x.altZh]), [["cover.png", "新版演示"]]);
  assert.deepEqual(pickMedia(m, []), []);
  assert.equal(pickMedia(m, undefined).length, 2);
  assert.deepEqual(pickMedia(undefined, [1]), []);
  assert.ok(IDEA_SCHEMA.required.includes("covers"));
});

test("直接引用的原图超过 8 MB 就不用，小图带上中文说明", async () => {
  const { execFileSync } = await import("node:child_process");
  try { execFileSync("ffprobe", ["-version"], { stdio: "ignore" }); } catch { return; }   /* 没有 ffprobe 的环境跳过 */
  const png = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAZAAAADICAAAAADjfug+AAABJklEQVR42u3RMQEAAAzCMKQjHRM7dqQSmlSvigVABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRABASIgAARECACAkRAgAiIgAARECACAkRAgAiIgAARECACAkRAgAiIgAARECACAkRAgAiIgAARECACAkRAgAiIgAARECACAkRAgAiIgAARECACAkRAgAiIgAARECACAkRAgAiIgAARECACAkRAgAgIEAERECACAkRAgAgIEAERECACAkRAgAgIEAERECACAkSXDaPUSSUywj6sAAAAAElFTkSuQmCC", "base64");
  const realFetch = globalThis.fetch, logs = [];
  globalThis.fetch = async u => new Response(String(u).includes("big") ? Buffer.concat([png, Buffer.alloc(9 * 1024 * 1024)]) : png, { headers: { "content-type": "image/png" } });
  try {
    const c = await prepareCover("x", [{ kind: "gif", url: "https://a/big.gif", altZh: "大图" }, { kind: "image", url: "https://a/ok.png", altZh: "小图", credit: { name: "a", url: "https://a" } }], { workdir: os.tmpdir(), log: m => logs.push(m) });
    assert.match(logs.join("\n"), /直接引用太大/);
    assert.deepEqual([c.type, c.src, c.ratio, c.alt], ["image", "https://a/ok.png", 2, "小图"]);
  } finally { globalThis.fetch = realFetch; }
});

test("引文核对：README 里的粗体、代码、链接标记不算对不上，改写过的照样提醒", () => {
  const src = "it cuts memory use by **82%** (42.4 → 7.58 GiB) and runs on [`llama.cpp`](https://x.y/z) today";
  assert.ok(quoteFound(src, "cuts memory use by 82% (42.4 → 7.58 GiB)"));
  assert.ok(quoteFound(src, "runs on llama.cpp today"));
  assert.ok(quoteFound(src, "cuts memory use by **82%**"));
  assert.ok(!quoteFound(src, "cuts memory use by 92%"));
  assert.ok(!quoteFound(src, "**"));
});

test("初筛：从思考文字或代码块里取出 JSON，分数夹在 0–10", () => {
  const t = "<think>嗯</think>```json\n{\"items\":[{\"i\":0,\"score\":12,\"band\":\"now\",\"why\":\"新\"},{\"i\":5,\"score\":8}]}\n```";
  assert.deepEqual(parseScreen(t, 2), [{ i: 0, score: 10, band: "now", why: "新" }]);
  assert.deepEqual(parseScreen("不是 JSON", 2), []);
  assert.ok(screenPrompt([{ title: "x", url: "https://a" }]).includes("#0 x"));
});

test("转码参数：去掉声音、限制时长、手机能播", () => {
  const a = videoArgs("in", "out.mp4");
  for (const x of ["-an", "-t", "libx264", "yuv420p", "+faststart"]) assert.ok(a.includes(x), x);
  assert.equal(r2Ready({ accountId: "a", accessKey: "b", secretKey: "c", bucket: "d" }), false);
  assert.equal(rcloneEnv({ accountId: "acc", accessKey: "k", secretKey: "s" }).RCLONE_CONFIG_R2_ENDPOINT, "https://acc.r2.cloudflarestorage.com");
});

test("整理条目：出处由流水线定，claims 指向原文，去掉解读站链接，id 不重名", () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "ideas-"));
  fs.writeFileSync(path.join(dir, "omlx-cache.json"), "{}");
  const src = { sourceUrl: "https://github.com/jundot/omlx", sourceType: "github", title: "jundot/omlx", who: { name: "jundot", url: "https://github.com/jundot" } };
  const it = normalizeIdea({ id: "oMLX Cache", band: "now", kind: "tool", title: "标题能存进硬盘", hl: "不在标题里", before: "b", after: "a",
    who: { name: "", role: "作者" }, steps: ["1", "2"], links: [{ t: "x", url: "https://xiaohu.ai/ideas/a/" }],
    claims: [{ text: "端口", value: 8000, source_url: "https://elsewhere" }], coi: " " }, { date: "2026-12-08", source: src, via: { name: "小互灵感库", url: "https://xiaohu.ai/ideas/a/" }, ideasDir: dir });
  assert.equal(it.id, "omlx-cache-2");
  assert.equal(it.source.url, src.sourceUrl);
  assert.equal(it.claims[0].source_url, src.sourceUrl);
  assert.equal(it.claims[0].value, "8000");
  assert.equal(it.who.name, "jundot");
  assert.ok(!("hl" in it) && !("coi" in it));
  assert.deepEqual(it.links, [{ t: "GitHub 仓库", url: src.sourceUrl }]);
  assert.equal(it.via.name, "小互灵感库");
  assert.equal(slug("Hello, 世界 World!"), "hello-world");
});

test("离线演练：整条流水线跑通，写出能通过校验的条目和去重记录", async () => {
  const { execFileSync } = await import("node:child_process");
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "ideas-run-")), data = path.join(root, "data"), fix = path.join(root, "fix");
  fs.mkdirSync(path.join(root, "prompts"), { recursive: true }); fs.mkdirSync(path.join(data, ".git"), { recursive: true }); fs.mkdirSync(fix);
  fs.copyFileSync(path.resolve("prompts/idea.md"), path.join(root, "prompts/idea.md"));
  const url = "https://github.com/a/tool";
  fs.writeFileSync(path.join(fix, "leads.json"), JSON.stringify([{ src: "github-trending", url, title: "a/tool", desc: "d", signal: 9 }]));
  fs.writeFileSync(path.join(fix, "sources.json"), JSON.stringify({ [url]: { sourceUrl: url, sourceType: "github", title: "a/tool", who: { name: "a" }, media: [], text: "a/tool\n" + "It supports 54 diagram types. ".repeat(20) } }));
  const filler = "这里是一段足够长的说明文字，用来满足字数要求。".repeat(4);
  fs.writeFileSync(path.join(fix, "idea.json"), JSON.stringify({ id: "a-tool", band: "now", kind: "tool", title: "一句话画出五十多种图", hl: "画出", before: "以前要手画", after: "现在说一句就行",
    summary: "速览。", what: filler, why_now: filler, trust: filler, watch: "注意。", for_you: [{ who: "甲", text: "有用" }, { who: "乙", text: "有用" }],
    start: { time: "十分钟", level: "easy" }, steps: ["装上", "用起来"], who: { name: "a", role: "作者" }, claims: [{ text: "图型", value: "54", as_written: "54 种" }] }));
  const out = execFileSync(process.execPath, [path.resolve("scripts/ideas-daily.mjs"), "--dry-run", "--max", "1"],
    { env: { ...process.env, WG_ROOT: root, WG_DATA: data, IDEAS_FIXTURE: fix, LOCAL_LLM_URL: "http://127.0.0.1:9", GH_TOKEN: "" }, encoding: "utf8" });
  assert.match(out, /写好 1 件/);
  const saved = JSON.parse(fs.readFileSync(path.join(root, "content/ideas/a-tool.json"), "utf8"));
  assert.equal(saved.source.url, url);
  assert.equal(saved.pos, 1);
  assert.ok(fs.existsSync(path.join(data, "sources")));
  assert.equal(JSON.parse(fs.readFileSync(path.join(data, "ideas/seen.json"), "utf8"))[url].status, "written");
});

test("Hugging Face 每日论文：统一成 arXiv 链接，按日期和点赞数过滤", () => {
  const r = parseHfPapers([
    { publishedAt: "2026-12-09T10:00:00Z", paper: { id: "2612.01234", title: "A  New\nMethod", summary: "We show x.", upvotes: 42 } },
    { publishedAt: "2026-12-09T10:00:00Z", paper: { id: "2612.05678", title: "Few votes", upvotes: 3 } },
    { publishedAt: "2026-11-01T10:00:00Z", paper: { id: "2611.00001", title: "Old", upvotes: 99 } },
    { publishedAt: "2026-12-09T10:00:00Z", paper: { id: "not-arxiv", title: "Bad id", upvotes: 99 } }
  ], { since: "2026-12-08" });
  assert.equal(r.length, 1);
  assert.deepEqual([r[0].url, r[0].title, r[0].signal, r[0].src], ["https://arxiv.org/abs/2612.01234", "A New Method", 42, "hf-papers"]);
  assert.deepEqual(parseHfPapers({ not: "an array" }), []);
});

test("三档均衡：最高分打头，soon、far 各留一个名额，其余保持原顺序", () => {
  const L = (id, band) => ({ url: id, screen: { band, score: 8 } });
  const ranked = [L("a", "now"), L("b", "now"), L("c", "now"), L("d", "soon"), L("e", "now"), L("f", "far"), L("g", "soon")];
  assert.deepEqual(balanceOrder(ranked).map(l => l.url), ["a", "d", "f", "b", "c", "e", "g"]);
  assert.deepEqual(balanceOrder([L("a", "now"), L("b", "now")]).map(l => l.url), ["a", "b"]);
  assert.deepEqual(balanceOrder([L("a", "far"), L("b", "now"), L("c", "far")]).map(l => l.url), ["a", "c", "b"]);
  assert.deepEqual(balanceOrder([]), []);
});
