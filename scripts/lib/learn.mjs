/* 边做边学：按「你想做什么」（做图、做视频、写代码……）排的学习路径（content/learn.json）。
   每个目标分几段，每段几样资料，按顺序学。资料是外部的官方文档和课程、开源教程和仓库、个人开发者写的好教程，
   以及站上的论文精读和教程（a:<slug>）。不收新闻和发布稿：a: 只能指向论文精读（paper）或教程（tutorial）。
   生成总览页（learn.html）、每个目标的页面（l/<k>.html），以及论文精读、教程页底部的「在边做边学里」导航。
   原来的学用路线（routes.html、r/<k>.html）改成跳转页，见 OLD_ROUTES。只有中文版。
   学过哪样记在读者自己的浏览器里（localStorage「lj-read」），站内文章由 app.js 写入，外部资料在点开时由 learn.js 写入 */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";

export const KINDS = ["官方指南", "官方文档", "官方教程", "官方课程", "官方长文", "官方练习", "开源课程", "开源教程", "开源仓库", "开源书", "开源书配套代码", "开源指南", "大学课程", "课程", "短课", "免费教程站", "图解长文", "交互演示", "视频", "X 帖子"];
export const SITE_KINDS = new Set(["paper", "tutorial"]);   // a: 只能指向这两类，新闻不进边做边学
const LANG = { zh: "中文", en: "英文", "zh-en": "中英" };

/* 原来学用路线的路线 → 现在的目标；找不到对应的跳到总览 */
export const OLD_ROUTES = { "coding-agents": "coding", "agent-tools": "agent", "local-models": "local", "create-media": "image", "read-benchmarks": "llm-basics", "ai-for-science": "" };

export function loadLearn(file) {
  if (!fs.existsSync(file)) return { goals: [], checked: "" };
  try { const j = JSON.parse(fs.readFileSync(file, "utf8")); return { goals: j.goals || [], checked: j.checked || "" }; } catch { return { goals: [], checked: "" }; }
}

/* 外部资料的稳定编号：读者点开过就记 u:<编号> */
export const urlKey = u => { let h = 5381; for (const c of String(u)) h = ((h * 33) ^ c.codePointAt(0)) >>> 0; return "u:" + h.toString(36); };

/* 把条目变成能显示的样子；站内文章找不到或不是论文精读 / 教程的，标 missing，页面上跳过，校验里报出来 */
export function resolveLearn(goals, { articles = [], minOf = () => 0 } = {}) {
  const A = new Map(articles.map(a => [a.slug, a]));
  return goals.map(g => {
    const stages = (g.stages || []).map(s => ({ ...s, items: (s.items || []).map(x => {
      if (x.url) return { ...x, kind: "ext", key: urlKey(x.url), href: x.url, label: x.kind, meta: [x.by, LANG[x.lang] || "", x.time].filter(Boolean).join(" · ") };
      const [t, k] = String(x.ref || "").split(":");
      const a = t === "a" && A.get(k);
      if (!a || !SITE_KINDS.has(a.category)) return { ...x, missing: true };
      return { ...x, kind: "site", key: `a:${k}`, href: `a/${k}.html`, title: a.title, label: a.category === "paper" ? "论文精读" : "教程", meta: `玲珑玉 · 约 ${minOf(a) || 5} 分钟` };
    }).filter(x => !x.missing) })).filter(s => s.items.length);
    const flat = stages.flatMap(s => s.items);
    return { ...g, stages, flat, n: flat.length };
  }).filter(g => g.n);
}

/* 校验：返回问题清单（给构建警告和测试用） */
export function learnProblems(goals, { articles = [] } = {}) {
  const A = new Map(articles.map(a => [a.slug, a])), out = [];
  const keys = new Set();
  for (const g of goals) {
    if (!/^[a-z0-9-]+$/.test(g.k || "")) out.push(`${g.k}: 目标编号只能用小写字母、数字和短横线`);
    if (keys.has(g.k)) out.push(`${g.k}: 目标编号重复`); keys.add(g.k);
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
        }
      }
    }
  }
  return out;
}

