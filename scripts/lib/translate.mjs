/* 英文版：把一篇中文解读翻成英文（DeepSeek）
   做法：把文章里所有要翻的中文字段拆成带编号的片段，整篇一次交给模型（模型看得到全文上下文，前后用词一致），
   拿回「编号 → 英文」，再填回原来的结构。数字字段（value、max 等）、链接、日期、栏目不经过模型，结构和数值不会被改坏。
   图和封面里「数字 + 亿 / 万」的单位先由程序换算成 billion / million（见 en-units.mjs），模型只翻后面的词。
   两遍：第一遍翻译改写（开思考），第二遍由「母语编辑」只改不地道的说法。每遍之后都核对数字，对不上就让模型改一次。 */
import fs from "node:fs";
import path from "node:path";
import { PROMPTS } from "./paths.mjs";
import { sha } from "./text.mjs";
import { parseChatStream, repairJson } from "./llm.mjs";
import { forEnglish, unitRepeatsNumber } from "./en-units.mjs";
import { literals, keepList, hasKept, hanParts, withoutKept, fitExamples } from "./en-examples.mjs";
import { expandBroken, lostBold } from "./en-style.mjs";

export const TRANSLATE_MODEL = process.env.WG_TRANSLATE_MODEL || "deepseek-v4-pro";

const CJK = /[⺀-鿿　-〿豈-﫿＀-￯]/;
/* 这些字段不翻：标识、链接、日期、颜色、图型名、原文引语（本来就是原文的语言）、代码。
   value、status、role 不在这里：只有写成中文的才会被拆出来（「数千」「未公布价格」、引语卡片的头衔「OpenAI 总裁」），这些要翻 */
const SKIP = new Set(["slug", "category", "date", "url", "source_url", "quote", "tone", "type", "kind",
  "lang", "translated_from", "pipeline", "code", "lines", "max", "min", "from", "to", "select", "id", "icon", "pic", "zh"]);

/* 片段的位置说明，给模型当上下文用 */
function where(p) {
  const s = p.join(".");
  if (s === "title") return "headline";
  if (s === "summary") return "standfirst (lede under the headline)";
  if (s === "ai_summary") return "AI summary box";
  if (p[0] === "brief") return "one-minute brief, bullet";
  if (p[0] === "claims") return p.at(-1) === "as_written" ? "fact list: how the article phrases this number" : "fact list: the fact";
  if (p[0] === "sources") return "sources box";
  if (p[0] === "cover") return `cover image ${p.at(-1)}`;
  if (p[0] === "sections") {
    const n = +p[1] + 1;
    if (p[2] === "h") return `section ${n} heading`;
    if (p.includes("fig")) return `section ${n} figure: ${p.slice(p.indexOf("fig") + 1).filter(x => !/^\d+$/.test(x)).join(" ")}`;
    if (p.includes("list")) return `section ${n} list item`;
    return `section ${n} paragraph`;
  }
  return s;
}

