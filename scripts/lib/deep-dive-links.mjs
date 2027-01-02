/* 文中写「见《CLIP》精读」时，自动链到那一篇。只在生成网页时加，文章 JSON 和导出的 Markdown 不变。
   - 中文：认「《X》精读」「《A》《B》精读」「《A》和《B》两篇精读」「精读《X》」。X 是那篇文章标题「精读《X》：……」里的名字；
     写短一点也认（《GQA》→《GQA 分组查询注意力》），但只对得上一篇才链，对得上好几篇就不链，免得链错。
   - 英文：译文的说法很多（our CLIP close read / deep dive / explainer），没法只看英文判断，
     所以先看中文版同一处提到了哪几篇，再到英文那一处找离「close read」最近的名字。
   - 链接先用三个私用区字符做记号，由 components.js 的 rich() 换成 <a class="dd-link"> */
const mark = (href, text) => `\uE000${href}\uE001${text}\uE002`;
const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

/* 文中习惯叫法和标题完全不同的 */
const ALIAS = { Transformer: "Attention Is All You Need", MoE: "稀疏混合专家（MoE）" };

/* 标题是中文的那几篇，英文版里会怎么写（按标题里的名字查；带英文缩写的如「GQA 分组查询注意力」会自动取 GQA） */
const EN_NAMES = {
  "AI 安全中的具体问题": ["Concrete Problems in AI Safety"],
  "GQA 分组查询注意力": ["GQA: Grouped-Query Attention", "Grouped-Query Attention"],
  "BPE 子词分词": ["BPE subword tokenization"],
  "Bahdanau 注意力": ["Bahdanau attention"],
  "Claude 3 模型卡": ["Claude 3 Model Card"],
  "Claude 4 系统卡": ["Claude 4 System Card"],
  "DeepSeek-V3 技术报告": ["DeepSeek-V3 Technical Report"],
  "GPT-4 技术报告": ["GPT-4 Technical Report"],
  "DPR 稠密段落检索": ["Dense Passage Retrieval"],
  "RoPE 旋转位置编码": ["Rotary Position Embedding"],
  "RAG 检索增强生成": ["RAG: Retrieval-Augmented Generation", "Retrieval-Augmented Generation"],
  "RAG 还是长上下文": ["RAG or long context", "RAG vs. long context", "RAG vs long context"],
  "上下文学习与归纳头": ["In-context Learning and Induction Heads"],
  "从人类偏好中学习的深度强化学习": ["Deep Reinforcement Learning from Human Preferences", "Learning from Human Preferences"],
  "从人类反馈中学习摘要": ["Learning to Summarize from Human Feedback", "Learning to Summarize"],
  "叠加的玩具模型": ["Toy Models of Superposition"],
  "大模型与代码安全": ["LLMs and code security", "code security"],
  "大语言模型是零样本推理者": ["Large Language Models are Zero-Shot Reasoners", "Zero-Shot Reasoners"],
  "宪法 AI": ["Constitutional AI"],
  "思维链提示": ["Chain-of-Thought Prompting", "Chain-of-Thought Prompt", "Chain-of-Thought"],
  "扩展单义性": ["Scaling Monosemanticity"],
  "投机解码": ["Speculative Decoding"],
  "涌现是幻觉吗": ["Are Emergent Abilities of Large Language Models a Mirage", "Are Emergent Abilities a Mirage", "Is Emergence a Mirage", "Mirage"],
  "潜在扩散模型": ["Latent Diffusion Models", "Latent Diffusion"],
  "知识蒸馏": ["Knowledge Distillation"],
  "稀疏混合专家（MoE）": ["Sparsely-Gated Mixture-of-Experts", "Sparse Mixture of Experts (MoE)", "Sparse Mixture-of-Experts", "Sparse MoE", "Mixture of Experts", "MoE"],
  "非平衡热力学与深度无监督学习": ["Deep Unsupervised Learning using Nonequilibrium Thermodynamics", "Nonequilibrium Thermodynamics"]
};

