/* 教程：我们自己写的系列课，一篇只教一件事（content/tutorials.json 定系列和顺序，每课是 category 为 tutorial 的文章）。
   每课的结构：一分钟速览 → 为什么 → 照着做 → 常见坑 → 练手 → 自测；依据官方文档和高质量教程重写，数字回查原文存档。
   系列课不再有单独的总览页：每套按 learn 字段排在「边做边学」对应方向页的最前面（见 learn.mjs），
   tutorials.html 改成跳转页。这里生成每课底部的「系列导航」。中英文两版（英文系列名在 content/tutorials.en.json）。
   教程和论文精读一样不算新闻：不进首页、专题和今日精选（见 build.mjs 的 NOT_NEWS） */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";

export function loadSeries(file) {
  if (!fs.existsSync(file)) return [];
  try { return JSON.parse(fs.readFileSync(file, "utf8")).series || []; } catch { return []; }
}

/* 把系列里的 slug 换成已发布的教程文章；找不到的跳过（写稿中的课不显示） */
/* hrefOf：课的地址（相对站点根）；英文版里还没翻的课指向中文页，并标 zh */
export function resolveSeries(series, { articles = [], minOf = () => 0, hrefOf = k => `a/${k}.html` } = {}) {
  const A = new Map(articles.filter(a => a.category === "tutorial").map(a => [a.slug, a]));
  return series.map(s => {
    const lessons = (s.lessons || []).map(k => A.get(k)).filter(Boolean).map((a, i) => ({ slug: a.slug, title: a.title, summary: a.summary, min: minOf(a) || 6, n: i + 1, href: hrefOf(a.slug), zh: !!a._zh }));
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
const short = t => String(t).replace(/^.{0,10}第\s*\d+\s*课[：:]\s*/, "").replace(/^[A-Za-z ,&-]{0,40}\blesson\s*\d+\s*[:：]\s*/i, "");
/* 界面文字：中文版和英文版 */
const TX = {
  zh: { home: "边做边学", lv: n => `第 ${n} 关`, dotsAria: "这套课的关卡", lvTitle: (n, t) => `第 ${n} 关：${t}`, starsAria: "本关星星", r: "读完", q: "自测全对", p: "练手打卡",
    toSide: g => `主线通关，去支线：「${g}」精选资料 →`, toNext: "主线通关，挑下一个方向 →", nextLv: t => `下一关：${t} →`, endAria: "过关", nOf: (i, n) => `第 ${i} / ${n} 课`,
    sealLast: "通关", seal: "过关", h: (i, last) => `第 ${i} 关${last ? "，也是主线最后一关" : ""}`, sr: "读完这一课", srs: "读到这里就算", sq: "自测题全部答对", sqs: "回去答题", sp: "做完练手并打卡", sps: "去练手框打卡", map: "回关卡地图", prev: "← 上一关" },
  en: { home: "Learn by doing", lv: n => `Level ${n}`, dotsAria: "Levels in this series", lvTitle: (n, t) => `Level ${n}: ${t}`, starsAria: "Stars for this level", r: "Read to the end", q: "Quiz all correct", p: "Practice done",
    toSide: g => `Main track cleared. On to the side quests: ${g} →`, toNext: "Main track cleared. Pick the next path →", nextLv: t => `Next level: ${t} →`, endAria: "Level complete", nOf: (i, n) => `Lesson ${i} of ${n}`,
    sealLast: "CLEAR", seal: "DONE", h: (i, last) => `Level ${i}${last ? ", the last one on the main track" : ""}`, sr: "Read this lesson", srs: "Reaching here counts", sq: "Answer every quiz question correctly", sqs: "Back to the quiz", sp: "Do the practice task and check in", sps: "Go to the practice box", map: "Back to the level map", prev: "← Previous level" }
};
const where = (slug, series, goals) => {
  const s = series.find(x => x.lessons.some(l => l.slug === slug));
  if (!s) return null;
  const g = goals.find(x => x.k === s.learn), i = s.lessons.findIndex(l => l.slug === slug);
  return { s, g, i, n: s.lessons.length };
};

/* 教程文章页顶部的关卡条：第几关、三颗星（星由 quest.js 按读者浏览器里的记录点亮） */
export function questBarHtml(slug, series, { up = "../", goals = [], lang = "zh" } = {}) {
  const w = where(slug, series, goals), T = TX[lang] || TX.zh;
  if (!w) return "";
  const map = w.g ? `${up}l/${esc(w.g.k)}.html#course` : `${up}learn.html`;
  return `<div class="qbar" data-quest="${esc(slug)}"><a class="qbar-map" href="${map}"><span>${w.g ? esc(w.g.title) : T.home}</span><b>${T.lv(w.i + 1)}</b><small>/ ${w.n}</small></a>
  <ol class="qbar-dots" aria-label="${T.dotsAria}">${w.s.lessons.map((l, j) => `<li class="${j === w.i ? "on" : ""}" data-ref="a:${esc(l.slug)}"><a href="${up}${esc(l.href || `a/${l.slug}.html`)}" title="${T.lvTitle(j + 1, esc(short(l.title)))}">${j + 1}</a></li>`).join("")}</ol>
  <span class="qbar-stars" data-stars aria-label="${T.starsAria}"><i data-s="r" title="${T.r}">★</i><i data-s="q" title="${T.q}">★</i><i data-s="p" title="${T.p}">★</i></span></div>`;
}

/* 教程文章页底部：过关卡（这一关的三颗星、下一关、回关卡地图）。星和文案由 quest.js 按记录更新 */
export function seriesNavHtml(slug, series, { up = "../", goals = [], lang = "zh" } = {}) {
  const w = where(slug, series, goals), T = TX[lang] || TX.zh;
  if (!w) return "";
  const { s, g, i, n } = w, last = i === n - 1, nx = s.lessons[i + 1], pv = s.lessons[i - 1];
  const home = g ? `${up}l/${esc(g.k)}.html` : `${up}learn.html`;
  const go = last
    ? (g && g.stages.length ? `<a class="btn lr-next" href="${home}#stages">${T.toSide(esc(g.title))}</a>` : `<a class="btn lr-next" href="${up}learn.html">${T.toNext}</a>`)
    : `<a class="btn lr-next" href="${up}${esc(nx.href || `a/${nx.slug}.html`)}">${T.nextLv(esc(short(nx.title)))}</a>`;
  return `<section class="qend${last ? " qend-last" : ""}" data-qend="${esc(slug)}" aria-label="${T.endAria}">
  <div class="qend-h"><span><a href="${home}#course">${T.home}${g ? ` · ${esc(g.title)}` : ""}</a> · ${esc(s.title)}</span><small>${T.nOf(i + 1, n)}</small></div>
  <div class="qend-b">
    <div class="qend-seal" aria-hidden="true"><b>${last ? T.sealLast : T.seal}</b></div>
    <div class="qend-t">
      <h3 data-qend-h>${T.h(i + 1, last)}</h3>
      <ul class="qend-stars">
        <li data-s="r"><i>★</i>${T.sr}<small>${T.srs}</small></li>
        <li data-s="q"><i>★</i>${T.sq}<small><a href="#quiz-start" data-jump-quiz>${T.sqs}</a></small></li>
        <li data-s="p"><i>★</i>${T.sp}<small><a href="#practice" data-jump-practice>${T.sps}</a></small></li>
      </ul>
    </div>
  </div>
  <div class="qend-act">${go}<a class="qend-map" href="${home}#course">${T.map}</a>${pv ? `<a class="qend-prev" href="${up}${esc(pv.href || `a/${pv.slug}.html`)}">${T.prev}</a>` : ""}</div>
</section>`;
}

/* 英文版课程标题统一写成「<系列短名>, lesson N: <标题>」：翻译模型每次给的前缀不一样（Coding Lesson 7、Launch lesson 1……），
   翻译完写文件前和 tools/tutorial/en_titles.mjs 都用这个函数统一 */
export const SERIES_SHORT_EN = { "work-basics": "Everyday work", "prompt-basics": "Prompting", "llm-how": "How AI works", "agent-basics": "Agents", "docs-basics": "Your documents", "local-basics": "Local AI", "ai-coding": "Coding with AI", "ai-ship": "Ship and share", "image-basics": "Images with AI", "video-basics": "Video with AI", "voice-basics": "Voiceovers with AI", "fde": "FDE" };
export function tutorialTitleEn(title, slug, series) {
  const s = series.find(x => (x.lessons || []).includes(slug)); if (!s) return title;
  const n = s.lessons.indexOf(slug) + 1, short = SERIES_SHORT_EN[s.k] || s.title;
  const m = String(title).match(/^[^:：]{0,60}\blesson\s*\d+\s*[:：]\s*(.+)$/i);
  let rest = (m ? m[1] : title).trim();
  rest = rest.charAt(0).toUpperCase() + rest.slice(1);
  return `${short}, lesson ${n}: ${rest}`;
}
