/* 边做边学：站上所有“学”的内容的唯一入口（content/learn.json + content/tutorials.json）。
   - 总览页 learn.html：先是“方向目录”（按板块分组的学习方向，一眼看全），再是每个方向的卡片、本站系列课和论文精读主线。
   - 方向页 l/<k>.html：最上面是本站课程（tutorials.json 里 learn 指向这个方向的系列，一课只教一件事），
     下面是分段排好的精选资料：官方文档和课程、开源教程和仓库、个人开发者的好教程，以及站上的论文精读（a:<slug>）。
   - 不收新闻和发布稿：a: 只能指向论文精读（paper）或教程（tutorial）；本方向自己的系列课已经排在最前面，stages 里不要再放。
   - 论文精读页底部有“在边做边学里第几步”的导航；教程页底部是系列课的上一课 / 下一课（见 tutorials.mjs）。
   原来的学用路线（routes.html、r/<k>.html）和教程总览（tutorials.html）都改成跳转页。
   中英文两版：英文的文字在 content/learn.en.json，界面文字在下面的 UI 表里。
   学过哪样记在读者自己的浏览器里（localStorage「lj-read」），站内文章由 app.js 写入，外部资料在点开时由 learn.js 写入 */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";

export const KINDS = ["官方指南", "深度长文", "研究论文", "调研报告", "安全清单", "法规", "官方文档", "官方教程", "官方课程", "官方长文", "官方练习", "开源课程", "开源教程", "开源仓库", "开源书", "开源书配套代码", "开源指南", "大学课程", "课程", "短课", "免费教程站", "图解长文", "交互演示", "视频", "X 帖子"];
/* 资料类型在英文版里的叫法（KINDS 一一对应） */
const KIND_EN = { "官方指南": "Official guide", "深度长文": "Long read", "研究论文": "Research paper", "调研报告": "Survey report", "安全清单": "Security checklist", "法规": "Regulation", "官方文档": "Official docs", "官方教程": "Official tutorial", "官方课程": "Official course", "官方长文": "Official long read", "官方练习": "Official exercises", "开源课程": "Open course", "开源教程": "Open tutorial", "开源仓库": "Open-source repo", "开源书": "Open book", "开源书配套代码": "Book companion code", "开源指南": "Open guide", "大学课程": "University course", "课程": "Course", "短课": "Short course", "免费教程站": "Free tutorial site", "图解长文": "Illustrated explainer", "交互演示": "Interactive demo", "视频": "Video", "X 帖子": "X post" };
export const SITE_KINDS = new Set(["paper", "tutorial"]);   // a: 只能指向这两类，新闻不进边做边学
/* 界面文字：中文版和英文版各一套。构建时先 setLearnLang("en") 再渲染英文页（见 build.mjs） */
const UI = {
  zh: { lang: { zh: "中文", en: "英文", "zh-en": "中英" }, paper: "论文精读", lesson: "教程", siteMeta: m => `玲珑玉 · 约 ${m} 分钟`, more: "更多方向",
    nLes: n => `${n} 课`, nRes: n => `${n} 份资料`, min: m => `约 ${m} 分钟`, goalKind: t => `方向 · ${t}`, newHere: "第一次来？", notStarted: "还没开始", next: "下一步",
    eyebrow: "边做边学", stats: (g, l, r) => `${g} 个方向 · ${l} 课本站课程 · ${r} 份精选资料`, h1: "想学什么？<em>挑一个方向</em>，照着学、跟着做。",
    lede: "每个方向先是我们自己写的课：一课只教一件事，有练手和自测；再往下是一份份打开核对过的官方文档、开源教程和论文精读，从入门排到进阶。不放新闻。学过的会打勾，只记在你自己的浏览器里。",
    toTree: "直接看技能树 ↓", gloss: "概念小词典", glossDesc: "Token、上下文、MCP、蒙版……看不懂的词先来这里查，每个都告诉你在哪一课学透", glossN: n => `${n} 个词 →`,
    resume: "继续闯关 →", tocAria: "学习方向目录", clearAria: "主线通关", seal: "通关", mainN: n => `主线 ${n} 关`, sep: "、",
    courses: "本站系列课", coursesDesc: "我们自己写的课，一课只教一件事，每套都放在对应方向的最前面。", seriesMeta: (n, g) => `${n} 课 · ${g}`,
    papers: "只想读懂原理？", papersDesc: n => `论文精读按 ${n} 条主线排好了顺序，从词向量一路读到推理模型。`, trackName: t => t.zh, trackDone: (d, n) => `${d} / ${n} 篇已精读`,
    checked: c => `资料最近一次逐条核对：${c}。`, foot: "链接失效或者你有更好的资料，欢迎<a href=\"about.html#corrections\">告诉我们</a>。",
    chap: (n, k) => `第 ${n} 章 · ${k}`, main: "主线", side: "支线", stage: "关卡", lvAria: (n, t) => `第 ${n} 关：${t}`, nextLv: "下一关", lvMeta: (n, m) => `第 ${n} 关 · 约 ${m} 分钟`,
    starR: "读完", starQ: "自测全对", starP: "练手打卡", endTrack: "主线终点", sealT: n => `读完全部 ${n} 关，盖上通关印章`, sealP: n => `集齐 ${n} 颗星就是满星通关。`, comingNext: "接下来写",
    practice: "练手", nextStop: "下一站", coiTitle: "这份资料出自 Anthropic，本页由 Anthropic 的 Claude 参与整理", coiTag: "Anthropic 出品", allPaths: "全部方向", tagNo: n => `边做边学 ${n}`, who: "适合",
    hudMain: n => `主线 <i data-hud-main>0</i>/${n} 关`, goLesson: "开始闯关：第 1 关", goRes: "从第一站开始",
    rule: "<b>怎么拿星</b>每一关三颗星：<span>★ 读到课末尾</span><span>★ 自测题全部答对</span><span>★ 做完练手点“打卡”</span>。关卡不上锁，想先看哪关都行；进度只记在你自己的浏览器里。",
    inAria: "本页目录", inMain: "主", inN: n => `${n} 关`, resH: "支线：学完主线，接着看这些", resH0: "照着这些资料一站站学", resP: "按顺序从入门排到进阶，每份都是我们打开看过的。点开过的会点亮。",
    coiNote: "利益相关说明：标「Anthropic 出品」的资料出自 Anthropic；本页由 Anthropic 的 Claude 参与整理。这些资料是因为对这个方向确实有用才收进来，同一段里也尽量放了别家或开源的资料。",
    moreH: "同一板块和其他方向", moreH0: "其他方向", prev: "← 上一步", nextStep: "下一步 →", step: (i, n) => `第 ${i} / ${n} 步`, doneGoal: "这个方向学完了", pickNext: "挑下一个方向 →", zhOnly: "" },
  en: { lang: { zh: "In Chinese", en: "English", "zh-en": "Chinese & English" }, paper: "Paper deep dive", lesson: "Lesson", siteMeta: m => `Lyra-Jade · ~${m} min`, more: "More paths",
    nLes: n => `${n} lesson${n === 1 ? "" : "s"}`, nRes: n => `${n} resource${n === 1 ? "" : "s"}`, min: m => `~${m} min`, goalKind: t => `Path · ${t}`, newHere: "New here?", notStarted: "Not started", next: "Next",
    eyebrow: "Learn by doing", stats: (g, l, r) => `${g} paths · ${l} lessons by us · ${r} hand-picked resources`, h1: "What do you want to learn? <em>Pick a path</em>, then learn by doing.",
    lede: "Each path starts with lessons we wrote ourselves: one lesson teaches one thing, with a practice task and a quiz. Below them are official docs, open-source tutorials and paper deep dives that we opened and checked one by one, ordered from beginner to advanced. No news. What you finish gets a tick, stored only in your own browser.",
    toTree: "Jump to the skill tree ↓", gloss: "Glossary", glossDesc: "Tokens, context, MCP, masks… look up any term here, with a pointer to the lesson that teaches it", glossN: n => `${n} terms →`,
    resume: "Continue →", tocAria: "Learning paths", clearAria: "Main track complete", seal: "CLEAR", mainN: n => `Main track · ${n} levels`, sep: ", ",
    courses: "Our lesson series", coursesDesc: "Lessons we wrote ourselves. Each teaches one thing, and each series sits at the top of its path.", seriesMeta: (n, g) => `${n} lessons · ${g}`,
    papers: "Just want the theory?", papersDesc: n => `Our paper deep dives are ordered along ${n} tracks, from word vectors all the way to reasoning models.`, trackName: t => t.en || t.zh, trackDone: (d, n) => `${d} / ${n} read closely`,
    checked: c => `Resources last checked one by one: ${c}. `, foot: "Found a broken link or a better resource? <a href=\"about.html#corrections\">Tell us</a>.",
    chap: (n, k) => `Chapter ${n} · ${k}`, main: "Main track", side: "Side quest", stage: "Stage", lvAria: (n, t) => `Level ${n}: ${t}`, nextLv: "Next", lvMeta: (n, m) => `Level ${n} · ~${m} min`,
    starR: "Read to the end", starQ: "Quiz all correct", starP: "Practice done", endTrack: "End of the main track", sealT: n => `Finish all ${n} levels to earn the stamp`, sealP: n => `Collect all ${n} stars for a perfect clear.`, comingNext: "Coming next",
    practice: "Try it", nextStop: "Next", coiTitle: "This resource is by Anthropic; this page was put together with help from Anthropic's Claude", coiTag: "By Anthropic", allPaths: "All paths", tagNo: n => `Learn by doing ${n}`, who: "For",
    hudMain: n => `Main <i data-hud-main>0</i>/${n}`, goLesson: "Start: level 1", goRes: "Start at stop 1",
    rule: "<b>How stars work</b>Three stars per level: <span>★ read to the end</span><span>★ answer every quiz question correctly</span><span>★ finish the practice task and check in</span>. Nothing is locked, so start anywhere; progress is stored only in your own browser.",
    inAria: "On this page", inMain: "M", inN: n => `${n} levels`, resH: "Side quests: after the main track, read these", resH0: "Work through these resources, stop by stop", resP: "Ordered from beginner to advanced. We opened and checked every one. The ones you open light up.",
    coiNote: "Disclosure: resources marked \"By Anthropic\" come from Anthropic, and this page was put together with help from Anthropic's Claude. They are here because they are genuinely useful for this path; where we could, we put resources from other companies or open-source projects alongside them.",
    moreH: "Same section and other paths", moreH0: "Other paths", prev: "← Previous", nextStep: "Next →", step: (i, n) => `Step ${i} of ${n}`, doneGoal: "You finished this path", pickNext: "Pick the next path →", zhOnly: "In Chinese" }
};
let U = UI.zh;
export const setLearnLang = l => { U = UI[l] || UI.zh; };

