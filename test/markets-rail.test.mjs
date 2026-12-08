/* 首页右侧栏：行情解析、迷你走势图、卡片 */
import test from "node:test";
import assert from "node:assert/strict";
import { parseChart, thin, sparkPath, fmtPrice, fetchMarkets, SYMBOLS } from "../scripts/lib/markets.mjs";
import { railHtml } from "../scripts/lib/rail.mjs";

const chart = (meta, close) => ({ chart: { result: [{ meta, indicators: { quote: [{ close }] } }] } });

test("行情：涨跌幅优先用接口给的，没有就按昨收算；空值跳过", () => {
  const a = parseChart(chart({ regularMarketPrice: 110, chartPreviousClose: 100, regularMarketChangePercent: -1.234, currency: "USD", regularMarketTime: 5 }, [1, null, 2]));
  assert.equal(a.pct, -1.23); assert.deepEqual(a.spark, [1, 2]);
  assert.equal(parseChart(chart({ regularMarketPrice: 110, previousClose: 100 }, [])).pct, 10);
  assert.equal(parseChart({ chart: { result: null } }), null);
  assert.equal(thin([...Array(100).keys()], 40).length, 40);
  assert.match(sparkPath([1, 2, 3]), /^M0\.0 /);
  assert.equal(sparkPath([1]), "");
  assert.equal(fmtPrice("btc", 47781.87), "$47,782");
  assert.equal(fmtPrice("spx", 7222.5), "7,222.50");
});

test("行情：query1 失败时换 query2，全部失败的品种跳过", async () => {
  let calls = 0;
  const fake = async url => { calls++; if (url.includes("query1")) return { ok: false, status: 429 };
    if (url.includes("BTC")) throw new Error("boom");
    return { ok: true, json: async () => chart({ regularMarketPrice: 1, regularMarketChangePercent: 0.5 }, [1, 2]) }; };
  const snap = await fetchMarkets({ fetchImpl: fake });
  assert.equal(snap.items.length, SYMBOLS.length - 1);
  assert.ok(!snap.items.some(x => x.key === "btc"));
  assert.equal(calls, SYMBOLS.length * 2);
});

test("侧栏：中文版有灵感引擎和市场，英文版没有灵感引擎；没数据的卡片不出现", () => {
  const ideas = [{ id: "a", date: "2026-12-08", band: "now", kind: "tool", title: "标题", start: { time: "十分钟" }, cover: { type: "none" } }];
  const markets = { updated: "2026-12-08T09:23:00Z", items: [{ key: "spx", price: 7000, pct: -1, spark: [1, 2] }, { key: "sse", price: 3600, pct: 1.1, spark: [2, 1] }] };
  const zh = railHtml({ lang: "zh", ideas, markets, papers: [{ slug: "p", title: "论文", summary: "s" }] });
  assert.ok(zh.includes("灵感引擎") && zh.includes("i/a.html") && zh.includes("市场速览") && zh.includes("论文精读"));
  assert.ok(zh.includes("down") && zh.includes("up") && zh.includes("快照 · 12-08 17:23") && zh.includes("markets.js"));
  const en = railHtml({ lang: "en", ideas, markets });
  assert.ok(!en.includes("灵感引擎") && en.includes("Markets") && en.includes("S&amp;P 500"));
  assert.equal(railHtml({ lang: "en" }), "");
  assert.ok(!railHtml({ lang: "zh", ideas }).includes("市场速览"));
});
