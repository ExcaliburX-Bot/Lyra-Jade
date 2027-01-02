/* 灵感引擎（content/ideas/*.json）的发布前检查：字段齐不齐、数字能不能在原文里找到、封面有没有署名
   errors 必须清零才能合并；warnings 交给编辑判断。条目格式见 docs/灵感引擎.md */
import { normNum, quoteFound } from "./text.mjs";

const numCore = v => normNum(v).replace(/^(约|超过|逾|近|~|≈|>|＞|\+)+/, "").replace(/(\+|以上|左右|多)+$/, "");
export const BANDS = ["now", "soon", "far"];
export const KINDS = ["tool", "skill", "product", "research"];
const LEVELS = ["easy", "mid", "hard"];
const SOURCE_TYPES = ["github", "x", "hn", "blog", "paper", "site", "video"];
const HYPE = ["革命性", "炸裂", "颠覆", "史诗级", "遥遥领先", "王炸", "吊打", "震撼发布", "杀疯了", "天花板", "碾压", "封神", "秒杀", "神器"];
const len = s => [...String(s || "")].length;
const isUrl = s => /^https:\/\/[^\s]+$/.test(String(s || ""));

/* 正文里会显示出来的文字（数字检查用） */
export function ideaText(it) {
  return [it.title, it.summary, it.before, it.after, it.what, it.why_now, it.trust, it.watch,
    ...(it.for_you || []).map(x => x.text), ...(it.steps || []), it.start?.need].filter(Boolean).join(" ");
}

