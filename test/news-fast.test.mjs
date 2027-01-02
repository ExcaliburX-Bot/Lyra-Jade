/* 重要发布写得更快、读不到原文的不漏：补跑写稿的例外、浏览器再读、同一次发布的其他页面、「缺原文」清单和提醒 */
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { draftDue } from "../scripts/ci/draft-due.mjs";
import { plan, issueFor, markOf } from "../scripts/ci/needs-source-alert.mjs";
import { robotsAllow, looksGated } from "../scripts/lib/render.mjs";
import { archiveBody, proseChars, releaseNames, sameRelease, noteNeedsSource, pruneNeedsSource } from "../scripts/lib/thin.mjs";
import { toCandidates } from "../scripts/lib/score.mjs";

const ROOT = new URL("..", import.meta.url).pathname;
const FX = path.join(ROOT, "test/fixtures");
const at = s => Date.parse(s);
const run = (created_at, conclusion = "success", status = "completed") => ({ created_at, conclusion, status });
const cand = (o = {}) => ({ id: "aaaaaaaaaa", title: "Introducing Orbit-8", url: "https://ex.com/orbit-8", tier: "official", publisher: "Ex", score: 6.3, seen: "2026-12-23T11:30:00Z", ...o });

test("补跑写稿：上次写稿之后来了重要的官方发布，不等 5 小时；高峰时段也写，但只写这几篇", () => {
  const runs = [run("2026-12-23T10:20:00Z")], now = at("2026-12-23T11:45:00Z");
  assert.equal(draftDue(runs, now).due, false, "没有候选时照旧等 5 小时");
  const r = draftDue(runs, now, [cand()]);
  assert.equal(r.due, true);
  assert.equal(r.top, undefined, "平时写一整批");
  assert.match(r.why, /Orbit-8/);
  const peak = draftDue([run("2026-12-23T05:00:00Z")], at("2026-12-23T07:00:00Z"), [cand({ seen: "2026-12-23T06:40:00Z" }), cand({ id: "b", score: 4.5, seen: "2026-12-23T06:40:00Z" })]);
  assert.deepEqual([peak.due, peak.top], [true, 1], "高峰时段只写重要的那一篇");
});

test("补跑写稿：不重要的、上次写稿之前就来的、线索和媒体、旧闻，都不插队；有写稿在跑也不插队", () => {
  const runs = [run("2026-12-23T10:20:00Z")], now = at("2026-12-23T11:45:00Z");
  for (const [why, o] of [["分数不到", { score: 5.9 }], ["上次写稿前就来了", { seen: "2026-12-23T10:00:00Z" }], ["线索", { tier: "discovery", score: 9 }], ["旧闻", { stale: true }], ["旧格式没有 seen", { seen: undefined }]])
    assert.equal(draftDue(runs, now, [cand(o)]).due, false, why);
  assert.equal(draftDue([run("2026-12-23T11:40:00Z", null, "in_progress")], now, [cand()]).due, false);
  assert.equal(draftDue([run("2026-12-23T11:35:00Z", "failure")], now, [cand()]).due, false, "刚失败过，不马上重试");
});

test("候选带上最近一次有新素材进库的时间", () => {
  const it = (o) => ({ id: "x", tier: "official", weight: 1, publisher: "Ex", source: "a", title: "Introducing Orbit-8 open model", published: "2026-12-23T08:00:00Z", ...o });
  const [c] = toCandidates([it({ key: "https://ex.com/a", url: "https://ex.com/a", fetched_at: "2026-12-23T09:00:00Z" }), it({ key: "https://ex.com/b", url: "https://ex.com/b", source: "b", fetched_at: "2026-12-23T11:00:00Z" })], at("2026-12-23T12:00:00Z"));
  assert.equal(c.seen, "2026-12-23T11:00:00Z");
});

