/* 高质量个人长文（AGENTS.md 第 5 节）：层级固定为 discovery，标记 essay，能写稿、能自动发布、文章页标「作者观点」 */
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { checkInboxItem } from "../scripts/lib/inbox.mjs";
import { toCandidates, draftableMain, isEssay } from "../scripts/lib/score.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const FX = path.join(ROOT, "test/fixtures");
const readJson = f => JSON.parse(fs.readFileSync(path.join(FX, f), "utf8"));

test("个人长文：收件箱只接受 discovery 层级", () => {
  const it = { title: "Your ambition is the bottleneck", url: "https://addyo.substack.com/p/ambition", tier: "discovery", source: "bot:browser", essay: true };
  assert.deepEqual(checkInboxItem(it), []);
  assert.match(checkInboxItem({ ...it, tier: "official" }).join(""), /必须是 discovery/);
  assert.match(checkInboxItem({ ...it, tier: "primary" }).join(""), /必须是 discovery/);
  assert.match(checkInboxItem({ ...it, essay: "yes" }).join(""), /true 或 false/);
});

test("个人长文：x-add 加 --essay 时层级固定为 discovery，名单里的官方账号也一样", async () => {
  const { xAddItem } = await import("../scripts/bot.mjs");
  const groups = [{ id: "x-leaders", tier: "official", category: "product", enabled: true, handles: ["sama"] }];
  const text = "A long essay about how I use coding agents.\n\nFirst, I write the plan.\n\nThen I let the agent run.";
  const listed = xAddItem({ url: "https://x.com/sama/status/1991234567890123456", text, essay: true }, groups).item;
  assert.equal(listed.tier, "discovery");
  assert.equal(listed.essay, true);
  assert.equal(listed.category, "insight");
  assert.equal(xAddItem({ url: "https://x.com/someone/status/1991234567890123456", text, essay: true, category: "howto" }, groups).item.category, "howto");
  assert.throws(() => xAddItem({ url: "https://x.com/sama/status/1991234567890123456", text, essay: true, tier: "official" }, groups), /只能是 discovery/);
  /* 不加 --essay：行为不变 */
  assert.equal(xAddItem({ url: "https://x.com/sama/status/1991234567890123456", text }, groups).item.tier, "official");
  assert.equal(xAddItem({ url: "https://x.com/sama/status/1991234567890123456", text }, groups).item.essay, undefined);
});

test("个人长文：候选带上 essay 标记，按一手研究的权重打分；同一事件有官方原文时仍以官方为主材料", () => {
  const now = Date.parse("2026-12-04T12:00:00Z");
  const base = { tier: "discovery", source: "bot:browser", publisher: "Addy Osmani", published: "2026-12-04T08:00:00Z", fetched_at: "2026-12-04T08:00:00Z", weight: 1 };
  const essay = { ...base, key: "https://addyo.substack.com/p/ambition", url: "https://addyo.substack.com/p/ambition", title: "Your ambition is the bottleneck for agents", essay: true };
  const plain = { ...base, key: "https://news.ycombinator.com/item?id=1", url: "https://news.ycombinator.com/item?id=1", title: "Show HN: something unrelated entirely" };
  const [ce, cp] = [toCandidates([essay], now)[0], toCandidates([plain], now)[0]];
  assert.equal(ce.essay, true);
  assert.equal(cp.essay, undefined);
  assert.ok(ce.score > cp.score + 1, `${ce.score} vs ${cp.score}`);
  assert.ok(ce.score >= 4, "新鲜的个人长文能过定时写稿的 4 分门槛");
  const official = { ...base, tier: "official", publisher: "Example Labs", key: "https://example.com/blog/agents", url: "https://example.com/blog/agents", title: essay.title };
  const both = toCandidates([essay, official], now)[0];
  assert.equal(both.url, official.url);
  assert.equal(both.essay, undefined);
  assert.equal(draftableMain({ tier: "official" }), true);
  assert.equal(draftableMain({ tier: "primary" }), true);
  assert.equal(draftableMain({ tier: "discovery", essay: true }), true);
  assert.equal(draftableMain({ tier: "discovery" }), false);
  assert.equal(draftableMain({ tier: "media", essay: true }), false, "只有 discovery 层级的长文才算");
  assert.equal(isEssay({ tier: "official", essay: true }), false);
});

