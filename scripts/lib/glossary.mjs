/* 概念小词典（content/glossary.json，由 tools/glossary/mk_glossary.py 生成）：边做边学里的一页 glossary.html。
   - 每个词：一句话、讲清楚、打个比方、在哪一课 / 哪篇论文精读里学透、相关的词。页面上可以搜索，每个词有锚点 #t-<k>。
   - 课程和论文精读（中文版）正文里，每个词第一次出现时自动链到词典（见 components.js 的 glink），悬停显示一句话。
   - 只有中文版。 */
import fs from "node:fs";
import { esc, figure } from "../../site/assets/components.js";

export function loadGlossary(file) {
  const empty = { groups: [], terms: [] };
  if (!fs.existsSync(file)) return empty;
  try { const j = JSON.parse(fs.readFileSync(file, "utf8")); return { groups: j.groups || [], terms: j.terms || [] }; } catch { return empty; }
}

/* 校验：编号唯一、字段齐、分组存在、相关词存在、课和论文精读都已发布且类别对 */
export function glossaryProblems(g, { articles = [] } = {}) {
  const out = [], A = new Map(articles.map(a => [a.slug, a])), K = new Set(), G = new Set(g.groups.map(x => x.k));
  for (const t of g.terms) {
    if (!/^[a-z0-9-]+$/.test(t.k || "")) out.push(`${t.k}: 编号只能用小写字母、数字和短横线`);
    if (K.has(t.k)) out.push(`${t.k}: 编号重复`); K.add(t.k);
    for (const f of ["term", "short", "text"]) if (!t[f]) out.push(`${t.k}: 缺 ${f}`);
    const cjk = /[\u4e00-\u9fff]/.test(t.short || ""), lim = cjk ? 40 : 110;   /* 英文版放宽 */
    if ((t.short || "").length > lim) out.push(`${t.k}: 一句话（short）超过 ${lim} 字`);
    if (!G.has(t.g)) out.push(`${t.k}: 分组 ${t.g} 不存在`);
    if (t.lab && (t.lab.type !== "lab" || !["ctx", "passk", "scope", "temp"].includes(t.lab.kind))) out.push(`${t.k}: 互动小工坊的 kind 不对`);
    for (const s of t.lessons || []) if (A.get(s)?.category !== "tutorial") out.push(`${t.k}: 课 ${s} 找不到或不是教程`);
    for (const s of t.papers || []) if (A.get(s)?.category !== "paper") out.push(`${t.k}: 论文精读 ${s} 找不到或不是论文精读`);
  }
  for (const t of g.terms) for (const s of t.see || []) if (!K.has(s)) out.push(`${t.k}: 相关词 ${s} 不存在`);
  return out;
}

/* 正文自动加链接用的规则：拉丁字母写法前后不能紧挨字母数字（RAG 不匹配 STORAGE） */
const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
export function glossLinker(g, { href = "../glossary.html", max = 12 } = {}) {
  const list = g.terms.filter(t => t.match?.length).map(t => ({
    k: t.k, short: t.short,
    re: new RegExp(t.match.map(m => /^[\x00-\x7f]+$/.test(m) ? `(?<![A-Za-z0-9])${reEsc(esc(m))}(?![A-Za-z0-9])` : reEsc(esc(m))).join("|"))
  }));
  return { href, max, list };
}

const shortTitle = t => String(t).replace(/^.{0,10}第\s*\d+\s*课[：:]\s*/, "").replace(/^精读《([^》]+)》.*$/, "《$1》").replace(/^[A-Za-z ,&-]{0,40}\blesson\s*\d+\s*[:：]\s*/i, "");
const GT = {
  zh: { plain: "打个比方", les: "在这几课学", pap: "论文精读", see: "相关", home: "边做边学", eyebrow: n => `概念小词典 · ${n} 个词`, h1: "看不懂的词，<em>先来这里查</em>。",
    lede: "每个词先用一句话说清是什么，再讲为什么要懂它、打个比方，最后告诉你在哪一课、哪篇论文精读里能学透。课程和论文精读里这些词第一次出现时，都会链到这里。",
    ph: "搜一个词，比如 上下文、MCP、蒙版", aria: "搜索概念", navAria: "分组", empty: "没找到这个词。想让我们加上，可以<a href=\"about.html#corrections\">告诉我们</a>。",
    foot: "定义是本站自己写的通用说法；具体数字和细节以对应的课、论文精读和官方文档为准。说得不对或者想加词，欢迎<a href=\"about.html#corrections\">告诉我们</a>。", zh: "" },
  en: { plain: "Think of it as", les: "Lessons", pap: "Paper deep dives", see: "Related", home: "Learn by doing", eyebrow: n => `Glossary · ${n} terms`, h1: "Stuck on a term? <em>Look it up here</em>.",
    lede: "Each term gets one plain sentence, then why it matters and an everyday comparison, then the lessons and paper deep dives that teach it properly. Lessons and deep dives link here the first time a term appears.",
    ph: "Search a term, e.g. context, MCP, mask", aria: "Search terms", navAria: "Sections", empty: "No match. If you'd like us to add it, <a href=\"about.html#corrections\">let us know</a>.",
    foot: "These are our own plain-language definitions; for exact numbers and details, the lessons, deep dives and official docs take precedence. Spot a mistake or want a term added? <a href=\"about.html#corrections\">Let us know</a>.", zh: "In Chinese" }
};

