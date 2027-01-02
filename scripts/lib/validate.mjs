/* 发布前的自动检查：格式、图的数据、数字能不能在原文里找到、措辞
   errors 必须清零才能合并；warnings 交给编辑判断 */
import { FIGURE_SPEC, GLYPH_SPEC, timeVal, refYear } from "../../site/assets/components.js";
import { normNum, quoteFound } from "./text.mjs";
/* 「500,000+」「约 30%」这类：比对时去掉前后的修饰符 */
const numCore = v => normNum(v).replace(/^(约|超过|逾|近|~|≈|>|＞|\+)+/, "").replace(/(\+|以上|左右|多)+$/, "");

const CATEGORIES = ["product", "research", "deep", "biz", "howto", "visual", "insight", "other", "paper", "tutorial", "pick"];
const HYPE = ["革命性", "炸裂", "颠覆", "史诗级", "遥遥领先", "王炸", "吊打", "震撼发布", "杀疯了", "天花板", "很炫", "碾压", "封神", "秒杀"];
const TITLE_RANK = /第一|最强|最好|最佳|榜首|冠军|SOTA|No\.?\s?1|#1/i;
const SCHEMATIC = ["lab", "heatmap", "timeline", "route", "steps", "pipeline", "beforeafter", "schematic", "storyboard", "illustration"];

/* 日期类事实：原文常写「November 20, 2026」或「Today」，模型统一写成 2026-11-20。
   返回 true＝原文里有同一天的其他写法；"relative"＝原文是 Today/Yesterday 且换算后和发布日一致；false＝找不到 */
const MONTHS = ["january","february","march","april","may","june","july","august","september","october","november","december"];
export function dateCheck(value, hay, pubDates = []) {
  const m = String(value).trim().match(/^(\d{4})[-/.年](\d{1,2})[-/.月](\d{1,2})日?$/);
  if (!m) return false;
  const [y, mo, d] = [+m[1], +m[2], +m[3]], full = MONTHS[mo - 1], short = full.slice(0, 3), p2 = n => String(n).padStart(2, "0");
  const variants = [`${full} ${d}, ${y}`, `${short} ${d}, ${y}`, `${short}. ${d}, ${y}`, `${d} ${full} ${y}`, `${d} ${short} ${y}`,
    `${y}年${mo}月${d}日`, `${y}/${p2(mo)}/${p2(d)}`, `${y}/${mo}/${d}`, `${mo}/${d}/${y}`, `${y}-${p2(mo)}-${p2(d)}`];
  if (variants.some(v => hay.includes(normNum(v)))) return true;
  const iso = `${y}-${p2(mo)}-${p2(d)}`, shift = (s, n) => new Date(Date.parse(s + "T00:00:00Z") + n * 864e5).toISOString().slice(0, 10);
  const pubs = pubDates.filter(Boolean);
  if (/today|今天|今日/.test(hay) && pubs.includes(iso)) return "relative";
  if (/yesterday|昨天|昨日/.test(hay) && pubs.some(p => shift(p, -1) === iso)) return "relative";
  return false;
}