test("个人长文：写稿流水线会写，并在文章上标记；没标记的线索照旧跳过", () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "wg-essay-"));
  const data = path.join(tmp, "data"), content = path.join(tmp, "content");
  fs.mkdirSync(data, { recursive: true }); fs.mkdirSync(content, { recursive: true });
  const c = (id, extra) => ({ id, title: `Essay ${id}`, url: `https://blog.example/${id}`, publisher: "Jane Doe", tier: "discovery", published: "2026-12-04T08:00:00Z", score: 5, category_hint: "insight", related: [], ...extra });
  fs.writeFileSync(path.join(data, "candidates.json"), JSON.stringify([c("essay01", { essay: true }), c("lead0001", {})]));
  const out = execFileSync(process.execPath, ["scripts/draft.mjs", "--top", "5", "--mock", "--min-score", "0"],
    { cwd: ROOT, env: { ...process.env, WG_DATA: data, WG_CONTENT: content }, encoding: "utf8" });
  assert.match(out, /主材料不是一手来源（discovery：https:\/\/blog\.example\/lead0001）/);
  const made = JSON.parse(fs.readFileSync(path.join(data, "new-drafts.json"), "utf8"));
  assert.equal(made.length, 1);
  const a = JSON.parse(fs.readFileSync(path.join(content, path.basename(made[0].file)), "utf8"));
  assert.equal(a.essay, true);
  assert.deepEqual([a.pipeline.tier, a.pipeline.essay, a.pipeline.candidate], ["discovery", true, "essay01"]);
  const skips = JSON.parse(fs.readFileSync(path.join(data, "skip.json"), "utf8"));
  assert.deepEqual(skips.map(s => s.id), ["lead0001"], "只有没标记的线索进跳过清单");
  fs.rmSync(tmp, { recursive: true, force: true });
});

test("个人长文：直接上线模式可以自动发布；没有 essay 标记的 discovery 仍不行", async () => {
  const { automergeProblems } = await import("../scripts/ci/automerge-check.mjs");
  const src = fs.readFileSync(path.join(FX, "pages/source.html"), "utf8");
  const a = structuredClone(readJson("llm-article.json"));
  Object.assign(a, { date: "2026-12-04", verified: false, category: "insight", essay: true, pipeline: { tier: "discovery", essay: true }, sources: { ...a.sources, main: { url: "https://example.com/blog/orbit-7" } } });
  a.sections[2].blocks[0].p = "想在自己机器上跑编程 Agent 的团队可以试试。";
  a.claims = a.claims.filter(c => c.value !== "120ms");
  const pr = { headRefName: "draft/essay", labels: [{ name: "auto-publish" }], files: [{ path: "content/articles/essay.json" }], fileIsNew: true };
  const o = { mode: "direct", label: "auto-publish", categories: ["product"], sourceTexts: Object.fromEntries(a.claims.map(c => [c.source_url, src])) };
  assert.deepEqual(automergeProblems(pr, a, o), []);
  assert.match(automergeProblems(pr, { ...a, essay: undefined }, o).join(""), /不是 official 或 primary/);
  assert.match(automergeProblems(pr, { ...a, pipeline: { tier: "discovery" } }, o).join(""), /不是 official 或 primary/);
  assert.match(automergeProblems(pr, { ...a, pipeline: { tier: "media", essay: true } }, o).join(""), /不是 official 或 primary/);
  /* 初审修好、打了 bot-reviewed 的也能直接上线；初审标「需要人看」或还带「需修改」的不行；on 模式仍只认 bot-reviewed */
  const reviewed = { ...pr, labels: [{ name: "bot-reviewed" }] };
  assert.deepEqual(automergeProblems(reviewed, a, o), []);
  assert.match(automergeProblems({ ...pr, labels: [{ name: "bot-reviewed" }, { name: "bot-needs-human" }] }, a, o).join(""), /需要人看/);
  assert.match(automergeProblems({ ...pr, labels: [{ name: "bot-reviewed" }, { name: "需修改" }] }, a, o).join(""), /需修改/);
  assert.match(automergeProblems({ ...pr, labels: [{ name: "待审核" }] }, a, o).join(""), /没有「auto-publish」或「bot-reviewed」标签/);
});

