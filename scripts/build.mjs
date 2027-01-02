#!/usr/bin/env node
import crypto from "node:crypto";
/* 第 8 步：把 content/articles 里的文章生成静态网站到 dist/
   首页 index.html、每篇 a/<slug>.html、关于页 about.html、订阅源 rss.xml、sitemap.xml、robots.txt、404.html，
   英文版在 en/ 下（en/index.html、en/a/<slug>.html、en/about.html、en/rss.xml），文章来自 content/en（scripts/translate.mjs 生成），
   以及给 App 和第三方用的只读内容 API：api/v1/{index,articles,categories}.json、api/v1/articles/<slug>.json */
import fs from "node:fs";
import { execFileSync } from "node:child_process";
import path from "node:path";
import { CONTENT, CONTENT_EN, DIST, SITE, ROOT } from "./lib/paths.mjs";
import { readJson } from "./lib/store.mjs";
import { sha } from "./lib/text.mjs";
import { coverHtml, ogCardHtml } from "./lib/cover.mjs";
import { sourceHash } from "./lib/translate.mjs";
import { qrSvg } from "./lib/qr.mjs";
import { topicsOf, topicList } from "./lib/topics.mjs";
import { coverObject, coverObjectsByDay } from "./lib/cover-object.mjs";
import { renderArticleBody, esc, setFigLang, setPlainZh } from "../site/assets/components.js";
import { articleMarkdown } from "./lib/markdown.mjs";
import { buildWeeks, weekHtml } from "./lib/weekly.mjs";
import { loadSeries, resolveSeries, seriesProblems, seriesNavHtml, questBarHtml } from "./lib/tutorials.mjs";
import { loadGlossary, glossaryProblems, glossLinker, glossaryHtml } from "./lib/glossary.mjs";
import { deepDiveNames, linkDeepDives } from "./lib/deep-dive-links.mjs";
import { loadSkills, skillProblems, skillTreeHtml } from "./lib/skills.mjs";
import { loadCourses, courseProblems, coursesListing, courseDetail } from "./lib/courses.mjs";
import { setLearnLang, startProblems, loadLearn, resolveLearn, learnProblems, groupGoals, listingHtml as learnListing, detailHtml as learnDetail, learnNavHtml, redirectHtml, tutorialsRedirectHtml, OLD_ROUTES } from "./lib/learn.mjs";
import { loadIdeas, listingHtml as ideasListing, detailHtml as ideaDetail, ideaIndex } from "./lib/ideas.mjs";
import { railHtml } from "./lib/rail.mjs";
import { pricesPageHtml } from "./lib/prices-page.mjs";

const SITE_NAME = "玲珑玉 Lyra-Jade";
const SITE_URL = (process.env.WG_SITE_URL || "https://example.com").replace(/\/$/, "");
/* Cloudflare Web Analytics 的站点令牌（仓库变量 WG_CF_ANALYTICS）；没配就不加统计脚本 */
const CF = (process.env.WG_CF_ANALYTICS || "").trim();
const ANALYTICS = /^[A-Za-z0-9]{16,64}$/.test(CF) ? `<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token":"${CF}"}'></script>` : "";
const CONTACT = (process.env.WG_CONTACT_EMAIL || "").trim();
/* 勘误和作者请求：链到 GitHub Issue 表单（.github/ISSUE_TEMPLATE），网址和标题预先填好 */
const REPO = (process.env.WG_REPO || process.env.GITHUB_REPOSITORY || "ExcaliburX-Bot/Lyra-Jade").trim();
const issueUrl = (tpl, title, page) => `https://github.com/${REPO}/issues/new?template=${tpl}.yml&title=${encodeURIComponent(title)}${page ? `&page=${encodeURIComponent(page)}` : ""}`;
/* 每篇单独的分享图：WG_OG=1 时构建写出卡片 HTML（dist/og/_src/），再由 scripts/og.mjs 截成 PNG。没开就都用通用图 */
const OG = process.env.WG_OG === "1";
const OGIMAGE = `${SITE_URL}/assets/og.png`;
const CAT_NAME = { product: "产品发布", research: "研究解读", deep: "深度", biz: "商业动态", howto: "AI 实操", visual: "商业视觉实战", insight: "洞察", paper: "论文精读", tutorial: "教程", pick: "精选好文", other: "其他" };
const CAT_NAME_EN = { product: "Launches", research: "Research", deep: "Deep dives", biz: "Business", howto: "How-to", visual: "Visual work", insight: "Insights", paper: "Paper deep dives", tutorial: "Tutorials", pick: "Editor's picks", other: "Other" };
/* 论文书单（content/papers/library.json）：论文精读页下面的待读清单，精读过的链到文章 */
const LIBRARY = readJson(path.join(ROOT, "content/papers/library.json")) || { areas: [], papers: [] };
/* 英文页书单上的机构名：书单里写中文的换成英文，“某某 等”换成 et al. */
const ORG_EN = { "斯坦福大学": "Stanford", "普林斯顿大学": "Princeton", "华盛顿大学": "University of Washington", "芝加哥大学": "University of Chicago", "东京大学": "University of Tokyo", "厄勒布鲁大学": "Örebro University", "浙江大学": "Zhejiang University", "香港大学": "University of Hong Kong", "字节跳动": "ByteDance", "微软": "Microsoft" };
const orgEn = s => String(s || "").split(" · ").map(x => ORG_EN[x] || x.replace(/ 等$/, " et al.")).join(" · ");
const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const enDate = iso => { const [y, m, d] = String(iso).split("-").map(Number); return `${MON[m - 1]} ${d}, ${y}`; };

/* 页面框架里的固定文案（模板里的 {{U_xxx}}） */
const UI = {
  zh: { sections: "栏目", closeSide: "收起侧栏", openSide: "展开侧栏", rss: "RSS 订阅", rssNote: "新解读发布后自动推送到你的阅读器", brandShort: "玲珑玉",
    search: "搜索", appearance: "外观：深浅色与风格", about: "关于", aboutSite: "关于本站", aiNote: "AI 生成说明", api: "内容 API", toTop: "回到顶部",
    filter: "按栏目筛选", sort: "排列方式", topics: "专题" },
  en: { sections: "Sections", closeSide: "Collapse sidebar", openSide: "Open sidebar", rss: "RSS feed", rssNote: "New explainers land in your reader as soon as they're published", brandShort: "Lyra-Jade",
    search: "Search", appearance: "Appearance: theme and style", about: "About", aboutSite: "About", aiNote: "How we use AI", api: "Content API", toTop: "Back to top",
    filter: "Filter by section", sort: "Sort", topics: "Topics" }
};

const tpl = fs.readFileSync(path.join(SITE, "templates/page.html"), "utf8");
const listingTpl = fs.readFileSync(path.join(SITE, "templates/listing.html"), "utf8");
const ARCHIVE_RE = /<!--ARCHIVE-->([\s\S]*?)<!--\/ARCHIVE-->/;   /* 「按月份看全部」：论文精读页把它挪到页面最下面 */
/* 灵感引擎条目（首页右侧栏也要用，所以先读） */
const IDEAS = loadIdeas(path.join(ROOT, "content/ideas"));
/* 市场快照：发布工作流先跑 scripts/markets.mjs 写到 WG_MARKETS 指的文件；没有就不显示市场卡片 */
const MARKETS = (() => { try { return process.env.WG_MARKETS ? JSON.parse(fs.readFileSync(process.env.WG_MARKETS, "utf8")) : null; } catch { return null; } })();
/* 侧栏的模型价格和热门开源项目：发布工作流先跑 scripts/side-data.mjs 写到 WG_SIDE 指的文件 */
const SIDE = (() => { try { return process.env.WG_SIDE ? JSON.parse(fs.readFileSync(process.env.WG_SIDE, "utf8")) : null; } catch { return null; } })();
const fill = (t, v) => t.replace(/\{\{(\w+)\}\}/g, (m, k) => v[k] ?? "");
const safeJson = x => JSON.stringify(x).replace(/</g, "\\u003c");
const textLen = a => (a.sections || []).flatMap(s => s.blocks.map(b => b.p || (b.list || []).join(""))).join("").length;
const wordLen = a => (a.sections || []).flatMap(s => s.blocks.map(b => b.p || (b.list || []).join(" "))).join(" ").split(/\s+/).filter(Boolean).length;

/* 排序按「在本站上线的时间」，不按原文日期：晚几天才写的稿子也排在最前面，原文日期另外显示。
   上线时间取这篇文章文件第一次进入仓库的提交时间（部署时要完整历史：deploy.yml 的 fetch-depth: 0）；取不到就退回原文日期 */
