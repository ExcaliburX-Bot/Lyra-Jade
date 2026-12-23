/* 时效：超过 72 小时的旧事降权、标 stale，不再占每日选题前 12 个的名额 */
import { test } from "node:test";
import assert from "node:assert/strict";
import { toCandidates, isStale, isCaseStudy, isChannelNote, STALE_PENALTY } from "../scripts/lib/score.mjs";

const now = Date.parse("2026-12-14T08:00:00Z");
const item = (over) => ({ key: over.url, title: "Example Labs releases Orbit-8 model", url: "https://example.com/blog/orbit-8", publisher: "Example Labs",
  tier: "official", source: "example-blog", weight: 1, fetched_at: "2026-12-14T07:00:00Z", ...over });

test("时效：发布超过 72 小时的事件降权并标 stale；72 小时内的不动", () => {
  const fresh = toCandidates([item({ published: "2026-12-12T08:00:00Z" })], now)[0];
  const old = toCandidates([item({ published: "2026-12-10T07:00:00Z" })], now)[0];
  assert.equal(fresh.stale, undefined);
  assert.equal(old.stale, true);
  /* 同一条素材，48 小时还有 0.5 分时效加分，旧的没有，再减 STALE_PENALTY */
  assert.equal(Math.round((fresh.score - old.score) * 10) / 10, 0.5 + STALE_PENALTY);
  assert.ok(old.score < 4, "旧事应落到写稿门槛 4 分以下");
});

test("时效：按事件里最早的真实发布时间算；只有抓取时间的素材不算旧", () => {
  /* 旧发布被聚合站今天重发：两条并成一个事件，仍按最早那条算 */
  const ev = { items: [item({ published: "2026-12-09T00:00:00Z" }), item({ url: "https://news.example/re-post", source: "hn", tier: "discovery", published: "2026-12-14T06:00:00Z" })] };
  assert.equal(isStale(ev, now), true);
  /* 没有发布时间：不判断，交给机器人打开页面确认 */
  assert.equal(isStale({ items: [item({ published: undefined, fetched_at: "2026-12-01T00:00:00Z" })] }, now), false);
});

test("选题：客户案例按网址认，降到写稿门槛以下", () => {
  const c = item({ published: "2026-12-14T06:00:00Z", title: "PerfectTed is making AI everyone's advantage with a new model launch", url: "https://openai.com/business/customer-stories/perfectted" });
  assert.ok(isCaseStudy(c));
  assert.ok(toCandidates([c], now)[0].score < 4);
  assert.ok(!isCaseStudy({ url: "https://openai.com/index/introducing-gpt-6-3-astra" }));
});

test("选题：别家平台说「某模型现在能在我们这里用」算渠道短讯；厂商自己发的、平台自家功能不算", () => {
  const x = (title, publisher) => ({ title, publisher, url: "https://x.com/a/status/1" });
  assert.ok(isChannelNote(x("Gemini Helium is now available in Grok Build.", "@build")));
  assert.ok(isChannelNote(x("GPT-6.3 Astra is now available in Perplexity and Computer.", "@perplexity_ai")));
  assert.ok(isChannelNote(x("Muse Glimmer 1.5 from Meta is live on Inworld Inference.", "@inworld")));
  assert.ok(!isChannelNote(x("Claude Opus 5.6 is now available on all plans", "@claudeai")));
  assert.ok(!isChannelNote(x("Voice Remix is now in beta on Inworld.", "@inworld")));
  assert.ok(!isChannelNote(x("Image and video generation are now available on the Perplexity Orchestrator API.", "@perplexitydevs")));
  assert.ok(!isChannelNote({ ...x("Gemini Helium is now available in Grok Build.", "@build"), url: "https://x.ai/news/helium" }));
  const c = item({ ...x("Gemini Helium is now available in Grok Build.", "@build"), key: "x1", published: "2026-12-14T06:00:00Z", via: "x" });
  assert.ok(toCandidates([c], now)[0].score < 4);
});
