/* 灵感引擎：条目校验和页面片段 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { validateIdea } from "../scripts/lib/validate-idea.mjs";
import { loadIdeas, cardHtml, detailHtml, listingHtml, ratioOf } from "../scripts/lib/ideas.mjs";

const SRC = "https://github.com/example/tool";
const base = () => ({
  id: "example-tool", date: "2026-12-07", status: "published", band: "now", kind: "tool",
  title: "示例工具能把一件事做成了", hl: "做成了",
  before: "以前要人工一步步做，很慢", after: "现在装上工具就能自动完成",
  start: { time: "十分钟", level: "easy" },
  who: { name: "example", role: "作者" }, source: { url: SRC, type: "github" }, cover: { type: "none" },
  summary: "一个示例工具的速览。",
  what: "这里写它做了什么，至少要四十个字。这里写它做了什么，至少要四十个字。这里写它做了什么。",
  why_now: "这里写以前为什么做不到，至少要四十个字。这里写以前为什么做不到，至少要四十个字。",
  trust: "这里写证据来自哪里、谁说的，至少三十个字。这里写证据来自哪里、谁说的。",
  watch: "这里写要当心的地方。",
  for_you: [{ who: "开发者", text: "有用" }, { who: "做内容的", text: "也有用" }],
  steps: ["第一步", "第二步"], claims: []
});

test("合格的条目没有错误", () => {
  const r = validateIdea(base());
  assert.deepEqual(r.errors, []);
});

test("上手就能用必须有步骤和门槛", () => {
  const it = base(); delete it.steps; delete it.start;
  const r = validateIdea(it);
  assert.ok(r.errors.some(e => e.includes("上手步骤")));
  assert.ok(r.errors.some(e => e.includes("start.time")));
  /* 正在路上的条目不要求步骤 */
  const s = { ...it, band: "soon", gap: "只有论文，没有代码" };
  assert.ok(!validateIdea(s).errors.some(e => e.includes("上手步骤")));
});

test("正在路上要写还差什么，卡片和详情页显示出来", () => {
  const s = { ...base(), band: "soon" }; delete s.steps; delete s.start;
  assert.ok(validateIdea(s).errors.some(e => e.includes("还差什么")));
  s.gap = "这一句故意写得非常非常长，超过了二十四个字的上限，应该被拦下来";
  assert.ok(validateIdea(s).errors.some(e => e.includes("不超过 24 字")));
  s.gap = "只有论文，没有代码";
  assert.deepEqual(validateIdea(s).errors, []);
  assert.ok(cardHtml(s).includes("<b>还差</b>只有论文，没有代码"));
  assert.ok(detailHtml(s, { list: [s] }).includes("<dt>还差</dt><dd>只有论文，没有代码</dd>"));
  /* 远处的信号可写可不写；上手就能用写了只提醒，页面不显示 */
  const f = { ...s, band: "far" }; delete f.gap;
  assert.deepEqual(validateIdea(f).errors, []);
  const n = { ...base(), gap: "多余" };
  assert.deepEqual(validateIdea(n).errors, []);
  assert.ok(validateIdea(n).warnings.some(w => w.includes("gap")));
  assert.ok(!cardHtml(n).includes("还差"));
});

test("视频和图片封面必须署名、写比例，视频还要首帧图", () => {
  const it = base(); it.cover = { type: "video", src: "https://cdn.example.com/a.mp4" };
  const r = validateIdea(it);
  assert.ok(r.errors.some(e => e.includes("署名")));
  assert.ok(r.errors.some(e => e.includes("宽高比")));
  assert.ok(r.errors.some(e => e.includes("首帧图")));
  it.cover = { type: "video", src: "https://cdn.example.com/a.mp4", poster: "https://cdn.example.com/a.jpg", ratio: 1.78, credit: { name: "作者", url: "https://x.com/a/status/1" } };
  assert.deepEqual(validateIdea(it).errors, []);
});

test("正文里的数字要列进事实清单，并能在原文里找到", () => {
  const it = base(); it.what += "它支持 54 种图型。";
  assert.ok(validateIdea(it).errors.some(e => e.includes("没有列进事实清单")));
  it.claims = [{ text: "图型数量", value: "54", as_written: "54 种", source_url: SRC }];
  assert.deepEqual(validateIdea(it, { sourceTexts: { [SRC]: "54 diagram types" } }).errors, []);
  assert.ok(validateIdea(it, { sourceTexts: { [SRC]: "55 diagram types" } }).errors.some(e => e.includes("在原文里找不到")));
});