const chips = g => g.stages.map(s => `<span>${esc(s.name)}</span>`).join("<i>→</i>");
const extIcon = `<span class="lr-ext" aria-hidden="true">↗</span>`;

export function listingHtml(goals, { paperTracks = [], checked = "" } = {}) {
  const ext = goals.reduce((s, g) => s + g.flat.filter(x => x.kind === "ext").length, 0);
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<div class="lr wrap">
  <header class="lr-head">
    <div class="lr-eyebrow"><span>边做边学</span><i></i><span>${goals.length} 个目标 · ${ext} 份精选资料</span></div>
    <h1>你想做什么？<em>挑一个</em>，照着学、跟着做。</h1>
    <p class="lr-lede">每个目标从入门排到进阶。资料都是我们一份份打开看过的：官方文档和课程、开源教程、个人开发者写的好教程，再配上站上的论文精读。不放新闻。大多数资料附了一个练手任务，学完就动手做一遍。学过的会在这里打勾，只记在你自己的浏览器里。</p>
  </header>
  <div class="lr-grid">${goals.map((g, i) => `<a class="lr-card" href="l/${esc(g.k)}.html" data-refs="${esc(g.flat.map(x => x.key).join(" "))}">
    <div class="lr-card-top"><span class="lr-no">${String(i + 1).padStart(2, "0")}</span><small>${g.n} 份</small></div>
    <h2>${esc(g.title)}</h2>
    <p>${esc(g.goal)}</p>
    <div class="lr-chips">${chips(g)}</div>
    <div class="lr-prog"><span class="lr-bar"><b style="width:0"></b></span><small data-prog>还没开始</small></div>
  </a>`).join("")}</div>
  ${paperTracks.length ? `<section class="lr-papers">
    <div class="lr-sec-h"><h2>只想读懂原理？</h2><p>论文精读按 ${paperTracks.length} 条主线排好了顺序，从词向量一路读到推理模型。</p></div>
    <div class="lr-tracks">${paperTracks.map(t => `<a href="papers.html#path-${esc(t.k)}"><b>${esc(t.zh)}</b><small>${t.done} / ${t.n} 篇已精读</small></a>`).join("")}</div>
  </section>` : ""}
  <p class="lr-foot">${checked ? `资料最近一次逐条核对：${esc(checked)}。` : ""}链接失效或者你有更好的资料，欢迎<a href="about.html#corrections">告诉我们</a>。</p>
</div>
<script defer src="{{BASE}}assets/learn.js"></script>`;
}

export function detailHtml(g, { goals }) {
  const i = goals.findIndex(x => x.k === g.k), other = goals.filter(x => x.k !== g.k).slice(0, 3);
  let n = 0;
  const href = x => x.kind === "ext" ? esc(x.href) : `../${esc(x.href)}`;
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<article class="reader learn" id="reader" data-refs="${esc(g.flat.map(x => x.key).join(" "))}">
  <a href="../learn.html" class="back"><svg class="i"><use href="#i-chev-l"/></svg>全部目标</a>
  <div class="tags"><span class="tag">边做边学 ${String(i + 1).padStart(2, "0")}</span><span class="muted">${g.n} 份资料 · 分 ${g.stages.length} 段</span></div>
  <h1>${esc(g.title)}</h1>
  <p class="lede">${esc(g.goal)}</p>
  <div class="lr-who"><b>适合</b>${esc(g.who)}</div>
  <p class="body">${esc(g.desc)}</p>
  <div class="lr-go"><a class="btn lr-next" href="${href(g.flat[0])}"${g.flat[0].kind === "ext" ? ' target="_blank" rel="noopener"' : ""} data-next>从第一份开始 →</a><span class="lr-prog"><span class="lr-bar"><b style="width:0"></b></span><small data-prog>还没开始</small></span></div>
  ${g.stages.map((s, si) => `<section class="lr-stage">
    <h2><span>${si + 1}</span>${esc(s.name)}</h2>
    <ol>${s.items.map(x => { n++; const ext = x.kind === "ext";
      return `<li data-ref="${esc(x.key)}"><a href="${href(x)}"${ext ? ' target="_blank" rel="noopener"' : ""}>
      <i class="lr-n">${n}</i>
      <div><span class="lr-lab ${ext ? "lr-x" : "lr-site"}">${esc(x.label)}</span>${x.coi ? `<span class="lr-coi" title="这份资料出自 Anthropic，本页由 Anthropic 的 Claude 参与整理">Anthropic 出品</span>` : ""}<b>${esc(x.title)}${ext ? extIcon : ""}</b><p>${esc(x.why)}</p>${x.do ? `<p class="lr-do"><em>练手</em>${esc(x.do)}</p>` : ""}<small>${esc(x.meta)}${x.proof ? ` · ${esc(x.proof)}` : ""}${x.paid ? ` · ${esc(x.paid)}` : ""}</small></div>
      <em class="lr-done" aria-label="看过">✓</em></a></li>`; }).join("")}</ol>
  </section>`).join("")}
  ${g.flat.some(x => x.coi) ? `<p class="lr-note">利益相关说明：标「Anthropic 出品」的资料出自 Anthropic；本页由 Anthropic 的 Claude 参与整理。这些资料是因为对这个目标确实有用才收进来，同一段里也尽量放了别家或开源的资料。</p>` : ""}
  ${other.length ? `<div class="lr-more"><h3>其他目标</h3><div class="lr-grid">${other.map(o => `<a class="lr-card lr-card-s" href="${esc(o.k)}.html"><h2>${esc(o.title)}</h2><p>${esc(o.goal)}</p><div class="lr-chips">${chips(o)}</div></a>`).join("")}</div></div>` : ""}
</article>
<script defer src="{{BASE}}assets/learn.js"></script>`;
}