/* 原来学用路线的路线 → 现在的方向；找不到对应的跳到总览 */
export const OLD_ROUTES = { "coding-agents": "coding", "agent-tools": "agent", "local-models": "local", "create-media": "image", "read-benchmarks": "llm-basics", "ai-for-science": "" };

export function loadLearn(file) {
  const empty = { goals: [], groups: [], checked: "", start: null };
  if (!fs.existsSync(file)) return empty;
  try { const j = JSON.parse(fs.readFileSync(file, "utf8")); return { goals: j.goals || [], groups: j.groups || [], checked: j.checked || "", start: j.start || null }; } catch { return empty; }
}

/* 外部资料的稳定编号：读者点开过就记 u:<编号> */
export const urlKey = u => { let h = 5381; for (const c of String(u)) h = ((h * 33) ^ c.codePointAt(0)) >>> 0; return "u:" + h.toString(36); };

/* 把条目变成能显示的样子。series 是 resolveSeries 之后的系列课：learn 指向哪个方向，就排在那个方向页的最前面。
   g.course 是这个方向的系列课，g.lessons 是摊平的课，g.path 是分段资料摊平后的顺序（论文精读页底部导航用），
   g.flat 是全部（课 + 资料，进度条用）。站内文章找不到或不是论文精读 / 教程的，标 missing，页面上跳过，校验里报出来 */
