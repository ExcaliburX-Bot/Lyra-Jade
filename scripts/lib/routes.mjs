/* 学用路线：按「想做成哪件事」把 AI 解读、论文精读和灵感引擎串成按顺序读的路线（content/routes.json）。
   生成路线总览页（routes.html）、每条路线的页面（r/<k>.html），以及文章页、灵感页底部的「在这条路线里」导航。
   只有中文版。读过哪篇记在读者自己的浏览器里（localStorage「lj-read」），见 site/assets/routes.js 和 app.js */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";
import { BAND } from "./ideas.mjs";

export function loadRoutes(file) {
  if (!fs.existsSync(file)) return [];
  try { return JSON.parse(fs.readFileSync(file, "utf8")).routes || []; } catch { return []; }
}

/* 把 a:<slug> / i:<id> 换成能显示的条目；找不到的（还没发布、改了名）标 missing，页面上跳过，校验里报出来 */
export function resolveRoutes(routes, { articles = [], ideas = [], catName = {}, minOf = () => 0 } = {}) {
  const A = new Map(articles.map(a => [a.slug, a])), I = new Map(ideas.map(it => [it.id, it]));
  return routes.map(r => {
    const stages = (r.stages || []).map(s => ({ ...s, items: (s.items || []).map(x => {
      const [t, k] = String(x.ref || "").split(":");
      if (t === "a" && A.has(k)) { const a = A.get(k);
        return { ...x, kind: "a", href: `a/${k}.html`, title: a.title, label: a.category === "paper" ? "论文精读" : (catName[a.category] || "AI 解读"), meta: `约 ${minOf(a) || 5} 分钟` }; }
      if (t === "i" && I.has(k)) { const it = I.get(k), b = BAND[it.band] || BAND.now;
        return { ...x, kind: "i", href: `i/${k}.html`, title: it.title, label: "灵感引擎", meta: b.name + (it.band === "now" && it.start?.time ? ` · ${it.start.time}` : "") }; }
      return { ...x, missing: true };
    }).filter(x => !x.missing) })).filter(s => s.items.length);
    const flat = stages.flatMap(s => s.items);
    return { ...r, stages, flat, n: flat.length };
  }).filter(r => r.n);
}

/* 路线里引用了但站上找不到的条目（给校验和测试用） */
export function missingRefs(routes, { articles = [], ideas = [] } = {}) {
  const ok = new Set([...articles.map(a => `a:${a.slug}`), ...ideas.map(it => `i:${it.id}`)]);
  return routes.flatMap(r => (r.stages || []).flatMap(s => (s.items || []).filter(x => !ok.has(x.ref)).map(x => `${r.k}: ${x.ref}`)));
}

const chips = r => r.stages.map(s => `<span>${esc(s.name)}</span>`).join("<i>→</i>");

export function listingHtml(routes, { paperTracks = [] } = {}) {
  const total = new Set(routes.flatMap(r => r.flat.map(x => x.ref))).size;
  return `<link rel="stylesheet" href="{{BASE}}assets/routes.css">
<div class="rt wrap">
  <header class="rt-head">
    <div class="rt-eyebrow"><span>学用路线</span><i></i><span>${routes.length} 条路线 · ${total} 篇</span></div>
    <h1>想做成哪件事？<em>挑一条路线</em>，按顺序读。</h1>
    <p class="rt-lede">每条路线从一个具体目标出发，把站上的 AI 解读、论文精读和灵感引擎排成先后：先弄懂原理，再上手，最后解决用起来以后的问题。读过的会在这里打勾，只记在你自己的浏览器里。</p>
  </header>
  <div class="rt-grid">${routes.map((r, i) => `<a class="rt-card" href="r/${esc(r.k)}.html" data-route="${esc(r.k)}" data-refs="${esc(r.flat.map(x => x.ref).join(" "))}">
    <div class="rt-card-top"><span class="rt-no">${String(i + 1).padStart(2, "0")}</span><small>${r.n} 篇</small></div>
    <h2>${esc(r.title)}</h2>
    <p>${esc(r.goal)}</p>
    <div class="rt-chips">${chips(r)}</div>
    <div class="rt-prog"><span class="rt-bar"><b style="width:0"></b></span><small data-prog>还没开始</small></div>
  </a>`).join("")}</div>
  ${paperTracks.length ? `<section class="rt-papers">
    <div class="rt-sec-h"><h2>只想读懂原理？</h2><p>论文精读按 ${paperTracks.length} 条主线排好了顺序，从词向量一路读到推理模型。</p></div>
    <div class="rt-tracks">${paperTracks.map(t => `<a href="papers.html#path-${esc(t.k)}"><b>${esc(t.zh)}</b><small>${t.done} / ${t.n} 篇已精读</small></a>`).join("")}</div>
  </section>` : ""}
</div>
<script defer src="{{BASE}}assets/routes.js"></script>`;
}

