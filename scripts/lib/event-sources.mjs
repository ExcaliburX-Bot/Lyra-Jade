/* AI 大事日历的自动来源
   1. 学术会议和投稿截止：Hugging Face 维护的 ai-deadlines 数据集（MIT），发布时现取（fetchConferences）
   2. 产业大会和政策节点：每周读一遍官网，模型抽日期，原文核对通过才收（scripts/events-watch.mjs，结果在 data 分支 events/watch.json）
   3. 手工补充：content/data/events.json
   合并（mergeEvents）时同一个 id 的优先级：手工标了 pin 的 > 官网核对 > 手工带 verified 的 > ai-deadlines > 其余手工条目（兜底） */
import { parseYaml } from "./yaml-lite.mjs";
import { decodeEntities } from "./text.mjs";

const DAY = 864e5;
const ISO = /^\d{4}-\d{2}-\d{2}$/;
const iso = d => new Date(d).toISOString().slice(0, 10);

/* 收哪些会议。top：另外收投稿截止和录用公布日 */
export const CONFS = {
  neurips: { top: true }, icml: { top: true }, iclr: { top: true }, cvpr: { top: true }, aaai: { top: true },
  acl: { top: true }, emnlp: { top: true }, iccv: {}, eccv: {}, naacl: {}, ijcai: {}, kdd: {}, colm: {}, corl: {}, siggraph: {}, icra: {}, rss: {}
};
export const DEADLINES_RAW = "https://raw.githubusercontent.com/huggingface/ai-deadlines/main/src/data/conferences";

const COUNTRY = { USA: "美国", "United States": "美国", Canada: "加拿大", China: "中国", "South Korea": "韩国", Korea: "韩国", Japan: "日本", Singapore: "新加坡", Brazil: "巴西", France: "法国", Germany: "德国", Italy: "意大利", Spain: "西班牙", Portugal: "葡萄牙", Austria: "奥地利", Hungary: "匈牙利", Australia: "澳大利亚", "United Kingdom": "英国", UK: "英国", India: "印度", Mexico: "墨西哥", Netherlands: "荷兰", Switzerland: "瑞士", Sweden: "瑞典", Thailand: "泰国", Vietnam: "越南", "Hong Kong": "中国香港", Taiwan: "中国台湾", UAE: "阿联酋", Israel: "以色列", Ireland: "爱尔兰", Denmark: "丹麦", Finland: "芬兰", Norway: "挪威", Poland: "波兰", Greece: "希腊", Czechia: "捷克", "Czech Republic": "捷克", Belgium: "比利时", Morocco: "摩洛哥", Egypt: "埃及", "South Africa": "南非", Kenya: "肯尼亚", Argentina: "阿根廷", Chile: "智利", Colombia: "哥伦比亚", "New Zealand": "新西兰", Malaysia: "马来西亚", Indonesia: "印度尼西亚", Philippines: "菲律宾", Turkey: "土耳其", "Saudi Arabia": "沙特阿拉伯", Qatar: "卡塔尔" };
const CITY = { Seoul: "首尔", Busan: "釜山", Jeju: "济州", "San Francisco": "旧金山", "San Diego": "圣迭戈", "San Jose": "圣何塞", Anaheim: "阿纳海姆", "Long Beach": "长滩", "Los Angeles": "洛杉矶", "Las Vegas": "拉斯维加斯", Seattle: "西雅图", Vancouver: "温哥华", Toronto: "多伦多", Montreal: "蒙特利尔", "Montréal": "蒙特利尔", "New Orleans": "新奥尔良", Honolulu: "檀香山", Denver: "丹佛", Nashville: "纳什维尔", Atlanta: "亚特兰大", Boston: "波士顿", Philadelphia: "费城", Pittsburgh: "匹兹堡", Chicago: "芝加哥", "New York": "纽约", Washington: "华盛顿", "Mexico City": "墨西哥城", "Rio de Janeiro": "里约热内卢", Vienna: "维也纳", Paris: "巴黎", London: "伦敦", Edinburgh: "爱丁堡", Amsterdam: "阿姆斯特丹", Munich: "慕尼黑", Berlin: "柏林", Bremen: "不来梅", Budapest: "布达佩斯", Lisbon: "里斯本", Barcelona: "巴塞罗那", Madrid: "马德里", Milan: "米兰", Rome: "罗马", Prague: "布拉格", Copenhagen: "哥本哈根", Stockholm: "斯德哥尔摩", Dublin: "都柏林", Geneva: "日内瓦", Zurich: "苏黎世", Singapore: "新加坡", Bangkok: "曼谷", Tokyo: "东京", Kyoto: "京都", Yokohama: "横滨", Sydney: "悉尼", Melbourne: "墨尔本", Shanghai: "上海", Beijing: "北京", Shenzhen: "深圳", Hangzhou: "杭州", "Hong Kong": "香港", Taipei: "台北", "Abu Dhabi": "阿布扎比", Dubai: "迪拜", Suzhou: "苏州", "Malmö": "马尔默", Austin: "奥斯汀", Miami: "迈阿密", Hamburg: "汉堡", Oslo: "奥斯陆", Helsinki: "赫尔辛基" };
const place = (city, country, lang) => {
  const c = [city, country].filter(Boolean);
  if (!c.length) return lang === "zh" ? "地点待定" : "TBA";
  if (lang === "en") return c.join(", ");
  const tz = CITY[city] || city || "";
  const cz = COUNTRY[country] || (CITY[city] ? "" : country || "");   /* 不认识的「国家」多半是州名，城市认得就只写城市 */
  if (cz === tz) return tz;
  return CITY[city] || !city ? `${cz}${tz}` : [cz, tz].filter(Boolean).join(" ");
};

