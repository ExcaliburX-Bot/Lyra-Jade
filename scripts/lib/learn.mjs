/* 边做边学：站上所有“学”的内容的唯一入口（content/learn.json + content/tutorials.json）。
   - 总览页 learn.html：先是“方向目录”（按板块分组的学习方向，一眼看全），再是每个方向的卡片、本站系列课和论文精读主线。
   - 方向页 l/<k>.html：最上面是本站课程（tutorials.json 里 learn 指向这个方向的系列，一课只教一件事），
     下面是分段排好的精选资料：官方文档和课程、开源教程和仓库、个人开发者的好教程，以及站上的论文精读（a:<slug>）。
   - 不收新闻和发布稿：a: 只能指向论文精读（paper）或教程（tutorial）；本方向自己的系列课已经排在最前面，stages 里不要再放。
   - 论文精读页底部有“在边做边学里第几步”的导航；教程页底部是系列课的上一课 / 下一课（见 tutorials.mjs）。
   原来的学用路线（routes.html、r/<k>.html）和教程总览（tutorials.html）都改成跳转页。只有中文版。
   学过哪样记在读者自己的浏览器里（localStorage「lj-read」），站内文章由 app.js 写入，外部资料在点开时由 learn.js 写入 */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";

export const KINDS = ["官方指南", "深度长文", "研究论文", "调研报告", "安全清单", "法规", "官方文档", "官方教程", "官方课程", "官方长文", "官方练习", "开源课程", "开源教程", "开源仓库", "开源书", "开源书配套代码", "开源指南", "大学课程", "课程", "短课", "免费教程站", "图解长文", "交互演示", "视频", "X 帖子"];
export const SITE_KINDS = new Set(["paper", "tutorial"]);   // a: 只能指向这两类，新闻不进边做边学
const LANG = { zh: "中文", en: "英文", "zh-en": "中英" };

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
export function resolveLearn(goals, { articles = [], minOf = () => 0, series = [] } = {}) {
  const A = new Map(articles.map(a => [a.slug, a]));
  return goals.map(g => {
    const stages = (g.stages || []).map(s => ({ ...s, items: (s.items || []).map(x => {
      if (x.url) return { ...x, kind: "ext", key: urlKey(x.url), href: x.url, label: x.kind, meta: [x.by, LANG[x.lang] || "", x.time].filter(Boolean).join(" · ") };
      const [t, k] = String(x.ref || "").split(":");
      const a = t === "a" && A.get(k);
      if (!a || !SITE_KINDS.has(a.category)) return { ...x, missing: true };
      return { ...x, kind: "site", key: `a:${k}`, href: `a/${k}.html`, title: a.title, label: a.category === "paper" ? "论文精读" : "教程", meta: `玲珑玉 · 约 ${minOf(a) || 5} 分钟` };
    }).filter(x => !x.missing) })).filter(s => s.items.length);
    const course = series.filter(s => s.learn === g.k && s.n);
    const lessons = course.flatMap(s => s.lessons.map(l => ({ kind: "lesson", key: `a:${l.slug}`, href: `a/${l.slug}.html`, title: l.title, why: l.summary, min: l.min, n: l.n, series: s.k })));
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
  if (rest.length) out.push({ k: "more", title: "更多方向", desc: "", goals: rest });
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
    if (st.lesson) { const l = L.get(st.lesson); return l && { ref: `a:${st.lesson}`, href: l.href, title: shortTitle(l.title), why: st.why, kind: l.goal.title, time: `约 ${l.min} 分钟`, lesson: st.lesson }; }
    if (st.goal) { const g = G.get(st.goal); return g && { ref: st.ref, href: `l/${g.k}.html`, title: st.title, why: st.why, kind: `方向 · ${g.title}`, time: st.time }; }
    return { ref: st.ref, href: st.page, title: st.title, why: st.why, kind: st.kind || "", time: st.time };
  }).filter(Boolean);
  return `<section class="lr-start" id="start" data-start data-lessons="${steps.filter(x => x.lesson).map(x => esc(x.lesson)).join(" ")}">
    <div class="lr-start-h"><div><span class="lr-start-k">第一次来？</span><h2>${esc(start.title)}</h2><p>${esc(start.desc)}</p></div>
      <div class="lr-start-p"><div class="lr-bar"><b></b></div><span data-prog>还没开始</span></div></div>
    <ol class="lr-steps">${steps.map((x, i) => `<li data-ref="${esc(x.ref)}"><a href="${esc(x.href)}" data-start-ref="${esc(x.ref)}">
      <i>${i + 1}</i><small>${esc(x.kind)}${x.time ? ` · ${esc(x.time)}` : ""}</small><b>${esc(x.title)}</b><span>${esc(x.why)}</span><em class="lr-step-next">下一步</em></a></li>`).join("")}</ol>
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
          if (!LANG[x.lang]) out.push(`${g.k}: ${x.url} 的 lang 只能是 zh、en、zh-en`);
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
const counts = g => [g.nLessons ? `${g.nLessons} 课` : "", g.nRes ? `${g.nRes} 份资料` : ""].filter(Boolean).join(" · ");
const refs = g => esc(g.flat.map(x => x.key).join(" "));

export function listingHtml(goals, { groups = [], paperTracks = [], checked = "", glossary = 0, start = null } = {}) {
  const G = groupGoals(goals, groups);
  const nRes = goals.reduce((s, g) => s + g.nRes, 0), nLes = goals.reduce((s, g) => s + g.nLessons, 0);
  const series = goals.flatMap(g => g.course.map(s => ({ s, g })));
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<div class="lr wrap">
  <header class="lr-head">
    <div class="lr-eyebrow"><span>边做边学</span><i></i><span>${goals.length} 个方向 · ${nLes} 课本站课程 · ${nRes} 份精选资料</span></div>
    <h1>想学什么？<em>挑一个方向</em>，照着学、跟着做。</h1>
    <p class="lr-lede">每个方向先是我们自己写的课：一课只教一件事，有练手和自测；再往下是一份份打开核对过的官方文档、开源教程和论文精读，从入门排到进阶。不放新闻。学过的会打勾，只记在你自己的浏览器里。</p>
  </header>
  ${glossary ? `<a class="lr-gl" href="glossary.html"><b>概念小词典</b><span>Token、上下文、MCP、蒙版……看不懂的词先来这里查，每个都告诉你在哪一课学透</span><em>${glossary} 个词 →</em></a>` : ""}
  ${start?.steps?.length ? startHtml(start, goals) : ""}
  <div class="lr-resume" data-resume hidden><span class="lr-resume-i" aria-hidden="true">★</span><div><b data-resume-t></b><small data-resume-s></small></div><a class="btn lr-next" data-resume-go href="#">继续闯关 →</a></div>
  <nav class="lr-toc" aria-label="学习方向目录">${G.map(gr => `<div class="lr-toc-g">
    <a class="lr-toc-h" href="#g-${esc(gr.k)}"><b>${esc(gr.title)}</b>${gr.desc ? `<small>${esc(gr.desc)}</small>` : ""}</a>
    <ul>${gr.goals.map(g => `<li><a href="l/${esc(g.k)}.html" data-refs="${refs(g)}" data-lessons="${esc(g.lessons.map(l => l.key.slice(2)).join(" "))}"><i>${no(g.no)}</i><span>${esc(g.title)}</span><small>${counts(g)}</small><em class="lr-toc-ok" aria-label="主线通关"><b>通关</b></em></a></li>`).join("")}</ul>
  </div>`).join("")}</nav>
  ${G.map(gr => `<section class="lr-group" id="g-${esc(gr.k)}">
    <div class="lr-sec-h"><h2>${esc(gr.title)}</h2>${gr.desc ? `<p>${esc(gr.desc)}</p>` : ""}</div>
    <div class="lr-grid">${gr.goals.map(g => `<a class="lr-card" href="l/${esc(g.k)}.html" data-refs="${refs(g)}" data-lessons="${esc(g.lessons.map(l => l.key.slice(2)).join(" "))}">
      <div class="lr-card-top"><span class="lr-no">${no(g.no)}</span><small>${counts(g)}</small></div>
      ${g.nLessons ? `<span class="lr-seal" aria-hidden="true"><b>通关</b></span>` : ""}
      <h2>${esc(g.title)}</h2>
      <p>${esc(g.goal)}</p>
      ${g.nLessons ? `<div class="lr-course-tag"><b>主线 ${g.nLessons} 关</b>${g.course.map(s => esc(s.title)).join("、")}<span class="lr-card-stars" data-card-stars></span></div>` : ""}
      <div class="lr-chips">${chips(g)}</div>
      <div class="lr-prog"><span class="lr-bar"><b style="width:0"></b></span><small data-prog>还没开始</small></div>
    </a>`).join("")}</div>
  </section>`).join("")}
  ${series.length ? `<section class="lr-papers lr-shelf" id="courses">
    <div class="lr-sec-h"><h2>本站系列课</h2><p>我们自己写的课，一课只教一件事，每套都放在对应方向的最前面。</p></div>
    <div class="lr-tracks">${series.map(({ s, g }) => `<a href="l/${esc(g.k)}.html#course"><b>${esc(s.title)}</b><small>${s.n} 课 · ${esc(g.title)}</small></a>`).join("")}</div>
  </section>` : ""}
  ${paperTracks.length ? `<section class="lr-papers">
    <div class="lr-sec-h"><h2>只想读懂原理？</h2><p>论文精读按 ${paperTracks.length} 条主线排好了顺序，从词向量一路读到推理模型。</p></div>
    <div class="lr-tracks">${paperTracks.map(t => `<a href="papers.html#path-${esc(t.k)}"><b>${esc(t.zh)}</b><small>${t.done} / ${t.n} 篇已精读</small></a>`).join("")}</div>
  </section>` : ""}
  <p class="lr-foot">${checked ? `资料最近一次逐条核对：${esc(checked)}。` : ""}链接失效或者你有更好的资料，欢迎<a href="about.html#corrections">告诉我们</a>。</p>
</div>
<script defer src="{{BASE}}assets/learn.js"></script>`;
}

