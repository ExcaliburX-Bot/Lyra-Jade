/* 首页右侧「市场速览」：发布时取一次快照（东方财富行情接口 + Coinbase），读者浏览器里再实时刷新（site/assets/markets.js）
   2026-12-08：原先用 Yahoo Finance，GitHub Actions 机房的 IP 全部被它返回 429，改用东方财富
   快照取不到也照样输出卡片，由读者浏览器去取实时数据 */

/* em：东方财富代码（快照和实时刷新都用它）；live：Coinbase 交易对（比特币，实时推送）
   tab：卡片里的三个小标签（股指 / 商品汇率 / 加密）；dp：小数位；pre：价格前缀；delay：免费渠道有延迟的品种 */
export const SYMBOLS = [
  { key: "spx", em: "100.SPX", zh: "标普 500", en: "S&P 500", group: "us", tab: "idx", dp: 2, delay: true },
  { key: "ndx", em: "100.NDX", zh: "纳斯达克", en: "Nasdaq", group: "us", tab: "idx", dp: 2, delay: true },
  { key: "sse", em: "1.000001", zh: "上证指数", en: "SSE Composite", group: "cn", tab: "idx", dp: 2 },
  { key: "csi", em: "1.000300", zh: "沪深 300", en: "CSI 300", group: "cn", tab: "idx", dp: 2 },
  { key: "hsi", em: "100.HSI", zh: "恒生指数", en: "Hang Seng", group: "hk", tab: "idx", dp: 2 },
  { key: "gold", em: "101.GC00Y", zh: "黄金", en: "Gold", group: "cmd", tab: "cmd", dp: 1, pre: "$", unit: { zh: "美元/盎司", en: "USD/oz" }, delay: true },
  { key: "oil", em: "102.CL00Y", zh: "原油", en: "Crude oil", group: "cmd", tab: "cmd", dp: 2, pre: "$", unit: { zh: "美元/桶", en: "USD/bbl" }, delay: true },
  { key: "cnh", em: "133.USDCNH", zh: "美元兑人民币", en: "USD/CNH", group: "fx", tab: "cmd", dp: 4, unit: { zh: "离岸汇率", en: "Offshore" } },
  { key: "btc", live: "BTC-USD", zh: "比特币", en: "Bitcoin", group: "crypto", tab: "crypto", dp: 0, pre: "$", unit: { zh: "美元 · 实时", en: "USD · live" } }
];
export const TABS = [{ k: "idx", zh: "股指", en: "Indices" }, { k: "cmd", zh: "商品汇率", en: "Commodities & FX" }, { k: "crypto", zh: "加密", en: "Crypto" }];

/* 东方财富 ulist 接口：{ "1.000001": { price, pct, time } } */
export function parseUlist(json) {
  const out = {};
  for (const d of json?.data?.diff || []) {
    if (typeof d.f2 !== "number") continue;
    out[`${d.f13}.${d.f12}`] = { price: d.f2, pct: typeof d.f3 === "number" ? d.f3 : null, time: d.f124 || 0 };
  }
  return out;
}
/* 东方财富分时接口：["2026-12-08 09:30,3600.10", …] → 价格数组 */
export const parseTrends = json => (json?.data?.trends || []).map(t => Number(String(t).split(",")[1])).filter(v => isFinite(v) && v > 0);
/* Coinbase K 线（新的在前）[time, low, high, open, close, volume] → 按时间顺序的收盘价 */
export const parseCandles = rows => (Array.isArray(rows) ? rows : []).slice(0, 96).reverse().map(r => Number(r[4])).filter(v => isFinite(v) && v > 0);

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

const UA = { "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36", referer: "https://quote.eastmoney.com/" };
async function getJson(url, fetchImpl) {
  const res = await fetchImpl(url, { headers: { ...UA, accept: "application/json" }, signal: AbortSignal.timeout(15_000) });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

export async function fetchMarkets({ log = () => {}, fetchImpl = fetch } = {}) {
  const items = [];
  const em = SYMBOLS.filter(s => s.em);
  let quotes = {};
  try { quotes = parseUlist(await getJson(`https://push2.eastmoney.com/api/qt/ulist.np/get?fltt=2&fields=f2,f3,f12,f13,f124&secids=${em.map(s => s.em).join(",")}`, fetchImpl)); }
  catch (e) { log(`  东方财富行情失败：${e.message}`); }
  for (const s of em) {
    const q = quotes[s.em];
    if (!q) continue;
    let spark = [];
    try { spark = thin(parseTrends(await getJson(`https://push2his.eastmoney.com/api/qt/stock/trends2/get?secid=${s.em}&fields1=f1,f2,f8&fields2=f51,f53&ndays=1&iscr=0`, fetchImpl)), 40); }
    catch (e) { log(`  ${s.em} 分时失败：${e.message}`); }
    items.push({ key: s.key, price: q.price, pct: q.pct, time: q.time, spark });
  }
  for (const s of SYMBOLS.filter(x => x.live)) {
    try {
      const st = await getJson(`https://api.exchange.coinbase.com/products/${s.live}/stats`, fetchImpl);
      const last = Number(st.last), open = Number(st.open);
      if (!isFinite(last) || !last) throw new Error("没有价格");
      let spark = [];
      try { spark = thin(parseCandles(await getJson(`https://api.exchange.coinbase.com/products/${s.live}/candles?granularity=900`, fetchImpl)), 40); } catch { /* 走势图可以没有 */ }
      items.push({ key: s.key, price: last, pct: open ? Math.round((last / open - 1) * 10000) / 100 : null, time: Math.floor(Date.now() / 1000), spark });
    } catch (e) { log(`  ${s.live} 失败：${e.message}`); }
  }
  return { source: "Eastmoney, Coinbase", updated: new Date().toISOString(), items };
}