/* 名字 → slug。只看已发布、标题写成「精读《X》」的文章 */
export function deepDiveNames(articles) {
  const names = new Map();
  for (const a of articles) { const m = /^精读《([^《》]+)》/.exec(a.title || ""); if (m) names.set(m[1], a.slug); }
  return names;
}

/* 文中写的名字对应哪一篇：先完全相同，再看别名，最后看是不是某个标题的开头（只有一篇符合才算） */
export function findDeepDive(names, x) {
  const full = names.has(x) ? x : names.has(ALIAS[x]) ? ALIAS[x] : null;
  if (full) return { name: full, slug: names.get(full) };
  if (x.length < 2) return null;
  const hit = [...names.keys()].filter(n => n.startsWith(x) && !/^[A-Za-z0-9.\-+]/.test(n.slice(x.length)));
  return hit.length === 1 ? { name: hit[0], slug: names.get(hit[0]) } : null;
}

const RUN = /((?:《[^《》]+》(?:、|和|与|以及)?)+)((?:[这那]?[一两三四五]篇)?精读)|精读《([^《》]+)》/g;

/* 一段中文里提到了哪几篇：[{ said, name, slug }] */
export function mentionsIn(names, text, self = "") {
  const out = [];
  for (const m of String(text).matchAll(RUN)) for (const t of (m[1] || `《${m[3]}》`).matchAll(/《([^《》]+)》/g)) {
    const d = findDeepDive(names, t[1]);
    if (d && d.slug !== self) out.push({ said: t[1], ...d });
  }
  return out;
}

export function linkZh(names, text, { self = "", href, onMiss = () => {} }) {
  const one = x => { const d = findDeepDive(names, x); if (!d) onMiss({ said: x }); return d && d.slug !== self ? href(d.slug) : null; };
  return String(text).replace(RUN, (all, run, tail, after) => {
    if (after) { const h = one(after); return h ? mark(h, all) : all; }
    /* 一串书名共用一个「精读」：每个书名各链各的；紧跟在最后一个书名后面的「精读」两个字也算进链接，好点一些 */
    const join = tail === "精读" && run.endsWith("》"), parts = run.split(/(《[^《》]+》)/), last = parts.findLastIndex(p => p.startsWith("《"));
    return parts.map((p, i) => {
      const h = p.startsWith("《") ? one(p.slice(1, -1)) : null, t = join && i === last ? p + tail : p;
      return h ? mark(h, t) : t;
    }).join("") + (join ? "" : tail);
  });
}