/* 关卡地图里的课名去掉「做视频第 2 课：」这样的前缀，节点旁边已经写了第几关 */
export const shortTitle = t => String(t).replace(/^.{0,10}第\s*\d+\s*课[：:]\s*/, "");
/* 路线左右摆动的位置：0 居中，正数往右，负数往左（CSS 里乘以振幅） */
const SWAY = [0, 1, 2, 1, 0, -1, -2, -1];

export function detailHtml(g, { goals, groups = [] }) {
  const G = groupGoals(goals, groups), gr = G.find(x => x.goals.some(y => y.k === g.k));
  const other = [...(gr ? gr.goals : []), ...goals].filter((x, i, arr) => x.k !== g.k && arr.findIndex(y => y.k === x.k) === i).slice(0, 3);
  const href = x => x.kind === "ext" ? esc(x.href) : `../${esc(x.href)}`;
  const first = g.flat[0];
  let step = 0, ch = 0;
  const chap = (kind, title, sub, id) => `<header class="qm-ch"${id ? ` id="${id}"` : ""}><span class="qm-ch-n">第 ${++ch} 章 · ${kind}</span><h2>${title}</h2>${sub ? `<p>${sub}</p>` : ""}</header>`;
  const main = g.course.map((s, ci) => `${chap("主线", esc(s.title), `${esc(s.desc)}`, ci ? `course-${esc(s.k)}` : "course")}
    <ol class="qm-path" data-path>${s.lessons.map((l, i) => { step++; return `<li class="qm-lv" data-ref="a:${esc(l.slug)}" data-slug="${esc(l.slug)}" style="--x:${SWAY[i % SWAY.length]}">
      <a class="qm-node" href="../a/${esc(l.slug)}.html" aria-label="第 ${l.n} 关：${esc(shortTitle(l.title))}"><b>${l.n}</b><i class="qm-ok" aria-hidden="true">✓</i><span class="qm-flag" aria-hidden="true">下一关</span></a>
      <a class="qm-card" href="../a/${esc(l.slug)}.html"><small>第 ${l.n} 关 · 约 ${l.min} 分钟</small><b>${esc(shortTitle(l.title))}</b><p>${esc(l.summary)}</p>
        <span class="qm-stars" data-stars><i title="读完">★</i><i title="自测全对">★</i><i title="练手打卡">★</i><em data-stars-t>还没开始</em></span></a>
    </li>`; }).join("")}
      <li class="qm-lv qm-seal-lv" data-seal style="--x:${SWAY[s.lessons.length % SWAY.length]}"><span class="qm-seal" aria-hidden="true"><b>通关</b></span>
        <div class="qm-card qm-card-seal"><small>主线终点</small><b data-seal-t>读完全部 ${s.n} 关，盖上通关印章</b><p data-seal-p>集齐 ${s.n * 3} 颗星就是满星通关。</p></div></li>
    </ol>
    ${(s.next || []).length ? `<p class="lt-next"><b>接下来写</b>${s.next.map(esc).join(" · ")}</p>` : ""}`).join("");
  const side = g.stages.map((st, si) => `<section class="qm-side" id="stage-${si + 1}">
    ${chap(g.nLessons ? "支线" : "关卡", esc(st.name), "", "")}
    <ol class="qm-path qm-path-s" data-path>${st.items.map((x, i) => { step++; const ext = x.kind === "ext";
      return `<li class="qm-lv qm-res" data-ref="${esc(x.key)}" style="--x:${SWAY[(i + 2) % SWAY.length]}">
      <a class="qm-node" href="${href(x)}"${ext ? ' target="_blank" rel="noopener"' : ""} aria-label="${esc(x.title)}"><b>${step}</b><i class="qm-ok" aria-hidden="true">✓</i><span class="qm-flag" aria-hidden="true">下一站</span></a>
      <a class="qm-card" href="${href(x)}"${ext ? ' target="_blank" rel="noopener"' : ""}><small><span class="lr-lab ${ext ? "lr-x" : "lr-site"}">${esc(x.label)}</span>${x.coi ? `<span class="lr-coi" title="这份资料出自 Anthropic，本页由 Anthropic 的 Claude 参与整理">Anthropic 出品</span>` : ""}</small><b>${esc(x.title)}${ext ? extIcon : ""}</b><p>${esc(x.why)}</p>${x.do ? `<p class="lr-do"><em>练手</em>${esc(x.do)}</p>` : ""}<small class="qm-meta">${esc(x.meta)}${x.proof ? ` · ${esc(x.proof)}` : ""}${x.paid ? ` · ${esc(x.paid)}` : ""}</small></a>
    </li>`; }).join("")}</ol>
  </section>`).join("");
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<article class="reader learn qm-page" id="reader" data-refs="${refs(g)}" data-goal="${esc(g.k)}">
  <a href="../learn.html" class="back"><svg class="i"><use href="#i-chev-l"/></svg>全部方向</a>
  <div class="tags"><span class="tag">边做边学 ${no(g.no || 1)}${gr && gr.k !== "more" ? ` · ${esc(gr.title)}` : ""}</span><span class="muted">${counts(g)}</span></div>
  <h1>${esc(g.title)}</h1>
  <p class="lede">${esc(g.goal)}</p>
  <div class="lr-who"><b>适合</b>${esc(g.who)}</div>
  <p class="body">${esc(g.desc)}</p>
  <div class="qm-hud" data-hud>
    <svg class="qm-ring" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="19"/><circle class="qm-ring-v" cx="22" cy="22" r="19" pathLength="100" stroke-dasharray="0 100"/></svg>
    <div class="qm-hud-t"><b data-hud-pct>0%</b><span>${g.nLessons ? `<em>主线 <i data-hud-main>0</i>/${g.nLessons} 关</em><em>★ <i data-hud-star>0</i>/${g.nLessons * 3}</em>` : ""}${g.nRes ? `<em>${g.nLessons ? "支线" : "关卡"} <i data-hud-side>0</i>/${g.nRes}</em>` : ""}</span></div>
    <a class="btn lr-next qm-go" href="${href(first)}"${first.kind === "ext" ? ' target="_blank" rel="noopener"' : ""} data-next>${first.kind === "lesson" ? "开始闯关：第 1 关" : "从第一站开始"} →</a>
  </div>
  ${g.nLessons ? `<p class="qm-rule"><b>怎么拿星</b>每一关三颗星：<span>★ 读到课末尾</span><span>★ 自测题全部答对</span><span>★ 做完练手点“打卡”</span>。关卡不上锁，想先看哪关都行；进度只记在你自己的浏览器里。</p>` : ""}
  <nav class="lr-in" aria-label="本页目录">${g.course.map((s, ci) => `<a href="#${ci ? `course-${esc(s.k)}` : "course"}"><i>主</i>${esc(s.title)} · ${s.n} 关</a>`).join("")}${g.stages.map((st, si) => `<a href="#stage-${si + 1}"><i>${si + 1}</i>${esc(st.name)}</a>`).join("")}</nav>
  <div class="qm">${main}
  ${g.stages.length ? `<div class="lr-res-h" id="stages"><h2>${g.nLessons ? "支线：学完主线，接着看这些" : "照着这些资料一站站学"}</h2><p>按顺序从入门排到进阶，每份都是我们打开看过的。点开过的会点亮。</p></div>` : ""}
  ${side}</div>
  ${g.flat.some(x => x.coi) ? `<p class="lr-note">利益相关说明：标「Anthropic 出品」的资料出自 Anthropic；本页由 Anthropic 的 Claude 参与整理。这些资料是因为对这个方向确实有用才收进来，同一段里也尽量放了别家或开源的资料。</p>` : ""}
  ${other.length ? `<div class="lr-more"><h3>${gr && gr.k !== "more" ? `同一板块和其他方向` : "其他方向"}</h3><div class="lr-grid">${other.map(o => `<a class="lr-card lr-card-s" href="${esc(o.k)}.html"><h2>${esc(o.title)}</h2><p>${esc(o.goal)}</p><div class="lr-chips">${chips(o)}</div></a>`).join("")}</div></div>` : ""}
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
    return `<a class="pn-${dir}" href="${h}"${ext ? ' target="_blank" rel="noopener"' : ""}><small>${dir === "prev" ? "← 上一步" : "下一步 →"}${ext ? ` · ${esc(x.label)}` : ""}</small><b>${esc(x.title)}</b></a>`;
  };
  return `<nav class="pathnav" aria-label="边做边学">${rows.map(({ g, i }) => {
    const last = i === g.path.length - 1;
    return `<div class="pn"><div class="pn-h"><a href="${up}l/${esc(g.k)}.html"><span class="tr-n">边做边学</span>${esc(g.title)}</a><small>第 ${i + 1} / ${g.path.length} 步</small></div>
      <div class="pn-row">${link(g.path[i - 1], "prev")}${last ? `<a class="pn-next pn-end" href="${up}learn.html"><small>这个方向学完了</small><b>挑下一个方向 →</b></a>` : link(g.path[i + 1], "next")}</div></div>`;
  }).join("")}</nav>`;
}

/* 旧地址的跳转页 */
export function redirectHtml(to, title, msg = "学用路线已改名「边做边学」") {
  return `<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>${esc(title)}</title><meta name="robots" content="noindex"><link rel="canonical" href="${esc(to)}"><meta http-equiv="refresh" content="0; url=${esc(to)}"></head><body><p>${esc(msg)}，正在跳转：<a href="${esc(to)}">${esc(title)}</a></p></body></html>`;
}

/* 原来的教程总览 tutorials.html：带 #系列 的旧链接跳到对应方向页的课程区，其余跳到边做边学总览 */
export function tutorialsRedirectHtml(series, title) {
  const map = Object.fromEntries(series.filter(s => s.learn).map(s => [s.k, `l/${s.learn}.html#course`]));
  return `<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>${esc(title)}</title><meta name="robots" content="noindex"><link rel="canonical" href="learn.html">
<script>(function(){var m=${JSON.stringify(map).replace(/</g, "\\u003c")};location.replace(m[location.hash.slice(1)]||"learn.html")})();</script>
<noscript><meta http-equiv="refresh" content="0; url=learn.html"></noscript></head><body><p>教程已并入「边做边学」，正在跳转：<a href="learn.html">${esc(title)}</a></p></body></html>`;
}
