/* 互动小工坊（图型 lab）：静态渲染、校验、Markdown 导出 */
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { figure } from "../site/assets/components.js";
import { validateArticle } from "../scripts/lib/validate.mjs";
import { articleMarkdown } from "../scripts/lib/markdown.mjs";

test("四种小工坊都能渲染出控件，四象限用给定的条目", () => {
  for (const kind of ["ctx", "passk", "scope", "temp"]) {
    const h = figure({ type: "lab", kind, title: "t", subtitle: "互动示意" });
    assert.ok(h.includes(`data-lab="${kind}"`) && h.includes('type="range"'), kind);
  }
  const h = figure({ type: "lab", kind: "scope", title: "t", items: [{ label: "甲", impact: 5, effort: 1 }] });
  assert.ok(h.includes("甲") && h.includes('value="5"') && !h.includes("拟回复初稿"));
});

test("Markdown 导出写成「互动示意，见网页版」", () => {
  const md = articleMarkdown({ slug: "x", title: "x", sections: [{ h: "一", blocks: [{ fig: { type: "lab", kind: "passk", title: "跑 k 次" } }] }], sources: {}, claims: [] });
  assert.ok(md.includes("**图：跑 k 次**") && md.includes("互动示意，见网页版"));
});

test("校验：kind 不认识的拦下；小工坊不算进「图偏多」", () => {
  const base = { slug: "x", category: "tutorial", date: "2026-12-16", title: "标题", summary: "导语", ai_summary: "字".repeat(120), brief: ["一", "二"],
    sources: { main: { url: "https://e.org" } }, claims: [{ value: "1", source_url: "https://e.org" }] };
  const figs = n => Array.from({ length: n }, () => ({ fig: { type: "cards", title: "t", subtitle: "示意", items: [{ title: "a" }, { title: "b" }] } }));
  const sec = blocks => [{ h: "一", blocks }, { h: "二", blocks: [{ p: "x" }] }, { h: "三", blocks: [{ p: "x" }] }];
  const ok = validateArticle({ ...base, sections: sec([...figs(7), { fig: { type: "lab", kind: "passk", title: "t", subtitle: "互动示意" } }]) });
  assert.ok(!ok.errors.some(e => e.includes("互动")) && !ok.warnings.some(w => w.includes("偏多")));
  const bad = validateArticle({ ...base, sections: sec([{ fig: { type: "lab", kind: "nope", title: "t", subtitle: "互动示意" } }]) });
  assert.ok(bad.errors.some(e => e.includes("kind 只能是")));
});

test("校验：对比图两边的条目必须是 {label} 对象（写成字符串会渲染成空白）", () => {
  const base = { slug: "x", category: "tutorial", date: "2026-12-16", title: "标题", summary: "导语", ai_summary: "字".repeat(120), brief: ["一", "二"],
    sources: { main: { url: "https://e.org" } }, claims: [{ value: "1", source_url: "https://e.org" }] };
  const cmp = items => ({ ...base, sections: [{ h: "一", blocks: [{ fig: { type: "compare", title: "t", subtitle: "示意", left: { label: "a", items }, right: { label: "b", items } } }] }] });
  assert.ok(validateArticle(cmp(["字符串"])).errors.some(e => e.includes("对比图两边")));
  assert.ok(!validateArticle(cmp([{ label: "对象" }])).errors.some(e => e.includes("对比图两边")));
});

test("样式：小工坊的两栏排版不落到图表标签上（两处都叫 .lab）", () => {
  const css = readFileSync(new URL("../site/assets/site.css", import.meta.url), "utf8").replace(/\/\*[\s\S]*?\*\//g, "");
  const hits = [...css.matchAll(/([^{}]+)\{([^{}]*)\}/g)].filter(([, sel, body]) => sel.split(",").some(x => x.trim() === ".lab") && /display:\s*(inline-)?(grid|flex)/.test(body));
  assert.deepEqual(hits.map(h => h[1].trim()), []);
  assert.match(css, /\.lab:where\(\[data-lab\]\)\{display:grid/);
  const bars = figure({ type: "bars", title: "t", groups: [{ label: "g", items: [{ label: "甲", sub: "说明", v: 1 }] }] });
  assert.ok(bars.includes('class="lab"') && !bars.includes("data-lab"));
});
