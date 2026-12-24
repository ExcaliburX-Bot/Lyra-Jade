import { test } from "node:test";
import assert from "node:assert/strict";
import { shingles, findSameStory } from "../scripts/lib/same-story.mjs";

const words = (p, n) => Array.from({ length: n }, (_, i) => `${p}${i}`).join(" ");
const story = (slug, url, text) => ({ slug, title: slug, url, grams: shingles(text) });

test("防重复：同一公告发在两个网站，标题和网址不同也认得出", () => {
  const body = words("live", 300);
  const old = [story("first", "https://blog.google/a", `Home Menu ${body} Footer`), story("other", "https://openai.com/x", words("other", 300))];
  const hit = findSameStory("https://deepmind.google/b", `URL: https://deepmind.google/b\nFETCHED: x\n\nDeepMind nav ${body} Subscribe`, old);
  assert.equal(hit.slug, "first");
  assert.ok(hit.share > 0.95);
});

test("防重复：网址相同（只差跟踪参数）直接认定", () => {
  assert.equal(findSameStory("https://a.com/x?utm_source=rss", "短", [story("same", "https://www.a.com/x", "")]).slug, "same");
});

test("防重复：不同的事、后续更新、太短的材料、全站套话都不拦", () => {
  const body = words("live", 300);
  const old = [story("first", "https://a.com/1", body)];
  assert.equal(findSameStory("https://a.com/2", words("new", 300), old), null);
  assert.equal(findSameStory("https://a.com/3", `${body} ${words("update", 400)}`, old), null, "多出大量新内容的后续更新要能写");
  assert.equal(findSameStory("https://a.com/4", words("live", 20), old), null);
  const nav = words("nav", 200);
  const site = Array.from({ length: 6 }, (_, i) => story(`s${i}`, `https://b.com/${i}`, `${nav} ${words(`p${i}x`, 100)}`));
  assert.equal(findSameStory("https://b.com/9", `${nav} ${words("fresh", 100)}`, site), null, "同一网站的导航和页脚不算重合");
});