export function validateArticle(a, { sourceTexts = {} } = {}) {
  const errors = [], warnings = [];
  const need = (cond, msg) => { if (!cond) errors.push(msg); };

  need(/^[a-z0-9-]{3,80}$/.test(a.slug || ""), "slug 只能用小写字母、数字和连字符");
  need(/^\d{4}-\d{2}-\d{2}$/.test(a.date || ""), "date 格式应为 YYYY-MM-DD");
  need(CATEGORIES.includes(a.category), `category 必须是 ${CATEGORIES.join(" / ")} 之一`);
  need(a.title && a.title.length <= 60, "标题必填，且不超过 60 字");
  if (a.title && TITLE_RANK.test(a.title)) warnings.push(`标题里有排名或最高级说法「${a.title.match(TITLE_RANK)[0]}」：排名写进正文并注明出处，标题写发生了什么`);
  need(a.summary && a.summary.length <= 160, "导语必填，且不超过 160 字");
  const aiLen = [...String(a.ai_summary || "").replace(/\s/g, "")].length;
  need(aiLen >= 100 && aiLen <= 300, `AI 总结（ai_summary）要 100–300 字，现在 ${aiLen} 字`);
  need(Array.isArray(a.brief) && a.brief.length >= 2 && a.brief.length <= 4, "一分钟速览要 2–4 条");
  need(Array.isArray(a.sections) && a.sections.length >= 3, "至少 3 个小节");
  need(a.sources?.main?.url, "来源块必须有主材料链接");
  need(Array.isArray(a.claims) && a.claims.length > 0, "事实清单不能为空：正文里的数字要列进 claims");

  /* 图 */
  let figCount = 0;
  (a.sections || []).forEach((sec, si) => (sec.blocks || []).forEach((b, bi) => {
    const at = `第 ${si + 1} 节第 ${bi + 1} 块`;
    /* 论文精读用的块：提示框、公式、自测题 */
    if (b.callout) need(b.callout.text || b.callout.list?.length, `${at}的提示框没有内容`);
    if (b.say) need(Array.isArray(b.say.items) && b.say.items.length && b.say.items.every(x => x.when && x.text && x.text.length <= 200), `${at}的「直接发给 AI」每条要有 when 和 text，text 不超过 200 字`);
    if (b.formula) need(b.formula.expr, `${at}的公式缺少 expr`);
    if (b.plain) need((b.plain.text || b.plain.pic) && (!b.plain.pic || /^[a-z0-9-]{1,60}$/.test(b.plain.pic)), `${at}的小白版要有 text 或 pic，pic 只能用小写字母、数字和连字符`);
    if (b.quiz) need(Array.isArray(b.quiz.options) && b.quiz.options.length >= 2 && Number.isInteger(b.quiz.answer) && b.quiz.answer >= 0 && b.quiz.answer < b.quiz.options.length && b.quiz.q,
      `${at}的自测题要有题目、至少 2 个选项，answer 是正确选项的序号（从 0 数）`);
    if (b.quiz && !b.quiz.why) warnings.push(`${at}的自测题没有写解释（why）`);
    if (!b.fig) return;
    if (b.fig.type !== "lab") figCount++;   /* 互动小工坊不算图，不占「图偏多」的名额 */
    const f = b.fig, where = `第 ${si + 1} 节第 ${bi + 1} 块的图`;
    if (!FIGURE_SPEC[f.type]) { errors.push(`${where}：不认识的图型 ${f.type}`); return; }
    FIGURE_SPEC[f.type].forEach(k => need(f[k] != null, `${where}（${f.type}）缺少字段 ${k}`));
    /* 引语卡片不需要标题和副标题 */
    if (f.type !== "quote") {
      need(f.title, `${where} 缺少标题`);
      if (!f.subtitle) warnings.push(`${where} 没有副标题（应写明「示意图」或单位）`);
    }
    if (SCHEMATIC.includes(f.type) && f.subtitle && !f.subtitle.includes("示意")) warnings.push(`${where} 是示意类图型，副标题里应写「示意」`);
    if (f.type === "capacity") (f.items || []).forEach(it => need(typeof it.value === "number" && it.value >= 0 && it.value <= f.max, `${where}：${it.label} 的数值不在 0 到 max 之间`));
    if (f.type === "bars") (f.groups || []).flatMap(g => g.items || []).forEach(it => need(typeof it.value === "number" || it.status, `${where}：${it.label} 既没有数值也没有状态说明`));
    if (f.type === "timeline") need(f.axis?.ticks === undefined || Array.isArray(f.axis.ticks), `${where}：时间轴的 ticks 要写成数组，比如 [0, 1, 2]`);
    if (f.type === "timeline") {
      /* 时间可以写数字，也可以写日期（2026-11-18、2026-11、11/18）；同一天的事件 from＝to 也行 */
      const y = refYear(f.axis), T = v => timeVal(v, y), A = T(f.axis?.from), B = T(f.axis?.to);
      need(Number.isFinite(A) && Number.isFinite(B) && A < B, `${where}：时间轴的 from、to 要写成数字或日期（如 2026-11-18），且 from 早于 to`);
      (f.lanes || []).flatMap(l => l.segments || []).forEach(s => {
        const a = T(s.from), b = T(s.to);
        need(Number.isFinite(a) && Number.isFinite(b) && a <= b && a >= A && b <= B, `${where}：时间段 ${s.from}–${s.to} 超出坐标轴`);
      });
    }
    /* 示意小图零件：零件名要认识、必填参数要有 */
    const glyphs = [f.glyph, ...(f.items || []).map(x => x?.glyph), ...(f.panels || []).map(x => x?.glyph)].filter(Boolean);
    glyphs.forEach(g => {
      if (!GLYPH_SPEC[g.kind]) { errors.push(`${where}：不认识的示意零件 ${g.kind}`); return; }
      GLYPH_SPEC[g.kind].forEach(k => need(g[k] != null, `${where}：示意零件 ${g.kind} 缺少参数 ${k}`));
    });
    if (f.type === "storyboard") need((f.panels || []).length >= 2 && f.panels.length <= 4, `${where}：分镜要 2–4 格`);
    if (f.type === "schematic") need((f.items || []).length >= 1 && f.items.length <= 5, `${where}：规格示意 1–5 行`);
    /* 颜色要在副标题里交代：用了琥珀（hi）或蓝（def），副标题就得说它们代表什么 */
    const tones = JSON.stringify(f).match(/"(tone|state)":"(hi|def)"/g) || [];
    if (tones.some(t => t.endsWith('"hi"')) && !/琥珀|橙/.test(f.subtitle || "")) warnings.push(`${where}：用了琥珀色（hi），副标题要说明它代表什么`);
    if (tones.some(t => t.endsWith('"def"')) && !/蓝/.test(f.subtitle || "")) warnings.push(`${where}：用了蓝色（def），副标题要说明它代表什么（只用来标默认档）`);
    if (f.type === "columns") (f.items || []).forEach(it => need(typeof it.value === "number" && it.value >= 0, `${where}：${it.label} 的数值要是非负数字`));
    if (f.type === "table") (f.rows || []).forEach((r, i) => need(Array.isArray(r) && r.length === (f.columns || []).length, `${where}：第 ${i + 1} 行的格数和表头对不上`));
    /* 表格：高亮的行是琥珀色，高亮的列是蓝色 */
    if (f.type === "table" && f.highlight?.col != null && /琥珀色列/.test(f.subtitle || "")) warnings.push(`${where}：表格高亮的列显示为蓝色，说明里写成了「琥珀色列」`);
    if (f.type === "table" && f.highlight?.row != null && /蓝色(一)?行/.test(f.subtitle || "")) warnings.push(`${where}：表格高亮的行显示为琥珀色，说明里写成了「蓝色行」`);
    if (f.type === "heatmap") need((f.values || []).length === (f.rows || []).length && f.values.every(r => Array.isArray(r) && r.length === (f.cols || []).length), `${where}：热力图 values 的行列数要和 rows / cols 对上`);
    if (f.type === "compare") need([f.left, f.right].every(c => Array.isArray(c?.items) && c.items.every(x => x && typeof x === "object" && x.label)), `${where}：对比图两边的条目要写成 {"label": …}`);
    if (f.type === "lab") need(["ctx", "passk", "scope", "temp"].includes(f.kind), `${where}：互动小工坊的 kind 只能是 ctx、passk、scope、temp`);
    if (f.type === "cards") need((f.items || []).length >= 2 && f.items.length <= 6, `${where}：卡片要 2–6 张`);
    if (f.type === "quote") {
      /* 引语必须逐字出自原文：编造或改写的引语直接拦下 */
      const src = sourceTexts[f.source_url];
      if (!src) warnings.push(`${where}：引语的出处没有存档，无法核对，需人工确认`);
      else need(normNum(src).includes(normNum(f.text)), `${where}：引语在原文里找不到，必须逐字复制原文`);
      if ([...String(f.text || "")].length > 320) warnings.push(`${where}：引语太长，控制在两三句以内`);
    }
    if (f.type === "code") {
      const inSource = Object.values(sourceTexts).some(t => normNum(t).includes(normNum(String(f.code || "").split("\n").find(l => l.trim().length > 12) || "\u0000")));
      if (!inSource && f.subtitle && !f.subtitle.includes("示意")) warnings.push(`${where}：代码不是原文里的，副标题要写「示意」`);
    }
  }));
  if (figCount === 0) warnings.push("全文没有图：确认这篇确实不需要配图");
  if (figCount > (a.category === "paper" ? 14 : 7)) warnings.push(`图有 ${figCount} 张，偏多`);   /* 论文精读篇幅长，图可以多一些 */

  /* 事实清单：数字回查原文 */
  (a.claims || []).forEach((c, i) => {
    need(c.value != null && c.source_url, `事实 #${i + 1} 缺少 value 或 source_url`);
    const text = sourceTexts[c.source_url];
    if (!text) { warnings.push(`事实 #${i + 1}「${c.text}」的原文没有存档，无法自动回查，需人工核对`); return; }
    const hay = normNum(text);
    /* 数值只在正文里找：存档头部的网址和抓取时间不是原文，抓取时间里的「05」「2026」曾让数值 5、6 误判为找到了（#503）。
       日期另由 dateCheck 在整份存档里找（相对日期、页面元数据日期要靠头部） */
    const body = normNum(String(text).replace(/^(?:(?:URL|FETCHED):[^\n]*\n)+/, ""));
    if (!body.includes(normNum(c.value)) && !body.includes(numCore(c.value))) {
      const d = dateCheck(c.value, hay, [a.date, a.sources?.main?.date]);
      if (d === "relative") warnings.push(`事实 #${i + 1}「${c.text}」：原文写的是相对日期（如 Today），已按发布日换算为 ${c.value}，请确认`);
      else if (!d) errors.push(`事实 #${i + 1}「${c.text}」：数值 ${c.value} 在原文里找不到`);
    }
    if (c.quote && !quoteFound(text, c.quote)) warnings.push(`事实 #${i + 1} 的引文和原文对不上，可能是改写过`);
  });

  /* 正文里出现、却不在事实清单里的数字 */
  const claimed = new Set((a.claims || []).flatMap(c => [c.value, c.as_written].filter(Boolean).flatMap(v => [normNum(v), numCore(v)])));
  const bodyText = [a.ai_summary, a.summary, ...(a.brief || []), ...(a.sections || []).flatMap(s => s.blocks.map(b => [b.p || (b.list || []).join(" ") || [b.callout?.text, ...(b.callout?.list || [])].filter(Boolean).join(" ") || (b.say?.items || []).map(x => `${x.when} ${x.text}`).join(" "), b.plain?.text].filter(Boolean).join(" ")))].filter(Boolean).join(" ");
  /* 教程：要放进系列（tutorial.series），要有练手和自测 */
  if (a.category === "tutorial") {
    need(a.tutorial?.series, "教程要有 tutorial.series（属于哪套系列课，见 content/tutorials.json）");
    const blocks = (a.sections || []).flatMap(s => s.blocks || []);
    if (!blocks.some(b => b.quiz)) warnings.push("教程建议至少 1 道自测题");
    if (!blocks.some(b => b.callout?.kind === "takeaway" && /练手/.test(b.callout.title || ""))) warnings.push("教程建议有一个练手任务（takeaway 提示框，标题含「练手」）");
  }
  /* 精选好文：要有原文题录（作者、标题、链接），按个人长文处理；只放要点转述和极短引语，不转载原文 */
  if (a.category === "pick") {
    need(a.original?.title && a.original?.url && a.original?.author, "精选好文要有 original 字段（至少 title、author、url）");
    need(a.essay === true, "精选好文是个人作者的文章，要写 essay: true（页面会标「作者观点」）");
    const origs = (a.sections || []).flatMap(s => s.blocks || []).filter(b => b.callout?.kind === "orig").length;
    if (origs < 2) warnings.push(`精选好文建议每节先用「原文怎么说」框转述原文，现在只有 ${origs} 个`);
  }
  /* 论文精读：要有论文信息、至少 2 道自测题 */
  if (a.category === "paper") {
    need(a.paper?.title && a.paper?.url, "论文精读要有 paper 字段（至少 title 和 url）");
    const quizzes = (a.sections || []).flatMap(s => s.blocks || []).filter(b => b.quiz).length;
    if (quizzes < 2) warnings.push(`论文精读建议至少 2 道自测题，现在 ${quizzes} 道`);
  }
  const nums = [...new Set((bodyText.match(/\d[\d,.]*\s?(%|GB|TB|美元|亿|万|倍|核|fps|W)/g) || []).map(normNum))];
  const orphan = nums.filter(n => ![...claimed].some(c => c.includes(n) || n.includes(c)));
  if (orphan.length) warnings.push(`正文里这些数字没有列进事实清单：${orphan.slice(0, 12).join("、")}`);

  /* 封面材料（可选）：字要短，大数字要在事实清单里，零件要认识 */
  if (a.cover) {
    const cv = a.cover;
    if (cv.headline && [...cv.headline].length > 18) warnings.push(`封面大字（cover.headline）超过 18 字，会被截断`);
    if (cv.highlight && [...cv.highlight].length > 22) warnings.push(`封面结论（cover.highlight）超过 22 字，会被截断`);
    if (cv.big?.value != null && ![...claimed].some(c => c.includes(normNum(cv.big.value)) || numCore(cv.big.value) && c.includes(numCore(cv.big.value))))
      errors.push(`封面大数字 ${cv.big.value} 不在事实清单里`);
    if (cv.glyph) {
      if (!GLYPH_SPEC[cv.glyph.kind]) errors.push(`封面：不认识的示意零件 ${cv.glyph.kind}`);
      else GLYPH_SPEC[cv.glyph.kind].forEach(k => need(cv.glyph[k] != null, `封面：示意零件 ${cv.glyph.kind} 缺少参数 ${k}`));
    }
  }

  /* 措辞 */
  const all = JSON.stringify(a);
  HYPE.forEach(w => { if (all.includes(w)) warnings.push(`出现夸张用词「${w}」`); });

  return { errors, warnings };
}

export function reportMarkdown(a, r) {
  const li = xs => xs.length ? xs.map(x => `- ${x}`).join("\n") : "- 无";
  return `### 自动校验：${a.title}\n\n**必须修改（${r.errors.length}）**\n${li(r.errors)}\n\n**请人工确认（${r.warnings.length}）**\n${li(r.warnings)}\n`;
}
