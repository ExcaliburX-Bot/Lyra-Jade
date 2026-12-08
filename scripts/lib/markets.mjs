/* 首页右侧「市场速览」：发布时从 Yahoo Finance 的图表接口取一次快照（美股、A 股、黄金、比特币）
   网站是静态的，数据随每次发布更新（发布工作流每小时跑一次），页面上写明更新时间和「有延迟」 */

export const SYMBOLS = [
  { key: "spx", sym: "^GSPC", zh: "标普 500", en: "S&P 500", group: "us" },
  { key: "ndx", sym: "^IXIC", zh: "纳斯达克", en: "Nasdaq", group: "us" },
  { key: "sse", sym: "000001.SS", zh: "上证指数", en: "SSE Composite", group: "cn" },
  { key: "csi", sym: "000300.SS", zh: "沪深 300", en: "CSI 300", group: "cn" },
  { key: "gold", sym: "GC=F", zh: "黄金", en: "Gold", group: "cmd", unit: { zh: "美元/盎司", en: "USD/oz" } },
  { key: "btc", sym: "BTC-USD", zh: "比特币", en: "Bitcoin", group: "crypto", unit: { zh: "美元", en: "USD" } }
];

/* 图表接口的一条结果 → { price, pct, time, spark[] }；涨跌幅优先用接口给的 regularMarketChangePercent */
export function parseChart(json) {
  const r = json?.chart?.result?.[0];
  const m = r?.meta;
  if (!m || typeof m.regularMarketPrice !== "number") return null;
  const prev = m.previousClose ?? m.chartPreviousClose;
  const pct = typeof m.regularMarketChangePercent === "number" ? m.regularMarketChangePercent : prev ? (m.regularMarketPrice / prev - 1) * 100 : null;
  const closes = (r.indicators?.quote?.[0]?.close || []).filter(v => typeof v === "number");
  return { price: m.regularMarketPrice, pct: pct == null ? null : Math.round(pct * 100) / 100, currency: m.currency || "", time: m.regularMarketTime || 0, spark: thin(closes, 40) };
}

/* 迷你走势图最多留 40 个点 */
export function thin(xs, n) {
  if (xs.length <= n) return xs.map(v => +v.toFixed(4));
  return Array.from({ length: n }, (_, i) => +xs[Math.round(i * (xs.length - 1) / (n - 1))].toFixed(4));
}

/* 迷你走势图的 SVG 路径（宽 72、高 22） */
export function sparkPath(xs, w = 72, h = 22) {
  if (!xs || xs.length < 2) return "";
  const lo = Math.min(...xs), hi = Math.max(...xs), span = hi - lo || 1;
  return xs.map((v, i) => `${i ? "L" : "M"}${(i * w / (xs.length - 1)).toFixed(1)} ${(h - 2 - (v - lo) / span * (h - 4)).toFixed(1)}`).join(" ");
}

export function fmtPrice(key, v, lang = "zh") {
  const loc = lang === "en" ? "en-US" : "zh-CN";
  if (key === "btc") return "$" + Math.round(v).toLocaleString(loc);
  if (key === "gold") return "$" + v.toLocaleString(loc, { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  return v.toLocaleString(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

export async function fetchMarkets({ log = () => {}, fetchImpl = fetch } = {}) {
  const items = [];
  for (const s of SYMBOLS) {
    let got = null;
    for (const host of ["query1", "query2"]) {
      try {
        const res = await fetchImpl(`https://${host}.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(s.sym)}?range=1d&interval=15m`, {
          headers: { "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36", accept: "application/json" },
          signal: AbortSignal.timeout(15_000)
        });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        got = parseChart(await res.json());
        if (got) break;
      } catch (e) { log(`  ${s.sym}（${host}）失败：${e.message}`); }
    }
    if (got) items.push({ key: s.key, ...got });
  }
  return { source: "Yahoo Finance", updated: new Date().toISOString(), items };
}