export function detailHtml(r, { routes }) {
  const i = routes.findIndex(x => x.k === r.k), other = routes.filter(x => x.k !== r.k).slice(0, 3);
  let n = 0;
  return `<link rel="stylesheet" href="{{BASE}}assets/routes.css">
<article class="reader route" id="reader" data-route="${esc(r.k)}" data-refs="${esc(r.flat.map(x => x.ref).join(" "))}">
  <a href="../routes.html" class="back"><svg class="i"><use href="#i-chev-l"/></svg>全部学用路线</a>
  <div class="tags"><span class="tag">路线 ${String(i + 1).padStart(2, "0")}</span><span class="muted">${r.n} 篇 · 分 ${r.stages.length} 段</span></div>
  <h1>${esc(r.title)}</h1>
  <p class="lede">${esc(r.goal)}</p>
  <div class="rt-who"><b>适合</b>${esc(r.who)}</div>
  <p class="body">${esc(r.desc)}</p>
  <div class="rt-go"><a class="btn rt-next" href="../${esc(r.flat[0].href)}" data-next>从第一篇开始 →</a><span class="rt-prog"><span class="rt-bar"><b style="width:0"></b></span><small data-prog>还没开始</small></span></div>
  ${r.stages.map((s, si) => `<section class="rt-stage">
    <h2><span>${si + 1}</span>${esc(s.name)}</h2>
    <ol>${s.items.map(x => { n++; return `<li data-ref="${esc(x.ref)}"><a href="../${esc(x.href)}">
      <i class="rt-n">${n}</i>
      <div><span class="rt-lab rt-${x.kind === "i" ? "idea" : x.label === "论文精读" ? "paper" : "news"}">${esc(x.label)}</span><b>${esc(x.title)}</b><p>${esc(x.why)}</p><small>${esc(x.meta)}</small></div>
      <em class="rt-done" aria-label="已读">✓</em></a></li>`; }).join("")}</ol>
  </section>`).join("")}
  ${other.length ? `<div class="rt-more"><h3>其他路线</h3><div class="rt-grid">${other.map(o => `<a class="rt-card rt-card-s" href="${esc(o.k)}.html"><h2>${esc(o.title)}</h2><p>${esc(o.goal)}</p><div class="rt-chips">${chips(o)}</div></a>`).join("")}</div></div>` : ""}
</article>
<script defer src="{{BASE}}assets/routes.js"></script>`;
}

/* 文章页、灵感页底部：这篇在哪几条路线里，第几篇，上一篇 / 下一篇 */
export function routeNavHtml(ref, routes, { up = "../" } = {}) {
  const rows = routes.map(r => ({ r, i: r.flat.findIndex(x => x.ref === ref) })).filter(x => x.i >= 0);
  if (!rows.length) return "";
  const link = (x, dir) => !x ? `<span class="pn-${dir} pn-none"></span>`
    : `<a class="pn-${dir}" href="${up}${esc(x.href)}"><small>${dir === "prev" ? "← 上一篇" : "下一篇 →"}</small><b>${esc(x.title)}</b></a>`;
  return `<nav class="pathnav" aria-label="学用路线">${rows.map(({ r, i }) => {
    const last = i === r.flat.length - 1;
    return `<div class="pn"><div class="pn-h"><a href="${up}r/${esc(r.k)}.html"><span class="tr-n">学用路线</span>${esc(r.title)}</a><small>第 ${i + 1} / ${r.flat.length} 篇</small></div>
      <div class="pn-row">${link(r.flat[i - 1], "prev")}${last ? `<a class="pn-next pn-end" href="${up}routes.html"><small>这条路线读完了</small><b>选下一条路线 →</b></a>` : link(r.flat[i + 1], "next")}</div></div>`;
  }).join("")}</nav>`;
}