test("高亮词必须在标题里，三档和种类只认固定值", () => {
  const it = base(); it.hl = "不存在"; it.band = "later"; it.kind = "app";
  const r = validateIdea(it);
  assert.ok(r.errors.some(e => e.includes("高亮词")));
  assert.ok(r.errors.some(e => e.includes("band")));
  assert.ok(r.errors.some(e => e.includes("kind")));
});

test("读取：只要已发布的，新的在前，同一天按 pos", () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "ideas-"));
  const w = (o) => fs.writeFileSync(path.join(dir, `${o.id}.json`), JSON.stringify({ ...base(), ...o }));
  w({ id: "a-old", date: "2026-12-01" }); w({ id: "b-new2", pos: 2 }); w({ id: "c-new1", pos: 1 }); w({ id: "d-draft", status: "draft" });
  assert.deepEqual(loadIdeas(dir).map(x => x.id), ["c-new1", "b-new2", "a-old"]);
});

test("卡片和详情页会转义文字，视频卡片静音循环、不带 autoplay", () => {
  const it = { ...base(), title: "<b>标题</b>做成了", cover: { type: "video", src: "https://cdn.example.com/a.mp4", poster: "https://cdn.example.com/a.jpg", ratio: 1.5, credit: { name: "作者", url: "https://x.com/a" } } };
  const c = cardHtml(it);
  assert.ok(c.includes("&lt;b&gt;") && !c.includes("<b>标题"));
  assert.ok(/<video muted loop playsinline preload="metadata"/.test(c) && !c.includes("autoplay"));
  assert.ok(c.includes("aspect-ratio:1.5"));
  const d = detailHtml(it, { list: [it] });
  assert.ok(d.includes("打开声音") && d.includes("画面："));
  assert.ok(listingHtml([it]).includes('id="band-now"'));
  /* 没有素材的字卡比例固定在几档之间 */
  assert.ok([1.25, 1.5, 1.1, 1.33].includes(ratioOf(base())));
});

test("线索可以来自别的站点，但出处和封面必须回到原帖", () => {
  const it = { ...base(), via: { name: "小互灵感库", url: "https://xiaohu.ai/ideas/" } };
  assert.deepEqual(validateIdea(it).errors, []);
  /* 线索来源只做内部记录，页面上不显示 */
  assert.ok(!detailHtml(it, { list: [it] }).includes("xiaohu") && !detailHtml(it, { list: [it] }).includes("线索来自"));
  const bad = { ...it, source: { url: "https://xiaohu.ai/ideas/abc/", type: "site" } };
  assert.ok(validateIdea(bad).errors.some(e => e.includes("解读站")));
  const badCover = { ...it, cover: { type: "image", src: "https://pic.xiaohu.ai/ideas/abc/x.jpg", ratio: 1, credit: { name: "a", url: "https://x.com/a" } } };
  assert.ok(validateIdea(badCover).errors.some(e => e.includes("转存")));
});

test("详情页底部有勘误和作者请求入口", () => {
  const it = base();
  const h = detailHtml(it, { list: [it], issue: { err: "https://github.com/o/r/issues/new?template=erratum.yml", author: "https://github.com/o/r/issues/new?template=author-request.yml" } });
  assert.ok(h.includes("提交勘误") && h.includes("想修改或下线") && h.includes("template=author-request.yml"));
  assert.ok(!detailHtml(it, { list: [it] }).includes("提交勘误"));
});

test("灵感引擎：存档头部的网址和抓取时间不算原文", () => {
  const it = base(); it.what += "它支持 5 种图型。";
  it.claims = [{ text: "图型数量", value: "5", as_written: "5 种", source_url: SRC }];
  assert.ok(validateIdea(it, { sourceTexts: { [SRC]: "URL: https://x\nFETCHED: 2026-12-20T05:09:00Z\n\nno number here" } }).errors.some(e => e.includes("在原文里找不到")));
  assert.deepEqual(validateIdea(it, { sourceTexts: { [SRC]: "URL: https://x\nFETCHED: 2026-12-20T05:09:00Z\n\n5 diagram types" } }).errors, []);
});
