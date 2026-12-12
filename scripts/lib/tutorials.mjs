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

/* 教程文章页底部：这是系列第几课，上一课 / 下一课 */
export function seriesNavHtml(slug, series, { up = "../", goals = [] } = {}) {
  const s = series.find(x => x.lessons.some(l => l.slug === slug));
  if (!s) return "";
  const g = goals.find(x => x.k === s.learn);
  const home = g ? `${up}l/${esc(g.k)}.html` : `${up}learn.html`;
  const i = s.lessons.findIndex(l => l.slug === slug), last = i === s.lessons.length - 1;
  const link = (l, dir) => !l ? `<span class="pn-${dir} pn-none"></span>`
    : `<a class="pn-${dir}" href="${esc(l.slug)}.html"><small>${dir === "prev" ? "← 上一课" : "下一课 →"}</small><b>${esc(l.title)}</b></a>`;
  const end = g && g.stages.length ? `<a class="pn-next pn-end" href="${home}#stages"><small>这套课学完了</small><b>接着看「${esc(g.title)}」的精选资料 →</b></a>`
    : `<a class="pn-next pn-end" href="${up}learn.html"><small>这套课学完了</small><b>挑下一个方向 →</b></a>`;
  return `<nav class="pathnav" aria-label="系列课"><div class="pn"><div class="pn-h"><a href="${home}#course"><span class="tr-n">边做边学${g ? ` · ${esc(g.title)}` : ""}</span>${esc(s.title)}</a><small>第 ${i + 1} / ${s.lessons.length} 课</small></div>
    <div class="pn-row">${link(s.lessons[i - 1], "prev")}${last ? end : link(s.lessons[i + 1], "next")}</div></div></nav>`;
}
