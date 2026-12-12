import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { renderArticleBody } from "../site/assets/components.js";
import { validateArticle } from "../scripts/lib/validate.mjs";
import { topicsOf } from "../scripts/lib/topics.mjs";
import { ZH_ONLY_CATEGORIES } from "../scripts/lib/translate.mjs";

const base = JSON.parse(fs.readFileSync("test/fixtures/llm-article.json", "utf8"));
const pick = { ...base, slug: "k", category: "pick", essay: true, publisher: "Andrew Wilkinson", title: "精读《测试》：OpenAI 和 Anthropic",
  original: { title: "Software Ate the World", author: "Andrew Wilkinson", venue: "X 长文", date: "2026-11-30", url: "https://x.com/a/status/1" },
  sections: [...base.sections, { h: "原文配精读", blocks: [{ callout: { kind: "orig", text: "作者说……" } }, { callout: { kind: "orig", text: "作者又说……" } }] }] };

test("精选好文：要有原文题录、要标 essay；页面开头是原文卡片，转述框标「原文怎么说」", () => {
  const ok = validateArticle(pick);
  assert.ok(!ok.errors.some(e => e.includes("精选好文")), ok.errors.join("；"));
  assert.ok(validateArticle({ ...pick, original: undefined }).errors.some(e => e.includes("original")));
  assert.ok(validateArticle({ ...pick, essay: false }).errors.some(e => e.includes("essay")));
  const html = renderArticleBody(pick);
  assert.match(html, /精读的原文/);
  assert.match(html, /读原文 ↗/);
  assert.match(html, /co-orig[\s\S]*原文怎么说/);
  assert.match(html, /<blockquote class="twitter-tweet" data-dnt="true"[^>]*>[\s\S]*href="https:\/\/x\.com\/a\/status\/1"/);
  assert.doesNotMatch(renderArticleBody({ ...pick, original: { ...pick.original, url: "https://example.com/post" } }), /twitter-tweet/);
});

test("精选好文：不进厂商专题，先只做中文版", () => {
  assert.deepEqual(topicsOf(pick), []);
  assert.ok(ZH_ONLY_CATEGORIES.has("pick"));
});
