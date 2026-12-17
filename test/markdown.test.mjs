/* 文章导出成 Markdown */
import test from "node:test";
import assert from "node:assert/strict";
import { articleMarkdown } from "../scripts/lib/markdown.mjs";

const a = {
  slug: "demo", title: "示例文章", publisher: "示例公司", _day: "2026-12-10", summary: "一句话速览。", brief: ["要点一", "要点二"],
  sections: [{ h: "先说结论", blocks: [
    { p: "正文里的 **加粗** 和 `代码` 原样保留。", plain: { title: "小白版标题", text: "用大白话讲一遍。", pic: "x" } },
    { list: ["第一条", "第二条"] },
    { callout: { kind: "takeaway", title: "一句话版本", text: "核心结论。" } },
    { formula: { expr: "y = ax + b", parts: [{ sym: "a", desc: "斜率" }], note: "只是示例。" } },
    { quiz: { q: "选哪个？", options: ["甲", "乙"], answer: 1, why: "因为乙。" } },
    { fig: { type: "table", title: "一张表", subtitle: "单位：%", columns: ["模型", "分数"], rows: [["A|B", "55.7"]], note: "本站整理" } },
    { fig: { type: "kpi", title: "关键数字", items: [{ value: 8160, unit: "亿参数", label: "最大模型", note: "可本地跑" }] } },
    { fig: { type: "illustration", title: "示意图", glyph: { kind: "hub" } } },
    { fig: { type: "code", title: "命令", lang: "bash", code: "npm test" } },
    { say: { title: "示例", items: [{ when: "它说做完了", text: "请把命令和输出贴出来。" }] } }
  ] }],
  sources: { main: { title: "原文标题", url: "https://example.org/post", publisher: "示例公司", date: "2026-12-09" }, note: "本站说明。" },
  claims: [{ value: "55.7" }, { value: "8160" }]
};

test("文章转成 Markdown：标题、速览、各类块、来源和核对说明都在", () => {
  const md = articleMarkdown(a, { url: "https://site/a/demo.html" });
  assert.match(md, /^# 示例文章\n/);
  assert.ok(md.includes("*发布 2026-12-10 · 来源 示例公司 · 本文网址 https://site/a/demo.html*"));
  assert.ok(md.includes("**一分钟速览**\n\n- 要点一\n- 要点二"));
  assert.ok(md.includes("## 01 先说结论"));
  assert.ok(md.includes("正文里的 **加粗** 和 `代码` 原样保留。"));
  assert.ok(md.includes("> **小白版：小白版标题**\n> 用大白话讲一遍。"));
  assert.ok(md.includes("> **要点：一句话版本**\n> 核心结论。"));
  assert.ok(md.includes("`y = ax + b`\n- `a`：斜率\n注：只是示例。"));
  assert.ok(md.includes("- B. 乙") && md.includes("答案：B。因为乙。"));
  assert.ok(md.includes("| 模型 | 分数 |\n| --- | --- |\n| A\\|B | 55.7 |"));
  assert.ok(md.includes("- **最大模型**：8,160 亿参数（可本地跑）"));
  assert.ok(md.includes("*（示意图，见网页版）*"));
  assert.ok(md.includes("```bash\nnpm test\n```"));
  assert.ok(md.includes("**直接发给 AI：示例**\n- 它说做完了\n\n  > 请把命令和输出贴出来。"));
  assert.ok(md.includes("- **来源**：[原文标题](https://example.org/post) · 示例公司 · 2026-12-09"));
  assert.ok(md.includes("文中 2 个数字已逐条对照原文"));
  assert.ok(!md.includes("undefined"));
});

test("英文版用英文标签", () => {
  const md = articleMarkdown(a, { lang: "en", nchk: 2 });
  assert.ok(md.includes("**In one minute**") && md.includes("> **Key point: 一句话版本**") && md.includes("all 2 figures cited were checked"));
});

test("网页版：代码块和「直接发给 AI」都带复制按钮", async () => {
  const { renderArticleBody } = await import("../site/assets/components.js");
  const html = renderArticleBody(a);
  assert.equal((html.match(/data-copy/g) || []).length, 2);
  assert.ok(html.includes('<p class="say-t">请把命令和输出贴出来。</p>'));
  assert.ok(html.includes('<div class="say-when">它说做完了</div>'));
});
