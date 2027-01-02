/* 英文版：图和封面里的大数字换算
   中文的数字和单位分在两个字段里（value: 16，unit: 「亿 token」）。翻译只看得到单位，「亿」单独翻不出来，
   以前会变成「16 billion tokens」（差 10 倍）或「16 100M tokens」（没法读）。
   所以数量级不交给模型：翻译前先按数值换算成英文写法（1.6 + billion token），模型只翻后面的词。 */

const MULT = { "万亿": 1e12, "千亿": 1e11, "百亿": 1e10, "十亿": 1e9, "亿": 1e8, "千万": 1e7, "百万": 1e6, "十万": 1e5, "万": 1e4 };
const MAG = "万亿|千亿|百亿|十亿|亿|千万|百万|十万|万";
const CURRENCY = [["美元", "$"], ["美金", "$"], ["欧元", "€"], ["英镑", "£"], ["日元", "JP¥"], ["港元", "HK$"], ["人民币", "CN¥"], ["元", "CN¥"]];
const SCALES = [["trillion", 1e12], ["billion", 1e9], ["million", 1e6]];
const EN_SCALE = { trillion: 1e12, billion: 1e9, million: 1e6, thousand: 1e3, k: 1e3, m: 1e6, b: 1e9, t: 1e12 };
const round = n => +n.toPrecision(12);
const scaleFor = total => SCALES.find(([, m]) => total >= m) || ["", 1];

/* 「16」「1,195」「约 300」「240–340」「700+」→ 数字、前缀、加号；认不出就返回 null */
function parseValue(v) {
  if (typeof v === "number") return Number.isFinite(v) ? { nums: [v], pre: "", plus: "" } : null;
  const m = String(v ?? "").trim().match(/^(约|超过?|[~≈<>≤≥])?\s*(\d[\d,]*(?:\.\d+)?)(?:\s*[–—~～-]\s*(\d[\d,]*(?:\.\d+)?))?\s*([+＋])?$/);
  if (!m) return null;
  return { nums: [m[2], m[3]].filter(Boolean).map(x => parseFloat(x.replace(/,/g, ""))), pre: m[1] === "约" ? "~" : /^超/.test(m[1] || "") ? ">" : m[1] || "", plus: m[4] ? "+" : "" };
}

/* 一个「数字 + 单位」：单位以中文数量级开头才处理（「美元 / 百万 token」的数量级在分母，不动） */
export function convertUnit(value, unit) {
  const u = String(unit ?? "").match(new RegExp(`^\\s*(${MAG})\\s*([+＋]|多|余)?\\s*(.*)$`)), v = parseValue(value);
  if (!u || !v) return null;
  let rest = u[3], cur = "";
  for (const [zh, en] of CURRENCY) if (rest.startsWith(zh)) { cur = en; rest = rest.slice(zh.length).trim(); break; }
  const totals = v.nums.map(n => round(n * MULT[u[1]])), [word, m] = scaleFor(Math.max(...totals)), plus = u[2] || v.plus ? "+" : "";
  const plain = v.nums.length === 1 && !v.pre && !cur, scaled = totals.map(t => round(t / m));
  const text = v.pre + cur + scaled.map(n => n.toLocaleString("en-US", { maximumFractionDigits: 6 })).join("–");
  if (/^tokens?$/i.test(rest)) rest = "tokens";
  return { value: word ? (plain && typeof value === "number" ? scaled[0] : text) : text + plus, unit: word ? `${word}${plus}${rest ? ` ${rest}` : ""}` : rest };
}

