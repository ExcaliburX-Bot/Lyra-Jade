/* 英文版：哪些字要照抄，示例怎么断行（2027-01 检查 21 课英文版以后加的）

   一、照抄的：命令参数（START=明月）、反引号里的代码、文件名。翻了就不能用。
   二、留着的中文：诗句、要照着输入的字。由中文稿的 pipeline.keep_zh 列出来，英文版保留原文，后面用括号写意思。
       没列出来的，一个中文字都不能留；名单只认主分支上的中文稿，翻译和 PR 都不能自己加。
   三、示例提示词：中文稿一行放得下手机，英文也要放得下。一行一行翻，英文会变长，所以翻完由程序重新断行，不靠模型。 */

const HAN = /[\u3400-\u9fff]/;
const PLACEHOLDER = /你的|您的|自己的|某|【|贴上|xx/i;   /* KEY=你的名字：这是请读者填的，要翻 */

/* 命令参数：三个字母以上的大写名字才算，K=4、E=1.69 是公式，不管 */
const KEY_VALUE = /(?<![A-Za-z0-9_])[A-Z][A-Z0-9_]{2,}=[^\s，。；、：！？）)（(【】`”“"'」]+/g;
const FILE_NAME = /(?<![\w./-])[\w-]+(?:\.[\w-]+)*\.(?:py|mjs|js|ts|json|md|sh|toml|ya?ml|csv|gguf|ipynb)(?![\w-])/gi;

/* 这段话里要一字不差照抄的 */
export function literals(text) {
  const s = String(text), out = new Set();
  for (const m of s.matchAll(KEY_VALUE)) out.add(HAN.test(m[0]) && PLACEHOLDER.test(m[0]) ? m[0].slice(0, m[0].indexOf("=") + 1) : m[0]);
  for (const m of s.matchAll(/`([^`\n]+)`/g)) if (!HAN.test(m[1])) out.add(m[1]);
  for (const m of s.matchAll(FILE_NAME)) out.add(m[0]);
  return [...out];
}

/* 这篇文章里作者说要留的中文，长的排前面 */
export function keepList(a) {
  return [...new Set((Array.isArray(a?.pipeline?.keep_zh) ? a.pipeline.keep_zh : []).filter(x => typeof x === "string" && HAN.test(x)))].sort((x, y) => y.length - x.length);
}

/* 这段话里有没有这一句。单个字只认引号里的：“月”算，「1 月」不算 */
export const hasKept = (text, k) => k.length > 1 ? String(text).includes(k) : new RegExp(`[“「『]${k}[”」』]`).test(String(text));

/* 照抄的命令里的中文字（START=明月 里的「明月」）：后面解释它的意思时可以单独再写一次 */
export const hanParts = list => list.flatMap(c => c.match(/[\u3400-\u9fff]{2,}/g) || []);

/* 去掉允许留下的中文，剩下的再检查有没有残留 */
export function withoutKept(en, kept) {
  let s = String(en);
  for (const k of [...kept].sort((x, y) => y.length - x.length)) s = s.split(k).join(" ");
  return s;
}

/* 整篇文章允许留下的中文：作者列的 + 正文里带中文的命令参数。自动合并前的检查用 */
export function keptChinese(a) {
  const out = new Set(keepList(a));
  const walk = (o, k) => {
    if (k === "pipeline" || k === "quote") return;
    if (typeof o === "string") { for (const x of literals(o)) if (HAN.test(x)) { out.add(x); for (const h of hanParts([x])) out.add(h); } }
    else if (o && typeof o === "object") for (const [kk, v] of Object.entries(o)) walk(v, kk);
  };
  walk(a, "");
  return [...out];
}

/* ---------- 示例断行 ---------- */
export const PHONE_WIDTH = 34;   /* 390 像素宽的手机，示例框放得下 34 个英文字母，或 17 个汉字 */
const WIDE = /[\u1100-\u115f\u2e80-\ua4cf\uac00-\ud7a3\uf900-\ufaff\ufe30-\ufe4f\uff00-\uff60\uffe0-\uffe6\u2705\u274c\u{1f300}-\u{1faff}]/u;
export const textWidth = s => [...String(s)].reduce((n, c) => n + (WIDE.test(c) ? 2 : 1), 0);
const MARK = /^(\s*)(?:[-*•]|\d+[.)])\s+/;
const indentOf = s => s.match(/^\s*/)[0];

function wrapLine(first, rest, text, width) {
  const out = []; let line = first;
  for (const w of text.split(/\s+/).filter(Boolean)) {
    const empty = line === first || line === rest;
    if (!empty && textWidth(line) + 1 + textWidth(w) > width) { out.push(line); line = rest + w; } else line += (empty ? "" : " ") + w;
  }
  out.push(line);
  return out;
}

/* zh、en 是同一段示例，行数一样。中文为了放进手机，一句话会拆成几行；英文先照中文的样子接回一句，再重新断行 */
export function fitExample(zh, en, width = PHONE_WIDTH) {
  const Z = String(zh).split("\n"), E = String(en).split("\n");
  if (Z.length !== E.length) return en;
  if (Z.some(l => textWidth(l) > width + 2)) return en;   /* 中文稿本来就不是照手机宽度写的，不动 */
  if (E.every(l => textWidth(l) <= width)) return en;     /* 已经放得下 */
  const out = [];
  for (let i = 0; i < E.length; i++) {
    if (!E[i].trim()) { out.push(""); continue; }
    const mark = E[i].match(MARK), own = indentOf(E[i]);
    const body = [E[i].slice(mark ? mark[0].length : own.length).trim()];
    let hang = mark ? " ".repeat(mark[0].length) : own;
    /* 中文这一行没说完（停在汉字或逗号上），英文下一行也接得上（小写开头，或者这一行停在逗号）：是同一句 */
    while (i + 1 < E.length && E[i + 1].trim() && !MARK.test(E[i + 1]) && /[\u3400-\u9fff，、]$/.test(Z[i].trim()) && (/^\s*[a-z]/.test(E[i + 1]) || /,$/.test(E[i].trim()))) {
      i++; body.push(E[i].trim()); if (!mark) hang = indentOf(E[i]);
    }
    out.push(...wrapLine(mark ? mark[0] : own, hang, body.join(" "), width));
  }
  return out.join("\n");
}

/* 整篇：只处理示例提示词、说明文件这类纯文字；真的程序不动 */
export function fitExamples(zh, en, proseLangs) {
  (en.sections || []).forEach((sec, i) => (sec.blocks || []).forEach((b, j) => {
    const f = b.fig, z = zh.sections?.[i]?.blocks?.[j]?.fig;
    if (f?.type === "code" && z && proseLangs.has(String(f.lang || "").toLowerCase())) f.code = fitExample(z.code, f.code);
  }));
  return en;
}
