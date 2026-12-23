/* 灵感引擎：读 content/ideas/*.json，生成列表页（ideas.html）和详情页（i/<id>.html）的 HTML 片段。
   页面框架（侧栏、顶栏、页脚）由 build.mjs 的 render 套上；前端交互在 site/assets/ideas.js */
import fs from "node:fs";
import path from "node:path";
import { esc } from "../../site/assets/components.js";
import { sha } from "./text.mjs";

export const BAND = {
  now:  { name: "上手就能用", desc: "装个工具、加个 Skill、照着做一遍，今天就能用上。", hue: 152 },
  soon: { name: "正在路上",   desc: "已经有代码、内测或论文，离日常可用还差一步。先知道它，想想自己会怎么用。", hue: 205 },
  far:  { name: "远处的信号", desc: "实验、评测和预言。现在还用不上，但能看出风往哪边吹。", hue: 285 }
};
export const KIND = { tool: "工具", skill: "Skill", product: "产品", research: "研究" };
export const LEVEL = { easy: "容易", mid: "要折腾一下", hard: "门槛较高" };
export const SRC = { github: "GitHub", x: "X", hn: "Hacker News", blog: "博客", paper: "论文", site: "官网", video: "视频" };

export function loadIdeas(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir).filter(f => f.endsWith(".json"))
    .map(f => { try { return JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")); } catch { return null; } })
    .filter(x => x && x.status === "published")
    /* 新的在前；同一天按 pos（编辑排的顺序）再按标题 */
    .sort((a, b) => b.date.localeCompare(a.date) || (a.pos ?? 99) - (b.pos ?? 99) || a.title.localeCompare(b.title));
}

/* 标题里的高亮词 */
const titleHtml = it => {
  const t = esc(it.title);
  if (!it.hl || !it.title.includes(it.hl)) return t;
  const h = esc(it.hl);
  return t.replace(h, `<mark>${h}</mark>`);
};
/* 没有素材时的字卡：比例按 id 固定在几档之间，瀑布流才错落 */
const TYPO_R = [1.25, 1.5, 1.1, 1.33];
export const ratioOf = it => (it.cover?.type === "image" || it.cover?.type === "video") ? it.cover.ratio : TYPO_R[parseInt(sha(it.id, 2), 16) % TYPO_R.length];

export function mediaHtml(it, { detail = false } = {}) {
  const cv = it.cover || { type: "none" };
  if (cv.type === "video") return `<video ${detail ? "autoplay " : ""}muted loop playsinline preload="${detail ? "auto" : "metadata"}" poster="${esc(cv.poster)}" data-auto aria-label="${esc(it.title)}的演示视频"><source src="${esc(cv.src)}" type="video/mp4"></video>`;
  if (cv.type === "image") return `<img src="${esc(cv.src)}" alt="${esc(cv.alt || it.title)}" loading="lazy" decoding="async">`;
  const b = BAND[it.band] || BAND.now, word = it.hl || it.title.slice(0, 10);
  return `<div class="ic-typo" style="--h:${(b.hue + parseInt(sha(it.id, 2), 16) % 40 - 20 + 360) % 360}" aria-hidden="true"><b>${esc(word)}</b><span>${esc(KIND[it.kind] || "")}</span></div>`;
}

const startText = it => it.start?.time ? `${it.start.time}${it.start.level ? ` · ${LEVEL[it.start.level]}` : ""}` : "";
/* 正在路上和远处的信号：卡片正文里写还差什么（右上角放不下整句） */
const gapHtml = it => it.band !== "now" && it.gap ? `<p class="ic-gap"><b>还差</b>${esc(it.gap)}</p>` : "";
const searchText = it => [it.title, it.summary, it.before, it.after, it.who?.name, it.who?.role, KIND[it.kind], ...(it.tags || [])].filter(Boolean).join(" ").toLowerCase();

export function cardHtml(it, { base = "", hero = false } = {}) {
  const b = BAND[it.band] || BAND.now, st = startText(it);
  const typo = !it.cover || it.cover.type === "none";
  return `<a class="ic${hero ? " ic-hero" : ""}${typo ? " is-typo" : ""}" href="${base}i/${esc(it.id)}.html" data-idea="${esc(it.id)}" data-band="${esc(it.band)}" data-q="${esc(searchText(it))}">
    <figure class="ic-m" style="aspect-ratio:${hero ? "auto" : ratioOf(it)}">${mediaHtml(it)}
      <span class="ic-tags"><span class="ic-band b-${esc(it.band)}"><i></i>${b.name}</span>${st ? `<span class="ic-st">${esc(st)}</span>` : ""}</span>
    </figure>
    <div class="ic-b">
      <h3>${titleHtml(it)}</h3>
      ${hero ? `<dl class="ic-flip"><dt>以前</dt><dd><s>${esc(it.before)}</s></dd><dt>现在</dt><dd>${esc(it.after)}</dd></dl>` : `<p class="ic-flip"><s>${esc(it.before)}</s><span>${esc(it.after)}</span></p>`}${gapHtml(it)}
      <span class="ic-who">${esc(it.who?.name || "")} · ${esc(SRC[it.source?.type] || "")}</span>
    </div>
  </a>`;
}

/* 给前端速览弹窗用的精简数据 */
export const ideaIndex = (list) => list.map(it => ({ id: it.id, date: it.date, band: it.band, kind: it.kind, title: it.title, hl: it.hl || "",
  before: it.before, after: it.after, summary: it.summary, start: startText(it), gap: it.band === "now" ? "" : it.gap || "", who: it.who?.name || "", role: it.who?.role || "",
  src: SRC[it.source?.type] || "", url: it.source?.url, n: (it.claims || []).length }));

const MD = iso => { const [, m, d] = iso.split("-").map(Number); return `${m} 月 ${d} 日`; };
const WEEK = ["周日", "周一", "周二", "周三", "周四", "周五", "周六"];

export function listingHtml(list) {
  const latest = list[0]?.date, today = list.filter(it => it.date === latest);
  const days = new Set(list.map(it => it.date)).size;
  const wd = latest ? WEEK[new Date(latest + "T00:00:00Z").getUTCDay()] : "";
  const bands = Object.keys(BAND).map(k => ({ k, ...BAND[k], items: list.filter(it => it.band === k) })).filter(b => b.items.length);
  const hero = today[0], rest = today.slice(1, 5);
  return `<link rel="stylesheet" href="{{BASE}}assets/ideas.css">
<div class="ib wrap">
  <header class="ib-head">
    <div class="ib-eyebrow"><span>灵感引擎</span><i></i><span>${latest ? `${MD(latest)} · ${wd}` : ""}</span><i></i><span>收录 ${list.length} 件 · ${days} 天</span></div>
    <h1>AI 刚让什么<em>变得可行</em>？</h1>
    <p class="ib-lede">每天从开源仓库、开发者社区和各类发布里挑几件：以前做不到、现在能做的事。每件都写清以前卡在哪、现在怎么做到的、谁说的、靠不靠谱。</p>
  </header>
  ${hero ? `<section class="ib-today" aria-label="最新收录">
    <div class="ib-sec-h"><h2>今天收录</h2><small>${MD(latest)} · ${today.length} 件</small></div>
    <div class="ib-mosaic n${Math.min(rest.length, 4)}">${cardHtml(hero, { hero: true })}<div class="ib-mosaic-side">${rest.map(it => cardHtml(it)).join("")}</div></div>
  </section>` : ""}
  <div class="ib-bar">
    <nav class="ib-jump" aria-label="按离你多远跳转">${bands.map(b => `<a href="#band-${b.k}" class="b-${b.k}"><i></i>${b.name}<span>${b.items.length}</span></a>`).join("")}</nav>
    <label class="ib-search"><svg class="i"><use href="#i-search"/></svg><input id="ideaQ" type="search" placeholder="搜索灵感" autocomplete="off"><small id="ideaN"></small></label>
  </div>
  ${bands.map(b => `<section class="ib-band" id="band-${b.k}" data-band="${b.k}">
    <div class="ib-sec-h"><h2 class="b-${b.k}"><i></i>${b.name}</h2><p>${esc(b.desc)}</p><small>${b.items.length} 件</small></div>
    <div class="ib-masonry">${b.items.map(it => cardHtml(it)).join("")}</div>
  </section>`).join("")}
  <p class="ib-empty" id="ideaEmpty" hidden>没有找到相关的灵感，换个词试试。</p>
  <section class="ib-how" id="how">
    <h2>怎么挑的</h2>
    <ul>
      <li><b>以前做不到。</b>只收「以前要很多人工、很贵或者根本做不到，现在能做」的事；同类工具多一个不算。</li>
      <li><b>回到原始出处。</b>每件都链到作者的仓库、帖子、论文或官网，写清发布者是谁。所有条目都按原帖重新整理、重新讲解。</li>
      <li><b>数字对过原文。</b>出现的数字逐条对照原文，详情页标出核对了几个；对不上的不发。</li>
      <li><b>画面署名。</b>封面里的演示画面来自原帖或原仓库，署名并链回原处。作者不希望被收录，在详情页底部点「想修改或下线」，我们会尽快处理。</li>
      <li><b>AI 辅助撰写。</b>条目由 AI 按固定格式整理，以原始出处为准。<a href="{{HOME}}about.html#ai">关于我们的内容</a></li>
    </ul>
  </section>
</div>
<div class="iq-scrim" id="iqScrim" hidden><div class="iq" role="dialog" aria-modal="true" aria-labelledby="iqT" id="iq"></div></div>
<script defer src="{{BASE}}assets/ideas.js"></script>`;
}

export function detailHtml(it, { list, contact = "", routeNav = "", issue = {} }) {
  const b = BAND[it.band] || BAND.now, cv = it.cover || {}, n = (it.claims || []).length;
  const i = list.findIndex(x => x.id === it.id), prev = list[i - 1], next = list[i + 1];
  const rel = list.filter(x => x.id !== it.id && x.band === it.band).slice(0, 3);
  const credit = cv.credit?.name ? `<figcaption>画面：<a href="${esc(cv.credit.url)}" target="_blank" rel="noopener">${esc(cv.credit.name)} ↗</a>${cv.type === "video" ? `<button class="id-sound" data-sound aria-pressed="false">打开声音</button>` : ""}</figcaption>` : "";
  return `<link rel="stylesheet" href="{{BASE}}assets/ideas.css">
<article class="reader idea" id="reader">
  <div class="id-nav"><a href="../ideas.html" class="back"><svg class="i"><use href="#i-chev-l"/></svg>返回灵感引擎</a>
    <span>${prev ? `<a href="${esc(prev.id)}.html" rel="prev">‹ 上一件</a>` : ""}${next ? `<a href="${esc(next.id)}.html" rel="next">下一件 ›</a>` : ""}</span></div>
  <div class="tags"><span class="ic-band b-${esc(it.band)}"><i></i>${b.name}</span><span class="tag">${esc(KIND[it.kind] || it.kind)}</span><span class="muted">${MD(it.date)}收录</span></div>
  <h1>${titleHtml(it)}</h1>
  <div class="id-top">
    <figure class="id-media${!it.cover || it.cover.type === "none" ? " is-typo" : ""}" style="aspect-ratio:${!it.cover || it.cover.type === "none" ? "3.2" : ratioOf(it)}">${mediaHtml(it, { detail: true })}${credit}</figure>
    <div class="id-side">
      <dl class="id-flip"><div><dt>以前</dt><dd>${esc(it.before)}</dd></div><div><dt>现在</dt><dd>${esc(it.after)}</dd></div>
        ${it.band !== "now" && it.gap ? `<div class="id-gap"><dt>还差</dt><dd>${esc(it.gap)}</dd></div>` : ""}
        ${it.start?.time ? `<div class="id-start"><dt>上手</dt><dd><b>${esc(it.start.time)}</b>${it.start.level ? ` · ${LEVEL[it.start.level]}` : ""}${it.start.need ? `<small>需要：${esc(it.start.need)}</small>` : ""}</dd></div>` : ""}</dl>
      <div class="id-who"><b>${esc(it.who?.name || "")}</b>${it.who?.role ? `<span>${esc(it.who.role)}</span>` : ""}
        <a href="${esc(it.source.url)}" target="_blank" rel="noopener">看原始出处（${esc(SRC[it.source.type] || "")}）↗</a>
        ${n ? `<em class="id-chk"><svg class="i"><use href="#i-check"/></svg>${n} 个数字已对照原文</em>` : ""}</div>
    </div>
  </div>
  <p class="lede">${esc(it.summary)}</p>
  ${(it.steps || []).length ? `<section class="id-try"><h2>动手试试<small>${it.steps.length} 步</small></h2><ol>${it.steps.map(s => `<li>${esc(s)}</li>`).join("")}</ol></section>` : ""}
  <h2><span class="id-q">01</span>它做了什么</h2><p class="body">${esc(it.what)}</p>
  <h2><span class="id-q">02</span>以前卡在哪</h2><p class="body">${esc(it.why_now)}</p>
  <h2><span class="id-q">03</span>信得过吗</h2><p class="body">${esc(it.trust)}</p>
  <aside class="id-watch"><b>要当心</b><p>${esc(it.watch)}</p></aside>
  <h2><span class="id-q">04</span>对你有什么用</h2>
  <div class="id-you">${(it.for_you || []).map(x => `<div><b>${esc(x.who)}</b><p>${esc(x.text)}</p></div>`).join("")}</div>
  ${(it.links || []).length ? `<div class="id-links">${it.links.map(l => `<a href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.t)} ↗</a>`).join("")}</div>` : ""}
  ${routeNav}
  <aside class="disclose"><svg class="i"><use href="#i-info"/></svg><p>${it.coi ? `${esc(it.coi)} ` : ""}本条由 AI 辅助整理，依据上方链接的原始出处${n ? `，${n} 个数字已逐条对照原文` : ""}；如有出入，以原文为准。${cv.credit?.name ? "封面画面版权属于原作者。" : ""}<a href="../ideas.html#how">怎么挑的</a>${issue.err ? ` · 发现错误？<a href="${esc(issue.err)}" target="_blank" rel="noopener">提交勘误 ↗</a>` : ""}${issue.author ? ` · 你是作者？<a href="${esc(issue.author)}" target="_blank" rel="noopener">想修改或下线 ↗</a>` : ""}${contact ? ` · 联系 <a href="mailto:${esc(contact)}">${esc(contact)}</a>` : ""}</p></aside>
  ${rel.length ? `<div class="id-rel"><h3>同样${b.name}</h3><div class="ib-masonry">${rel.map(x => cardHtml(x, { base: "../" })).join("")}</div></div>` : ""}
</article>
<script defer src="{{BASE}}assets/ideas.js"></script>`;
}
