/* 概念小词典：校验、正文自动加链接、页面 */
import test from "node:test";
import assert from "node:assert/strict";
import path from "node:path";
import { loadGlossary, glossaryProblems, glossLinker, glossaryHtml } from "../scripts/lib/glossary.mjs";
import { renderArticleBody } from "../site/assets/components.js";

const G = {
  groups: [{ k: "basics", title: "基础" }],
  terms: [
    { k: "rag", term: "检索增强生成（RAG）", g: "basics", short: "先找资料再回答", text: "说明。", match: ["检索增强生成", "RAG"], lessons: ["tut-a"], papers: ["p-a"], see: ["mcp"] },
    { k: "mcp", term: "MCP", g: "basics", short: "接工具的标准", text: "说明。", match: ["MCP"], lessons: [], papers: [], see: [] },
    { k: "temp", term: "温度", g: "basics", short: "随机程度", text: "说明。", match: [], see: [] }
  ]
};
const articles = [{ slug: "tut-a", category: "tutorial", title: "写代码第 4 课：上下文怎么管" }, { slug: "p-a", category: "paper", title: "精读《RAG 检索增强生成》：让模型先翻书" }];

test("校验：找不到的课、类别不对、相关词不存在、分组不存在都报出来", () => {
  assert.deepEqual(glossaryProblems(G, { articles }), []);
  const bad = { groups: G.groups, terms: [{ ...G.terms[0], lessons: ["p-a", "nope"], see: ["x"], g: "zz" }] };
  const out = glossaryProblems(bad, { articles });
  assert.ok(out.some(m => m.includes("课 p-a")) && out.some(m => m.includes("课 nope")) && out.some(m => m.includes("相关词 x")) && out.some(m => m.includes("分组 zz")));
});

test("正文：每个词只链第一次，不进代码，英文词要整词匹配", () => {
  const gloss = glossLinker(G);
  const a = { sections: [{ h: "一", blocks: [
    { p: "STORAGE 不算。`RAG` 在代码里不算。RAG 第一次出现要链，RAG 第二次不链；MCP 也链。" },
    { list: ["检索增强生成 已经链过了"] }
  ] }] };
  const html = renderArticleBody(a, { gloss });
  assert.equal((html.match(/class="gl-link"/g) || []).length, 2);
  assert.ok(html.includes('<code>RAG</code>'));
  assert.ok(html.includes('<a class="gl-link" href="../glossary.html#t-rag" title="先找资料再回答">RAG</a> 第一次'));
  assert.ok(html.includes('#t-mcp'));
  assert.ok(!renderArticleBody(a).includes("gl-link"), "不传 gloss 就不加链接");
});

test("一篇最多链 max 个词", () => {
  const gloss = glossLinker(G, { max: 1 });
  const html = renderArticleBody({ sections: [{ h: "一", blocks: [{ p: "RAG 和 MCP" }] }] }, { gloss });
  assert.equal((html.match(/gl-link/g) || []).length, 1);
});

test("页面：分组、锚点、课和论文精读的链接、相关词", () => {
  const html = glossaryHtml(G, { articles });
  assert.ok(html.includes('id="t-rag"') && html.includes('href="#gg-basics"'));
  assert.ok(html.includes('<a href="a/tut-a.html">上下文怎么管</a>') && html.includes('<a href="a/p-a.html">《RAG 检索增强生成》</a>'));
  assert.ok(html.includes('<a href="#t-mcp">MCP</a>'));
});

test("仓库里的词典没有问题，词条够用", () => {
  const g = loadGlossary(path.resolve("content/glossary.json"));
  assert.ok(g.terms.length >= 30);
  for (const t of g.terms) assert.ok(t.short.length <= 40, t.k);
  const en = loadGlossary(path.resolve("content/glossary.en.json"));
  assert.equal(en.terms.length, g.terms.length);
  for (const t of en.terms) assert.ok(t.short.length <= 110, t.k);
});