export function glossaryHtml(g, { articles = [], lang = "zh", hrefOf = k => `a/${k}.html` } = {}) {
  const A = new Map(articles.map(a => [a.slug, a])), T = new Map(g.terms.map(t => [t.k, t])), X = GT[lang] || GT.zh;
  const link = s => { const a = A.get(s); return a ? `<a href="${esc(hrefOf(s))}">${esc(shortTitle(a.title))}${a._zh && X.zh ? ` <small>(${X.zh})</small>` : ""}</a>` : ""; };
  const groups = g.groups.map(gr => ({ ...gr, terms: g.terms.filter(t => t.g === gr.k) })).filter(gr => gr.terms.length);
  const term = t => {
    const les = (t.lessons || []).map(link).filter(Boolean), pap = (t.papers || []).map(link).filter(Boolean);
    const see = (t.see || []).map(k => T.get(k)).filter(Boolean);
    const words = [t.term, t.en, ...(t.match || []), t.short].join(" ").toLowerCase();
    return `<article class="gl-t" id="t-${esc(t.k)}" data-s="${esc(words)}">
      <h3><a href="#t-${esc(t.k)}">${esc(t.term)}</a>${t.en ? `<small>${esc(t.en)}</small>` : ""}</h3>
      <p class="gl-short">${esc(t.short)}</p>
      <p class="gl-text">${esc(t.text)}</p>
      ${t.plain ? `<p class="gl-plain"><b>${X.plain}</b>${esc(t.plain)}</p>` : ""}
      ${t.lab ? figure(t.lab) : ""}
      ${les.length || pap.length ? `<dl class="gl-where">${les.length ? `<div><dt>${X.les}</dt><dd>${les.join("")}</dd></div>` : ""}${pap.length ? `<div><dt>${X.pap}</dt><dd>${pap.join("")}</dd></div>` : ""}</dl>` : ""}
      ${see.length ? `<div class="gl-see"><span>${X.see}</span>${see.map(s => `<a href="#t-${esc(s.k)}">${esc(s.term)}</a>`).join("")}</div>` : ""}
    </article>`;
  };
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<div class="lr wrap gl">
  <header class="lr-head">
    <div class="lr-eyebrow"><span><a href="learn.html">${X.home}</a></span><i></i><span>${X.eyebrow(g.terms.length)}</span></div>
    <h1>${X.h1}</h1>
    <p class="lr-lede">${X.lede}</p>
  </header>
  <div class="gl-bar">
    <label class="gl-q"><svg class="i" aria-hidden="true"><use href="#i-search"/></svg><input type="search" id="gl-q" placeholder="${X.ph}" aria-label="${X.aria}" autocomplete="off"></label>
    <nav class="gl-nav" aria-label="${X.navAria}">${groups.map(gr => `<a href="#gg-${esc(gr.k)}">${esc(gr.title)}<small>${gr.terms.length}</small></a>`).join("")}</nav>
  </div>
  <p class="gl-empty" hidden>${X.empty}</p>
  ${groups.map(gr => `<section class="gl-g" id="gg-${esc(gr.k)}">
    <div class="lr-sec-h"><h2>${esc(gr.title)}</h2>${gr.desc ? `<p>${esc(gr.desc)}</p>` : ""}</div>
    <div class="gl-list">${gr.terms.map(term).join("")}</div>
  </section>`).join("")}
  <p class="lr-foot">${X.foot}</p>
</div>
<script>(function(){var q=document.getElementById("gl-q"),ts=[].slice.call(document.querySelectorAll(".gl-t")),gs=[].slice.call(document.querySelectorAll(".gl-g")),em=document.querySelector(".gl-empty");
function run(){var v=q.value.trim().toLowerCase(),n=0;ts.forEach(function(t){var on=!v||t.dataset.s.indexOf(v)>=0;t.hidden=!on;if(on)n++});gs.forEach(function(g){g.hidden=!g.querySelector(".gl-t:not([hidden])")});em.hidden=n>0}
q.addEventListener("input",run);
function mark(){document.querySelectorAll(".gl-t.on").forEach(function(t){t.classList.remove("on")});var t=location.hash.indexOf("#t-")===0&&document.getElementById(location.hash.slice(1));if(t){if(t.hidden){q.value="";run()}t.classList.add("on")}}
addEventListener("hashchange",mark);mark()})()</script>`;
}
