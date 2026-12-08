/* 首页右侧栏：宽屏时贴在内容右边，窄屏时变成「今日精选」下面的一排卡片
   - 灵感引擎：最新几件（只有中文版）
   - 市场速览：美股、A 股、黄金、比特币（发布时的快照，见 lib/markets.mjs）
   - 论文精读：最新一篇 */
import { esc } from "../../site/assets/components.js";
import { SYMBOLS, TABS, sparkPath, fmtPrice } from "./markets.mjs";
import { BAND, KIND } from "./ideas.mjs";
import { sha } from "./text.mjs";

const T = {
  zh: { live: "实时", snap: "快照", liveNote: "A 股、港股、汇率实时，标「延迟」的有几分钟到 15 分钟延迟。",
    ideas: "灵感引擎", ideasSub: "AI 刚让什么变得可行", more: "查看更多", connecting: "连接中…", mk: "市场速览", updated: "更新于", bj: "北京时间",
    foot: "数据：东方财富、Coinbase。仅供参考，不构成投资建议。", groups: { us: "美股", cn: "A 股", hk: "港股", cmd: "期货", fx: "汇率", crypto: "加密货币" },
    paper: "论文精读", paperAll: n => `全部 ${n} 篇`, items: n => `${n} 件` },
  en: { mk: "Markets", updated: "Updated", bj: "Beijing time", live: "Live", snap: "Snapshot", liveNote: "China, Hong Kong and FX are real-time; items marked delayed lag by minutes. ",
    foot: "Data: Eastmoney, Coinbase. Not investment advice.", more: "See more", connecting: "Connecting…",
    groups: { us: "US", cn: "China", hk: "HK", cmd: "Futures", fx: "FX", crypto: "Crypto" }, paper: "Paper deep dives", paperAll: n => `All ${n}` }
};
const MD = iso => { const [, m, d] = iso.split("-").map(Number); return `${m} 月 ${d} 日`; };
const bjTime = iso => { const d = new Date(new Date(iso).getTime() + 8 * 3600e3); const p = n => String(n).padStart(2, "0"); return `${p(d.getUTCMonth() + 1)}-${p(d.getUTCDate())} ${p(d.getUTCHours())}:${p(d.getUTCMinutes())}`; };

function ideasCard(ideas) {
  if (!ideas?.length) return "";
  const t = T.zh, latest = ideas[0].date, today = ideas.filter(x => x.date === latest);
  const show = (today.length >= 3 ? today : ideas).slice(0, 4);
  const thumb = it => {
    const cv = it.cover || {};
    const src = cv.type === "video" ? cv.poster : cv.type === "image" ? cv.src : "";
    if (src) return `<span class="rc-th"><img src="${esc(src)}" alt="" loading="lazy" decoding="async"></span>`;
    const h = ((BAND[it.band] || BAND.now).hue + parseInt(sha(it.id, 2), 16) % 40 - 20 + 360) % 360;
    return `<span class="rc-th rc-th-t" style="--h:${h}" aria-hidden="true">${esc(KIND[it.kind] || "")}</span>`;
  };
  return `<section class="rc rc-ideas" aria-labelledby="rcIdeas">
    <a class="rc-h" href="ideas.html"><span class="rc-k" id="rcIdeas"><svg class="i"><use href="#i-bulb"/></svg>${t.ideas}</span><small>${MD(latest)} · ${t.items(today.length)}</small></a>
    <p class="rc-sub">${t.ideasSub}</p>
    <ul class="rc-list">${show.map(it => `<li><a href="i/${esc(it.id)}.html">${thumb(it)}<span class="rc-tx"><b>${esc(it.title)}</b><em class="b-${esc(it.band)}"><i></i>${(BAND[it.band] || BAND.now).name}${it.start?.time ? ` · ${esc(it.start.time)}` : ""}</em></span></a></li>`).join("")}</ul>
    <a class="rc-more" href="ideas.html">${t.more}<svg class="i"><use href="#i-chev-r"/></svg></a>
  </section>`;
}

