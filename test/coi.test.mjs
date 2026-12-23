import { test } from "node:test";
import assert from "node:assert/strict";
import { needsCoi, renderArticleBody } from "../site/assets/components.js";
import { articleMarkdown } from "../scripts/lib/markdown.mjs";

const art = (over = {}) => ({ slug: "x", title: "某产品发布", publisher: "Example", sections: [], sources: { main: { url: "https://example.com/a", title: "t", publisher: "p", date: "2026-12-01" } }, ...over });

test("利益相关：涉及 Anthropic / Claude 且没写说明时自动补", () => {
  assert.equal(needsCoi(art()), false);
  assert.equal(needsCoi(art({ sources: { main: { url: "https://www.anthropic.com/news/x" } } })), true);
  assert.equal(needsCoi(art({ sources: { main: { url: "https://claude.com/blog/x" } } })), true);
  assert.equal(needsCoi(art({ title: "Claude Opus 5.6 发布" })), true);
  assert.equal(needsCoi(art({ sources: { main: { url: "https://claude.dev/blog/x" } } })), true);
  assert.equal(needsCoi(art({ title: "Claude Opus 5.6 发布", sources: { note: "利益相关说明：……" } })), false);
  assert.equal(needsCoi(art({ title: "Claude ships X", sources: { note: "Disclosure: …" } })), false);
  assert.equal(needsCoi(art({ sources: { main: { url: "https://notanthropic.com.evil.io/x" } } })), false);
});

test("利益相关：网页和 Markdown 版都带上，中英文各一句", () => {
  const a = art({ title: "Claude 发布", sources: { main: { url: "https://www.anthropic.com/news/x", title: "t", publisher: "Anthropic", date: "2026-12-01" } } });
  assert.ok(renderArticleBody(a, { lang: "zh" }).includes("本站由 Anthropic 的 Claude 参与整理"));
  assert.ok(renderArticleBody(a, { lang: "en" }).includes("put together with help from Anthropic's Claude"));
  assert.ok(articleMarkdown(a, { lang: "zh" }).includes("**利益相关**"));
  assert.ok(!renderArticleBody(art(), { lang: "zh" }).includes("参与整理"));
});
