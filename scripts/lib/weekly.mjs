/* 读者周报：按北京时间的自然周（周一到周日）把一周的 AI 解读、论文精读和灵感引擎串成一页，错过几天一页补完。
   总览 weekly.html 是最新一周，每一周另有 w/<年>-W<周>.html。只有中文版。
   「本周必读」默认按规则挑（人工核对过的优先，再看栏目和篇幅）；想手动指定，在 content/weekly/<年>-W<周>.json 里写
   { "must": ["slug", …], "note": "编者按，一两句" } */
import fs from "node:fs";
import path from "node:path";
import { esc } from "../../site/assets/components.js";
import { BAND } from "./ideas.mjs";

export const CAT_HUE = { product: 158, research: 220, deep: 30, biz: 300, howto: 265, visual: 15, insight: 190, paper: 48, other: 95 };
const WD = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"];

/* ISO 周：周一开始，含周四的那一周算当年的第几周 */
export function isoWeek(day) {
  const d = new Date(day + "T00:00:00Z"), dow = (d.getUTCDay() + 6) % 7;
  const thu = new Date(d); thu.setUTCDate(d.getUTCDate() - dow + 3);
  const y = thu.getUTCFullYear(), jan4 = new Date(Date.UTC(y, 0, 4));
  const w = 1 + Math.round(((thu - jan4) / 864e5 - 3 + ((jan4.getUTCDay() + 6) % 7)) / 7);
  const mon = new Date(d); mon.setUTCDate(d.getUTCDate() - dow);
  const days = [...Array(7)].map((_, i) => { const x = new Date(mon); x.setUTCDate(mon.getUTCDate() + i); return x.toISOString().slice(0, 10); });
  return { id: `${y}-W${String(w).padStart(2, "0")}`, year: y, week: w, days };
}
const MD = iso => { const [, m, d] = iso.split("-").map(Number); return `${m} 月 ${d} 日`; };
const range = days => { const [a, b] = [days[0], days[6]]; return a.slice(5, 7) === b.slice(5, 7) ? `${MD(a)} – ${Number(b.slice(8))} 日` : `${MD(a)} – ${MD(b)}`; };

/* 默认的「本周必读」：人工核对过的优先；其次深度、研究、洞察、实操这类值得细读的栏目；再看篇幅 */
const W_CAT = { deep: 3, research: 3, insight: 2, howto: 2, product: 1, biz: 0, visual: 1, other: 0 };
function pickMust(news, minOf, n = 3) {
  return news.slice().sort((a, b) => (!!b.verified - !!a.verified) || (W_CAT[b.category] ?? 0) - (W_CAT[a.category] ?? 0) || minOf(b) - minOf(a) || a.slug.localeCompare(b.slug)).slice(0, n);
}

export function buildWeeks({ articles, ideas, minOf, catName, today, overridesDir }) {
  const by = new Map();
  const add = (day, kind, x) => { if (!/^\d{4}-\d{2}-\d{2}$/.test(day || "")) return; const w = isoWeek(day); if (!by.has(w.id)) by.set(w.id, { ...w, news: [], papers: [], ideas: [] }); by.get(w.id)[kind].push(x); };
  for (const a of articles) add(a._day, a.category === "paper" || a.category === "tutorial" || a.category === "pick" ? "papers" : "news", a);
  for (const it of ideas) add(it.date, "ideas", it);
  const weeks = [...by.values()].sort((a, b) => b.id.localeCompare(a.id));
  for (const w of weeks) {
    const ov = overridesDir && fs.existsSync(path.join(overridesDir, `${w.id}.json`)) ? JSON.parse(fs.readFileSync(path.join(overridesDir, `${w.id}.json`), "utf8")) : {};
    const bySlug = new Map(w.news.concat(w.papers).map(a => [a.slug, a]));
    const forced = (ov.must || []).map(s => bySlug.get(s)).filter(Boolean);
    w.must = forced.length ? forced : pickMust(w.news, minOf);
    w.note = ov.note || "";
    w.open = today >= w.days[0] && today <= w.days[6];
    w.minutes = w.news.concat(w.papers).reduce((s, a) => s + minOf(a), 0);
    const cats = {};
    for (const a of w.news) (cats[a.category] ||= []).push(a);
    w.lines = Object.entries(cats).map(([k, items]) => ({ k, name: catName[k] || k, items: items.sort((a, b) => b._pub.localeCompare(a._pub)) })).sort((a, b) => b.items.length - a.items.length);
  }
  return weeks;
}