/* ai-deadlines 的一条会议 → 日历事件：会议本身，top 会议再加投稿截止、录用公布 */
export function fromConference(c, slug) {
  const out = [], y = Number(c.year), name = `${c.title} ${y}`, url = c.link || "";
  if (!/^https:\/\//.test(url) || !y) return out;
  const pz = place(c.city, c.country, "zh"), pe = place(c.city, c.country, "en");
  if (ISO.test(c.start || "") && ISO.test(c.end || "") && c.end >= c.start)
    out.push({ id: `${slug}-${y}`, start: c.start, end: c.end, kind: "conf", url, src: "ai-deadlines",
      zh: { title: name, place: pz }, en: { title: name, place: pe } });
  if (!CONFS[slug]?.top) return out;
  const dl = Array.isArray(c.deadlines) ? c.deadlines : [];
  const day = t => { const d = dl.find(x => t.includes(x?.type)); return d && /^\d{4}-\d{2}-\d{2}/.test(d.date || "") ? String(d.date).slice(0, 10) : null; };
  const sub = day(["paper", "submission"]), ntf = day(["notification", "final-notification"]);
  if (sub) out.push({ id: `${slug}-${y}-paper`, start: sub, end: sub, kind: "date", url, src: "ai-deadlines",
    zh: { title: `${name} 投稿截止`, place: "AoE（UTC−12）" }, en: { title: `${name} paper deadline`, place: "AoE (UTC−12)" } });
  if (ntf) out.push({ id: `${slug}-${y}-notify`, start: ntf, end: ntf, kind: "date", url, src: "ai-deadlines",
    zh: { title: `${name} 公布录用结果`, place: "作者通知" }, en: { title: `${name} decisions`, place: "Author notification" } });
  return out;
}

export function conferencesFromYaml(text, slug) {
  const list = parseYaml(text);
  return (Array.isArray(list) ? list : []).flatMap(c => (c && typeof c === "object" ? fromConference(c, slug) : []));
}

export async function fetchConferences({ fetchImpl = fetch, slugs = Object.keys(CONFS) } = {}) {
  const res = await Promise.allSettled(slugs.map(async s => {
    const r = await fetchImpl(`${DEADLINES_RAW}/${s}.yml`, { signal: AbortSignal.timeout(20_000) });
    if (!r.ok) throw new Error(`${s}: HTTP ${r.status}`);
    return conferencesFromYaml(await r.text(), s);
  }));
  return { events: res.flatMap(r => r.status === "fulfilled" ? r.value : []), errors: res.filter(r => r.status === "rejected").map(r => String(r.reason?.message || r.reason)) };
}

/* 合并三路来源，同 id 按优先级取一条 */
export function mergeEvents({ manual = [], watch = [], conf = [] } = {}) {
  const rank = e => e.pin ? 5 : e.src === "official" ? 4 : e.verified ? 3 : e.src === "ai-deadlines" ? 2 : 1;
  const by = new Map();
  for (const e of [...manual, ...watch, ...conf]) { const p = by.get(e.id); if (!p || rank(e) > rank(p)) by.set(e.id, e); }
  return [...by.values()].sort((a, b) => a.start.localeCompare(b.start) || a.id.localeCompare(b.id));
}

/* ---------- 官网核对（scripts/events-watch.mjs 用） ---------- */

/* 网页 → 文字：保留页眉页脚，日期横幅常在那里 */
export function pageText(html) {
  return decodeEntities(String(html ?? "")
    .replace(/<(script|style|noscript|svg|template)\b[\s\S]*?<\/\1>/gi, " ")
    .replace(/<\/(p|div|li|h[1-6]|tr|td|th|section|article|header|footer|span|a|time)>/gi, "$&\n")
    .replace(/<br\s*\/?>/gi, "\n")
    .replace(/<[^>]+>/g, " "))
    .replace(/[ \t ]+/g, " ").replace(/\n\s*\n+/g, "\n").trim();
}

const MONTHS = "jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec";
/* 只把带年份或月份的行送给模型，省 token，也减少乱猜 */
export function dateLines(text, years, max = 7000) {
  const re = new RegExp(`\\b(${years.join("|")})\\b|\\b(${MONTHS})[a-z]*\\.?\\s+\\d{1,2}|\\d{1,2}\\s+(${MONTHS})|\\d{1,2}\\s*月\\s*\\d{1,2}\\s*日|\\b\\d{4}[-/.]\\d{1,2}[-/.]\\d{1,2}\\b`, "i");
  const ls = text.split("\n").map(s => s.trim()).filter(Boolean);
  const keep = new Set();
  ls.forEach((l, i) => { if (re.test(l)) for (const j of [i - 1, i, i + 1]) if (ls[j]) keep.add(j); });
  let out = "";
  for (const i of [...keep].sort((a, b) => a - b)) { const l = ls[i].slice(0, 400); if (out.length + l.length > max) break; out += l + "\n"; }
  return out;
}

export function watchPrompt(item, excerpt, today) {
  return {
    system: "你从官网页面文字里找活动日期。只依据给出的文字，不要用你记得的信息。找不到就 found=false。只输出 JSON。",
    user: `活动：${item.en.title}（${item.zh.title}）
今天：${today}
要找：今天以后（或正在进行）最近一届的开始和结束日期（举办地当地日期）、举办城市。
输出 JSON：{"found":true|false,"start":"YYYY-MM-DD","end":"YYYY-MM-DD","city_en":"…","city_zh":"…","quote":"页面上写着日期的那一小段原文，逐字照抄，不超过 120 个字符"}
单日活动 start 和 end 相同。页面只写了往届日期、或只写「即将公布」，就 found=false。

页面文字：
${excerpt}`
  };
}

const norm = s => String(s || "").toLowerCase().replace(/[–—‒−]/g, "-").replace(/\s+/g, " ").trim();
/* 模型给的结果必须过这几关才收：引文逐字出现在页面里；引文里有开始那天的日子数；日期合理 */
export function verifyExtraction(x, text, today) {
  if (!x || x.found !== true) return "没找到";
  if (!ISO.test(x.start || "") || !ISO.test(x.end || "")) return "日期格式不对";
  if (x.end < x.start) return "结束早于开始";
  if ((Date.parse(x.end) - Date.parse(x.start)) / DAY > 14) return "跨度超过两周";
  const t0 = Date.parse(today);
  if (Date.parse(x.end) < t0 - 7 * DAY) return "已经过去了";
  if (Date.parse(x.start) > t0 + 550 * DAY) return "太远了";
  const q = norm(x.quote);
  if (q.length < 6 || !norm(text).includes(q)) return "引文在页面上找不到";
  const dd = String(Number(x.start.slice(8)));
  if (!new RegExp(`(^|\\D)0?${dd}(\\D|$)`).test(q)) return "引文里没有开始那天";
  return "";
}

export function watchEvent(item, x, year) {
  const pz = x.city_zh ? `${item.zh.country || ""}${x.city_zh}` : item.zh.place || "", pe = x.city_en ? [x.city_en, item.en.country].filter(Boolean).join(", ") : item.en.place || "";
  return { id: `${item.key}-${year}`, start: x.start, end: x.end, kind: item.kind, url: item.url_used, src: "official", checked: x.checked, quote: x.quote,
    zh: { title: item.zh.title.replace("{year}", year), place: pz || "地点待定", ...(item.zh.note ? { note: item.zh.note } : {}) },
    en: { title: item.en.title.replace("{year}", year), place: pe || "TBA", ...(item.en.note ? { note: item.en.note } : {}) } };
}

/* 清单里的地址可以带 {year} / {yy}：今年和明年各试一次 */
export function watchUrls(item, today) {
  const y = Number(today.slice(0, 4));
  return [...new Set((item.urls || []).flatMap(u => /\{(year|yy)\}/.test(u) ? [y, y + 1].map(v => u.replace("{year}", v).replace("{yy}", String(v).slice(2))) : [u]))];
}

export { iso };
