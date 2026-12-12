/* 教程：我们自己写的系列课，一篇只教一件事（content/tutorials.json 定系列和顺序，每课是 category 为 tutorial 的文章）。
   每课的结构：一分钟速览 → 为什么 → 照着做 → 常见坑 → 练手 → 自测；依据官方文档和高质量教程重写，数字回查原文存档。
   系列课不再有单独的总览页：每套按 learn 字段排在「边做边学」对应方向页的最前面（见 learn.mjs），
   tutorials.html 改成跳转页。这里生成每课底部的「系列导航」。只有中文版。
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

/* 课名去掉「做视频第 2 课：」前缀（关卡条、过关卡里已经写了第几关） */
const short = t => String(t).replace(/^.{0,10}第\s*\d+\s*课[：:]\s*/, "");
const where = (slug, series, goals) => {
  const s = series.find(x => x.lessons.some(l => l.slug === slug));
  if (!s) return null;
  const g = goals.find(x => x.k === s.learn), i = s.lessons.findIndex(l => l.slug === slug);
  return { s, g, i, n: s.lessons.length };
};

/* 教程文章页顶部的关卡条：第几关、三颗星（星由 quest.js 按读者浏览器里的记录点亮） */
export function questBarHtml(slug, series, { up = "../", goals = [] } = {}) {
  const w = where(slug, series, goals);
  if (!w) return "";
  const map = w.g ? `${up}l/${esc(w.g.k)}.html#course` : `${up}learn.html`;
  return `<div class="qbar" data-quest="${esc(slug)}"><a class="qbar-map" href="${map}"><span>${w.g ? esc(w.g.title) : "边做边学"}</span><b>第 ${w.i + 1} 关</b><small>/ ${w.n}</small></a>
  <ol class="qbar-dots" aria-label="这套课的关卡">${w.s.lessons.map((l, j) => `<li class="${j === w.i ? "on" : ""}" data-ref="a:${esc(l.slug)}"><a href="${esc(l.slug)}.html" title="第 ${j + 1} 关：${esc(short(l.title))}">${j + 1}</a></li>`).join("")}</ol>
  <span class="qbar-stars" data-stars aria-label="本关星星"><i data-s="r" title="读完">★</i><i data-s="q" title="自测全对">★</i><i data-s="p" title="练手打卡">★</i></span></div>`;
}

/* 教程文章页底部：过关卡（这一关的三颗星、下一关、回关卡地图）。星和文案由 quest.js 按记录更新 */
export function seriesNavHtml(slug, series, { up = "../", goals = [] } = {}) {
  const w = where(slug, series, goals);
  if (!w) return "";
  const { s, g, i, n } = w, last = i === n - 1, nx = s.lessons[i + 1], pv = s.lessons[i - 1];
  const home = g ? `${up}l/${esc(g.k)}.html` : `${up}learn.html`;
  const go = last
    ? (g && g.stages.length ? `<a class="btn lr-next" href="${home}#stages">主线通关，去支线：「${esc(g.title)}」精选资料 →</a>` : `<a class="btn lr-next" href="${up}learn.html">主线通关，挑下一个方向 →</a>`)
    : `<a class="btn lr-next" href="${esc(nx.slug)}.html">下一关：${esc(short(nx.title))} →</a>`;
  return `<section class="qend${last ? " qend-last" : ""}" data-qend="${esc(slug)}" aria-label="过关">
  <div class="qend-h"><span><a href="${home}#course">边做边学${g ? ` · ${esc(g.title)}` : ""}</a> · ${esc(s.title)}</span><small>第 ${i + 1} / ${n} 课</small></div>
  <div class="qend-b">
    <div class="qend-seal" aria-hidden="true"><b>${last ? "通关" : "过关"}</b></div>
    <div class="qend-t">
      <h3 data-qend-h>第 ${i + 1} 关${last ? "，也是主线最后一关" : ""}</h3>
      <ul class="qend-stars">
        <li data-s="r"><i>★</i>读完这一课<small>读到这里就算</small></li>
        <li data-s="q"><i>★</i>自测题全部答对<small><a href="#quiz-start" data-jump-quiz>回去答题</a></small></li>
        <li data-s="p"><i>★</i>做完练手并打卡<small><a href="#practice" data-jump-practice>去练手框打卡</a></small></li>
      </ul>
    </div>
  </div>
  <div class="qend-act">${go}<a class="qend-map" href="${home}#course">回关卡地图</a>${pv ? `<a class="qend-prev" href="${esc(pv.slug)}.html">← 上一关</a>` : ""}</div>
</section>`;
}