export function resolveLearn(goals, { articles = [], minOf = () => 0, series = [], hrefOf = k => `a/${k}.html` } = {}) {
  const A = new Map(articles.map(a => [a.slug, a]));
  return goals.map(g => {
    const stages = (g.stages || []).map(s => ({ ...s, items: (s.items || []).map(x => {
      if (x.url) return { ...x, kind: "ext", key: urlKey(x.url), href: x.url, label: U === UI.en ? KIND_EN[x.kind] || x.kind : x.kind, meta: [x.by, U.lang[x.lang] || "", x.time].filter(Boolean).join(" · ") };
      const [t, k] = String(x.ref || "").split(":");
      const a = t === "a" && A.get(k);
      if (!a || !SITE_KINDS.has(a.category)) return { ...x, missing: true };
      return { ...x, kind: "site", key: `a:${k}`, href: hrefOf(k), title: a.title, label: a.category === "paper" ? U.paper : U.lesson, meta: [U.siteMeta(minOf(a) || 5), a._zh ? U.zhOnly : ""].filter(Boolean).join(" · ") };
    }).filter(x => !x.missing) })).filter(s => s.items.length);
    const course = series.filter(s => s.learn === g.k && s.n);
    const lessons = course.flatMap(s => s.lessons.map(l => ({ kind: "lesson", key: `a:${l.slug}`, href: l.href || `a/${l.slug}.html`, title: l.title, why: l.summary, min: l.min, n: l.n, series: s.k })));
    const path = stages.flatMap(s => s.items);
    const flat = [...lessons, ...path];
    return { ...g, stages, course, lessons, path, flat, n: flat.length, nRes: path.length, nLessons: lessons.length };
  }).filter(g => g.n);
}

