/* 侧栏：热门开源项目、模型价格 */
import test from "node:test";
import assert from "node:assert/strict";
import { isAiRepo, pickTrending, parseModels, latestPerVendor, fmtUsd, fmtCtx, fetchSideData } from "../scripts/lib/side-data.mjs";
import { railHtml } from "../scripts/lib/rail.mjs";
import { pricesPageHtml } from "../scripts/lib/prices-page.mjs";

const M = (id, day, p, c, extra = {}) => ({ id, name: `X: ${id}`, created: 1.7e9 + day * 86400, context_length: 1048576, architecture: { output_modalities: ["text"] }, pricing: { prompt: p, completion: c }, ...extra });

test("热门开源项目：只留和 AI 有关的，去掉 awesome 清单，按本周星数排", () => {
  assert.ok(isAiRepo({ title: "a/b", desc: "An agent skill for Claude Code" }));
  assert.ok(!isAiRepo({ title: "bitcoin/bitcoin", desc: "Bitcoin Core integration/staging tree" }));
  assert.ok(!isAiRepo({ title: "x/awesome-llm", desc: "awesome LLM list" }));
  const r = pickTrending([{ title: "a/x", url: "https://github.com/a/x", desc: "LLM tool", signal: 5 }, { title: "a/y", url: "https://github.com/a/y", desc: "AI agent", signal: 9 }, { title: "a/z", url: "u", desc: "fonts", signal: 99 }]);
  assert.deepEqual(r.map(x => x.repo), ["a/y", "a/x"]);
});

test("模型价格：只收主要厂商、去掉变体和免费、只输出文字的模型；每家取最新一个", () => {
  const ms = parseModels({ data: [
    M("openai/a", 200, "0.000002", "0.00001"), M("openai/a:batch", 300, "0.000001", "0.000005"), M("openai/old", 100, "0.000001", "0.000002"),
    M("google/img", 400, "0.0000015", "0.0000075", { architecture: { output_modalities: ["image", "text"] } }), M("google/g", 150, "0.000003", "0.000015"),
    M("unknown/x", 500, "0.1", "0.1"), M("deepseek/free", 500, "0", "0"), M("openai/gpt-cyber", 600, "0.00001", "0.00007")
  ] });
  assert.deepEqual(ms.map(m => m.id), ["openai/a", "google/g", "openai/old"]);
  assert.equal(ms[0].in, 2); assert.equal(ms[0].out, 10); assert.equal(ms[0].name, "openai/a");
  assert.deepEqual(latestPerVendor(ms).map(m => m.id), ["openai/a", "google/g"]);
  assert.deepEqual([fmtUsd(40), fmtUsd(2), fmtUsd(0.253), fmtUsd(0.02), fmtUsd(3.1)], ["$40", "$2", "$0.253", "$0.02", "$3.1"]);
  assert.deepEqual([fmtCtx(1048576), fmtCtx(1050000), fmtCtx(500000)], ["1M", "1.1M", "500K"]);
});

test("取数：一个来源失败不影响另一个", async () => {
  const fake = async url => url.includes("github") ? { ok: false, status: 503 } : { ok: true, json: async () => ({ data: [M("openai/a", 200, "0.000002", "0.00001")] }) };
  const d = await fetchSideData({ fetchImpl: fake });
  assert.equal(d.trending.length, 0); assert.equal(d.models.length, 1);
});

test("卡片和价格页：已收录的仓库标出灵感引擎链接；没数据时卡片不出现、价格页等浏览器现取", () => {
  const side = { trending: [{ repo: "a/x", url: "https://github.com/a/x", desc: "d", stars: 1234 }], models: parseModels({ data: [M("openai/a", 200, "0.000002", "0.00001")] }) };
  const ideas = [{ id: "ix", date: "2026-12-08", band: "now", kind: "tool", title: "t", source: { url: "https://github.com/a/x" } }];
  const zh = railHtml({ lang: "zh", ideas, side });
  assert.ok(zh.includes("模型价格") && zh.includes("prices.html") && zh.includes("热门开源项目") && zh.includes('href="i/ix.html"') && zh.includes("本周 +1,234 星"));
  assert.ok(!railHtml({ lang: "zh", ideas }).includes("模型价格"));
  const page = pricesPageHtml({ models: side.models, updated: "2026-12-08T10:23:00Z", lang: "zh" });
  assert.ok(page.includes('data-in="2"') && page.includes("2026-12-08 18:23") && page.includes("prices.js"));
  const empty = pricesPageHtml({ models: [], lang: "en" });
  assert.ok(empty.includes("Loading the latest prices") && !empty.includes("<tr data-v"));
});