test("robots.txt：点名的组优先，最长规则说了算，支持 * 和 $", () => {
  const t = "User-agent: *\nDisallow: /m/\nDisallow: /*.pdf$\nAllow: /m/open/\n\nUser-agent: BadBot\nDisallow: /\n";
  assert.equal(robotsAllow(t, "/blog?id=1"), true);
  assert.equal(robotsAllow(t, "/m/list"), false);
  assert.equal(robotsAllow(t, "/m/open/1"), true);
  assert.equal(robotsAllow(t, "/a/b.pdf"), false);
  assert.equal(robotsAllow(t, "/a/b.pdf?x=1"), true);
  assert.equal(robotsAllow("User-agent: LyraJadeBot\nDisallow: /\n\nUser-agent: *\nAllow: /\n", "/a"), false, "点名不让我们读，就不读");
  assert.equal(robotsAllow("User-agent: *\nDisallow:\n", "/a"), true, "空的 Disallow 等于放行");
  assert.equal(robotsAllow("", "/a"), true);
});

test("人机验证页不算读到；只读到菜单也不算正文", () => {
  assert.ok(looksGated("Just a moment...\nVerify you are human by completing the action below."));
  assert.ok(!looksGated("Orbit-8 is our new open model. ".repeat(200)));
  assert.equal(proseChars("Try it\nDownload\nResearch\nGitHub\nRSS"), 0);
  assert.ok(proseChars("Orbit-8 follows instructions more closely than its predecessor.\n它在处理长文档和复杂表格时明显更稳，速度也更快一些。") > 80);
  assert.equal(archiveBody("URL: https://a\nFETCHED: 2026\nPUBLISHED: 2026-12-01（页面元数据里的发布日期）\nNOTE: x\n\n正文 URL: b"), "正文 URL: b");
});

test("同一次发布：按名字和版本号认，不同版本、时间太远、线索都不算", () => {
  assert.deepEqual(releaseNames("Qwen-Image-3.5 正式发布：生编一体"), ["qwenimage35"]);
  assert.deepEqual(releaseNames("Hy4.1 flash"), ["hy41flash"]);
  assert.deepEqual(releaseNames("Top 10 predictions for December 2026"), []);
  const c = { title: "Qwen-Image-3.5 正式发布", url: "https://qwen.ai/a", published: "2026-12-30T08:00:00Z", related: [] };
  const it = (title, o = {}) => ({ title, url: `https://e.com/${title}`, tier: "official", published: "2026-12-30T09:00:00Z", ...o });
  const items = {
    a: it("Introducing Qwen-Image-3.5!", { url: "https://x.com/Alibaba_Qwen/status/1", text: "…" }), b: it("Qwen-Image-3.5 API pricing"),
    c: it("Qwen-Image-3 is here"), d: it("Qwen-Image-3.5 review", { tier: "media" }), e: it("About Qwen-Image-3.5", { published: "2026-12-20T09:00:00Z" })
  };
  assert.deepEqual(sameRelease(c, items).map(r => r.title), ["Qwen-Image-3.5 API pricing", "Introducing Qwen-Image-3.5!"], "网页排在帖子前面");
  assert.deepEqual(sameRelease({ ...c, title: "Qwen-Image-3 is here" }, { a: items.a }), [], "3 不能对上 3.5");
});

test("「缺原文」清单：重试累计次数，写成的、人工不写的、过期的清掉", () => {
  const c = cand();
  let l = noteNeedsSource([], c, { chars: 107, reason: "官方页面只读到 107 字", now: "2026-12-30T12:00:00Z" });
  l = noteNeedsSource(l, { ...c, score: 4.1 }, { chars: 107, reason: "官方页面只读到 107 字", now: "2026-12-30T18:00:00Z" });
  assert.deepEqual([l.length, l[0].tries, l[0].score, l[0].at, l[0].last], [1, 2, 6.3, "2026-12-30T12:00:00Z", "2026-12-30T18:00:00Z"]);
  const now = at("2026-12-31T00:00:00Z");
  assert.equal(pruneNeedsSource(l, { now }).length, 1);
  assert.equal(pruneNeedsSource(l, { drafted: [c.id], now }).length, 0);
  assert.equal(pruneNeedsSource(l, { skipped: [c.id], now }).length, 0);
  assert.equal(pruneNeedsSource([{ ...l[0], blocked: true }], { skipped: [c.id], now }).length, 1, "被网站拒绝的同时在不写清单里，仍要提醒人");
  assert.equal(pruneNeedsSource(l, { now: at("2027-01-20T00:00:00Z") }).length, 0);
});