const firstCommit = file => {
  try {
    const out = execFileSync("git", ["log", "--diff-filter=A", "--format=%cI", "--", file], { cwd: ROOT, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim().split("\n").filter(Boolean);
    return out.length ? out[out.length - 1] : null;
  } catch { return null; }
};
const bjDay = iso => new Date(iso).toLocaleDateString("sv-SE", { timeZone: "Asia/Shanghai" });
const articles = fs.existsSync(CONTENT) ? fs.readdirSync(CONTENT).filter(f => f.endsWith(".json"))
  .map(f => { const a = readJson(path.join(CONTENT, f)); if (a) a._pub = firstCommit(path.join(CONTENT, f)) || `${a.date}T00:00:00+08:00`; return a; })
  .filter(a => a && a.status === "published")
  .sort((a, b) => b._pub.localeCompare(a._pub) || b.date.localeCompare(a.date) || a.title.localeCompare(b.title)) : [];
for (const a of articles) { a._day = bjDay(a._pub); a._topics = topicsOf(a); }

/* 英文版：只收和当前中文稿对得上的译文（中文稿改过、还没重翻的先不显示，免得中英文事实不一致）。
   上线时间、核对状态、编号跟中文稿走 */
const articlesEn = articles.map(zh => {
  const en = readJson(path.join(CONTENT_EN, `${zh.slug}.json`));
  if (!en || en.translated_from !== sourceHash(zh)) return null;
  return { ...en, _pub: zh._pub, _day: zh._day, _topics: zh._topics, verified: zh.verified, status: zh.status, no: zh.no, _nchk: (zh.claims || []).length };
}).filter(Boolean);
const hasEn = new Set(articlesEn.map(a => a.slug));

/* 教程（content/tutorials.json 定系列，每课是 category 为 tutorial 的文章）；只有中文版 */
const minOf = a => a.readMinutes || Math.max(3, Math.ceil(textLen(a) / 450));
const SERIES_RAW = loadSeries(path.join(ROOT, "content/tutorials.json"));
const SERIES = resolveSeries(SERIES_RAW, { articles, minOf });
for (const m of seriesProblems(SERIES_RAW, { articles })) console.warn(`教程：${m}`);
/* 边做边学（content/learn.json）：站上所有“学”的内容的唯一入口。按板块分的学习方向，每个方向先是本站系列课，
   再是外部好资料和论文精读，不收新闻；只有中文版 */
const LEARN_RAW = loadLearn(path.join(ROOT, "content/learn.json"));
const LEARN = resolveLearn(LEARN_RAW.goals, { articles, minOf, series: SERIES });
groupGoals(LEARN, LEARN_RAW.groups);   /* 给每个方向编上目录里的序号 */
for (const m of learnProblems(LEARN_RAW.goals, { articles, groups: LEARN_RAW.groups, series: SERIES_RAW })) console.warn(`边做边学：${m}`);
/* 在线课程（content/courses.json）：别人办的免费课，加上我们写的「怎么上」。只有中文版，见 scripts/lib/courses.mjs */
const COURSES = loadCourses(path.join(ROOT, "content/courses.json"));
for (const m of courseProblems(COURSES, { articles, goals: LEARN_RAW.goals })) console.warn(`在线课程：${m}`);
/* 概念小词典（content/glossary.json）：glossary.html，课程和论文精读正文里的词自动链过去 */
const GLOSS = loadGlossary(path.join(ROOT, "content/glossary.json"));
for (const m of glossaryProblems(GLOSS, { articles })) console.warn(`概念小词典：${m}`);
const GLOSS_LINK = glossLinker(GLOSS);
for (const m of startProblems(LEARN_RAW.start, { articles, goals: LEARN_RAW.goals })) console.warn(`边做边学：${m}`);
/* 技能树（content/skills.json）：learn.html 上的一段，见 scripts/lib/skills.mjs */
const SKILLS = loadSkills(path.join(ROOT, "content/skills.json")), SKILLS_EN = loadSkills(path.join(ROOT, "content/skills.en.json"));
for (const m of skillProblems(SKILLS, { goals: LEARN_RAW.goals, series: SERIES_RAW })) console.warn(`技能树：${m}`);
/* 边做边学英文版：content/learn.en.json、tutorials.en.json、glossary.en.json 和中文版同结构，只是文字是英文（结构一致由 test/learn-en.test.mjs 检查）。
   课和论文精读有英文版就链英文页；还没翻的链回中文页，并标「In Chinese」 */
const LEARN_RAW_EN = loadLearn(path.join(ROOT, "content/learn.en.json"));
const SERIES_RAW_EN = loadSeries(path.join(ROOT, "content/tutorials.en.json"));
const GLOSS_EN = loadGlossary(path.join(ROOT, "content/glossary.en.json"));
const LEARN_EN_ON = LEARN_RAW_EN.goals.length > 0;
const enLearnArticles = articles.filter(a => a.category === "tutorial" || a.category === "paper").map(a => articlesEn.find(x => x.slug === a.slug) || { ...a, _zh: true });
const enHref = k => hasEn.has(k) ? `a/${k}.html` : `../a/${k}.html`;
setLearnLang("en");
const SERIES_EN = resolveSeries(SERIES_RAW_EN, { articles: enLearnArticles, minOf, hrefOf: enHref });
const LEARN_EN = resolveLearn(LEARN_RAW_EN.goals, { articles: enLearnArticles, minOf, series: SERIES_EN, hrefOf: enHref });
groupGoals(LEARN_EN, LEARN_RAW_EN.groups);
setLearnLang("zh");
const GLOSS_LINK_EN = glossLinker(GLOSS_EN);
/* 「见《CLIP》精读」自动链到那一篇（scripts/lib/deep-dive-links.mjs）。英文页对照中文版同一处找名字；那一篇还没有英文版时链到中文页 */
const DIVES = deepDiveNames(articles), ZH_BY_SLUG = new Map(articles.map(a => [a.slug, a]));
const ddMiss = [];
const withDives = (a, en) => linkDeepDives(a, { names: DIVES, lang: en ? "en" : "zh", zh: en ? ZH_BY_SLUG.get(a.slug) : null,
  href: en ? k => hasEn.has(k) ? `${k}.html` : `../../a/${k}.html` : k => `${k}.html`, onMiss: m => { if (!en) ddMiss.push(`${a.slug} → 《${m.said}》`); } });
{ const dir = path.join(SITE, "assets/plain"), fl = fs.existsSync(dir) ? fs.readdirSync(dir) : [];
  setPlainZh(fl.filter(f => f.endsWith(".svg") && !f.endsWith(".en.svg") && /[\u4e00-\u9fff]/.test(fs.readFileSync(path.join(dir, f), "utf8"))).map(f => f.slice(0, -4)), fl.filter(f => f.endsWith(".en.svg")).map(f => f.slice(0, -7))); }
for (const m of glossaryProblems(GLOSS_EN, { articles })) console.warn(`概念小词典（英文）：${m}`);
const lessonGoalEn = slug => { const s = SERIES_EN.find(x => x.lessons.some(l => l.slug === slug)); return s && LEARN_EN.find(g => g.k === s.learn); };
const lessonGoal = slug => { const s = SERIES.find(x => x.lessons.some(l => l.slug === slug)); return s && LEARN.find(g => g.k === s.learn); };
/* 不算新闻的栏目：只出现在自己的页面上，不进首页、专题、今日精选 */
const NOT_NEWS = new Set(["paper", "tutorial", "pick"]);

/* 「今天」按北京时间算，和文章的上线日（_day）同一个时区；原来用 UTC，北京时间 0–8 点构建时会差一天 */
const today = bjDay(new Date().toISOString());
fs.rmSync(DIST, { recursive: true, force: true });
fs.mkdirSync(path.join(DIST, "a"), { recursive: true });
fs.cpSync(path.join(SITE, "assets"), path.join(DIST, "assets"), { recursive: true });

/* 一种语言一套页面。dir：放在哪个子目录；base：页面到网站根（资源、API）的相对路径由深度决定 */
const LANGS = {
  zh: { lang: "zh", html: "zh-CN", dir: "", list: articles, cat: CAT_NAME, siteDesc: "每天从一手来源和高质量个人长文里挑出值得讲的 AI 内容，用文字和动态图讲透。",
    titleTail: SITE_NAME, home: "AI 解读", altLabel: "EN", altTitle: "English edition", altLang: "en" },
  en: { lang: "en", html: "en", dir: "en/", list: articlesEn, cat: CAT_NAME_EN, siteDesc: "The AI releases and essays worth understanding, explained from the original sources, every day.",
    titleTail: "Lyra-Jade", home: "AI Explained", altLabel: "中文", altTitle: "中文版", altLang: "zh-CN" }
};
const abs = (L, p) => `${SITE_URL}/${L.dir}${p}`.replace(/\/index\.html$/, "/");
/* 只有中文版的页面：灵感引擎 */
const LEARN_PAGE = page => page === "glossary.html" || page === "learn.html" || page.startsWith("l/");
const zhOnly = page => (LEARN_PAGE(page) && !LEARN_EN_ON) || page === "ideas.html" || page.startsWith("i/") || page === "courses.html" || page.startsWith("c/") || page === "tutorials.html" || page === "weekly.html" || page.startsWith("w/");
/* 同一页面在另一种语言里的地址（相对当前页面）；另一边没有这篇时退回那边的首页 */
function alt(L, depth, page) {
  const up = "../".repeat(depth);
  if (L.lang === "zh") return `${up}en/${page && !zhOnly(page) && (!page.startsWith("a/") || hasEn.has(page.slice(2, -5))) ? page : "index.html"}`;
  return `${"../".repeat(depth + 1)}${page || "index.html"}`;
}
function hreflang(page) {
  const zh = `${SITE_URL}/${page}`.replace(/\/index\.html$/, "/");
  const enOk = !zhOnly(page) && (!page.startsWith("a/") || hasEn.has(page.slice(2, -5)));
  return [`<link rel="alternate" hreflang="zh-CN" href="${zh}">`, enOk ? `<link rel="alternate" hreflang="en" href="${SITE_URL}/en/${page}">`.replace(/\/index\.html"/, '/"') : "",
    `<link rel="alternate" hreflang="x-default" href="${zh}">`].filter(Boolean).join("\n");
}

/* 分享：手机上直接调系统分享面板（里面有微信、X 等）；电脑上展开菜单：分享到 X、复制链接、微信扫码 */
function shareHtml(L, a, url, where) {
  const en = L.lang === "en";
  const T = en ? { btn: "Share", x: "Share on X", copy: "Copy link", md: "Copy as Markdown", dl: "Download .md", wx: "Scan with WeChat", wxNote: "Scan with your phone to open it in WeChat, then share", qr: "QR code for this article" }
    : { btn: "分享", x: "分享到 X", copy: "复制链接", md: "复制 Markdown", dl: "下载 .md", wx: "微信扫一扫", wxNote: "用手机微信扫码打开，再转发给朋友或朋友圈", qr: "这篇文章的二维码" };
  const xUrl = `https://x.com/intent/tweet?text=${encodeURIComponent(a.title)}&url=${encodeURIComponent(url)}`;
  return `<div class="share share-${where}" data-share data-title="${esc(a.title)}" data-url="${esc(url)}" data-text="${esc(a.summary)}">
      <button class="btn btn-ghost share-btn" data-share-open aria-expanded="false"><svg class="i"><use href="#i-share"/></svg><span>${T.btn}</span></button>
      <div class="share-menu" role="menu">
        <a role="menuitem" href="${esc(xUrl)}" target="_blank" rel="noopener"><b class="share-x">𝕏</b><span>${T.x}</span></a>
        <button role="menuitem" data-share-copy><svg class="i"><use href="#i-link"/></svg><span>${T.copy}</span></button>
        <button role="menuitem" data-md-copy="${esc(a.slug)}.md"><svg class="i"><use href="#i-md"/></svg><span>${T.md}</span></button>
        <a role="menuitem" href="${esc(a.slug)}.md" download><svg class="i"><use href="#i-download"/></svg><span>${T.dl}</span></a>
        <div class="share-qr"><div class="share-qr-h"><svg class="i"><use href="#i-qr"/></svg><span>${T.wx}</span></div>${qrSvg(url, { label: T.qr })}<p>${T.wxNote}</p></div>
      </div>
    </div>`;
}

/* 静态资源加版本号（内容的短哈希）：改了样式或脚本，浏览器就不会拿缓存里的旧文件配新页面 */
const ASSET_V = Object.fromEntries(["site.css", "themes/coss.css", "themes/jade.css", "cover-art.js", "logos.js", "app.js", "components.js", "ideas.css", "ideas.js", "learn.css", "learn.js", "skills.js", "quest.js", "weekly.css", "markets.js", "prices.js"].map(f => [f, crypto.createHash("sha1").update(fs.readFileSync(path.join(SITE, "assets", f))).digest("hex").slice(0, 8)]));
const versioned = html => html.replace(/assets\/(site\.css|themes\/coss\.css|themes\/jade\.css|cover-art\.js|logos\.js|app\.js|components\.js|ideas\.css|ideas\.js|learn\.css|learn\.js|skills\.js|quest\.js|weekly\.css|markets\.js|prices\.js)(?=["'])/g, (m, f) => `assets/${f}?v=${ASSET_V[f]}`);
function render(L, { page, depth, title, desc, bodyClass = "", main, data, ogType = "website", ogImage = OGIMAGE }) {
  const base = "../".repeat(depth + (L.dir ? 1 : 0)) || "./";
  const home = "../".repeat(depth) || "./";
  const ui = Object.fromEntries(Object.entries(UI[L.lang]).map(([k, v]) => [`U_${k}`, v]));
  /* 页面数据里的文章索引如果就是这一语言的完整索引，改成引用外部文件 */
  let pageData = data, dataJs = "";
  if (data && L.index && data.articles === L.index) { const { articles, ...rest } = data; pageData = rest; dataJs = `<script src="${base}assets/data/${L.dataFile}"></script>`; }
  const vars = { ...ui, ANALYTICS, DATAJS: dataJs, OGIMAGE: ogImage, OGTYPE: ogType, HTMLLANG: L.html, LANG: L.lang, BASE: base, HOME: home, TITLE: title, DESC: desc, BODYCLASS: bodyClass,
    URL: abs(L, page), ALTURL: alt(L, depth, page), ALTLABEL: L.lang === "en" || articlesEn.length ? L.altLabel : "", ALTTITLE: L.altTitle, ALTLANG: L.altLang, HREFLANG: hreflang(page), DATA: safeJson(pageData) };
  const out = path.join(DIST, L.dir, page);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, versioned(fill(tpl, { ...vars, MAIN: fill(main, vars) })));
}

/* 封面物件按中文版的发布日分配：同一天的卡片尽量不用同一个物件（英文版沿用） */
const OBJ_BY_DAY = coverObjectsByDay(articles);

function buildLang(L) {
  const list = L.list, en = L.lang === "en";
  const index = list.map((a, i) => ({
    id: a.slug, no: a.no ?? list.length - i, slug: a.slug, date: a._day, src: a.date, cat: a.category, co: a.publisher, title: a.title, summary: a.summary,
    min: a.readMinutes || (en ? Math.max(3, Math.ceil(wordLen(a) / 230)) : Math.max(3, Math.ceil(textLen(a) / 450))), verified: !!a.verified, pod: null,
    v: parseInt(sha(a.slug, 4), 16) % 5, h: parseInt(sha(a.slug + "h", 4), 16) % 360,
    cv: coverHtml(a),  /* 按内容生成的封面（见 lib/cover.mjs） */
    tp: a._topics,     /* 专题（见 lib/topics.mjs） */
    ob: OBJ_BY_DAY.get(a.slug) || coverObject(articles.find(x => x.slug === a.slug) || a),  /* 封面主题物件（见 lib/cover-object.mjs；同一天尽量不撞；英文版沿用中文版） */
    ...(a.category === "pick" && a.original ? { pk: { o: a.original.title, by: a.original.author, v: a.original.venue || "",   /* 精选好文：剪报卡片用的原文题录和各种结论章的数量 */
      st: Object.fromEntries(["solid", "tool", "mixed", "discount"].map(k => [k, (a.sections || []).filter(s => s.stamp === k).length])) } } : {})
  }));
  const minOf = a => index.find(x => x.slug === a.slug).min;
  /* 今日精选：最新上线的一篇（人工核对过的优先，但只在最近两天内找） */
  /* 论文精读只出现在论文精读页：首页（AI 解读）、专题、今日精选都不算它 */
  const news = list.filter(a => !NOT_NEWS.has(a.category));
  const featured = (news.find(a => a.verified && a._day >= bjDay(new Date(Date.now() - 2 * 864e5).toISOString())) || news[0])?.slug || null;
  /* 专题：两种语言用同一组（按中文版定），英文的篇数按英文版算 */
  const topics = topicList(news, L.lang, { keys: TOPIC_KEYS });
  /* 搜索弹窗也要能搜到灵感和学习方向（只有中文版有这两个栏目），这里放一份精简的索引 */
  const find = en ? (LEARN_EN_ON ? { learn: LEARN_EN.map(g => ({ k: g.k, t: g.title, s: g.goal })), terms: GLOSS_EN.terms.map(t => ({ k: t.k, t: t.term, s: [...(t.match || []), t.short].join(" ") })) } : null) : { ideas: IDEAS.map(it => ({ id: it.id, t: it.title, s: it.summary, b: it.band })), learn: LEARN.map(g => ({ k: g.k, t: g.title, s: g.goal })), courses: COURSES.courses.map(c => ({ k: c.k, t: c.zh, s: [c.name, c.by, c.get].join(" ") })), terms: GLOSS.terms.map(t => ({ k: t.k, t: t.term, s: [t.en, ...(t.match || []), t.short].join(" ") })) };
  const data = { articles: index, featured, today, topics, ...(find ? { find } : {}) };
  /* 文章索引单独成文件：每页只引用，不再内联（原来每页都带约 230 KB）。文件名带内容哈希，浏览器读过一次就一直用缓存 */
  const idxJs = `window.SITE_ARTICLES=${safeJson(index)};`;
  L.dataFile = `articles.${L.lang}.${crypto.createHash("sha1").update(idxJs).digest("hex").slice(0, 10)}.js`;
  L.index = index;
  fs.mkdirSync(path.join(DIST, "assets", "data"), { recursive: true });
  fs.writeFileSync(path.join(DIST, "assets", "data", L.dataFile), idxJs);

  /* 首页 */
  const rail = railHtml({ lang: L.lang, ideas: IDEAS, markets: MARKETS, papers: list.filter(a => a.category === "paper"), side: SIDE });
  /* 模型价格速查页：快照没取到时，页面脚本在读者浏览器里现取 */
  render(L, { page: "prices.html", depth: 0, title: en ? `Model prices · ${L.titleTail}` : `模型价格速查 · ${SITE_NAME}`,
    desc: en ? "List prices of major AI models on OpenRouter: input, output, context length, listing date." : "各家大模型在 OpenRouter 上的标价：输入、输出价格，上下文长度，上架时间，一张表比价。",
    main: pricesPageHtml({ models: SIDE?.models || [], updated: SIDE?.updated || "", lang: L.lang }), data: { ...data, section: "prices" } });
  render(L, { page: "index.html", depth: 0, title: en ? `AI Explained · ${L.titleTail}` : `AI 解读 · ${SITE_NAME}`, desc: L.siteDesc, main: listingTpl.replace("<!--RAIL-->", rail), data });

  /* 论文精读页：papers.html，最上面是最新一篇，接着是学习路线、论文书单，最下面按时间看全部 */
  const done = new Map(list.filter(a => a.category === "paper" && a.paper).map(a => [a.paper.arxiv || a.paper.url, a]));
  const libItems = LIBRARY.papers.map(p => ({ ...p, art: done.get(p.arxiv) || done.get(p.url) }));
  const libHtml = `<section class="wrap library" id="library">
    <div class="lib-h"><h2>${en ? "Reading list" : "论文书单"}</h2><p>${en ? `${libItems.length} papers on our list · <b>${libItems.filter(p => p.art).length}</b> explained so far. We work through them one at a time, each explained in depth.` : `共 ${libItems.length} 篇 · 已精读 <b>${libItems.filter(p => p.art).length}</b> 篇。我们一篇一篇讲透，标着「已精读」的点开就能看。`}</p></div>
    ${LIBRARY.areas.map(ar => { const items = libItems.filter(p => p.area === ar.k); if (!items.length) return "";
      items.sort((x, y) => (!!y.art - !!x.art) || (x.year || 0) - (y.year || 0));
      return `<div class="lib-area"><h3>${esc(en ? ar.en : ar.zh)}<small>${items.length}</small></h3><ul>${items.map(p => {
        const name = en ? (p.name_en || p.name) : p.name, sub = p.title && p.title !== name ? p.title : "";
        const meta = [en ? orgEn(p.org || p.author) : p.org || p.author, p.year].filter(Boolean).join(" · ");
        const extra = p.extra ? `<i class="lib-x" title="${en ? "Added to round out the curriculum" : "为体系化学习补充的论文"}">${en ? "added" : "补充"}</i>` : "";
        return `<li id="p-${esc(p.id)}" class="${p.art ? "done" : ""}">${p.art ? `<a href="a/${p.art.slug}.html">` : p.url ? `<a href="${esc(p.url)}" target="_blank" rel="noopener">` : "<div>"}<b>${esc(name)}${extra}</b>${sub ? `<span class="lib-t">${esc(sub)}</span>` : ""}<span class="lib-m">${esc(meta)}</span><em>${p.art ? (en ? "Read the deep dive →" : "已精读 →") : p.url ? (en ? "Coming up · original paper ↗" : "待精读 · 看原文 ↗") : (en ? "Coming up" : "待精读")}</em>${p.art || p.url ? "</a>" : "</div>"}</li>`; }).join("")}</ul></div>`; }).join("")}
  </section>`;
  /* 学习路线：几条按顺序读的主线，每条显示精读进度；书单是全集，路线是推荐的精读顺序 */
  const byId = new Map(libItems.map(p => [p.id, p]));
  const NUM = "一 二 三 四 五 六 七 八 九 十 十一 十二 十三 十四 十五 十六 十七 十八 十九 二十 二十一 二十二 二十三 二十四 二十五 二十六 二十七 二十八 二十九 三十".split(" ");
  const trackIds = new Set((LIBRARY.tracks || []).flatMap(t => t.ids));
  const tracksHtml = (LIBRARY.tracks || []).length ? `<section class="wrap lpaths" id="paths">
    <div class="lib-h"><h2>${en ? "Learning paths" : "学习路线"}</h2><p>${en ? `${LIBRARY.tracks.length} paths through the field, each read in order · <b>${[...trackIds].filter(id => byId.get(id)?.art).length}</b> of ${trackIds.size} papers explained so far. Deep dives follow these paths; the full reading list is below.` : `${LIBRARY.tracks.length} 条主线，每条按顺序读 · ${trackIds.size} 篇里已精读 <b>${[...trackIds].filter(id => byId.get(id)?.art).length}</b> 篇。精读按主线的顺序写，完整书单在下面。`}</p></div>
    ${LIBRARY.tracks.map((t, ti) => { const items = t.ids.map(id => byId.get(id)).filter(Boolean), n = items.filter(p => p.art).length;
      return `<div class="lpath" id="path-${esc(t.k)}"><div class="tr-h"><span class="tr-n">${en ? `Path ${ti + 1}` : `主线${NUM[ti] || ti + 1}`}</span><h3>${esc(en ? t.en : t.zh)}</h3><small>${en ? `${n} / ${items.length} explained` : `已精读 ${n} / ${items.length}`}</small></div>
        <p>${esc(en ? t.den : t.dzh)}</p><div class="tr-bar"><span style="width:${Math.round(100 * n / items.length)}%"></span></div>
        <ol>${items.map((p, i) => { const name = en ? (p.name_en || p.name) : p.name;
          return `<li class="${p.art ? "done" : ""}"><a href="${p.art ? `a/${p.art.slug}.html` : `#p-${esc(p.id)}`}"><i>${i + 1}</i><b>${esc(name)}</b><small>${esc(String(p.year || ""))}</small></a></li>`; }).join("")}</ol></div>`; }).join("")}
  </section>` : "";
  render(L, { page: "papers.html", depth: 0, title: en ? `Paper deep dives · ${L.titleTail}` : `论文精读 · ${SITE_NAME}`,
    desc: en ? "The AI papers that matter, explained in depth and in plain language." : "把重要的 AI 论文讲透：有深度，也让普通人看得懂。", main: listingTpl.replace(ARCHIVE_RE, "") + tracksHtml + libHtml + `<div class="wrap">${listingTpl.match(ARCHIVE_RE)[1]}</div>`, data: { ...data, section: "paper" } });

  /* 精选好文页：picks.html，只有中文版。放值得精读的外部好文：原文题录 + 逐节转述 + 精读 */
  if (!en) render(L, { page: "picks.html", depth: 0, title: `精选好文 · ${SITE_NAME}`,
    desc: "我们读到的特别好的文章：附原文链接，逐节讲清它说了什么、哪些站得住、哪些要打折扣。", bodyClass: "sec-pick", main: listingTpl, data: { ...data, section: "pick" } });

  /* 专题页：t/<专题>.html，和首页同一个列表模板，只显示这个专题的文章 */
  for (const tp of topics) {
    render(L, { page: `t/${tp.k}.html`, depth: 1, title: en ? `${tp.name} · AI Explained · ${L.titleTail}` : `${tp.name} 专题 · ${SITE_NAME}`,
      desc: en ? `Every Lyra-Jade explainer about ${tp.name} (${tp.sub}), from the original sources.` : `玲珑玉关于 ${tp.name}（${tp.sub}）的全部解读，以一手来源为依据。`, main: listingTpl, data: { ...data, topic: tp.k } });
  }

  /* 论文精读的路线导航：这篇论文在哪几条路线里，前后各是哪篇（已精读链到文章，没精读链到书单） */
  function pathNav(a) {
    if (a.category !== "paper") return "";
    const me = libItems.find(p => p.art === a);
    if (!me) return "";
    const rows = (LIBRARY.tracks || []).map((t, ti) => ({ t, ti, items: t.ids.map(id => byId.get(id)).filter(Boolean) }))
      .map(r => ({ ...r, i: r.items.findIndex(p => p.id === me.id) })).filter(r => r.i >= 0);
    if (!rows.length) return "";
    const nm = p => esc(en ? (p.name_en || p.name) : p.name);
    const link = (p, dir) => !p ? `<span class="pn-${dir} pn-none"></span>`
      : `<a class="pn-${dir}${p.art ? "" : " pn-todo"}" href="${p.art ? `${p.art.slug}.html` : `../papers.html#p-${esc(p.id)}`}"><small>${dir === "prev" ? (en ? "← Previous" : "← 上一篇") : (en ? "Next →" : "下一篇 →")}</small><b>${nm(p)}</b>${p.art ? "" : `<i>${en ? "Coming up" : "待精读"}</i>`}</a>`;
    return `<nav class="pathnav" aria-label="${en ? "Learning path" : "学习路线"}">${rows.map(({ t, ti, items, i }) => {
      const last = i === items.length - 1;
      return `<div class="pn"><div class="pn-h"><a href="../papers.html#path-${esc(t.k)}"><span class="tr-n">${en ? `Path ${ti + 1}` : `主线${NUM[ti] || ti + 1}`}</span>${esc(en ? t.en : t.zh)}</a><small>${en ? `${i + 1} of ${items.length}` : `第 ${i + 1} / ${items.length} 篇`}</small></div>
        <div class="pn-row">${link(items[i - 1], "prev")}${last ? `<a class="pn-next pn-end" href="../papers.html#paths"><small>${en ? "End of this path" : "这条路线读完了"}</small><b>${en ? "Pick the next path →" : "选下一条路线 →"}</b></a>` : link(items[i + 1], "next")}</div></div>`; }).join("")}</nav>`;
  }

  /* 文章页 */
  for (const a of list) {
    const rel = list.filter(x => x.slug !== a.slug && x.category === a.category).slice(0, 4);
    const nchk = a._nchk ?? (a.claims || []).length;  /* 中文稿校验时逐条回查过原文存档的数字；英文版沿用中文稿的个数 */
    const T = en ? {
      back: "Back to AI Explained", verified: "Checked by an editor", chk: `${nchk} figures checked against the source`, ai: "AI-assisted", pub: `Published ${enDate(a._day)}`, src: a.paper ? `Paper: ${[a.paper.venue, a.paper.year].filter((x, i, l) => x && !(i && String(l[0]).includes(String(x)))).join(" · ")}` : a.date !== a._day ? `Source dated ${enDate(a.date)}` : "",
      min: `${minOf(a)} min read`, from: `Source: ${a.publisher}`, more: "Keep reading", essay: "Author's view",
      disclose: `${a.essay ? `This piece explains a personal essay by ${esc(a.publisher)}. The views are the author's, not a company announcement. ` : ""}This explainer was written with AI assistance from the ${a.essay ? "original article" : "primary sources"} listed above, then translated and adapted into English by AI. ${nchk ? `All ${nchk} figures cited were checked one by one against the original` : "Key figures were checked against the original"}${a.verified ? " and an editor read it through" : ""}. If anything differs, the original source prevails. <a href="../about.html#ai">How we use AI</a> · Spotted an error? <a href="${esc(issueUrl("erratum", `勘误：${a.title}`, abs(L, `a/${a.slug}.html`)))}" target="_blank" rel="noopener">Report a correction ↗</a>${a.essay ? ` · Wrote the original? <a href="${esc(issueUrl("author-request", `作者请求：${a.title}`, abs(L, `a/${a.slug}.html`)))}" target="_blank" rel="noopener">Ask us to change or remove it ↗</a>` : ""}${CONTACT ? ` or email <a href="mailto:${esc(CONTACT)}">${esc(CONTACT)}</a>` : ""}`
    } : {
      back: "返回 AI 解读", verified: "人工已核对", chk: `${nchk} 个数字已对照原文`, ai: "AI 辅助撰写", pub: `${a._day} 发布`, src: a.original ? `原文 ${[a.original.venue, a.original.date].filter(Boolean).join(" · ")}` : a.paper ? `论文 ${[a.paper.venue, a.paper.year].filter((x, i, l) => x && !(i && String(l[0]).includes(String(x)))).join(" · ")}` : a.date !== a._day ? `原文 ${a.date}` : "",
      min: `约 ${minOf(a)} 分钟`, from: `来源 ${a.publisher}`, more: "继续读", essay: "作者观点",
      disclose: `${a.essay ? `本文解读 ${esc(a.publisher)} 的个人文章，观点属于原作者，不是厂商发布。` : ""}本文由 AI 辅助撰写，依据上方列出的${a.essay ? "作者原文" : "一手来源"}，${nchk ? `文中 ${nchk} 个数字已逐条对照原文` : "关键数字已与原文核对"}${a.verified ? "，并经编辑通读" : ""}。如有出入，请以原文为准。<a href="../about.html#ai">关于我们的内容</a> · 发现错误？<a href="${esc(issueUrl("erratum", `勘误：${a.title}`, abs(L, `a/${a.slug}.html`)))}" target="_blank" rel="noopener">提交勘误 ↗</a>${a.essay ? ` · 你是原文作者？<a href="${esc(issueUrl("author-request", `作者请求：${a.title}`, abs(L, `a/${a.slug}.html`)))}" target="_blank" rel="noopener">想修改或下线 ↗</a>` : ""}${CONTACT ? `，或写信到 <a href="mailto:${esc(CONTACT)}">${esc(CONTACT)}</a>` : ""}`
    };
    const main = `<article class="reader" id="reader">
    ${a.category === "tutorial" ? (g => `<a href="../${g ? `l/${g.k}.html#course` : "learn.html"}" class="back"><svg class="i"><use href="#i-chev-l"/></svg>${en ? (g ? `Back to ${esc(g.title)}` : "Back to Learn by doing") : g ? `返回${esc(g.title)}` : "返回边做边学"}</a>`)(en ? lessonGoalEn(a.slug) : lessonGoal(a.slug)) : a.category === "paper" ? `<a href="../papers.html" class="back"><svg class="i"><use href="#i-chev-l"/></svg>${en ? "Back to paper deep dives" : "返回论文精读"}</a>` : a.category === "pick" ? `<a href="../picks.html" class="back"><svg class="i"><use href="#i-chev-l"/></svg>${en ? "Back to editor's picks" : "返回精选好文"}</a>` : `<a href="../index.html" class="back" data-home><svg class="i"><use href="#i-chev-l"/></svg>${T.back}</a>`}
    <div class="tags"><span class="tag">${esc(L.cat[a.category] || a.category)}</span>${a.essay ? `<a class="tag" href="../about.html#essay">${T.essay}</a>` : ""}${(NOT_NEWS.has(a.category) ? [] : a._topics).map(k => `<a class="tag tag-tp" href="../t/${k}.html">${esc(topics.find(t => t.k === k)?.name || k)}</a>`).join("")}${a.verified ? `<span class="verified"><svg class="i"><use href="#i-check"/></svg>${T.verified}</span>` : `<a class="muted" href="../about.html#ai">${T.ai}</a>`}${nchk ? `<a class="chk" href="../about.html#ai" title="${en ? "Each figure is matched against our archived copy of the source before publishing" : "发布前，每个数字都和存档的原文逐条比对过"}"><svg class="i"><use href="#i-check"/></svg>${esc(T.chk)}</a>` : ""}</div>
    ${a.category === "tutorial" && (!en || LEARN_EN_ON) ? `<link rel="stylesheet" href="../${en ? "../" : ""}assets/learn.css">${en ? questBarHtml(a.slug, SERIES_EN, { goals: LEARN_EN, lang: "en" }) : questBarHtml(a.slug, SERIES, { goals: LEARN })}` : ""}
    <h1>${esc(a.title)}</h1>
    <div class="rmeta-row"><div class="rmeta"><span>${esc(T.pub)}</span>${T.src ? `<span>${esc(T.src)}</span>` : ""}<span>${esc(T.min)}</span><span>${esc(T.from)}</span></div>${shareHtml(L, a, abs(L, `a/${a.slug}.html`), "top")}</div>
    ${renderArticleBody(withDives(a, en), { lang: L.lang, assets: en ? "../../assets/" : "../assets/", gloss: a.category === "tutorial" || a.category === "paper" ? (en ? (LEARN_EN_ON && GLOSS_EN.terms.length ? GLOSS_LINK_EN : null) : GLOSS_LINK) : null })}
    ${pathNav(a)}${en ? (LEARN_EN_ON ? (setLearnLang("en"), seriesNavHtml(a.slug, SERIES_EN, { goals: LEARN_EN, lang: "en" }) + learnNavHtml(`a:${a.slug}`, LEARN_EN) + (setLearnLang("zh"), "")) : "") : seriesNavHtml(a.slug, SERIES, { goals: LEARN }) + learnNavHtml(`a:${a.slug}`, LEARN)}
    ${a.category === "tutorial" && (!en || LEARN_EN_ON) ? `<script defer src="../${en ? "../" : ""}assets/quest.js"></script>` : ""}
    <div class="share-end"><p>${en ? "Found this useful? Pass it on." : "觉得有用？转给需要的朋友。"}</p>${shareHtml(L, a, abs(L, `a/${a.slug}.html`), "end")}</div>
    <p class="md-tools">${en ? "Take it with you:" : "带走这篇："}<button class="linkish" data-md-copy="${esc(a.slug)}.md">${en ? "Copy as Markdown" : "复制 Markdown"}</button><a href="${esc(a.slug)}.md" download>${en ? "Download .md" : "下载 .md"}</a><span>${en ? "for your notes or your own AI" : "贴进笔记，或交给你自己的 AI"}</span></p>
    <aside class="disclose"><svg class="i"><use href="#i-info"/></svg><p>${T.disclose}</p></aside>
    ${rel.length ? `<div class="rel"><h3>${T.more}</h3><div class="toc">${rel.map(x => `<a href="${x.slug}.html"><span>${x._day.slice(5)}</span><span>${esc(x.title)}</span><span>${esc(L.cat[x.category] || "")}</span></a>`).join("")}</div></div>` : ""}
  </article>`;
    let ogImage = OGIMAGE;
    if (OG) {
      const name = `${L.dir.replace("/", "-")}${a.slug}`;
      fs.mkdirSync(path.join(DIST, "og/_src"), { recursive: true });
      fs.writeFileSync(path.join(DIST, "og/_src", `${name}.html`), ogCardHtml(a, { lang: L.lang }));
      ogImage = `${SITE_URL}/og/${name}.png`;
    }
    fs.mkdirSync(path.join(DIST, L.dir, "a"), { recursive: true });
    fs.writeFileSync(path.join(DIST, L.dir, "a", `${a.slug}.md`), articleMarkdown(a, { url: abs(L, `a/${a.slug}.html`), lang: L.lang, nchk: a._nchk ?? (a.claims || []).length }));
    render(L, { page: `a/${a.slug}.html`, depth: 1, title: `${esc(a.title)} · ${L.titleTail}`, desc: esc(a.summary), bodyClass: a.category === "pick" ? "reading sec-pick" : "reading", ogType: "article", main, data: NOT_NEWS.has(a.category) ? { ...data, section: a.category === "tutorial" ? "learn" : a.category } : data, ogImage });  /* 教程页：侧栏高亮“边做边学” */  /* 论文文章页：侧栏高亮“论文精读”，顶栏也写“论文精读” */
  }

  /* RSS */
  const rss = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>${en ? "Lyra-Jade · AI Explained" : `${SITE_NAME} · AI 解读`}</title><link>${SITE_URL}/${L.dir}</link><description>${en ? "The AI releases worth understanding, explained from primary sources." : "每天把最值得看的 AI 新动态讲清楚"}</description><language>${L.html}</language>
${list.slice(0, 30).map(a => `<item><title>${esc(a.title)}</title><link>${abs(L, `a/${a.slug}.html`)}</link><guid>${abs(L, `a/${a.slug}.html`)}</guid><pubDate>${new Date(a._pub).toUTCString()}</pubDate><description>${esc(a.summary)}</description></item>`).join("\n")}
</channel></rss>`;
  fs.writeFileSync(path.join(DIST, L.dir, "rss.xml"), rss);

  /* 关于页 */
  const about = en ? `<article class="reader about" id="reader">
  <a href="index.html" class="back" data-home><svg class="i"><use href="#i-chev-l"/></svg>Back to AI Explained</a>
  <h1>About Lyra-Jade</h1>
  <p class="lede">Every day, Lyra-Jade picks the AI releases worth understanding from vendor blogs, papers and official accounts, along with a few personal essays worth reading, and takes them apart in words and interactive figures: what happened, why it matters and who it's for.</p>
  <h2>Built on original sources</h2>
  <p class="body">Most explainers are built on an official announcement, paper, model card or code repository, linked at the end of the article. We don't rewrite secondhand coverage, chase funding rumors or tell you something is "game-changing".</p>
  <p class="body" id="essay">We also explain a small number of high-quality personal essays: pieces with a clear argument and methods or practices you can reuse. These are marked "Author's view". They are based on the author's own article, linked at the end, and the views are the author's, not a company announcement.</p>
  <h2 id="ai">How we use AI</h2>
  <p class="body">Our explainers are written with AI assistance, and every article says so. Each one is based on the original sources listed at the end, and its key figures are checked against the original one by one; anything that doesn't match isn't published.</p>
  <p class="body">Lyra-Jade is edited in Chinese first. The English edition is translated and adapted from the Chinese by AI, with every number checked against the Chinese version before it goes live. Articles an editor has read through are marked "Checked by an editor". If an article and its source disagree, the source prevails.</p>
  <h2>Labels you'll see</h2>
  <ul class="body">
    <li><b>AI summary</b>: the summary at the top of each article is generated by AI from the sources listed at the end; like the rest of the article, the source prevails.</li>
    <li><b>Author's view</b>: the article explains a personal essay; the views are the author's, not a company announcement.</li>
    <li><b>AI-assisted</b>: key figures checked against the original.</li>
    <li><b>Checked by an editor</b>: an editor has read it against the original.</li>
    <li><b>N figures checked against the source</b>: before publishing, our validator matches every figure in the Chinese edition against our archived copy of the original; an article with a figure it cannot find is not published. N is how many figures were checked.</li>
    <li><b>Illustrative</b>: the example in the figure shows the structure; it isn't data from the source. Data figures name their source.</li>
  </ul>
  <h2>Subscribe</h2>
  <p class="body">Follow new explainers with <a href="rss.xml">RSS</a>. Prefer Chinese? Read the <a href="../index.html">Chinese edition</a>.</p>
  <h2 id="corrections">Corrections and author requests</h2>
  <p class="body">Spotted a fact, figure or quote that doesn't match the source? Use <b>Report a correction</b> at the end of any article, or <a href="${esc(issueUrl("erratum", "勘误：", ""))}" target="_blank" rel="noopener">open a correction form ↗</a>. Please link the original if you can. Confirmed errors are fixed and noted in the article's editor's note.</p>
  <p class="body">If you're the author of something we explain or feature and want it changed or removed, <a href="${esc(issueUrl("author-request", "作者请求：", ""))}" target="_blank" rel="noopener">send an author request ↗</a>. Removal requests are handled promptly and need no reason. Both forms are public GitHub issues and need a GitHub account${CONTACT ? `; you can also email <a href="mailto:${esc(CONTACT)}">${esc(CONTACT)}</a>` : ""}.</p>
</article>` : `<article class="reader about" id="reader">
  <a href="index.html" class="back" data-home><svg class="i"><use href="#i-chev-l"/></svg>返回 AI 解读</a>
  <h1>关于玲珑玉</h1>
  <p class="lede">玲珑玉 Lyra-Jade 每天从厂商官方博客、论文和官方账号里挑出值得讲的 AI 发布，也挑少量值得一读的个人长文，用文字和动态图把它拆开讲透：发生了什么、为什么重要、对谁有用。</p>
  <h2>我们只写有原文出处的事</h2>
  <p class="body">大部分解读的主材料是官方公告、论文、模型卡或代码仓库，文末列出原文链接。我们不转述二手报道，不追融资传闻，也不替你下「颠覆」「最强」这类结论。</p>
  <p class="body" id="essay">我们也解读少量高质量的个人长文：作者有清楚的论点，并给出可以借鉴的方法或实践。这类文章标有「作者观点」，以作者原文为依据，文末链接原文；文中的观点属于作者，不是厂商发布。</p>
  <h2 id="ai">内容怎么来</h2>
  <p class="body">我们的解读由 AI 辅助撰写，并在每篇文章上明确标注。每篇都以文末列出的原文为依据，文中的关键数字会与原文逐条核对，对不上的不发布。</p>
  <p class="body">经编辑逐篇读过的文章会标注「人工已核对」。如果文章和原文有出入，请以原文为准。英文版由 AI 从中文版翻译改写，数字逐条与中文版核对后才上线。</p>
  <h2>页面上的标记</h2>
  <ul class="body">
    <li><b>AI 总结</b>：文章开头的这段总结由 AI 根据文末列出的原文生成，和正文一样以原文为准。</li>
    <li><b>作者观点</b>：这篇解读的是个人作者的文章，观点属于作者，不是厂商发布。</li>
    <li><b>AI 辅助撰写</b>：关键数字已与原文核对。</li>
    <li><b>人工已核对</b>：编辑对照原文通读过。</li>
    <li><b>N 个数字已对照原文</b>：发布前，校验程序把文中每个数字和我们存档的原文逐条比对，找不到出处的不能发布。N 是这篇文章里核对过的数字个数。</li>
    <li><b>示意图</b>：图里的例子用来说明结构，不是原文给出的数据；真实数据图会注明来源。</li>
  </ul>
  <h2>订阅与数据</h2>
  <p class="body">用 <a href="rss.xml">RSS</a> 订阅最新解读。全部文章也以 JSON 形式公开在 <a href="api/v1/articles.json">内容 API</a>，供 App 和工具读取。</p>
  <h2 id="corrections">勘误与作者请求</h2>
  <p class="body">发现文章里的事实、数字或引语和原文对不上，可以点每篇文末的「提交勘误」，或者直接<a href="${esc(issueUrl("erratum", "勘误：", ""))}" target="_blank" rel="noopener">打开勘误表单 ↗</a>，最好附上原文出处。核实后我们会直接改正，并在文末「本站说明」里注明改了什么。</p>
  <p class="body">如果你是被解读或被收录内容的作者，希望修改说法、更换画面或下线，请<a href="${esc(issueUrl("author-request", "作者请求：", ""))}" target="_blank" rel="noopener">提交作者请求 ↗</a>。下线请求会尽快处理，不需要说明理由。两个表单都是公开的 GitHub Issue，需要 GitHub 账号${CONTACT ? `；也可以写信到 <a href="mailto:${esc(CONTACT)}">${esc(CONTACT)}</a>` : ""}。</p>
</article>`;
  render(L, { page: "about.html", depth: 0, title: en ? "About · Lyra-Jade" : `关于 · ${SITE_NAME}`, desc: en ? "What Lyra-Jade is, what we cover and how we keep it accurate." : "玲珑玉是什么、写什么、怎么保证准确。", bodyClass: "reading", main: about, data });
  return { index, data, topics };
}

const TOPIC_KEYS = topicList(articles.filter(a => !NOT_NEWS.has(a.category)), "zh").map(t => t.k);
const zh = buildLang(LANGS.zh);
const en = buildLang(LANGS.en);

/* 灵感引擎（content/ideas）：只有中文版。列表页 ideas.html，详情页 i/<id>.html */
if (IDEAS.length) {
  const idata = { ...zh.data, section: "ideas", ideas: ideaIndex(IDEAS) };
  render(LANGS.zh, { page: "ideas.html", depth: 0, title: `灵感引擎 · ${SITE_NAME}`, desc: "AI 刚让什么变得可行：每天几件以前做不到、现在能做的事，写清以前卡在哪、谁说的、靠不靠谱。", main: ideasListing(IDEAS), data: idata });
  for (const it of IDEAS) render(LANGS.zh, { page: `i/${it.id}.html`, depth: 1, title: `${esc(it.title)} · 灵感引擎 · ${SITE_NAME}`, desc: esc(it.summary), bodyClass: "reading", ogType: "article", main: ideaDetail(it, { list: IDEAS, contact: CONTACT, issue: { err: issueUrl("erratum", `勘误：${it.title}`, `${SITE_URL}/i/${it.id}.html`), author: issueUrl("author-request", `作者请求：${it.title}`, `${SITE_URL}/i/${it.id}.html`) } }), data: idata });
}

/* 边做边学：总览 learn.html，每个目标 l/<k>.html；下面顺带列出论文精读的主线。原来学用路线的地址改成跳转页 */
if (LEARN.length) {
  const doneArx = new Set(articles.filter(a => a.category === "paper" && a.paper).flatMap(a => [a.paper.arxiv, a.paper.url].filter(Boolean)));
  const libById = new Map((LIBRARY.papers || []).map(p => [p.id, p]));
  const paperTracks = (LIBRARY.tracks || []).map(t => { const ps = t.ids.map(id => libById.get(id)).filter(Boolean);
    return { k: t.k, zh: t.zh, en: t.en, n: ps.length, done: ps.filter(p => doneArx.has(p.arxiv) || doneArx.has(p.url)).length }; });
  const ldata = { ...zh.data, section: "learn" };
  render(LANGS.zh, { page: "learn.html", depth: 0, title: `边做边学 · ${SITE_NAME}`, desc: "想学什么？做图、做视频、写代码、让 Agent 干活……每个方向先是我们自己写的课，再是逐份核对过的官方文档、开源教程和论文精读，不放新闻。", main: learnListing(LEARN, { groups: LEARN_RAW.groups, paperTracks, checked: LEARN_RAW.checked, glossary: GLOSS.terms.length, courses: COURSES.courses.length, start: LEARN_RAW.start, tree: skillTreeHtml(SKILLS, LEARN, { groups: LEARN_RAW.groups }) }), data: ldata });
  for (const g of LEARN) render(LANGS.zh, { page: `l/${g.k}.html`, depth: 1, title: `${esc(g.title)} · 边做边学 · ${SITE_NAME}`, desc: esc(g.goal), bodyClass: "reading", main: learnDetail(g, { goals: LEARN, groups: LEARN_RAW.groups }), data: ldata });
  setFigLang("zh");
  if (GLOSS.terms.length) render(LANGS.zh, { page: "glossary.html", depth: 0, title: `概念小词典 · 边做边学 · ${SITE_NAME}`, desc: `看不懂的 AI 词，先来这里查：${GLOSS.terms.length} 个词，每个都有一句话解释、打个比方，和在哪一课学透。`, main: glossaryHtml(GLOSS, { articles }), data: ldata });
  /* 英文版：同样三种页面，文字来自 *.en.json */
  if (LEARN_EN_ON) {
    const edata = { ...en.data, section: "learn" };
    setLearnLang("en"); setFigLang("en");
    render(LANGS.en, { page: "learn.html", depth: 0, title: `Learn by doing · ${LANGS.en.titleTail}`, desc: "What do you want to learn? Making images and video, coding with AI, putting AI to work… Each path starts with our own lessons, then official docs, open-source tutorials and paper deep dives we checked one by one. No news.", main: learnListing(LEARN_EN, { groups: LEARN_RAW_EN.groups, paperTracks, checked: LEARN_RAW_EN.checked, glossary: GLOSS_EN.terms.length, start: LEARN_RAW_EN.start, tree: skillTreeHtml(SKILLS_EN, LEARN_EN, { groups: LEARN_RAW_EN.groups, lang: "en" }) }), data: edata });
    for (const g of LEARN_EN) render(LANGS.en, { page: `l/${g.k}.html`, depth: 1, title: `${esc(g.title)} · Learn by doing · ${LANGS.en.titleTail}`, desc: esc(g.goal), bodyClass: "reading", main: learnDetail(g, { goals: LEARN_EN, groups: LEARN_RAW_EN.groups }), data: edata });
    if (GLOSS_EN.terms.length) render(LANGS.en, { page: "glossary.html", depth: 0, title: `Glossary · Learn by doing · ${LANGS.en.titleTail}`, desc: `Stuck on an AI term? ${GLOSS_EN.terms.length} terms, each with a one-line definition, an everyday comparison, and the lesson that teaches it.`, main: glossaryHtml(GLOSS_EN, { articles: enLearnArticles, lang: "en", hrefOf: enHref }), data: edata });
    setLearnLang("zh"); setFigLang("zh");
  }
  fs.writeFileSync(path.join(DIST, "routes.html"), redirectHtml("learn.html", `边做边学 · ${SITE_NAME}`));
  fs.mkdirSync(path.join(DIST, "r"), { recursive: true });
  for (const [o, n] of Object.entries(OLD_ROUTES)) fs.writeFileSync(path.join(DIST, "r", `${o}.html`), redirectHtml(n ? `../l/${n}.html` : "../learn.html", `边做边学 · ${SITE_NAME}`));
}

/* 在线课程：总览 courses.html，一门课一页 c/<k>.html；只有中文版 */
if (COURSES.courses.length) {
  const cdata = { ...zh.data, section: "courses" };
  render(LANGS.zh, { page: "courses.html", depth: 0, title: `在线课程：免费的好课，和怎么上 · ${SITE_NAME}`, desc: `${COURSES.courses.length} 门免费的 AI 课，每一门都写清楚：打开以后先点哪里、一堂课怎么上、一个星期学多少、卡住了怎么办。`, main: coursesListing(COURSES), data: cdata });
  for (const c of COURSES.courses) render(LANGS.zh, { page: `c/${c.k}.html`, depth: 1, title: `${esc(c.zh)}：怎么上 · 在线课程 · ${SITE_NAME}`, desc: esc(c.get), bodyClass: "reading", main: courseDetail(c, COURSES, { articles, goals: LEARN_RAW.goals }), data: cdata });
}

/* 原来的教程总览 tutorials.html：教程已并入边做边学，改成跳转页（带 #系列 的旧链接跳到对应方向的课程区） */
fs.writeFileSync(path.join(DIST, "tutorials.html"), tutorialsRedirectHtml(SERIES_RAW, `边做边学 · ${SITE_NAME}`));

/* 读者周报：最新一周 weekly.html，每一周 w/<年>-W<周>.html；只有中文版 */
const WEEKS = buildWeeks({ articles, ideas: IDEAS, today, catName: CAT_NAME, overridesDir: path.join(ROOT, "content/weekly"),
  minOf: a => a.readMinutes || Math.max(3, Math.ceil(textLen(a) / 450)) });
if (WEEKS.length) {
  const wmin = a => a.readMinutes || Math.max(3, Math.ceil(textLen(a) / 450));
  const wdata = { ...zh.data, section: "weekly" };
  const desc = w => `${w.year} 年第 ${w.week} 周：${w.news.length} 篇解读、${w.papers.length} 篇论文精读、${w.ideas.length} 件灵感，按内容线串好，错过几天一页补完。`;
  render(LANGS.zh, { page: "weekly.html", depth: 0, title: `周报 · ${SITE_NAME}`, desc: desc(WEEKS[0]), main: weekHtml(WEEKS[0], { weeks: WEEKS, minOf: wmin, catName: CAT_NAME, isIndex: true }), data: wdata });
  for (const w of WEEKS) render(LANGS.zh, { page: `w/${w.id}.html`, depth: 1, title: `周报 · ${w.year} 年第 ${w.week} 周 · ${SITE_NAME}`, desc: desc(w), main: weekHtml(w, { weeks: WEEKS, minOf: wmin, catName: CAT_NAME, up: "../" }), data: wdata });
}

/* 404（GitHub Pages 只认根目录这一个） */
const root404 = new URL(SITE_URL + "/").pathname;
fs.writeFileSync(path.join(DIST, "404.html"), fill(tpl, { ...Object.fromEntries(Object.entries(UI.zh).map(([k, v]) => [`U_${k}`, v])), ANALYTICS, OGIMAGE, OGTYPE: "website",
  HTMLLANG: "zh-CN", LANG: "zh", BASE: root404, HOME: root404, TITLE: `找不到这个页面 · ${SITE_NAME}`, DESC: "页面不存在", BODYCLASS: "reading", URL: `${SITE_URL}/404.html`,
  ALTURL: `${root404}en/index.html`, ALTLABEL: articlesEn.length ? "EN" : "", ALTTITLE: "English edition", ALTLANG: "en", HREFLANG: "",
  MAIN: `<article class="reader" id="reader"><h1>找不到这个页面 · Page not found</h1><p class="lede">链接可能写错了，或者文章已经改了地址。The link may be wrong, or the article has moved.</p><p class="body"><a href="${root404}index.html" data-home>回到 AI 解读首页</a> · <a href="${root404}en/index.html">English edition</a></p></article>`,
  DATAJS: `<script src="${root404}assets/data/${LANGS.zh.dataFile}"></script>`, DATA: safeJson((({ articles, ...rest }) => rest)(zh.data)) }));

/* 下线的文章（status 不是 published）不出页面；写了 moved_to 的，旧网址跳到合并后的那一篇，已经分享出去的链接不会断 */
for (const f of fs.existsSync(CONTENT) ? fs.readdirSync(CONTENT).filter(f => f.endsWith(".json")) : []) {
  const a = readJson(path.join(CONTENT, f)), to = a?.moved_to && articles.find(x => x.slug === a.moved_to);
  if (!to || a.status === "published") continue;
  const msg = { "": "这篇已并入另一篇解读", "en/": "This article has moved" };
  for (const dir of ["", "en/"]) {
    fs.mkdirSync(path.join(DIST, dir, "a"), { recursive: true });
    fs.writeFileSync(path.join(DIST, dir, "a", `${a.slug}.html`), redirectHtml(`${dir && !hasEn.has(to.slug) ? "../../a/" : ""}${to.slug}.html`, dir ? articlesEn.find(x => x.slug === to.slug)?.title || to.slug : to.title, msg[dir], dir ? "en" : "zh"));
  }
}

/* sitemap.xml 和 robots.txt */
const urls = [[`${SITE_URL}/`], [`${SITE_URL}/about.html`], [`${SITE_URL}/papers.html`], [`${SITE_URL}/en/papers.html`], [`${SITE_URL}/picks.html`], ...articles.map(a => [`${SITE_URL}/a/${a.slug}.html`, a._day]),
  [`${SITE_URL}/en/`], [`${SITE_URL}/en/about.html`], ...articlesEn.map(a => [`${SITE_URL}/en/a/${a.slug}.html`, a._day]),
  ...TOPIC_KEYS.flatMap(k => [[`${SITE_URL}/t/${k}.html`], [`${SITE_URL}/en/t/${k}.html`]]),
  [`${SITE_URL}/prices.html`], [`${SITE_URL}/en/prices.html`],
  ...(IDEAS.length ? [[`${SITE_URL}/ideas.html`, IDEAS[0].date], ...IDEAS.map(it => [`${SITE_URL}/i/${it.id}.html`, it.date])] : []),
  ...(GLOSS.terms.length ? [[`${SITE_URL}/glossary.html`]] : []),
  ...(LEARN.length ? [[`${SITE_URL}/learn.html`], ...LEARN.map(g => [`${SITE_URL}/l/${g.k}.html`])] : []),
  ...(LEARN_EN_ON ? [[`${SITE_URL}/en/learn.html`], [`${SITE_URL}/en/glossary.html`], ...LEARN_EN.map(g => [`${SITE_URL}/en/l/${g.k}.html`])] : []),
  ...(COURSES.courses.length ? [[`${SITE_URL}/courses.html`, COURSES.checked], ...COURSES.courses.map(c => [`${SITE_URL}/c/${c.k}.html`, c.checked])] : []),
  ...(WEEKS.length ? [[`${SITE_URL}/weekly.html`], ...WEEKS.map(w => [`${SITE_URL}/w/${w.id}.html`])] : [])];
fs.writeFileSync(path.join(DIST, "sitemap.xml"), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map(([u, d]) => `<url><loc>${u}</loc>${d ? `<lastmod>${d}</lastmod>` : ""}</url>`).join("\n")}
</urlset>
`);
fs.writeFileSync(path.join(DIST, "robots.txt"), `User-agent: *\nAllow: /\nSitemap: ${SITE_URL}/sitemap.xml\n`);

/* 内容 API（只读、静态 JSON）：App 第一版直接读它，不需要服务器。字段变动不兼容时升 v2，v1 保留 */
const index = zh.index;
const API = path.join(DIST, "api/v1");
fs.mkdirSync(path.join(API, "articles"), { recursive: true });
const pub = a => ({ slug: a.slug, url: `${SITE_URL}/a/${a.slug}.html`, api: `${SITE_URL}/api/v1/articles/${a.slug}.json`, markdown: `${SITE_URL}/a/${a.slug}.md`, published_at: a._pub, date: a.date,
  category: a.category, category_name: CAT_NAME[a.category] || a.category, publisher: a.publisher, title: a.title, summary: a.summary,
  ai_summary: a.ai_summary || null, brief: a.brief || [], verified: !!a.verified, read_minutes: index.find(x => x.slug === a.slug).min,
  source: a.sources?.main?.url || null, topics: a._topics || [] });
/* 对外不暴露流水线内部信息（候选、模型、生成时间等） */
const strip = a => { const { pipeline, status, _pub, _day, _topics, ...rest } = a; return { ...pub(a), ...rest }; };
const generated = new Date().toISOString();
fs.writeFileSync(path.join(API, "articles.json"), JSON.stringify({ version: 1, generated, count: articles.length, articles: articles.map(pub) }));
for (const a of articles) fs.writeFileSync(path.join(API, "articles", `${a.slug}.json`), JSON.stringify({ version: 1, generated, article: strip(a) }));
fs.writeFileSync(path.join(API, "categories.json"), JSON.stringify({ version: 1, generated,
  categories: Object.entries(CAT_NAME).map(([k, name]) => ({ key: k, name, count: articles.filter(a => a.category === k).length })) }));
/* 灵感引擎：只读列表，字段同 content/ideas，去掉流水线信息和内部记录的线索来源 */
if (MARKETS) fs.writeFileSync(path.join(API, "markets.json"), JSON.stringify(MARKETS));
fs.writeFileSync(path.join(API, "ideas.json"), JSON.stringify({ version: 1, generated, count: IDEAS.length,
  ideas: IDEAS.map(({ status, pipeline, via, ...it }) => ({ ...it, url: `${SITE_URL}/i/${it.id}.html` })) }));
fs.writeFileSync(path.join(API, "index.json"), JSON.stringify({ version: 1, generated, site: SITE_NAME, url: SITE_URL,
  endpoints: { articles: `${SITE_URL}/api/v1/articles.json`, article: `${SITE_URL}/api/v1/articles/{slug}.json`, categories: `${SITE_URL}/api/v1/categories.json`, ideas: `${SITE_URL}/api/v1/ideas.json`, rss: `${SITE_URL}/rss.xml` } }));

if (ddMiss.length) console.warn(`文中提到的精读没有对应的文章，没加链接：${[...new Set(ddMiss)].join("；")}`);
console.log(`已生成 ${articles.length} 篇文章（英文版 ${articlesEn.length} 篇）、灵感引擎 ${IDEAS.length} 件→ ${path.relative(process.cwd(), DIST) || DIST}`);