const row = (a, minOf, up) => `<a class="wk-row" href="${up}a/${esc(a.slug)}.html"><span>${a._day.slice(5).replace("-", ".")}</span><b>${esc(a.title)}</b><small>约 ${minOf(a)} 分钟</small></a>`;

export function weekHtml(w, { weeks, minOf, catName, up = "", isIndex = false }) {
  const i = weeks.findIndex(x => x.id === w.id), newer = weeks[i - 1], older = weeks[i + 1];
  const wl = x => isIndex ? `w/${esc(x.id)}.html` : `${esc(x.id)}.html`;  /* 总览页在根目录，每周的页面在 w/ 里 */
  const nNews = w.news.length, nPaper = w.papers.length, nIdea = w.ideas.length;
  const cnt = day => w.news.concat(w.papers).filter(a => a._day === day).length + w.ideas.filter(it => it.date === day).length;
  const top = w.lines[0];
  return `<link rel="stylesheet" href="{{BASE}}assets/weekly.css">
<div class="wk wrap">
  <header class="wk-head">
    <div class="wk-eyebrow"><span>周报</span><i></i><span>${w.year} 年第 ${w.week} 周 · ${range(w.days)}</span>${w.open ? `<i></i><span class="wk-live">本周进行中</span>` : ""}</div>
    <nav class="wk-pager">${older ? `<a href="${wl(older)}">‹ 上一周</a>` : `<span></span>`}${newer ? `<a href="${wl(newer)}">下一周 ›</a>` : ""}</nav>
    <h1>这一周，${nNews ? `<em>${nNews} 篇解读</em>` : ""}${nPaper ? `${nNews ? "、" : ""}${nPaper} 篇论文精读` : ""}${nIdea ? `${nNews || nPaper ? "、" : ""}${nIdea} 件灵感` : ""}。</h1>
    <p class="wk-lede">${w.note ? esc(w.note) : top ? `最多的一条线是「${esc(top.name)}」，${top.items.length} 篇${w.lines[1] ? `；其次是「${esc(w.lines[1].name)}」${w.lines[1].items.length} 篇` : ""}。按内容线串好了，错过几天也能在这一页补完。` : "这一周以论文精读和灵感为主。"}</p>
    <div class="wk-stats"><div><b>${nNews}</b><span>篇解读</span></div><div><b>${nPaper}</b><span>篇精读</span></div><div><b>${nIdea}</b><span>件灵感</span></div><div><b>${Math.round(w.minutes / 6) / 10}</b><span>小时读完</span></div></div>
  </header>

  ${w.must.length ? `<section class="wk-sec">
    <div class="wk-sec-h"><h2>本周必读</h2><p>${w.note ? "编辑挑的" : "人工核对过的优先，再看值得细读的栏目和篇幅"}</p></div>
    <div class="wk-must">${w.must.map((a, k) => `<a href="${up}a/${esc(a.slug)}.html" style="--h:${CAT_HUE[a.category] ?? 95}"><span class="wk-no">0${k + 1}</span><span class="wk-cat">${esc(catName[a.category] || "")}</span><b>${esc(a.title)}</b><p>${esc(a.summary)}</p><small>${a._day.slice(5).replace("-", ".")} · 约 ${minOf(a)} 分钟${a.verified ? " · 人工已核对" : ""}</small></a>`).join("")}</div>
  </section>` : ""}

  <section class="wk-sec">
    <div class="wk-sec-h"><h2>本周节奏</h2><p>每一格是一篇，颜色是它所在的栏目；点一格直接读</p></div>
    <div class="wk-days">${w.days.map((d, k) => { const items = w.news.concat(w.papers).filter(a => a._day === d), its = w.ideas.filter(it => it.date === d);
      return `<div class="wk-day${cnt(d) ? "" : " empty"}"><div class="wk-dh"><b>${WD[k]}</b><small>${d.slice(5).replace("-", ".")} · ${cnt(d)}</small></div>
        <div class="wk-cells">${items.map(a => `<a href="${up}a/${esc(a.slug)}.html" title="${esc(a.title)}" style="--h:${CAT_HUE[a.category] ?? 95}"></a>`).join("")}${its.map(it => `<a class="idea" href="${up}i/${esc(it.id)}.html" title="${esc(it.title)}"></a>`).join("")}</div></div>`; }).join("")}</div>
    <div class="wk-legend">${[...new Set(w.news.concat(w.papers).map(a => a.category))].map(k => `<span style="--h:${CAT_HUE[k] ?? 95}"><i></i>${esc(catName[k] || k)}</span>`).join("")}${nIdea ? `<span class="idea"><i></i>灵感</span>` : ""}</div>
  </section>

  ${w.lines.length ? `<section class="wk-sec">
    <div class="wk-sec-h"><h2>按内容线补</h2><p>${w.lines.length} 条线，新的在前</p></div>
    ${w.lines.map(l => `<div class="wk-line" style="--h:${CAT_HUE[l.k] ?? 95}"><h3><i></i>${esc(l.name)}<small>${l.items.length} 篇</small></h3>${l.items.map(a => row(a, minOf, up)).join("")}</div>`).join("")}
  </section>` : ""}

  ${nPaper ? `<section class="wk-sec">
    <div class="wk-sec-h"><h2>${w.papers.some(a => a.category === "tutorial") ? "论文精读和教程" : "论文精读"}</h2><p>本周新写的精读和教程</p></div>
    <div class="wk-line" style="--h:${CAT_HUE.paper}">${w.papers.slice().sort((a, b) => b._pub.localeCompare(a._pub)).map(a => row(a, minOf, up)).join("")}</div>
  </section>` : ""}

  ${nIdea ? `<section class="wk-sec">
    <div class="wk-sec-h"><h2>灵感引擎</h2><p>${Object.keys(BAND).map(k => [k, w.ideas.filter(it => it.band === k).length]).filter(([, n]) => n).map(([k, n]) => `${BAND[k].name} ${n} 件`).join(" · ")}</p></div>
    <div class="wk-ideas">${w.ideas.slice().sort((a, b) => b.date.localeCompare(a.date) || (a.pos ?? 99) - (b.pos ?? 99)).map(it => `<a class="b-${esc(it.band)}" href="${up}i/${esc(it.id)}.html"><span class="wk-band"><i></i>${BAND[it.band]?.name || ""}</span><b>${esc(it.title)}</b><small>${MD(it.date)}</small></a>`).join("")}</div>
  </section>` : ""}

  ${isIndex && weeks.length > 1 ? `<section class="wk-sec wk-arch">
    <div class="wk-sec-h"><h2>往期周报</h2></div>
    <div class="wk-archive">${weeks.slice(1).map(x => `<a href="${wl(x)}"><b>第 ${x.week} 周</b><span>${range(x.days)}</span><small>${x.news.length} 篇解读 · ${x.papers.length} 篇精读 · ${x.ideas.length} 件灵感</small></a>`).join("")}</div>
  </section>` : `<p class="wk-all"><a href="${up}weekly.html">看最新一期和全部往期 →</a></p>`}
</div>`;
}
