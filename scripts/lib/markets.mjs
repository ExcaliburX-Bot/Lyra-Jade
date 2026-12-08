/* 首页右侧「市场速览」：发布时从 Yahoo Finance 的图表接口取一次快照（美股、A 股、黄金、比特币）
   网站是静态的，数据随每次发布更新（发布工作流每小时跑一次），页面上写明更新时间和「有延迟」 */

/* sym：发布时取快照用的 Yahoo 代码；em：读者浏览器里实时刷新用的东方财富代码；live：btc 走 Coinbase 实时推送
   tab：卡片里的三个小标签（股指 / 商品汇率 / 加密）；dp：小数位；pre：价格前缀；delay：免费渠道有延迟的品种 */
export const SYMBOLS = [
  { key: "spx", sym: "^GSPC", em: "100.SPX", zh: "标普 500", en: "S&P 500", group: "us", tab: "idx", dp: 2, delay: true },
  { key: "ndx", sym: "^IXIC", em: "100.NDX", zh: "纳斯达克", en: "Nasdaq", group: "us", tab: "idx", dp: 2, delay: true },
  { key: "sse", sym: "000001.SS", em: "1.000001", zh: "上证指数", en: "SSE Composite", group: "cn", tab: "idx", dp: 2 },
  { key: "csi", sym: "000300.SS", em: "1.000300", zh: "沪深 300", en: "CSI 300", group: "cn", tab: "idx", dp: 2 },
  { key: "hsi", sym: "^HSI", em: "100.HSI", zh: "恒生指数", en: "Hang Seng", group: "hk", tab: "idx", dp: 2 },
  { key: "gold", sym: "GC=F", em: "101.GC00Y", zh: "黄金", en: "Gold", group: "cmd", tab: "cmd", dp: 1, pre: "$", unit: { zh: "美元/盎司", en: "USD/oz" }, delay: true },
  { key: "oil", sym: "CL=F", em: "102.CL00Y", zh: "原油", en: "Crude oil", group: "cmd", tab: "cmd", dp: 2, pre: "$", unit: { zh: "美元/桶", en: "USD/bbl" }, delay: true },
  { key: "cnh", sym: "CNH=X", em: "133.USDCNH", zh: "美元兑人民币", en: "USD/CNH", group: "fx", tab: "cmd", dp: 4, unit: { zh: "离岸汇率", en: "Offshore" } },
  { key: "btc", sym: "BTC-USD", live: "BTC-USD", zh: "比特币", en: "Bitcoin", group: "crypto", tab: "crypto", dp: 0, pre: "$", unit: { zh: "美元 · 实时", en: "USD · live" } }
];
export const TABS = [{ k: "idx", zh: "股指", en: "Indices" }, { k: "cmd", zh: "商品汇率", en: "Commodities & FX" }, { k: "crypto", zh: "加密", en: "Crypto" }];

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
  const s = SYMBOLS.find(x => x.key === key) || { dp: 2 };
  return (s.pre || "") + v.toLocaleString(lang === "en" ? "en-US" : "zh-CN", { minimumFractionDigits: s.dp, maximumFractionDigits: s.dp });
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