test("个人长文：文章页标「作者观点」，文末说明观点属于原作者；关于页说明这类文章", () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "wg-essay-build-"));
  const content = path.join(tmp, "content"), dist = path.join(tmp, "dist");
  fs.mkdirSync(content, { recursive: true });
  const a = { ...readJson("llm-article.json"), slug: "jane-doe-essay", date: "2026-12-04", status: "published", category: "insight", publisher: "Jane Doe（@janedoe）", essay: true };
  fs.writeFileSync(path.join(content, "jane-doe-essay.json"), JSON.stringify(a));
  execFileSync(process.execPath, ["scripts/build.mjs"], { cwd: ROOT, env: { ...process.env, WG_CONTENT: content, WG_DIST: dist }, stdio: "pipe" });
  const page = fs.readFileSync(path.join(dist, "a/jane-doe-essay.html"), "utf8");
  assert.match(page, /作者观点/);
  assert.match(page, /本文解读 Jane Doe（@janedoe） ?的个人文章，观点属于原作者/);
  assert.match(fs.readFileSync(path.join(dist, "about.html"), "utf8"), /id="essay"/);
  fs.rmSync(tmp, { recursive: true, force: true });
});

test("个人长文：小互指向的名单外 X 帖子只算线索；--essay 收录时把素材库里同一链接的旧条目改标", async () => {
  const { tierOfUrl } = await import("../scripts/lib/original.mjs");
  const official = new Set(["openai"]);
  assert.equal(tierOfUrl("https://x.com/OpenAI/status/1991234567890123456", official), "official");
  assert.equal(tierOfUrl("https://x.com/addyosmani/status/2128026328871952420", official), "discovery");
  assert.equal(tierOfUrl("https://twitter.com/someone/status/1", official), "discovery");
  assert.equal(tierOfUrl("https://openai.com/index/x", official), "official");

  /* 收件箱读写 WG_DATA，放到子进程里跑，免得碰到仓库里的 data/ */
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "wg-essay-inbox-"));
  const script = `
    import { ingestInbox, writeInbox } from "./scripts/lib/inbox.mjs";
    import { toCandidates } from "./scripts/lib/score.mjs";
    const post = "https://x.com/addyosmani/status/2128026328871952420";
    const items = {
      old1: { id: "old1", key: post, url: post, via: "https://xiaohu.ai/article/addy/", tier: "official", title: "Ambition", source: "xiaohu", fetched_at: "2026-12-04T00:00:00Z" },
      other: { id: "other", key: "https://openai.com/x", url: "https://openai.com/x", tier: "official", title: "Other", source: "openai", fetched_at: "2026-12-04T00:00:00Z" }
    };
    writeInbox("bot-x-test", [{ title: "Ambition", url: post, tier: "discovery", source: "bot:x", publisher: "@addyosmani", essay: true, category: "insight" }]);
    const log = ingestInbox(items, "2026-12-04T15:00:00Z").join("\\n");
    const cand = toCandidates(Object.values(items), Date.parse("2026-12-04T16:00:00Z")).find(c => c.url === post);
    console.log(JSON.stringify({ log, old1: items.old1, other: items.other, cand }));`;
  const r = JSON.parse(execFileSync(process.execPath, ["--input-type=module", "-e", script], { cwd: ROOT, env: { ...process.env, WG_DATA: tmp }, encoding: "utf8" }));
  assert.match(r.log, /1 条已有素材改标为个人长文/);
  assert.deepEqual([r.old1.tier, r.old1.essay], ["discovery", true]);
  assert.equal(r.other.essay, undefined);
  assert.deepEqual([r.cand.tier, r.cand.essay], ["discovery", true]);
  fs.rmSync(tmp, { recursive: true, force: true });
});
