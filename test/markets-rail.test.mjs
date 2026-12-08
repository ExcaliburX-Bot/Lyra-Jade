/* 首页右侧栏：行情解析、迷你走势图、卡片 */
import test from "node:test";
import assert from "node:assert/strict";
import { parseUlist, parseTrends, parseCandles, thin, sparkPath, fmtPrice, fetchMarkets, SYMBOLS } from "../scripts/lib/markets.mjs";
import { railHtml } from "../scripts/lib/rail.mjs";

test("行情解析：东方财富报价、分时，Coinbase K 线", () => {
  const q = parseUlist({ data: { diff: [{ f2: 3639.59, f3: 1.08, f12: "000001", f13: 1, f124: 9 }, { f2: "-", f12: "X", f13: 1 }] } });
  assert.deepEqual(q, { "1.000001": { price: 3639.59, pct: 1.08, time: 9 } });
  assert.deepEqual(parseTrends({ data: { trends: ["2026-12-08 09:30,3600.10", "2026-12-08 09:31,bad", "2026-12-08 09:32,3601"] } }), [3600.1, 3601]);
  assert.deepEqual(parseCandles([[3, 0, 0, 0, 30, 0], [2, 0, 0, 0, 20, 0], [1, 0, 0, 0, 10, 0]]), [10, 20, 30]);
  assert.equal(thin([...Array(100).keys()], 40).length, 40);
  assert.match(sparkPath([1, 2, 3]), /^M0\.0 /);
  assert.equal(sparkPath([1]), "");
  assert.equal(fmtPrice("btc", 47781.87), "$47,782");
  assert.equal(fmtPrice("cnh", 6.6754), "6.6754");
});

test("取快照：东方财富一次拿全部报价，再逐个取分时；比特币走 Coinbase；失败的跳过", async () => {
  const urls = [];
  const ok = j => ({ ok: true, json: async () => j });
  const fake = async url => {
    urls.push(url);
    if (url.includes("ulist")) return ok({ data: { diff: SYMBOLS.filter(s => s.em && s.key !== "oil").map(s => { const [m, c] = s.em.split("."); return { f2: 100, f3: 1, f12: c, f13: +m, f124: 1 }; }) } });
    if (url.includes("trends2")) return ok({ data: { trends: ["a,1", "b,2"] } });
    if (url.includes("/stats")) return ok({ last: "110", open: "100" });
    if (url.includes("/candles")) throw new Error("boom");
    return { ok: false, status: 404 };
  };
  const snap = await fetchMarkets({ fetchImpl: fake });
  assert.ok(!snap.items.some(x => x.key === "oil"));
  const btc = snap.items.find(x => x.key === "btc");
  assert.equal(btc.pct, 10); assert.deepEqual(btc.spark, []);
  assert.deepEqual(snap.items.find(x => x.key === "sse").spark, [1, 2]);
  assert.ok(urls.every(u => !u.includes("yahoo")));
});

test("侧栏：中文版有灵感引擎和市场，英文版没有灵感引擎；没快照时市场卡片照样出现，数字先是「—」", () => {
  const ideas = [{ id: "a", date: "2026-12-08", band: "now", kind: "tool", title: "标题", start: { time: "十分钟" }, cover: { type: "none" } }];
  const markets = { updated: "2026-12-08T09:23:00Z", items: [{ key: "spx", price: 7000, pct: -1, spark: [1, 2] }, { key: "sse", price: 3600, pct: 1.1, spark: [2, 1] }] };
  const zh = railHtml({ lang: "zh", ideas, markets, papers: [{ slug: "p", title: "论文", summary: "s" }] });
  assert.ok(zh.includes("灵感引擎") && zh.includes("i/a.html") && zh.includes("市场速览") && zh.includes("论文精读"));
  assert.equal((zh.match(/查看更多/g) || []).length, 2);
  assert.ok(zh.includes("快照 · 12-08 17:23") && zh.includes("markets.js"));
  const en = railHtml({ lang: "en", ideas, markets });
  assert.ok(!en.includes("灵感引擎") && en.includes("Markets") && en.includes("S&amp;P 500"));
  const none = railHtml({ lang: "zh", ideas });
  assert.ok(none.includes("市场速览") && none.includes("连接中") && none.includes("<b>—</b>"));
});