/* ---------- 英文 ---------- */
const KEY = /\b(?:close[- ]read(?:ings?|s)?|deep[- ]?(?:dive|read)(?:ing)?s?|explainers?)\b/gi;
const ADJ = /^["”’']?\s+(?:paper\s+)?(?:close[- ]read(?:ing)?|deep[- ]?(?:dive|read)(?:ing)?|explainer)\b(?!s)/i;

function enCandidates({ said, name }) {
  const head = x => (/^[\x20-\x7eτ·]+/.exec(x)?.[0] || "").replace(/[\s(（:：]+$/, "").trim();
  return [...new Set([...(EN_NAMES[name] || []), head(name), head(said)].filter(x => x.length > 1))];
}
/* 短的缩写要区分大小写（SAM、T5）；长名字不区分，空格和连字符通用。后面紧跟数字的不算（SAM ≠ SAM 2，Claude 3 ≠ Claude 3.5） */
const enRe = c => new RegExp(`(?<![A-Za-z0-9])${reEsc(c).replace(/(?:\\?-|\s)+/g, "[\\s-]+")}(?![A-Za-z0-9]|\\.\\d|[ -]\\d)`, c.length > 6 ? "gi" : "g");

export function linkEn(text, mentions, { href }) {
  const t = String(text), keys = [...t.matchAll(KEY)].map(m => [m.index, m.index + m[0].length]), used = [], miss = [];
  const free = (s, e) => used.every(u => e <= u.s || s >= u.e);
  const gap = (s, e) => keys.length ? Math.min(...keys.map(([a, b]) => a >= e ? a - e : s >= b ? s - b : 0)) : 0;
  for (const m of mentions) {
    let best = null;
    for (const c of enCandidates(m)) for (const x of t.matchAll(enRe(c))) {
      const s = x.index, e = s + x[0].length, g = gap(s, e);
      if (!free(s, e)) continue;
      if (!best || g < best.g || (g === best.g && e - s > best.e - best.s)) best = { s, e, g };
    }
    if (!best) { miss.push(m); continue; }
    const adj = ADJ.exec(t.slice(best.e));   /* our CLIP close read：把 close read 一起带上 */
    if (adj && free(best.s, best.e + adj[0].length)) { best.e += adj[0].length; if (/["”’']/.test(adj[0][0]) && /["“‘']/.test(t[best.s - 1] || "")) best.s--; }   /* 名字带引号时，前后引号一起带上 */
    used.push({ s: best.s, e: best.e, h: href(m.slug) });
  }
  /* 译文没写名字，只写「See our deep read」：只剩一篇、也只剩一处时，链在那几个字上 */
  const left = keys.filter(([s, e]) => free(s, e) && !used.some(u => Math.abs(u.e - s) < 24 || Math.abs(u.s - e) < 24));
  if (miss.length === 1 && left.length === 1) { used.push({ s: left[0][0], e: left[0][1], h: href(miss[0].slug) }); miss.length = 0; }
  let out = "", at = 0;
  for (const u of used.sort((a, b) => a.s - b.s)) { out += t.slice(at, u.s) + mark(u.h, t.slice(u.s, u.e)); at = u.e; }
  return { text: out + t.slice(at), miss };
}

/* ---------- 整篇 ---------- */
/* 能放链接的文字：段落、列表、提示框、小白版、公式和图下面的说明、自测题的解释。选项是按钮，里面不能放链接 */
const FIELDS = [["p"], ["list", "*"], ["callout", "text"], ["callout", "list", "*"], ["plain", "text"], ["formula", "note"], ["fig", "subtitle"], ["fig", "note"], ["quiz", "why"]];
function edit(o, path, fn, twin) {
  const [k, ...rest] = path;
  if (o == null) return o;
  if (k === "*") return Array.isArray(o) ? o.map((x, i) => rest.length ? edit(x, rest, fn, twin?.[i]) : typeof x === "string" ? fn(x, twin?.[i]) : x) : o;
  if (typeof o !== "object" || o[k] === undefined) return o;
  if (!rest.length) return typeof o[k] === "string" ? { ...o, [k]: fn(o[k], twin?.[k]) } : o;
  return { ...o, [k]: edit(o[k], rest, fn, twin?.[k]) };
}

/* a：要生成网页的文章；zh：它的中文版（生成英文页时必填）；href：slug → 链接地址；onMiss：没找到对应的文章（中文）或名字（英文）时报告 */
export function linkDeepDives(a, { names, lang = "zh", zh = null, href, onMiss = () => {} }) {
  if (!names.size || (lang === "en" && !zh)) return a;
  const fn = lang === "en"
    ? (s, twin) => { const ms = typeof twin === "string" ? mentionsIn(names, twin, a.slug) : []; if (!ms.length) return s; const r = linkEn(s, ms, { href }); r.miss.forEach(m => onMiss(m, s)); return r.text; }
    : s => linkZh(names, s, { self: a.slug, href, onMiss: m => onMiss(m, s) });
  return { ...a, sections: (a.sections || []).map((sec, i) => ({ ...sec, blocks: (sec.blocks || []).map((b, j) => FIELDS.reduce((x, f) => edit(x, f, fn, zh?.sections?.[i]?.blocks?.[j]), b)) })) };
}