test("提醒：重要的才开 Issue，同一个候选只开一次；写成后关掉", () => {
  const needs = [{ ...cand(), reason: "官方页面只读到 107 字", at: "2026-12-30T12:00:00Z" }, { ...cand({ id: "bbbbbbbbbb", score: 4.9 }), reason: "x" }];
  const p = plan(needs, []);
  assert.deepEqual(p.open.map(x => x.id), ["aaaaaaaaaa"]);
  const { title, body } = issueFor(needs[0]);
  assert.match(title, /^缺原文：Introducing Orbit-8/);
  assert.equal(markOf({ body }), "aaaaaaaaaa");
  assert.equal(plan(needs, [{ number: 1, state: "closed", body }]).open.length, 0, "人关掉了就不再开");
  assert.deepEqual(plan([], [{ number: 1, state: "open", body }], ["aaaaaaaaaa"]).close.map(i => i.number), [1]);
});

test("定时写稿：官方网页太薄，记进「缺原文」而不是不写清单；接着写下一个，下次还会再试", () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "wg-needs-"));
  const env = { ...process.env, WG_DATA: path.join(tmp, "data"), WG_CONTENT: path.join(tmp, "content"), WG_SOURCES: path.join(FX, "sources.test.json"), WG_CHROME: "off" };
  const sh = (...a) => execFileSync(process.execPath, a, { cwd: ROOT, env, encoding: "utf8" });
  const read = f => JSON.parse(fs.readFileSync(path.join(tmp, "data", f), "utf8"));
  sh("scripts/fetch.mjs", "--fixtures");
  const ok = read("candidates.json").find(c => c.url.includes("example.com"));
  const thin = { ...cand({ id: "cccccccccc", url: "https://thin.example/post" }), published: ok.published, related: [] };
  fs.writeFileSync(path.join(tmp, "data/candidates.json"), JSON.stringify([thin, ok]));
  fs.mkdirSync(path.join(tmp, "data/sources"), { recursive: true });
  const sha = execFileSync(process.execPath, ["--input-type=module", "-e", `import {sha} from "${ROOT}scripts/lib/text.mjs"; process.stdout.write(sha("${thin.url}"))`], { encoding: "utf8" });
  fs.writeFileSync(path.join(tmp, `data/sources/${sha}.txt`), `URL: ${thin.url}\nFETCHED: 2026-12-30T12:06:27Z\n\nTry it Download Research`);
  const out = sh("scripts/draft.mjs", "--top", "1", "--mock", "--min-score", "0");
  assert.match(out, /材料只有 24 字.*needs-source\.json/);
  assert.deepEqual(read("needs-source.json").map(x => [x.id, x.chars, x.tries]), [["cccccccccc", 24, 1]]);
  assert.ok(!fs.existsSync(path.join(tmp, "data/skip.json")), "没有记进不写清单");
  assert.deepEqual(read("drafted.json"), [ok.id], "接着写下一个");
  assert.match(sh("scripts/bot.mjs", "status"), /缺原文的候选（1 个）/);
  fs.rmSync(tmp, { recursive: true, force: true });
});

test("浏览器再读：脚本才显示的正文能读到，报的是机器人自己的名字；robots.txt 不让读就不读", async t => {
  const { chromePath, renderHtml } = await import("../scripts/lib/render.mjs");
  if (!chromePath()) return t.skip("这台机器没有 Chrome");
  const http = await import("node:http");
  const srv = http.createServer((q, r) => {
    if (q.url === "/robots.txt") { r.setHeader("content-type", "text/plain"); return r.end("User-agent: *\nDisallow: /no/\n"); }
    r.setHeader("content-type", "text/html");
    r.end("<html><body><div id=a></div><script>setTimeout(()=>{document.getElementById('a').textContent='loaded by '+navigator.userAgent},300)</script></body></html>");
  }).listen(0, "127.0.0.1");
  await new Promise(ok => srv.once("listening", ok));
  const base = `http://127.0.0.1:${srv.address().port}`;
  try {
    assert.match(await renderHtml(`${base}/post`) || "", /loaded by LyraJadeBot\/0\.1/);
    assert.equal(await renderHtml(`${base}/no/post`), null);
  } finally { srv.close(); }
});