/* 按 learn.json 的 groups 把方向分成几个板块；没放进任何板块的方向归到最后的“更多方向” */
export function groupGoals(goals, groups = []) {
  const byK = new Map(goals.map(g => [g.k, g])), used = new Set();
  const out = groups.map(gr => ({ ...gr, goals: (gr.goals || []).map(k => byK.get(k)).filter(Boolean) })).filter(gr => gr.goals.length);
  out.forEach(gr => gr.goals.forEach(g => used.add(g.k)));
  const rest = goals.filter(g => !used.has(g.k));
  if (rest.length) out.push({ k: "more", title: U.more, desc: "", goals: rest });
  let i = 0; out.forEach(gr => gr.goals.forEach(g => { g.no = ++i; }));
  return out;
}

/* 校验：返回问题清单（给构建警告和测试用） */
/* 新手顺序：learn.json 的 start，跨方向挑出来的入门路线。每一步是一课（lesson）、一个方向（goal）或站内一页（page）；
   课按「读完」算完成，方向和页面按点开过（ref，s:<名字>）算完成 */
export function startProblems(start, { articles = [], goals = [] } = {}) {
  if (!start) return [];
  const out = [], A = new Map(articles.map(a => [a.slug, a])), G = new Set(goals.map(g => g.k)), R = new Set();
  if (!start.title || !(start.steps || []).length) out.push("新手顺序缺标题或步骤");
  for (const [i, st] of (start.steps || []).entries()) {
    const at = `新手顺序第 ${i + 1} 步`;
    if ([st.lesson, st.goal, st.page].filter(Boolean).length !== 1) out.push(`${at}：lesson、goal、page 只能写一个`);
    if (st.lesson && A.get(st.lesson)?.category !== "tutorial") out.push(`${at}：课 ${st.lesson} 找不到或不是教程`);
    if (st.goal && !G.has(st.goal)) out.push(`${at}：方向 ${st.goal} 不存在`);
    if (!st.lesson && !/^s:[a-z0-9-]+$/.test(st.ref || "")) out.push(`${at}：不是课的步骤要写 ref（s:<名字>）`);
    if (!st.lesson && !st.title) out.push(`${at}：缺标题`);
    if (!st.why) out.push(`${at}：缺 why`);
    const r = st.lesson ? `a:${st.lesson}` : st.ref; if (R.has(r)) out.push(`${at}：和前面的步骤重复`); R.add(r);
  }
  return out;
}
function startHtml(start, goals) {
  const L = new Map(goals.flatMap(g => g.flat.filter(x => x.kind === "lesson").map(x => [x.href.slice(2, -5), { ...x, goal: g }])));
  const G = new Map(goals.map(g => [g.k, g]));
  const steps = start.steps.map(st => {
    if (st.lesson) { const l = L.get(st.lesson); return l && { ref: `a:${st.lesson}`, href: l.href, title: shortTitle(l.title), why: st.why, kind: l.goal.title, time: U.min(l.min), lesson: st.lesson }; }
    if (st.goal) { const g = G.get(st.goal); return g && { ref: st.ref, href: `l/${g.k}.html`, title: st.title, why: st.why, kind: U.goalKind(g.title), time: st.time }; }
    return { ref: st.ref, href: st.page, title: st.title, why: st.why, kind: st.kind || "", time: st.time };
  }).filter(Boolean);
  return `<section class="lr-start" id="start" data-start data-lessons="${steps.filter(x => x.lesson).map(x => esc(x.lesson)).join(" ")}">
    <div class="lr-start-h"><div><span class="lr-start-k">${U.newHere}</span><h2>${esc(start.title)}</h2><p>${esc(start.desc)}</p></div>
      <div class="lr-start-p"><div class="lr-bar"><b></b></div><span data-prog>${U.notStarted}</span></div></div>
    <ol class="lr-steps">${steps.map((x, i) => `<li data-ref="${esc(x.ref)}"><a href="${esc(x.href)}" data-start-ref="${esc(x.ref)}">
      <i>${i + 1}</i><small>${esc(x.kind)}${x.time ? ` · ${esc(x.time)}` : ""}</small><b>${esc(x.title)}</b><span>${esc(x.why)}</span><em class="lr-step-next">${U.next}</em></a></li>`).join("")}</ol>
  </section>`;
}

