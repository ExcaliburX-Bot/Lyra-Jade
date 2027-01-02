/* 英文版的两项写法检查（翻译时自动做，也用来守住已发布的英文版）：
   1. 缩写断句：it's、that's 这类缩写放在句末或「easier it's to」这种位置是病句，还原成 it is 就对，所以直接改，不用再问模型
   2. 丢加粗：中文用 **…** 标出的重点，英文里也要有 */

const FULL = { "'s": " is", "'re": " are", "'ve": " have", "'ll": " will", "'d": " would", "'m": " am" };
const PRON = "it|that|there|he|she|what|who|where|here|they|we|you|i";
const ADJ = "easy|easier|hard|harder|good|better|bad|worse|best|quick|quicker|fast|faster|slow|slower|cheap|cheaper|useful|possible|likely|important|safe|safer|simple|simpler|far|close|big|bigger|small|smaller|long|longer|short|shorter|high|higher|low|lower|much|many|more|less|strong|stronger|weak|weaker";
/* 1. 后面就是标点或结尾：「as good as it's.」  2. 「the harder it's for / easier it's to」  3. 句首动名词作主语：「Learning it's your job」 */
const BROKEN = [
  new RegExp(`\\b(${PRON})('(?:s|re|ve|ll|d|m))(?=\\s*(?:[.?!;:,)”]|$))`, "gim"),
  new RegExp(`(?<=\\b(?:${ADJ})\\s)(it|that|they|you|we)('(?:s|re))(?=\\s+(?:to|for|at|in|from|on|than)\\b)`, "gi"),
  /(?<=(?:^|[.!?]\s+)[A-Z][a-z]+ing\s)(it)('s)(?=\s+(?:your|the|a|an|my|our|their)\b)/gm
];
/* 弯引号、直引号都认；还原后多余的引号一起去掉。「Let's」「who's who」不在此列 */
export function expandBroken(text) {
  let t = String(text ?? "");
  for (const re of BROKEN) t = t.replace(new RegExp(re.source.replaceAll("'", "['’]"), re.flags), (m, a, b) => a + FULL[b.replace("’", "'").toLowerCase()]);
  return t;
}
export const brokenContractions = text => {
  const out = [];
  for (const re of BROKEN) for (const m of String(text ?? "").matchAll(new RegExp(re.source.replaceAll("'", "['’]"), re.flags))) out.push(String(text).slice(Math.max(0, m.index - 30), m.index + m[0].length + 20).replace(/\s+/g, " ").trim());
  return out;
};

/* 加粗的词组。路径里的 ** 通配符（data/**）不成对，不会算进来 */
export const boldSpans = text => [...String(text ?? "").matchAll(/\*\*([^*\n]+?)\*\*/g)].map(m => m[1]);
/* 中文有几处加粗、英文少了几处；少了就返回中文的那几处，给模型看 */
export function lostBold(zh, en) {
  const a = boldSpans(zh), b = boldSpans(en);
  return b.length < a.length ? a : null;
}