export function validateIdea(it, { sourceTexts = {} } = {}) {
  const errors = [], warnings = [];
  const need = (cond, msg) => { if (!cond) errors.push(msg); };

  need(/^[a-z0-9-]{3,60}$/.test(it.id || ""), "id 只能用小写字母、数字和连字符（3–60 个字符）");
  need(/^\d{4}-\d{2}-\d{2}$/.test(it.date || ""), "date（收录日）格式应为 YYYY-MM-DD");
  need(["published", "draft"].includes(it.status), "status 只能是 published 或 draft");
  need(BANDS.includes(it.band), `band 必须是 ${BANDS.join(" / ")} 之一（上手就能用 / 正在路上 / 远处的信号）`);
  need(KINDS.includes(it.kind), `kind 必须是 ${KINDS.join(" / ")} 之一`);

  /* 标题：一句话说清「现在能做什么」 */
  need(it.title && len(it.title) <= 34, "标题必填，且不超过 34 字");
  if (it.hl) need(String(it.title || "").includes(it.hl), "高亮词（hl）必须是标题里的一段");
  need(it.summary && len(it.summary) <= 120, "速览（summary）必填，且不超过 120 字");

  /* 以前 / 现在：这一栏的核心 */
  need(it.before && len(it.before) <= 48, "「以前」（before）必填，且不超过 48 字");
  need(it.after && len(it.after) <= 48, "「现在」（after）必填，且不超过 48 字");

  /* 正文 */
  need(it.what && len(it.what) >= 40, "「它做了什么」（what）必填，至少 40 字");
  need(it.why_now && len(it.why_now) >= 40, "「以前卡在哪」（why_now）必填，至少 40 字：讲清以前为什么做不到");
  need(it.trust && len(it.trust) >= 30, "「信得过吗」（trust）必填，至少 30 字：说明证据来自哪里、谁说的");
  need(it.watch, "「要当心」（watch）必填：风险、限制或还没验证的地方");
  need(Array.isArray(it.for_you) && it.for_you.length >= 2 && it.for_you.length <= 3 && it.for_you.every(x => x.who && x.text),
    "「对你有什么用」（for_you）要 2–3 条，每条有 who 和 text");

  /* 上手：「上手就能用」必须给步骤和门槛 */
  if (it.band === "now") {
    need(Array.isArray(it.steps) && it.steps.length >= 2 && it.steps.length <= 6, "上手就能用的条目要有 2–6 步上手步骤（steps）");
    need(it.start?.time && LEVELS.includes(it.start?.level), "上手就能用的条目要写 start.time（大概多久）和 start.level（easy / mid / hard）");
  }
  if (it.start?.level) need(LEVELS.includes(it.start.level), "start.level 只能是 easy / mid / hard");

  /* 还差什么：「正在路上」要写清离日常可用还差哪一步，「远处的信号」可写可不写 */
  if (it.band === "soon") need(it.gap && len(it.gap) <= 24, "正在路上的条目要写「还差什么」（gap），不超过 24 字");
  else if (it.gap) {
    if (it.band === "now") warnings.push("上手就能用的条目不用写「还差什么」（gap），页面上不会显示");
    else need(len(it.gap) <= 24, "「还差什么」（gap）不超过 24 字");
  }

  /* 出处：谁说的、在哪说的 */
  need(it.who?.name, "发布者（who.name）必填");
  if (!it.who?.role) warnings.push("发布者没有写身份（who.role）：是作者本人、官方，还是转述的人？");
  need(isUrl(it.source?.url), "原始出处（source.url）必填，且是 https 链接");
  need(SOURCE_TYPES.includes(it.source?.type), `source.type 必须是 ${SOURCE_TYPES.join(" / ")} 之一`);

  /* 线索来源 via：只做内部记录（查重、追溯），页面和接口都不显示；正文必须回到原始出处重新写 */
  if (it.via) {
    need(it.via.name && isUrl(it.via.url), "线索来源（via）要有 name 和 https 地址");
    if (it.via.url && it.source?.url && it.via.url === it.source.url) errors.push("线索来源不能当原始出处：source.url 要填作者的原帖、仓库或论文");
  }
  if (/xiaohu\.ai|xnews\.qiaomu\.ai/.test(it.source?.url || "")) errors.push("原始出处不能是解读站（xiaohu.ai、xnews.qiaomu.ai），请回到作者的原帖、仓库或论文");
  if (/pic\.xiaohu\.ai/.test(it.cover?.src || "") || /pic\.xiaohu\.ai/.test(it.cover?.poster || "")) errors.push("封面不能用解读站转存的文件，请从原帖取画面");

  /* 封面：视频和图片必须署名、链到原帖；没有素材就用字卡 */
  const cv = it.cover || { type: "none" };
  need(["none", "image", "video"].includes(cv.type), "cover.type 只能是 none / image / video");
  if (cv.type === "image" || cv.type === "video") {
    need(isUrl(cv.src), "封面素材要有 https 地址（cover.src）");
    need(cv.credit?.name && isUrl(cv.credit?.url), "封面素材必须署名（cover.credit.name）并链到原帖（cover.credit.url）");
    need(typeof cv.ratio === "number" && cv.ratio >= 0.3 && cv.ratio <= 3, "封面要写宽高比 cover.ratio（宽 ÷ 高，0.3–3），排版按原比例占位、不裁切");
  }
  if (cv.type === "video") {
    need(isUrl(cv.poster), "视频封面要有首帧图（cover.poster），视频没加载时先显示它");
    if (!/\.mp4(\?|$)/.test(cv.src || "")) warnings.push("视频封面建议用 H.264 编码的 mp4，手机浏览器兼容最好");
  }

  /* 链接 */
  (it.links || []).forEach((l, i) => need(l.t && isUrl(l.url), `第 ${i + 1} 个链接要有文字（t）和 https 地址（url）`));

  /* 事实清单：数字回查原文 */
  need(Array.isArray(it.claims), "claims 必须是数组（没有数字时写空数组）");
  (it.claims || []).forEach((c, i) => {
    need(c.value != null && c.source_url, `事实 #${i + 1} 缺少 value 或 source_url`);
    const text = sourceTexts[c.source_url];
    if (!text) { warnings.push(`事实 #${i + 1}「${c.text}」的原文没有存档，无法自动回查，需人工核对`); return; }
    const hay = normNum(String(text).replace(/^(?:(?:URL|FETCHED):[^\n]*\n)+/, ""));   /* 存档头部的网址和抓取时间不算原文 */
    if (!hay.includes(normNum(c.value)) && !hay.includes(numCore(c.value))) errors.push(`事实 #${i + 1}「${c.text}」：数值 ${c.value} 在原文里找不到`);
    if (c.quote && !quoteFound(text, c.quote)) warnings.push(`事实 #${i + 1} 的引文和原文对不上，可能是改写过`);
  });
  const claimed = new Set((it.claims || []).flatMap(c => [c.value, c.as_written].filter(Boolean).flatMap(v => [normNum(v), numCore(v)])));
  const nums = [...new Set((ideaText(it).match(/\d[\d,.]*\s?(%|GB|TB|美元|亿|万|倍|秒|分钟|小时|天|个|项|种|款|次|分|tok\/s|fps)/g) || []).map(normNum))];
  const orphan = nums.filter(n => ![...claimed].some(c => c.includes(n) || n.includes(c)));
  if (orphan.length) errors.push(`正文里这些数字没有列进事实清单：${orphan.slice(0, 12).join("、")}（能对上原文的列进 claims，否则改成不带数字的说法）`);

  /* 措辞 */
  const all = JSON.stringify(it);
  HYPE.forEach(w => { if (all.includes(w)) warnings.push(`出现夸张用词「${w}」`); });
  return { errors, warnings };
}

export function ideaReport(it, r) {
  const li = xs => xs.length ? xs.map(x => `- ${x}`).join("\n") : "- 无";
  return `### 自动校验（灵感引擎）：${it.title}\n\n**必须修改（${r.errors.length}）**\n${li(r.errors)}\n\n**请人工确认（${r.warnings.length}）**\n${li(r.warnings)}\n`;
}