/* 代码行里的注释：前半段（代码和注释符号）原样保留，后半段是注释正文 */
const CODE_COMMENT = /^(.*?(?:#|\/\/)\s*)(.*)$/;
/* 代码里引号中的字符串：只翻引号里面的中文，代码和引号原样保留 */
const CODE_STRING = /(["'“「『])([^"'”」』\n]*?)(["'”」』])/g;
/* 这些「代码块」其实是示例提示词、说明文件或纯文字：整行都翻，只保留行首的缩进和 # - * > 1. 这类标记 */
const PROSE_LANGS = new Set(["text", "txt", "plain", "markdown", "md", "prompt"]);
const PROSE_LINE = /^(\s*(?:[#>*+-]+\s+|\d+[.)]\s+)?)(.*)$/;
export const ZH_ONLY_CATEGORIES = new Set(["pick"]);   /* 精选好文只做中文版；教程（边做边学）2026-12 起也翻英文 */

/* 一行代码里要翻的片段：示例文字整行翻；真代码只翻注释和引号里的中文，剩下还有中文就整行翻 */
function codeLineParts(ln, lang) {
  if (PROSE_LANGS.has(String(lang || "").toLowerCase())) { const m = ln.match(PROSE_LINE); return [{ text: m[2], pre: m[1], post: "" }]; }
  const parts = [];
  const cm = ln.match(CODE_COMMENT);
  const codePart = cm && CJK.test(cm[2]) ? cm[1] : ln;
  if (cm && CJK.test(cm[2])) parts.push({ text: cm[2], pre: cm[1], post: "" });
  let rest = codePart;
  for (const m of codePart.matchAll(CODE_STRING)) if (CJK.test(m[2])) { parts.push({ text: m[2], span: m[0], open: m[1], close: m[3] }); rest = rest.replace(m[0], ""); }
  if (CJK.test(rest)) { const m = ln.match(PROSE_LINE); return [{ text: m[2], pre: m[1], post: "" }]; }
  return parts;
}

/* 换算过的单位：「billion 参数」只把「参数」交给模型，billion 原样拼回去 */
const SCALED_UNIT = /^((?:trillion|billion|million)\+?\s+)(.+)$/;

/* 拆片段：所有含中文的字符串（跳过 SKIP 里的字段；代码按行拆出要翻的部分）。只读，不改文章 */
export function collectSegments(a) {
  const out = [];
  const walk = (o, p, parent) => {
    if (typeof o === "string") {
      if (!CJK.test(o)) return;
      if (p.at(-1) === "code") {
        o.split("\n").forEach((ln, i) => {
          if (!CJK.test(ln)) return;
          for (const part of codeLineParts(ln, parent?.lang)) out.push({ id: `s${out.length + 1}`, path: p, where: `${where(p)} (one line of a code or prompt example: translate only this text; keep code, symbols and placeholders exactly)`, line: i, ...part });
        });
        return;
      }
      const u = p.at(-1) === "unit" && o.match(SCALED_UNIT);
      if (u) out.push({ id: `s${out.length + 1}`, path: p, where: `${where(p)} (shown right after “${parent.value} ${u[1].trim()}”: translate only these words, no digits and no million/billion)`, text: u[2], pre: u[1] });
      else if (!SKIP.has(p.at(-1))) out.push({ id: `s${out.length + 1}`, path: p, where: where(p), text: o });
      return;
    }
    if (Array.isArray(o)) return o.forEach((x, i) => walk(x, [...p, String(i)], o));
    if (o && typeof o === "object") for (const k of Object.keys(o)) { if (k !== "pipeline" && (!SKIP.has(k) || k === "code" || typeof o[k] === "object")) walk(o[k], [...p, k], o); }
  };
  walk(a, [], null);
  /* 这一段里要照抄的（命令、文件名）和要留着的中文（诗句、要照着输入的字），见 en-examples.mjs */
  const keep = keepList(a);
  for (const s of out) {
    const copy = literals(s.text), bare = copy.reduce((t, c) => t.split(c).join(" "), s.text), zh = keep.filter(k => hasKept(bare, k));   /* 只在命令里出现的，不用另外再写一遍 */
    if (copy.length) s.copy = copy;
    if (zh.length) { s.keep = zh; s.keepMust = s.path[0] === "sections"; }   /* 标题、摘要、事实清单里可以留，也可以改成用英文描述；正文和图里一定要留 */
  }
  return out;
}

/* 给模型看的段落标签：是什么位置，哪些要照抄 */
function tag(s) {
  const notes = [s.where];
  if (s.copy) notes.push(`copy exactly: ${s.copy.join(" , ")}`);
  if (s.keep) notes.push(`${s.keepMust ? "keep these in Chinese characters, each followed by its English meaning in parentheses, never pinyin" : "these may stay in Chinese characters with the English meaning in parentheses, or describe them in English instead, never pinyin"}: ${s.keep.join(" , ")}`);
  return notes.join("; ");
}

/* 中文稿的「内容指纹」：中文稿改了就要重翻；只改核对标记、流水线信息不算 */
export function sourceHash(a) {
  const { verified, pipeline, status, no, ...rest } = a;
  for (const k of Object.keys(rest)) if (k.startsWith("_")) delete rest[k];   /* 构建时加的 _pub、_day 不算 */
  return sha(JSON.stringify(rest), 16);
}

/* 填回去：深拷贝中文稿，按路径换成英文；引语卡片的中文译文去掉（英文版直接看原文） */
export function applySegments(a, segs, map, hash = sourceHash(a)) {
  const b = structuredClone(a);
  for (const s of segs) {
    let o = b;
    for (const k of s.path.slice(0, -1)) o = o[k];
    if (s.line !== undefined) {   /* 代码：只换掉那一行里要翻的部分 */
      const lines = String(o[s.path.at(-1)]).split("\n");
      const en = String(map[s.id]).replace(/\s*\n\s*/g, " ");
      if (s.span) {   /* 引号里的字符串：中文引号换成英文引号 */
        const q = c => ({ "「": "“", "『": "“", "」": "”", "』": "”" })[c] || c;
        lines[s.line] = lines[s.line].replace(s.span, q(s.open) + en.replace(/^["“]|["”]$/g, "") + q(s.close));
      } else lines[s.line] = s.pre + en + (s.post || "");
      o[s.path.at(-1)] = lines.join("\n");
    } else o[s.path.at(-1)] = (s.pre || "") + map[s.id];
  }
  for (const sec of b.sections || []) for (const bl of sec.blocks || []) if (bl.fig?.type === "quote") delete bl.fig.zh;
  b.lang = "en";
  b.translated_from = hash;
  delete b.pipeline;
  return b;
}

/* ---------- 数字核对 ----------
   每个片段里中文写到的数字，英文里都要有（按数值比，100 万 = 1 million = 1M，11 月 = November） */
const ZH_MULT = { "万亿": 1e12, "亿": 1e8, "万": 1e4, "千": 1e3, "百万": 1e6 };
const EN_MULT = { trillion: 1e12, billion: 1e9, million: 1e6, thousand: 1e3, k: 1e3, m: 1e6, b: 1e9, t: 1e12 };
const MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"];
const WORDS = { zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12,
  thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90,
  hundred: 100, first: 1, second: 2, third: 3, fourth: 4, fifth: 5, sixth: 6, seventh: 7, eighth: 8, ninth: 9, tenth: 10, half: 0.5, twice: 2, double: 2, triple: 3 };
const key = n => String(+n.toPrecision(9));

/* 折扣：「5 折」是付 50%、便宜 50%，英文写 50% off / half price；「95 折」是 5% off。
   不能按字面找 5 或 95，单独核对，方向写反（95 折写成 95% off）也要拦下 */
const ZHE = /(\d+(?:\.\d+)?)\s*折(?![叠线页射磨腾返])/g;
export function discountsZh(s) {
  return [...String(s).matchAll(ZHE)].map(m => {
    const n = parseFloat(m[1]), pay = n < 10 ? n * 10 : n;
    return { text: m[0], pay: +pay.toPrecision(6), off: +(100 - pay).toPrecision(6) };
  });
}
function discountOk({ pay, off }, en) {
  if (pay === 50 && /\bhalf\b/i.test(en)) return true;
  if (numbersEn(en).has(key(off))) return true;
  /* 也可以写成原价的百分之几（80% of the list price），但「80% off」这种说法不算 */
  const rest = en.replace(/\d+(?:\.\d+)?\s*(?:%|percent)[\s-]*(?:off|discount|cheaper|less|lower|cut|price cut|reduction)\b/gi, " ");
  return numbersEn(rest).has(key(pay));
}

/* 「5 万 4 千」是 54,000，「5 万 3 千 2 百」是 53,200，「1 亿 2,000 万」是 1.2 亿：单位一路变小，连起来是一个数。
   千瓦、千米、千字节、百分 里的「千」「百」不是数量级 */
const COMPOUND = /\d[\d,]*(?:\.\d+)?\s*(?:万亿|亿|万|千)(?:\s*\d[\d,]*(?:\.\d+)?\s*(?:亿|万|千|百)(?![瓦米克卡赫焦万亿分]|字节))+/g;
const ZH_STEP = { ...ZH_MULT, "百": 100 };
function compoundZh(t) {
  let sum = 0, last = Infinity;
  for (const m of t.matchAll(/(\d[\d,]*(?:\.\d+)?)\s*(万亿|亿|万|千|百)/g)) {
    const u = ZH_STEP[m[2]], n = parseFloat(m[1].replace(/,/g, ""));
    if (u >= last || (last < Infinity && n * u >= last)) return t;   /* 单位没有变小，是两个数，不合并 */
    sum += n * u; last = u;
  }
  return String(Math.round(sum));
}

export function numbersZh(s) {
  const out = [];
  s = String(s).replace(ZHE, " ").replace(COMPOUND, compoundZh);
  /* 「20 世纪 60 年代」是 1960s */
  s = s.replace(/(\d{1,2})\s*世纪\s*(\d0)\s*年代/g, (_, c, d) => String((c - 1) * 100 + +d));
  /* 区间「240–340 万」「2~3 亿」：数量级只写在后一个数后面，前一个数也按同一个数量级算 */
  s = String(s).replace(/(\d[\d,]*(?:\.\d+)?)(\s*[–—~～\-至到]\s*)(?=\d[\d,]*(?:\.\d+)?\s*(万亿|百万|亿|万))/g, "$1$3$2");
  for (const m of String(s).matchAll(/(\d[\d,]*(?:\.\d+)?)(?:\s*(?:多|余)?\s*(万亿|百万|亿|万|千(?![瓦米克字卡赫焦]))|([KMBT])(?![A-Za-z]))?/g)) {
    /* 「100 多亿」「50 余万」：多 / 余 夹在数字和数量级之间，仍按 100 亿、50 万算 */
    /* 「千」后面跟单位时是单位的一部分（千瓦时、千米、千克），不是数量级 */
    const n = parseFloat(m[1].replace(/,/g, "")) * (m[2] ? ZH_MULT[m[2]] : m[3] ? EN_MULT[m[3].toLowerCase()] : 1);
    if (Number.isFinite(n)) out.push(key(n));
  }
  return out;
}

export function numbersEn(s) {
  const out = new Set();
  /* 区间「2.4–3.4 million」「$1–2 billion」：数量级只写在后一个数后面，前一个数也按同一个数量级算 */
  const t = String(s).replace(/(\d[\d,]*(?:\.\d+)?)(\s*(?:[–—~-]|to)\s*\$?)(?=\d[\d,]*(?:\.\d+)?[\s-]*(trillion|billion|million|thousand)\b)/g, "$1 $3$2");
  for (const m of t.matchAll(/(\d[\d,]*(?:\.\d+)?)(?:[\s-]*(trillion|billion|million|thousand)\b|([kKMBT])(?![A-Za-z]))?/g)) {
    const base = parseFloat(m[1].replace(/,/g, ""));
    const mult = m[2] ? EN_MULT[m[2]] : m[3] ? EN_MULT[m[3].toLowerCase()] : 1;
    out.add(key(base * mult)); out.add(key(base));
  }
  /* 年代：中文「90 年代」英文写 1990s */
  for (const m of t.matchAll(/\b(?:1[6-9]|20)(\d0)s\b/g)) out.add(key(+m[1]));
  /* 像素：中文「1,200 万像素」英文写 12 MP / 12-megapixel，按数值也算对上（只认像素：千瓦、兆瓦两边的基准单位不同，不能这样换算） */
  for (const m of t.matchAll(/(\d[\d,]*(?:\.\d+)?)[\s-]*(?:(mega|giga)(?=pixel)|(MP)\b)/gi)) {
    out.add(key(parseFloat(m[1].replace(/,/g, "")) * (m[2] && m[2].toLowerCase() === "giga" ? 1e9 : 1e6)));
  }
  /* 分数：中文「1/3」英文写 a third、one-third；「2/3」写 two-thirds */
  const DENOM = { half: 2, third: 3, quarter: 4, fourth: 4, fifth: 5, sixth: 6, seventh: 7, eighth: 8, ninth: 9, tenth: 10 };
  for (const m of t.toLowerCase().matchAll(/\b(a|one|two|three|four|five|six|seven|eight|nine)[\s-]+(half|third|quarter|fourth|fifth|sixth|seventh|eighth|ninth|tenth)(s?)\b/g)) {
    out.add(key(m[1] === "a" ? 1 : WORDS[m[1]])); out.add(key(DENOM[m[2]]));
  }
  /* 几十几：中文「58 种」放在句首，英文按习惯写 Fifty-eight，是 58，不是 50 和 8 */
  for (const m of t.toLowerCase().matchAll(/\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)[\s-](one|two|three|four|five|six|seven|eight|nine)\b/g)) {
    out.add(key(WORDS[m[1]] + WORDS[m[2]]));
  }
  for (const m of t.toLowerCase().matchAll(/\b([a-z]+)\b/g)) {
    const w = m[1];
    if (w in WORDS) out.add(key(WORDS[w]));
    const mi = MONTHS.indexOf(w.slice(0, 3));
    if (mi >= 0 && (w.length === 3 || /^(january|february|march|april|may|june|july|august|september|october|november|december|sept)$/.test(w))) out.add(key(mi + 1));
  }
  return out;
}

/* 「距离每多 1 毫米」自然的英文是 each extra millimetre，不写 1：所有的 1 都跟在「每」后面、英文里有 each / every / per，就不算漏 */
function everyOne(zh, en) {
  const ones = (zh.match(/(?<![\d.,])1(?![\d.,%])/g) || []).length, each = (zh.match(/每[\u4e00-\u9fff]{0,3}\s*1(?![\d.,%])/g) || []).length;
  return each > 0 && ones === each && (en.match(/\b(?:each|every|per)\b/gi) || []).length >= each;
}

/* 核对一遍：缺片段、还有中文、数字对不上 → 返回问题清单（按片段） */
export function checkTranslation(segs, map) {
  const problems = [];
  for (const s of segs) {
    const en = map[s.id];
    if (typeof en !== "string" || !en.trim()) { problems.push({ id: s.id, msg: "missing translation" }); continue; }
    const rest = withoutKept(en, [...(s.keep || []), ...(s.copy || []), ...hanParts(s.copy || [])]);
    if (CJK.test(rest)) problems.push({ id: s.id, msg: `still contains Chinese characters or full-width punctuation: ${rest.match(new RegExp(CJK.source, "g")).slice(0, 6).join("")}` });
    /* 命令、文件名翻了就不能用；诗句写成拼音，读者看不懂 */
    for (const c of s.copy || []) if (!en.includes(c)) problems.push({ id: s.id, msg: `copy this exactly, character for character, or it will not work: ${c}` });
    for (const k of (s.keepMust && s.keep) || []) if (!en.includes(k)) problems.push({ id: s.id, msg: `keep 「${k}」 in Chinese characters (no pinyin), followed by its English meaning in parentheses` });
    if (s.keep && !/[A-Za-z]{2}/.test(rest)) problems.push({ id: s.id, msg: "add the English meaning in parentheses after the Chinese" });
    /* 3,000,000,000,000 这种长串读者没法读：大数用 3 trillion、1.2 billion、1M */
    if (/\d{1,3}(?:,\d{3}){3,}/.test(en) && !/\d{1,3}(?:,\d{3}){3,}/.test(s.text)) problems.push({ id: s.id, msg: "write large numbers the way English readers do (3 trillion, $119.5 billion, 1M), not as long digit strings" });
    if (s.path?.at(-1) === "unit") {   /* 单位前面已经有数字了：不能再写一遍，也不能自己加数量级 */
      if (unitRepeatsNumber(s.text, en)) problems.push({ id: s.id, msg: "this is only the unit; the figure already shows the number in front of it, so do not put a number here" });
      else if (!/[百千万亿]/.test(s.text) && /\b(?:trillion|billion|million|thousand)s?\b|(?:^|[\s$€£¥])[MBT](?![A-Za-z])/.test(en) && !/\b(?:trillion|billion|million|thousand)s?\b|(?:^|[\s$€£¥])[MBT](?![A-Za-z])/.test(s.text)) problems.push({ id: s.id, msg: "this is only the unit; do not add million, billion, M or B, the figure already shows the magnitude" });
    }
    /* 副标题里换算好的单位（「单位：billion 美元」）：数量级要照写 */
    const scale = s.text.match(/单位\s*[：:]\s*(trillion|billion|million)\b/)?.[1];
    if (scale && !new RegExp(`\\b${scale}s?\\b`, "i").test(en)) problems.push({ id: s.id, msg: `the figure's numbers are in ${scale}s: say “${scale}” here` });
    /* 没法换算的「（亿）」「单位：万」：数字在别的格子里，英文要写明是 100 million / 10,000 */
    const bare = s.text.match(/(?:单位\s*[：:]\s*|[（(])(亿|万)(?=\s*(?:[）)；;，,]|$|[A-Za-z]|美元|欧元|元|参数|人|个|次|条|行|步|小时|对))/)?.[1];
    if (bare && !(bare === "亿" ? /100\s*(?:M\b|million)|hundred million/i : /10,000|10\s*K\b|ten thousand/i).test(en)) problems.push({ id: s.id, msg: `「${bare}」 on its own is a unit of ${bare === "亿" ? "100 million" : "10,000"}: the numbers next to it are not converted, so say “${bare === "亿" ? "100 million" : "10,000"}” here, not ${bare === "亿" ? "billion" : "million"}` });
    const have = numbersEn(en);
    const miss = [...new Set(numbersZh(s.text))].filter(n => !have.has(n) && !(n === "1" && everyOne(s.text, en)));
    for (const d of discountsZh(s.text)) if (!discountOk(d, en)) problems.push({ id: s.id, msg: `discount missing or wrong: 「${d.text}」 means ${d.off}% off (you pay ${d.pay}% of the price)` });
    /* 丢了加粗：让模型补一次；补不回来也照样发，只记日志（soft），不为它扣下整篇 */
    const bold = lostBold(s.text, en);
    if (bold) problems.push({ id: s.id, soft: true, msg: `bold is missing: the Chinese marks ${bold.length} phrase(s) with ** (${bold.map(b => `「${b.slice(0, 60)}」`).join(", ")}). Mark the matching English words with **…** too, the same number of times, and change nothing else` });
    if (miss.length) problems.push({ id: s.id, msg: `numbers missing or changed: ${miss.join(", ")} (Chinese: ${s.text.slice(0, 120)})` });
  }
  return problems;
}

/* ---------- 调模型 ---------- */
export function translatorPrompt() { return fs.readFileSync(path.join(PROMPTS, "translator.md"), "utf8"); }

/* 长文分批翻译：每批不超过这么多个中文字符。每一批都带着全文（中文）和前面已经翻好的英文，保证上下文和用词一致 */
export const BATCH_CHARS = Number(process.env.WG_TRANSLATE_BATCH || 6000);
export function batches(segs, max = BATCH_CHARS) {
  const out = [[]]; let n = 0;
  for (const s of segs) { if (n + s.text.length > max && out.at(-1).length) { out.push([]); n = 0; } out.at(-1).push(s); n += s.text.length; }
  return out.filter(b => b.length);
}

export function translateUser(a, segs, sourceText = "", { only = segs, done = {} } = {}) {
  const whole = only.length < segs.length;
  const lines = (whole ? only : segs).map(s => `${s.id} [${tag(s)}]\n${s.text}`).join("\n\n");
  const ctx = whole ? `## The whole article in Chinese, for context (do NOT translate this part)\n\n${segs.map(s => `${s.id} ${s.text}`).join("\n")}\n\n` +
    (Object.keys(done).length ? `## Already translated (keep the same terms, names and tone)\n\n${Object.entries(done).map(([k, v]) => `${k} ${v}`).join("\n")}\n\n` : "") : "";
  const src = sourceText ? `\n\n## Primary source (English original, for terminology and official names only — do not copy its sentences)\n\n${sourceText.slice(0, 20000)}` : "";
  return `Article: ${a.title}\nPublisher: ${a.publisher}\nSection: ${a.category}\nSource: ${a.sources?.main?.title || ""} (${a.sources?.main?.url || ""})\n\n${ctx}## Segments to translate now (in reading order)\n\n${lines}${src}\n\nReturn one JSON object mapping every segment id (${only[0]?.id}…${only.at(-1)?.id}, ${only.length} in total) to its English text.`;
}

export function polishUser(a, segs, map, { done = {} } = {}) {
  const lines = segs.map(s => `${s.id} [${tag(s)}]\nZH: ${s.text}\nEN: ${map[s.id]}`).join("\n\n");
  const ctx = Object.keys(done).length ? `## Earlier parts of the article, already final (keep terms consistent; do not return these)\n\n${Object.entries(done).map(([k, v]) => `${k} ${v}`).join("\n")}\n\n` : "";
  return `Article: ${a.title}\n\n${ctx}${lines}\n\nReturn one JSON object mapping every segment id above to the final English text (${segs.length} in total). Keep a segment unchanged if it already reads well.`;
}

export function fixUser(segs, map, problems) {
  const byId = Object.fromEntries(segs.map(s => [s.id, s]));
  return problems.map(p => `${p.id} [${byId[p.id] ? tag(byId[p.id]) : ""}]\nZH: ${byId[p.id]?.text}\nEN: ${map[p.id] ?? ""}\nPROBLEM: ${p.msg}`).join("\n\n") +
    `\n\nFix only these segments and keep the rest of each sentence natural. Every number in the Chinese must appear in the English with the same value, written the way an English tech publication would: digits plus a word or suffix for large magnitudes (3 trillion, 3-trillion-parameter, $119.5 billion, 1M tokens), never long strings of zeros (万 = 10,000, 亿 = 100 million, 万亿 = trillion). Remove all Chinese characters and full-width punctuation (use “ ” for quotes), except the ones a segment's label tells you to copy or keep. Return a JSON object mapping only these ids to the corrected English.`;
}

export function parseMap(content) {
  const block = String(content).match(/```(?:json)?\s*([\s\S]*?)```/);
  const raw = block ? block[1] : String(content).slice(String(content).indexOf("{"), String(content).lastIndexOf("}") + 1);
  let o; try { o = JSON.parse(raw); } catch { try { o = JSON.parse(repairJson(raw)); } catch (e) { throw new Error(`翻译结果不是合法 JSON（${e.message.slice(0, 100)}）`); } }
  if (!o || typeof o !== "object" || Array.isArray(o)) throw new Error("翻译结果不是「编号 → 英文」的对象");
  if (o.segments && typeof o.segments === "object") o = o.segments;
  return o;
}

async function chat({ system, user, thinking }, tries = 2) {
  const k = process.env.DEEPSEEK_API_KEY;
  if (!k) throw new Error("缺少 DEEPSEEK_API_KEY");
  const started = Date.now();
  const body = { model: TRANSLATE_MODEL, messages: [{ role: "system", content: system }, { role: "user", content: user }],
    ...(thinking ? { reasoning_effort: "high" } : { thinking: { type: "disabled" } }), max_tokens: 32768, stream: true, stream_options: { include_usage: true } };
  let raw;
  try {
    const res = await fetch("https://api.deepseek.com/chat/completions", { method: "POST", headers: { "content-type": "application/json", authorization: `Bearer ${k}` }, body: JSON.stringify(body), signal: AbortSignal.timeout(20 * 60_000) });
    if (!res.ok) { const e = new Error(`DeepSeek 接口返回 ${res.status}：${(await res.text()).slice(0, 300)}`); e.status = res.status; throw e; }
    raw = await res.text();
  } catch (e) {
    /* 连接中断（terminated、超时、5xx）重试一次；4xx 是请求本身的问题，不重试 */
    if (tries > 1 && !(e.status >= 400 && e.status < 500)) { console.log(`  连接出错（${e.message.slice(0, 80)}），30 秒后重试`); await new Promise(r => setTimeout(r, 30_000)); return chat({ system, user, thinking }, tries - 1); }
    throw e;
  }
  const out = parseChatStream(raw);
  if (out.finish === "length") throw new Error("翻译输出被截断");
  console.log(`  DeepSeek ${Math.round((Date.now() - started) / 1000)} 秒${out.usage ? `，输入 ${out.usage.prompt_tokens} / 输出 ${out.usage.completion_tokens} token` : ""}`);
  return parseMap(out.content);
}

/* 整篇翻译。mock：测试用，传入 (阶段, 片段) => 编号到英文的对象 */
export async function translateArticle(a, { sourceText = "", polish = process.env.WG_TRANSLATE_POLISH !== "0", mock = null } = {}) {
  const z = forEnglish(a), segs = collectSegments(z);   /* 先换算大数字，再拆片段；指纹仍按原来的中文稿算 */
  const call = mock ? async (stage, user) => mock(stage, segs, user) : async (stage, user) => {
    const sys = translatorPrompt();
    if (stage === "translate") return chat({ system: sys, user, thinking: true });
    if (stage === "polish") return chat({ system: `${sys}\n\n# This pass: native-speaker edit\n\nYou are now the second editor. The draft below was translated from Chinese. Read it as a native English tech reader would and rewrite anything that sounds translated: Chinese word order, stiff nominalizations, filler, calques, inconsistent terms, headline case. Keep every fact, number, name and hedge exactly. Do not add information.`, user, thinking: false });
    return chat({ system: sys, user, thinking: false });
  };
  /* 断句的缩写（as good as it's.）还原成完整写法：改了一定对，不用问模型。代码和提示词示例不动 */
  const tidy = map => { for (const s of segs) if (s.line === undefined && typeof map[s.id] === "string") map[s.id] = expandBroken(map[s.id]); return map; };
  const fixUp = async (map, label) => {
    let problems = checkTranslation(segs, tidy(map));
    if (problems.length) {
      console.log(`  ${label}后有 ${problems.length} 处要改，让模型修一次`);
      const before = { ...map }, patch = await call("fix", fixUser(segs, map, problems));
      Object.assign(map, patch);
      tidy(map);
      /* 补加粗时改坏了别的（数字、漏字），那一段退回原来的 */
      const soft = new Set(problems.filter(p => p.soft).map(p => p.id)), hard0 = new Set(problems.filter(p => !p.soft).map(p => p.id));
      for (const p of checkTranslation(segs, map)) if (!p.soft && soft.has(p.id) && !hard0.has(p.id)) map[p.id] = before[p.id];
      problems = checkTranslation(segs, map);
      const left = problems.filter(p => p.soft).length;
      if (left) console.log(`  还有 ${left} 处没补上加粗，不影响发布`);
    }
    return problems.filter(p => !p.soft);
  };
  const parts = batches(segs);
  if (parts.length > 1) console.log(`  长文：分 ${parts.length} 批翻译`);
  let map = {};
  for (const part of parts) Object.assign(map, await call("translate", translateUser(a, segs, sourceText, parts.length > 1 ? { only: part, done: map } : {})));
  let problems = await fixUp(map, "翻译");
  if (polish && !problems.length) {
    const polished = { ...map };
    for (const [i, part] of parts.entries()) {
      const done = Object.fromEntries(parts.slice(0, i).flat().map(s => [s.id, polished[s.id]]));
      Object.assign(polished, await call("polish", polishUser(a, part, map, { done })));
    }
    const p2 = await fixUp(polished, "润色");
    if (!p2.length) map = polished; else console.log(`  润色版有 ${p2.length} 处没通过检查，保留第一遍译文`);
  }
  return { article: problems.length ? null : fitExamples(z, applySegments(z, segs, map, sourceHash(a)), PROSE_LANGS), problems, segments: segs.length };
}
