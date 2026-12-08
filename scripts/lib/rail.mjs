/* 首页右侧栏：宽屏时贴在内容右边，窄屏时变成「今日精选」下面的一排卡片
   - 灵感引擎：最新几件（只有中文版）
   - 市场速览：美股、A 股、黄金、比特币（发布时的快照，见 lib/markets.mjs）
   - 论文精读：最新一篇 */
import { esc } from "../../site/assets/components.js";
import { SYMBOLS, sparkPath, fmtPrice } from "./markets.mjs";
import { BAND, KIND } from "./ideas.mjs";
import { sha } from "./text.mjs";

const T = {
  zh: { ideas: "灵感引擎", ideasSub: "AI 刚让什么变得可行", allIdeas: n => `看全部 ${n} 件`, mk: "市场速览", updated: "更新于", bj: "北京时间",
    foot: "数据来自 Yahoo Finance，有延迟，仅供参考，不构成投资建议。", groups: { us: "美股", cn: "A 股", cmd: "期货", crypto: "加密货币" },
    paper: "论文精读", paperAll: n => `全部 ${n} 篇`, items: n => `${n} 件` },
  en: { mk: "Markets", updated: "Updated", bj: "Beijing time", foot: "Data from Yahoo Finance, delayed. For reference only, not investment advice.",
    groups: { us: "US", cn: "China", cmd: "COMEX", crypto: "Crypto" }, paper: "Paper deep dives", paperAll: n => `All ${n}` }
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
    <a class="rc-more" href="ideas.html">${t.allIdeas(ideas.length)}<svg class="i"><use href="#i-chev-r"/></svg></a>
  </section>`;
}

function marketsCard(snap, lang) {
  if (!snap?.items?.length) return "";
  const t = T[lang], by = new Map(snap.items.map(x => [x.key, x]));
  const rows = SYMBOLS.filter(s => by.has(s.key)).map(s => {
    const x = by.get(s.key), dir = x.pct == null ? "" : x.pct > 0 ? "up" : x.pct < 0 ? "down" : "";
    const pct = x.pct == null ? "—" : `${x.pct > 0 ? "+" : ""}${x.pct.toFixed(2)}%`;
    const d = sparkPath(x.spark);
    return `<li class="${dir}"><span class="mk-n">${esc(s[lang])}<small>${esc(t.groups[s.group])}${s.unit ? ` · ${esc(s.unit[lang])}` : ""}</small></span>
      ${d ? `<svg class="mk-s" viewBox="0 0 72 22" aria-hidden="true"><path d="${d}"/></svg>` : "<span></span>"}
      <span class="mk-v">${esc(fmtPrice(s.key, x.price, lang))}<em>${pct}</em></span></li>`;
  }).join("");
  return `<section class="rc rc-mk" aria-labelledby="rcMk">
    <div class="rc-h"><span class="rc-k" id="rcMk"><svg class="i"><use href="#i-spark"/></svg>${t.mk}</span><small>${lang === "en" ? `${bjTime(snap.updated)} UTC+8` : `${t.updated} ${bjTime(snap.updated)}`}</small></div>
    <ul class="mk">${rows}</ul>
    <p class="rc-foot">${t.foot}${lang === "zh" ? `时间为${t.bj}。` : ""}</p>
  </section>`;
}

function paperCard(papers, lang) {
  if (!papers?.length) return "";
  const t = T[lang], a = papers[0];
  return `<section class="rc rc-paper">
    <a class="rc-h" href="papers.html"><span class="rc-k"><svg class="i"><use href="#i-cap"/></svg>${t.paper}</span><small>${t.paperAll(papers.length)}</small></a>
    <a class="rc-paper-a" href="a/${esc(a.slug)}.html"><b>${esc(a.title)}</b><span>${esc(a.summary || "")}</span></a>
  </section>`;
}

export function railHtml({ lang = "zh", ideas = [], markets = null, papers = [] } = {}) {
  const cards = [lang === "zh" ? ideasCard(ideas) : "", marketsCard(markets, lang), paperCard(papers, lang)].filter(Boolean);
  if (!cards.length) return "";
  return `<aside class="rail" aria-label="${lang === "zh" ? "侧栏" : "Sidebar"}">${cards.join("")}</aside>`;
}
