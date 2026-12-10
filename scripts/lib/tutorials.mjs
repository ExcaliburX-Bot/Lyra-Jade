/* 教程：我们自己写的系列课，一篇只教一件事（content/tutorials.json 定系列和顺序，每课是 category 为 tutorial 的文章）。
   每课的结构：一分钟速览 → 为什么 → 照着做 → 常见坑 → 练手 → 自测；依据官方文档和高质量教程重写，数字回查原文存档。
   生成教程总览页（tutorials.html）和每课底部的「系列导航」。只有中文版。
   教程和论文精读一样不算新闻：不进首页、专题和今日精选（见 build.mjs 的 NOT_NEWS） */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";

export function loadSeries(file) {
  if (!fs.existsSync(file)) return [];
  try { return JSON.parse(fs.readFileSync(file, "utf8")).series || []; } catch { return []; }
}

/* 把系列里的 slug 换成已发布的教程文章；找不到的跳过（写稿中的课不显示） */
export function resolveSeries(series, { articles = [], minOf = () => 0 } = {}) {
  const A = new Map(articles.filter(a => a.category === "tutorial").map(a => [a.slug, a]));
  return series.map(s => {
    const lessons = (s.lessons || []).map(k => A.get(k)).filter(Boolean).map((a, i) => ({ slug: a.slug, title: a.title, summary: a.summary, min: minOf(a) || 6, n: i + 1 }));
    return { ...s, lessons, n: lessons.length, planned: (s.lessons || []).length + (s.next || []).length };
  }).filter(s => s.n);
}

/* 校验：系列里的每课都要是 tutorial；没进任何系列的教程也报出来 */
export function seriesProblems(series, { articles = [] } = {}) {
  const A = new Map(articles.map(a => [a.slug, a])), out = [], used = new Set();
  for (const s of series) {
    if (!/^[a-z0-9-]+$/.test(s.k || "")) out.push(`${s.k}: 系列编号只能用小写字母、数字和短横线`);
    for (const f of ["title", "goal", "desc"]) if (!s[f]) out.push(`${s.k}: 缺 ${f}`);
    for (const k of s.lessons || []) {
      const a = A.get(k);
      if (!a) out.push(`${s.k}: ${k} 找不到`);
      else if (a.category !== "tutorial") out.push(`${s.k}: ${k} 不是教程（${a.category}）`);
      if (used.has(k)) out.push(`${s.k}: ${k} 出现在多个系列里`); used.add(k);
    }
  }
  for (const a of articles) if (a.category === "tutorial" && !used.has(a.slug)) out.push(`${a.slug}: 教程没有放进任何系列`);
  return out;
}

export function hubHtml(series, { learn = [] } = {}) {
  const goal = k => learn.find(g => g.k === k);
  const total = series.reduce((s, x) => s + x.n, 0);
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css">
<div class="lr wrap">
  <header class="lr-head">
    <div class="lr-eyebrow"><span>教程</span><i></i><span>${series.length} 套系列课 · ${total} 课</span></div>
    <h1>不止看懂，<em>还要做出来</em>。</h1>
    <p class="lr-lede">我们自己写的系列课。一课只教一件事：先说为什么，再一步步照着做，最后有练手任务和自测题。内容依据官方文档和高质量教程重写，文中数字逐条对照原文存档，每课末尾列出处。</p>
  </header>
  ${series.map(s => { const g = goal(s.learn);
    return `<section class="lt-series" id="${esc(s.k)}">
    <div class="lt-h"><div><h2>${esc(s.title)}</h2><p>${esc(s.desc)}</p></div><small>${s.n} 课${s.planned > s.n ? ` · 计划 ${s.planned} 课` : ""}</small></div>
    <ol class="lt-list">${s.lessons.map(l => `<li data-ref="a:${esc(l.slug)}"><a href="a/${esc(l.slug)}.html"><i>${String(l.n).padStart(2, "0")}</i><div><b>${esc(l.title)}</b><p>${esc(l.summary)}</p><small>约 ${l.min} 分钟</small></div><em class="lr-done" aria-label="看过">✓</em></a></li>`).join("")}</ol>
    ${(s.next || []).length ? `<p class="lt-next"><b>接下来写</b>${s.next.map(esc).join(" · ")}</p>` : ""}
    ${g ? `<p class="lt-goal">想把这件事学完整？<a href="l/${esc(g.k)}.html">边做边学 · ${esc(g.title)} →</a> 那里按顺序排好了官方文档和开源教程。</p>` : ""}
  </section>`; }).join("")}
</div>
<script>(function(){var r={};try{(JSON.parse(localStorage.getItem("lj-read"))||[]).forEach(function(k){r[k]=1})}catch(e){}document.querySelectorAll(".lt-list li[data-ref]").forEach(function(li){if(r[li.dataset.ref])li.classList.add("read")})})();</script>`;
}

/* 教程文章页底部：这是系列第几课，上一课 / 下一课 */
export function seriesNavHtml(slug, series, { up = "../" } = {}) {
  const s = series.find(x => x.lessons.some(l => l.slug === slug));
  if (!s) return "";
  const i = s.lessons.findIndex(l => l.slug === slug), last = i === s.lessons.length - 1;
  const link = (l, dir) => !l ? `<span class="pn-${dir} pn-none"></span>`
    : `<a class="pn-${dir}" href="${esc(l.slug)}.html"><small>${dir === "prev" ? "← 上一课" : "下一课 →"}</small><b>${esc(l.title)}</b></a>`;
  return `<nav class="pathnav" aria-label="教程系列"><div class="pn"><div class="pn-h"><a href="${up}tutorials.html#${esc(s.k)}"><span class="tr-n">教程</span>${esc(s.title)}</a><small>第 ${i + 1} / ${s.lessons.length} 课</small></div>
    <div class="pn-row">${link(s.lessons[i - 1], "prev")}${last ? `<a class="pn-next pn-end" href="${up}tutorials.html"><small>这套课学完了</small><b>看看别的系列 →</b></a>` : link(s.lessons[i + 1], "next")}</div></div></nav>`;
}