export function learnProblems(goals, { articles = [], groups = [], series = [] } = {}) {
  const A = new Map(articles.map(a => [a.slug, a])), out = [];
  const keys = new Set(goals.map(g => g.k)), seenK = new Set();
  const own = new Map();   // 课 slug → 它所在系列的方向
  for (const s of series) {
    if (!s.learn) out.push(`系列 ${s.k}: 缺 learn（要指向边做边学里的一个方向）`);
    else if (!keys.has(s.learn)) out.push(`系列 ${s.k}: learn「${s.learn}」不是边做边学里的方向`);
    for (const k of s.lessons || []) own.set(typeof k === "string" ? k : k.slug, s.learn);
  }
  const inGroup = new Map();
  for (const gr of groups) {
    if (!gr.k || !gr.title) out.push(`板块 ${gr.k || "?"}: 缺 k 或 title`);
    for (const k of gr.goals || []) {
      if (!keys.has(k)) out.push(`板块 ${gr.k}: 方向 ${k} 不存在`);
      if (inGroup.has(k)) out.push(`方向 ${k} 同时在板块 ${inGroup.get(k)} 和 ${gr.k} 里`);
      inGroup.set(k, gr.k);
    }
  }
  for (const g of goals) {
    if (!/^[a-z0-9-]+$/.test(g.k || "")) out.push(`${g.k}: 方向编号只能用小写字母、数字和短横线`);
    if (seenK.has(g.k)) out.push(`${g.k}: 方向编号重复`); seenK.add(g.k);
    if (groups.length && !inGroup.has(g.k)) out.push(`${g.k}: 没放进任何板块（learn.json 的 groups）`);
    for (const f of ["title", "goal", "who", "desc"]) if (!g[f]) out.push(`${g.k}: 缺 ${f}`);
    const seen = new Set();
    for (const s of g.stages || []) {
      if (!s.name) out.push(`${g.k}: 有一段没写名字`);
      for (const x of s.items || []) {
        const id = x.url || x.ref;
        if (seen.has(id)) out.push(`${g.k}: ${id} 重复`); seen.add(id);
        if (!x.why || x.why.length > 60) out.push(`${g.k}: ${id} 的 why 要写，且不超过 60 字`);
        if (x.url) {
          if (!/^https:\/\//.test(x.url)) out.push(`${g.k}: ${x.url} 要用 https`);
          if (!x.title || !x.by) out.push(`${g.k}: ${x.url} 缺 title 或 by`);
          if (!KINDS.includes(x.kind)) out.push(`${g.k}: ${x.url} 的 kind「${x.kind}」不在 KINDS 里`);
          if (!UI.zh.lang[x.lang]) out.push(`${g.k}: ${x.url} 的 lang 只能是 zh、en、zh-en`);
          if (x.do && x.do.length > 50) out.push(`${g.k}: ${x.url} 的 do 不超过 50 字`);
        } else {
          const [t, k] = String(x.ref || "").split(":"), a = t === "a" && A.get(k);
          if (!a) out.push(`${g.k}: ${x.ref} 找不到`);
          else if (!SITE_KINDS.has(a.category)) out.push(`${g.k}: ${x.ref} 是「${a.category}」，边做边学只收论文精读和教程，不收新闻`);
          else if (a.category === "tutorial" && own.get(k) === g.k) out.push(`${g.k}: ${x.ref} 是这个方向自己的系列课，已经自动排在最前面，stages 里不要再放`);
        }
      }
    }
  }
  return out;
}

const chips = g => g.stages.map(s => `<span>${esc(s.name)}</span>`).join("<i>→</i>");
const extIcon = `<span class="lr-ext" aria-hidden="true">↗</span>`;
const no = n => String(n).padStart(2, "0");
const counts = g => [g.nLessons ? U.nLes(g.nLessons) : "", g.nRes ? U.nRes(g.nRes) : ""].filter(Boolean).join(" · ");
const refs = g => esc(g.flat.map(x => x.key).join(" "));

export function listingHtml(goals, { groups = [], paperTracks = [], checked = "", glossary = 0, courses = 0, start = null, tree = "" } = {}) {
  const G = groupGoals(goals, groups);
  const nRes = goals.reduce((s, g) => s + g.nRes, 0), nLes = goals.reduce((s, g) => s + g.nLessons, 0);
  const series = goals.flatMap(g => g.course.map(s => ({ s, g })));
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<div class="lr wrap">
  <header class="lr-head">
    <div class="lr-eyebrow"><span>${U.eyebrow}</span><i></i><span>${U.stats(goals.length, nLes, nRes)}</span></div>
    <h1>${U.h1}</h1>
    <p class="lr-lede">${U.lede}</p>
    ${tree ? `<a class="sk-jump" href="#skills">${U.toTree}</a>` : ""}
  </header>
  ${glossary ? `<a class="lr-gl" href="glossary.html"><b>${U.gloss}</b><span>${U.glossDesc}</span><em>${U.glossN(glossary)}</em></a>` : ""}
  ${courses ? `<a class="lr-gl" href="courses.html"><b>在线课程</b><span>想跟一门完整的课？大学和公司办的免费好课，每门都写清楚先点哪里、怎么上</span><em>${courses} 门 →</em></a>` : ""}
  ${start?.steps?.length ? startHtml(start, goals) : ""}
  ${tree}
  <div class="lr-resume" data-resume hidden><span class="lr-resume-i" aria-hidden="true">★</span><div><b data-resume-t></b><small data-resume-s></small></div><a class="btn lr-next" data-resume-go href="#">${U.resume}</a></div>
  <nav class="lr-toc" aria-label="${U.tocAria}">${G.map(gr => `<div class="lr-toc-g">
    <a class="lr-toc-h" href="#g-${esc(gr.k)}"><b>${esc(gr.title)}</b>${gr.desc ? `<small>${esc(gr.desc)}</small>` : ""}</a>
    <ul>${gr.goals.map(g => `<li><a href="l/${esc(g.k)}.html" data-refs="${refs(g)}" data-lessons="${esc(g.lessons.map(l => l.key.slice(2)).join(" "))}"><i>${no(g.no)}</i><span>${esc(g.title)}</span><small>${counts(g)}</small><em class="lr-toc-ok" aria-label="${U.clearAria}"><b>${U.seal}</b></em></a></li>`).join("")}</ul>
  </div>`).join("")}</nav>
  ${G.map(gr => `<section class="lr-group" id="g-${esc(gr.k)}">
    <div class="lr-sec-h"><h2>${esc(gr.title)}</h2>${gr.desc ? `<p>${esc(gr.desc)}</p>` : ""}</div>
    <div class="lr-grid">${gr.goals.map(g => `<a class="lr-card" href="l/${esc(g.k)}.html" data-refs="${refs(g)}" data-lessons="${esc(g.lessons.map(l => l.key.slice(2)).join(" "))}">
      <div class="lr-card-top"><span class="lr-no">${no(g.no)}</span><small>${counts(g)}</small></div>
      ${g.nLessons ? `<span class="lr-seal" aria-hidden="true"><b>${U.seal}</b></span>` : ""}
      <h2>${esc(g.title)}</h2>
      <p>${esc(g.goal)}</p>
      ${g.nLessons ? `<div class="lr-course-tag"><b>${U.mainN(g.nLessons)}</b>${g.course.map(s => esc(s.title)).join(U.sep)}<span class="lr-card-stars" data-card-stars></span></div>` : ""}
      <div class="lr-chips">${chips(g)}</div>
      <div class="lr-prog"><span class="lr-bar"><b style="width:0"></b></span><small data-prog>${U.notStarted}</small></div>
    </a>`).join("")}</div>
  </section>`).join("")}
  ${series.length ? `<section class="lr-papers lr-shelf" id="courses">
    <div class="lr-sec-h"><h2>${U.courses}</h2><p>${U.coursesDesc}</p></div>
    <div class="lr-tracks">${series.map(({ s, g }) => `<a href="l/${esc(g.k)}.html#course"><b>${esc(s.title)}</b><small>${U.seriesMeta(s.n, esc(g.title))}</small></a>`).join("")}</div>
  </section>` : ""}
  ${paperTracks.length ? `<section class="lr-papers">
    <div class="lr-sec-h"><h2>${U.papers}</h2><p>${U.papersDesc(paperTracks.length)}</p></div>
    <div class="lr-tracks">${paperTracks.map(t => `<a href="papers.html#path-${esc(t.k)}"><b>${esc(U.trackName(t))}</b><small>${U.trackDone(t.done, t.n)}</small></a>`).join("")}</div>
  </section>` : ""}
  <p class="lr-foot">${checked ? U.checked(esc(checked)) : ""}${U.foot}</p>
</div>
<script defer src="{{BASE}}assets/learn.js"></script>${tree ? '\n<script defer src="{{BASE}}assets/skills.js"></script>' : ""}`;
}

/* 关卡地图里的课名去掉「做视频第 2 课：」这样的前缀，节点旁边已经写了第几关 */
export const shortTitle = t => String(t).replace(/^.{0,10}第\s*\d+\s*课[：:]\s*/, "").replace(/^[A-Za-z ,&-]{0,40}\blesson\s*\d+\s*[:：]\s*/i, "");
/* 路线左右摆动的位置：0 居中，正数往右，负数往左（CSS 里乘以振幅） */
const SWAY = [0, 1, 2, 1, 0, -1, -2, -1];

export function detailHtml(g, { goals, groups = [] }) {
  const G = groupGoals(goals, groups), gr = G.find(x => x.goals.some(y => y.k === g.k));
  const other = [...(gr ? gr.goals : []), ...goals].filter((x, i, arr) => x.k !== g.k && arr.findIndex(y => y.k === x.k) === i).slice(0, 3);
  const href = x => x.kind === "ext" ? esc(x.href) : `../${esc(x.href)}`;
  const first = g.flat[0];
  let step = 0, ch = 0;
  const chap = (kind, title, sub, id) => `<header class="qm-ch"${id ? ` id="${id}"` : ""}><span class="qm-ch-n">${U.chap(++ch, kind)}</span><h2>${title}</h2>${sub ? `<p>${sub}</p>` : ""}</header>`;
  const main = g.course.map((s, ci) => `${chap(U.main, esc(s.title), `${esc(s.desc)}`, ci ? `course-${esc(s.k)}` : "course")}
    <ol class="qm-path" data-path>${s.lessons.map((l, i) => { step++; return `<li class="qm-lv" data-ref="a:${esc(l.slug)}" data-slug="${esc(l.slug)}" style="--x:${SWAY[i % SWAY.length]}">
      <a class="qm-node" href="../${esc(l.href || `a/${l.slug}.html`)}" aria-label="${U.lvAria(l.n, esc(shortTitle(l.title)))}"><b>${l.n}</b><i class="qm-ok" aria-hidden="true">✓</i><span class="qm-flag" aria-hidden="true">${U.nextLv}</span></a>
      <a class="qm-card" href="../${esc(l.href || `a/${l.slug}.html`)}"><small>${U.lvMeta(l.n, l.min)}${l.zh ? ` · ${U.zhOnly}` : ""}</small><b>${esc(shortTitle(l.title))}</b><p>${esc(l.summary)}</p>
        <span class="qm-stars" data-stars><i title="${U.starR}">★</i><i title="${U.starQ}">★</i><i title="${U.starP}">★</i><em data-stars-t>${U.notStarted}</em></span></a>
    </li>`; }).join("")}
      <li class="qm-lv qm-seal-lv" data-seal style="--x:${SWAY[s.lessons.length % SWAY.length]}"><span class="qm-seal" aria-hidden="true"><b>${U.seal}</b></span>
        <div class="qm-card qm-card-seal"><small>${U.endTrack}</small><b data-seal-t>${U.sealT(s.n)}</b><p data-seal-p>${U.sealP(s.n * 3)}</p></div></li>
    </ol>
    ${(s.next || []).length ? `<p class="lt-next"><b>${U.comingNext}</b>${s.next.map(esc).join(" · ")}</p>` : ""}`).join("");
  const side = g.stages.map((st, si) => `<section class="qm-side" id="stage-${si + 1}">
    ${chap(g.nLessons ? U.side : U.stage, esc(st.name), "", "")}
    <ol class="qm-path qm-path-s" data-path>${st.items.map((x, i) => { step++; const ext = x.kind === "ext";
      return `<li class="qm-lv qm-res" data-ref="${esc(x.key)}" style="--x:${SWAY[(i + 2) % SWAY.length]}">
      <a class="qm-node" href="${href(x)}"${ext ? ' target="_blank" rel="noopener"' : ""} aria-label="${esc(x.title)}"><b>${step}</b><i class="qm-ok" aria-hidden="true">✓</i><span class="qm-flag" aria-hidden="true">${U.nextStop}</span></a>
      <a class="qm-card" href="${href(x)}"${ext ? ' target="_blank" rel="noopener"' : ""}><small><span class="lr-lab ${ext ? "lr-x" : "lr-site"}">${esc(x.label)}</span>${x.coi ? `<span class="lr-coi" title="${U.coiTitle}">${U.coiTag}</span>` : ""}</small><b>${esc(x.title)}${ext ? extIcon : ""}</b><p>${esc(x.why)}</p>${x.do ? `<p class="lr-do"><em>${U.practice}</em>${esc(x.do)}</p>` : ""}<small class="qm-meta">${esc(x.meta)}${x.proof ? ` · ${esc(x.proof)}` : ""}${x.paid ? ` · ${esc(x.paid)}` : ""}</small></a>
    </li>`; }).join("")}</ol>
  </section>`).join("");
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<article class="reader learn qm-page" id="reader" data-refs="${refs(g)}" data-goal="${esc(g.k)}">
  <a href="../learn.html" class="back"><svg class="i"><use href="#i-chev-l"/></svg>${U.allPaths}</a>
  <div class="tags"><span class="tag">${U.tagNo(no(g.no || 1))}${gr && gr.k !== "more" ? ` · ${esc(gr.title)}` : ""}</span><span class="muted">${counts(g)}</span></div>
  <h1>${esc(g.title)}</h1>
  <p class="lede">${esc(g.goal)}</p>
  <div class="lr-who"><b>${U.who}</b>${esc(g.who)}</div>
  <p class="body">${esc(g.desc)}</p>
  <div class="qm-hud" data-hud>
    <svg class="qm-ring" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="19"/><circle class="qm-ring-v" cx="22" cy="22" r="19" pathLength="100" stroke-dasharray="0 100"/></svg>
    <div class="qm-hud-t"><b data-hud-pct>0%</b><span>${g.nLessons ? `<em>${U.hudMain(g.nLessons)}</em><em>★ <i data-hud-star>0</i>/${g.nLessons * 3}</em>` : ""}${g.nRes ? `<em>${g.nLessons ? U.side : U.stage} <i data-hud-side>0</i>/${g.nRes}</em>` : ""}</span></div>
    <a class="btn lr-next qm-go" href="${href(first)}"${first.kind === "ext" ? ' target="_blank" rel="noopener"' : ""} data-next>${first.kind === "lesson" ? U.goLesson : U.goRes} →</a>
  </div>
  ${g.nLessons ? `<p class="qm-rule">${U.rule}</p>` : ""}
  <nav class="lr-in" aria-label="${U.inAria}">${g.course.map((s, ci) => `<a href="#${ci ? `course-${esc(s.k)}` : "course"}"><i>${U.inMain}</i>${esc(s.title)} · ${U.inN(s.n)}</a>`).join("")}${g.stages.map((st, si) => `<a href="#stage-${si + 1}"><i>${si + 1}</i>${esc(st.name)}</a>`).join("")}</nav>
  <div class="qm">${main}
  ${g.stages.length ? `<div class="lr-res-h" id="stages"><h2>${g.nLessons ? U.resH : U.resH0}</h2><p>${U.resP}</p></div>` : ""}
  ${side}</div>
  ${g.flat.some(x => x.coi) ? `<p class="lr-note">${U.coiNote}</p>` : ""}
  ${other.length ? `<div class="lr-more"><h3>${gr && gr.k !== "more" ? U.moreH : U.moreH0}</h3><div class="lr-grid">${other.map(o => `<a class="lr-card lr-card-s" href="${esc(o.k)}.html"><h2>${esc(o.title)}</h2><p>${esc(o.goal)}</p><div class="lr-chips">${chips(o)}</div></a>`).join("")}</div></div>` : ""}
</article>
<script defer src="{{BASE}}assets/learn.js"></script>`;
}

/* 论文精读页底部：这篇在哪个方向的资料里第几步，下一步是什么（可能是外部资料）。教程页用系列课导航，不走这里 */
export function learnNavHtml(ref, goals, { up = "../" } = {}) {
  const rows = goals.map(g => ({ g, i: g.path.findIndex(x => x.key === ref) })).filter(x => x.i >= 0);
  if (!rows.length) return "";
  const link = (x, dir) => {
    if (!x) return `<span class="pn-${dir} pn-none"></span>`;
    const ext = x.kind === "ext", h = ext ? esc(x.href) : `${up}${esc(x.href)}`;
    return `<a class="pn-${dir}" href="${h}"${ext ? ' target="_blank" rel="noopener"' : ""}><small>${dir === "prev" ? U.prev : U.nextStep}${ext ? ` · ${esc(x.label)}` : ""}</small><b>${esc(x.title)}</b></a>`;
  };
  return `<nav class="pathnav" aria-label="${U.eyebrow}">${rows.map(({ g, i }) => {
    const last = i === g.path.length - 1;
    return `<div class="pn"><div class="pn-h"><a href="${up}l/${esc(g.k)}.html"><span class="tr-n">${U.eyebrow}</span>${esc(g.title)}</a><small>${U.step(i + 1, g.path.length)}</small></div>
      <div class="pn-row">${link(g.path[i - 1], "prev")}${last ? `<a class="pn-next pn-end" href="${up}learn.html"><small>${U.doneGoal}</small><b>${U.pickNext}</b></a>` : link(g.path[i + 1], "next")}</div></div>`;
  }).join("")}</nav>`;
}

/* 旧地址的跳转页 */
export function redirectHtml(to, title, msg = "学用路线已改名「边做边学」", lang = "zh") {
  return `<!DOCTYPE html><html lang="${lang === "en" ? "en" : "zh-CN"}"><head><meta charset="utf-8"><title>${esc(title)}</title><meta name="robots" content="noindex"><link rel="canonical" href="${esc(to)}"><meta http-equiv="refresh" content="0; url=${esc(to)}"></head><body><p>${esc(msg)}${lang === "en" ? ". Redirecting to: " : "，正在跳转："}<a href="${esc(to)}">${esc(title)}</a></p></body></html>`;
}

/* 原来的教程总览 tutorials.html：带 #系列 的旧链接跳到对应方向页的课程区，其余跳到边做边学总览 */
export function tutorialsRedirectHtml(series, title) {
  const map = Object.fromEntries(series.filter(s => s.learn).map(s => [s.k, `l/${s.learn}.html#course`]));
  return `<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>${esc(title)}</title><meta name="robots" content="noindex"><link rel="canonical" href="learn.html">
<script>(function(){var m=${JSON.stringify(map).replace(/</g, "\\u003c")};location.replace(m[location.hash.slice(1)]||"learn.html")})();</script>
<noscript><meta http-equiv="refresh" content="0; url=learn.html"></noscript></head><body><p>教程已并入「边做边学」，正在跳转：<a href="learn.html">${esc(title)}</a></p></body></html>`;
}