function marketsCard(snap, lang) {
  /* 快照取不到也照样输出卡片：数字先显示「—」，由读者浏览器去取实时数据 */
  const t = T[lang], by = new Map((snap?.items || []).map(x => [x.key, x]));
  const syms = SYMBOLS;
  const tabs = TABS.filter(tb => syms.some(s => s.tab === tb.k));
  const rows = syms.map(s => {
    const x = by.get(s.key) || { price: null, pct: null, spark: [] }, dir = x.pct == null ? "" : x.pct > 0 ? "up" : x.pct < 0 ? "down" : "";
    const pct = x.pct == null ? "—" : `${x.pct > 0 ? "+" : ""}${x.pct.toFixed(2)}%`;
    const d = sparkPath(x.spark);
    return `<li class="${dir}" data-key="${s.key}" data-tab="${s.tab}"${s.em ? ` data-em="${s.em}"` : ""}${s.live ? ` data-live="${s.live}"` : ""} data-dp="${s.dp}" data-pre="${s.pre || ""}" data-spark="${(x.spark || []).join(",")}"${s.tab === tabs[0].k ? "" : " hidden"}>
      <span class="mk-n">${esc(s[lang])}<small>${esc(s.unit ? s.unit[lang] : t.groups[s.group])}${s.delay ? `<i class="mk-dl" title="${lang === "zh" ? "免费渠道有延迟" : "Delayed"}">${lang === "zh" ? "延迟" : "delayed"}</i>` : ""}</small></span>
      <svg class="mk-s" viewBox="0 0 72 22" aria-hidden="true"><path d="${d}"/></svg>
      <span class="mk-v"><b>${x.price == null ? "—" : esc(fmtPrice(s.key, x.price, lang))}</b><em>${pct}</em></span></li>`;
  }).join("");
  return `<section class="rc rc-mk" aria-labelledby="rcMk" data-lang="${lang}">
    <div class="rc-h"><span class="rc-k" id="rcMk"><svg class="i"><use href="#i-spark"/></svg>${t.mk}</span><small class="mk-st" data-live="${t.live}" data-snap="${t.snap}" data-fail="${lang === "zh" ? "暂时取不到行情" : "Quotes unavailable"}"><i></i><span>${snap?.items?.length ? `${t.snap} · ${bjTime(snap.updated)}${lang === "en" ? " UTC+8" : ""}` : t.connecting}</span></small></div>
    ${tabs.length > 1 ? `<div class="mk-tabs" role="tablist">${tabs.map((tb, i) => `<button role="tab" data-tab="${tb.k}" aria-selected="${i === 0}">${tb[lang]}</button>`).join("")}</div>` : ""}
    <ul class="mk">${rows}</ul>
    <p class="rc-foot">${t.liveNote}${t.foot}</p>
  </section>`;
}

function paperCard(papers, lang) {
  if (!papers?.length) return "";
  const t = T[lang], a = papers[0];
  return `<section class="rc rc-paper">
    <a class="rc-h" href="papers.html"><span class="rc-k"><svg class="i"><use href="#i-cap"/></svg>${t.paper}</span><small>${t.paperAll(papers.length)}</small></a>
    <a class="rc-paper-a" href="a/${esc(a.slug)}.html"><b>${esc(a.title)}</b><span>${esc(a.summary || "")}</span></a>
    <a class="rc-more" href="papers.html">${t.more}<svg class="i"><use href="#i-chev-r"/></svg></a>
  </section>`;
}

export function railHtml({ lang = "zh", ideas = [], markets = null, papers = [] } = {}) {
  const cards = [lang === "zh" ? ideasCard(ideas) : "", marketsCard(markets, lang), paperCard(papers, lang)].filter(Boolean);   /* 市场卡片总会有 */
  if (!cards.length) return "";
  return `<aside class="rail" aria-label="${lang === "zh" ? "侧栏" : "Sidebar"}">${cards.join("")}</aside><script defer src="{{BASE}}assets/markets.js"></script>`;
}