/* 单位只写在副标题里的条形图、柱状图（「单位：亿美元」）：整组数一起换算，副标题里的「亿」换成英文数量级 */
const SUB_UNIT = new RegExp(`(单位\\s*[：:]\\s*)(${MAG})\\s*`);
function convertSeries(f) {
  const s = String(f.subtitle || "").match(SUB_UNIT);
  if (!s || !["bars", "columns"].includes(f.type)) return;
  const items = f.type === "bars" ? (f.groups || []).flatMap(g => g.items || []) : f.items || [];
  const nums = items.filter(x => x.value != null);
  const pure = x => x.display == null || parseValue(x.display);   /* 「80 亿」这种自带数量级的，照常交给模型翻，数字核对会管 */
  if (!nums.length || nums.some(x => typeof x.value !== "number") || items.some(x => x.calc)) return;
  const k = MULT[s[2]], [word, m] = scaleFor(Math.max(...nums.map(x => x.value)) * k), conv = n => round(n * k / m);
  for (const x of nums) { if (x.display != null && pure(x)) x.display = parseValue(x.display).nums.map(n => conv(n).toLocaleString("en-US", { maximumFractionDigits: 6 })).join("–"); x.value = conv(x.value); }
  if (typeof f.max === "number") f.max = conv(f.max);
  f.subtitle = f.subtitle.replace(SUB_UNIT, `$1${word ? `${word} ` : ""}`);
}

/* 指标卡的副标题「单位：亿美元、万美元、项」：换算后每张卡自带单位，这一句对不上了，去掉 */
function dropCardUnits(f) {
  if (f.type !== "kpi" || !f.subtitle) return;
  const t = f.subtitle.replace(/单位\s*[：:][^；;。]*[万亿][^；;。]*[；;。]?\s*/, "");
  if (t !== f.subtitle) f.subtitle = t.trim() ? t : "单位见各张卡片";
}

/* 翻译前的中文稿 → 大数字已经换成英文写法的副本（不改原稿） */
export function forEnglish(a) {
  const b = structuredClone(a);
  const walk = o => {
    if (Array.isArray(o)) return o.forEach(walk);
    if (!o || typeof o !== "object") return;
    const c = "value" in o && "unit" in o ? convertUnit(o.value, o.unit) : null;
    if (c) Object.assign(o, c);
    if (typeof o.type === "string") { convertSeries(o); dropCardUnits(o); }
    for (const [k, v] of Object.entries(o)) if (!["claims", "sources", "pipeline"].includes(k)) walk(v);
  };
  walk(b);
  return b;
}

/* ---------- 核对：英文版图里的数字，和中文按数值要对得上 ---------- */
const UNIT_DIGIT = /(?:^|[^A-Za-z\d.])\d/;   /* 单位里又写了一遍数字：「100M shares」「360° panorama」；CO2e 不算 */
export const unitRepeatsNumber = (zh, en) => !/[\d百千万亿]/.test(String(zh)) && UNIT_DIGIT.test(String(en));
const enTotal = (value, unit) => {
  const v = parseValue(typeof value === "string" ? value.replace(/^([~≈<>≤≥]?)\s*(?:US|HK|CN|JP)?[$€£¥]/, "$1") : value);
  if (!v) return null;
  const m = String(unit ?? "").match(/^\s*(?:[$€£¥]\s*)?(trillions?|billions?|millions?|thousands?|[KMBT])(?![A-Za-z])/i);
  return Math.max(...v.nums) * (m ? EN_SCALE[m[1].toLowerCase().replace(/(?<=.)s$/, "")] : 1);
};
export function figureProblems(zh, en) {
  const out = [], want = forEnglish(zh);
  const walk = (z, w, e, p) => {
    if (Array.isArray(z)) return z.forEach((x, i) => walk(x, w?.[i], e?.[i], [...p, i]));
    if (!z || typeof z !== "object" || !e || typeof e !== "object") return;
    const at = p.join(".");
    if ("value" in z && "unit" in z) {
      const a = enTotal(w.value, w.unit), b = enTotal(e.value, e.unit);
      if (a != null && (b == null || Math.abs(a - b) > Math.abs(a) * 0.005)) out.push(`${at}：中文「${z.value} ${z.unit}」，英文「${e.value} ${e.unit}」`);
      else if (unitRepeatsNumber(w.unit, e.unit) || a != null && convertUnit(z.value, z.unit) && UNIT_DIGIT.test(e.unit)) out.push(`${at}：英文单位里又写了数字「${e.value} ${e.unit}」`);
    } else if (typeof w.value === "number" && w.value !== z.value && e.value !== w.value) out.push(`${at}：应为 ${w.value}，英文是 ${e.value}`);
    for (const k of Object.keys(z)) if (!["claims", "sources", "pipeline"].includes(k)) walk(z[k], w?.[k], e[k], [...p, k]);
  };
  walk(zh, want, en, []);
  return out;
}