/* 论文精读、教程页底部：这篇在哪个目标里第几步，下一步是什么（可能是外部资料） */
export function learnNavHtml(ref, goals, { up = "../" } = {}) {
  const rows = goals.map(g => ({ g, i: g.flat.findIndex(x => x.key === ref) })).filter(x => x.i >= 0);
  if (!rows.length) return "";
  const link = (x, dir) => {
    if (!x) return `<span class="pn-${dir} pn-none"></span>`;
    const ext = x.kind === "ext", h = ext ? esc(x.href) : `${up}${esc(x.href)}`;
    return `<a class="pn-${dir}" href="${h}"${ext ? ' target="_blank" rel="noopener"' : ""}><small>${dir === "prev" ? "← 上一步" : "下一步 →"}${ext ? ` · ${esc(x.label)}` : ""}</small><b>${esc(x.title)}</b></a>`;
  };
  return `<nav class="pathnav" aria-label="边做边学">${rows.map(({ g, i }) => {
    const last = i === g.flat.length - 1;
    return `<div class="pn"><div class="pn-h"><a href="${up}l/${esc(g.k)}.html"><span class="tr-n">边做边学</span>${esc(g.title)}</a><small>第 ${i + 1} / ${g.flat.length} 步</small></div>
      <div class="pn-row">${link(g.flat[i - 1], "prev")}${last ? `<a class="pn-next pn-end" href="${up}learn.html"><small>这个目标学完了</small><b>挑下一个目标 →</b></a>` : link(g.flat[i + 1], "next")}</div></div>`;
  }).join("")}</nav>`;
}

/* 旧地址的跳转页 */
export function redirectHtml(to, title) {
  return `<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>${esc(title)}</title><meta name="robots" content="noindex"><link rel="canonical" href="${esc(to)}"><meta http-equiv="refresh" content="0; url=${esc(to)}"></head><body><p>学用路线已改名「边做边学」，正在跳转：<a href="${esc(to)}">${esc(title)}</a></p></body></html>`;
}
