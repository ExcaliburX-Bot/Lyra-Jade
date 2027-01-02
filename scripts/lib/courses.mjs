/* 在线课程：content/courses.json → courses.html（总览）和 c/<k>.html（一门课一页「怎么上」）。只有中文版。
   map 是「打开以后长什么样」的示意图：用我们自己的样式画，不截官网的图。
   map 里每一条可以带记号：「1|字」是第 1 步要点的地方，「x|字」是不用点的地方，没有记号就是普通的字。 */
import fs from "node:fs";

export const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]));
export const LANG = { zh: "中文", en: "英文" };
export const TAGS = { zh: "中文", nocode: "不用写程序", cert: "有免费证书", math: "要数学" };
const REF = { c: "在线课程", l: "边做边学", a: "站内文章" };
const ICON = `<svg class="i"><use href="#i-chev-l"/></svg>`;

export function loadCourses(file) {
  return fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, "utf8")) : { groups: [], courses: [] };
}

/* 一条「记号|字」拆开 */
const mark = s => { const m = /^(\d|x)\|(.*)$/s.exec(s); return m ? { n: m[1], t: m[2] } : { n: "", t: s }; };
const marksOf = c => [...c.map.menu, ...c.map.body.flatMap(b => b.split(" | "))].map(s => mark(s.trim()).n).filter(n => /\d/.test(n));

/* 校验：返回问题清单（给构建警告和测试用） */
export function courseProblems(data, { articles = [], goals = [] } = {}) {
  const out = [], C = data.courses || [], K = new Set(C.map(c => c.k)), A = new Map(articles.map(a => [a.slug, a])), G = new Set(goals.map(g => g.k)), groups = new Set((data.groups || []).map(g => g.k));
  const seen = new Set(), urls = new Set();
  for (const c of C) {
    const p = m => out.push(`课程 ${c.k}：${m}`);
    if (!/^[a-z0-9-]+$/.test(c.k || "")) p("编号只能用小写字母、数字和短横线");
    if (seen.has(c.k)) p("编号重复"); seen.add(c.k);
    if (!groups.has(c.g)) p(`分组「${c.g}」不存在`);
    for (const f of ["zh", "name", "by", "startT", "time", "need", "signup", "cost", "cert", "get", "who", "notfor"]) if (!c[f]) p(`缺 ${f}`);
    for (const f of ["url", "start"]) if (!/^https:\/\//.test(c[f] || "")) p(`${f} 要用 https`);
    if (urls.has(c.url)) p("网址和别的课重复"); urls.add(c.url);
    if (!LANG[c.lang]) p("lang 只能是 zh、en");
    for (const t of c.tags || []) if (!TAGS[t]) p(`标签「${t}」不存在`);
    if ((c.lang === "zh") !== (c.tags || []).includes("zh")) p("中文课要有 zh 标签，英文课不能有");
    if (!/^\d{4}-\d{2}-\d{2}$/.test(c.checked || "")) p("checked 要写核对日期");
    if ((c.first || []).length < 3) p("「先点哪里」至少三步");
    if ((c.lesson || []).length < 2) p("「一堂课怎么上」至少两步");
    if ((c.plan || []).length < 3) p("「每周学多少」至少三行");
    if (!(c.pits || []).length || !(c.ask || []).length) p("要写容易卡住的地方，和至少一句发给 AI 的话");
    for (const a of c.ask || []) if (a.text.length > 200) p("发给 AI 的话不超过 200 字");
    if (c.map) { const ms = marksOf(c); const bad = ms.filter(n => +n < 1 || +n > (c.first || []).length); if (!ms.includes("1")) p("示意图里没有标出第 1 步"); if (bad.length) p(`示意图里的 ${bad.join("、")} 没有对应的步骤`); } else p("缺 map");
    for (const n of c.next || []) {
      const [t, k] = String(n.ref).split(":");
      if (t === "c" ? !K.has(k) || k === c.k : t === "l" ? !G.has(k) : t === "a" ? !A.has(k) : true) p(`接着学的 ${n.ref} 找不到`);
      if (!n.why) p(`接着学的 ${n.ref} 缺 why`);
    }
  }
  for (const r of data.routes?.items || []) {
    if (!r.t || !r.d || (r.steps || []).length < 2) out.push(`路线「${r.t || "?"}」要写名字、说明，和至少两门课`);
    for (const k of r.steps || []) if (!K.has(k)) out.push(`路线「${r.t}」里的 ${k} 不存在`);
  }
  for (const r of data.pick?.rows || []) for (const k of [r.c, r.or].filter(Boolean)) if (!K.has(k)) out.push(`选课表里的 ${k} 不存在`);
  return out;
}

const tagRow = c => `<span class="cs-tags">${c.lang === "en" ? `<i>英文</i>` : ""}${(c.tags || []).map(t => `<i class="t-${t}">${TAGS[t]}</i>`).join("")}</span>`;
const say = x => `<li><div class="say-when">${esc(x.when)}</div><div class="say-box"><pre class="say-t">${esc(x.text)}</pre><button class="cp-btn" type="button" data-cs-copy>复制</button></div></li>`;

export function coursesListing(d) {
  const by = new Map(d.courses.map(c => [c.k, c])), link = k => `<a href="c/${esc(k)}.html">${esc(by.get(k).zh)}</a>`;
  const nZh = d.courses.filter(c => c.lang === "zh").length;
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css"><link rel="stylesheet" href="{{BASE}}assets/courses.css">
<div class="lr cs wrap">
  <header class="lr-head">
    <div class="lr-eyebrow"><span>在线课程</span><i></i><span>${d.courses.length} 门 · ${nZh} 门中文 · 都可以免费学</span></div>
    <h1>免费的好课，<em>和怎么上</em></h1>
    <p class="lr-lede">网上的好课很多，难的是点开以后不知道从哪里学起。这里每一门都写清楚：先点哪里，一堂课怎么上，一个星期学多少，卡住了怎么办。每个网址都打开核对过。</p>
    <nav class="cs-jump" aria-label="这一页有什么"><a href="#routes">照着一条线走</a><a href="#how">上网课的五步</a><a href="#subs">听不懂英文、打不开视频</a><a href="#sites">不同的网站先看哪里</a></nav>
  </header>
  <section class="cs-pick" id="pick"><h2>${esc(d.pick.title)}</h2>
    <ul>${d.pick.rows.map(r => `<li><span>${esc(r.q)}</span><b>${link(r.c)}</b>${r.or ? `<small>或者 ${link(r.or)}</small>` : ""}</li>`).join("")}</ul></section>
  ${d.routes?.items?.length ? `<section class="cs-routes" id="routes"><div class="lr-sec-h"><h2>${esc(d.routes.title)}</h2><p>${esc(d.routes.desc)}</p></div>
    ${d.routes.items.map(r => `<div class="cs-route"><div><b>${esc(r.t)}</b><p>${esc(r.d)}</p><small>${esc(r.time || "")}</small></div><ol>${r.steps.map(k => `<li data-k="${esc(k)}" data-n="${by.get(k).plan.length}">${link(k)}</li>`).join("")}</ol></div>`).join("")}</section>` : ""}
  <section class="cs-how" id="how"><div class="lr-sec-h"><h2>${esc(d.how.title)}</h2><p>${esc(d.how.desc)}</p></div>
    <ol>${d.how.steps.map((s, i) => `<li><i>${i + 1}</i><b>${esc(s.t)}</b><p>${esc(s.d)}</p></li>`).join("")}</ol></section>
  <div class="cs-filter" role="group" aria-label="筛选课程" data-filter hidden><button type="button" class="on" data-f="">全部</button>${Object.entries(TAGS).filter(([k]) => k !== "math").map(([k, t]) => `<button type="button" data-f="${k}">${t}</button>`).join("")}</div>
  ${d.groups.map(g => { const cs = d.courses.filter(c => c.g === g.k); return cs.length ? `<section class="lr-group cs-g" id="g-${esc(g.k)}">
    <div class="lr-sec-h"><h2>${esc(g.title)}</h2><p>${esc(g.desc)}</p></div>
    <div class="lr-grid">${cs.map(c => `<a class="lr-card cs-card" href="c/${esc(c.k)}.html" data-k="${esc(c.k)}" data-n="${c.plan.length}" data-tags="${esc((c.tags || []).join(" "))}">
      ${tagRow(c)}<h2>${esc(c.zh)}</h2><small class="cs-by">${esc(c.by)}</small><p>${esc(c.get)}</p>
      <dl><div><dt>多久</dt><dd>${esc(c.time)}</dd></div><div><dt>先会</dt><dd>${esc(c.need)}</dd></div></dl>
      <span class="cs-go" data-go>看怎么上 →</span></a>`).join("")}</div></section>` : ""; }).join("")}
  <section class="cs-subs" id="subs"><div class="lr-sec-h"><h2>${esc(d.subs.title)}</h2></div><div class="cs-two cs-2">${d.subs.items.map(s => `<div><b>${esc(s.t)}</b><p>${esc(s.d)}</p></div>`).join("")}</div></section>
  <section class="cs-subs" id="sites"><div class="lr-sec-h"><h2>${esc(d.sites.title)}</h2><p>${esc(d.sites.desc)}</p></div><div class="cs-two">${d.sites.items.map(s => `<div><small>${esc(s.e)}</small><b>${esc(s.t)}</b><p>${esc(s.d)}</p></div>`).join("")}</div></section>
  <p class="lr-foot">课程是各家学校和公司办的，这里只写怎么上。最近一次逐门打开核对：${esc(d.checked)}。官网会改版，要是找不到我们说的按钮，或者你知道更好的免费课，欢迎<a href="about.html#corrections">告诉我们</a>。</p>
</div>
<script defer src="{{BASE}}assets/courses.js"></script>`;
}

const cell = s => { const m = mark(s.trim()); return `<span class="${m.n === "x" ? "no" : m.n ? "hit" : ""}">${m.n && m.n !== "x" ? `<i>${m.n}</i>` : m.n === "x" ? `<i>✕</i>` : ""}${esc(m.t)}</span>`; };
function mapHtml(m) {
  const body = m.body.map(b => b.includes(" | ") ? `<div class="cm-r">${b.split(" | ").map(cell).join("")}</div>` : `<div class="cm-l">${cell(b)}</div>`).join("");
  return `<figure class="cm cm-${esc(m.layout)}"><div class="cm-bar"><i></i><i></i><i></i><span>${esc(m.bar)}</span></div>
    <div class="cm-in"><div class="cm-menu">${m.menu.map(cell).join("")}</div><div class="cm-body">${body}</div></div>
    <figcaption>示意图：打开以后大概是这样。圈起来的数字，对着下面的步骤${/"x\|/.test(JSON.stringify(m)) ? "；打叉的先不要点" : ""}。</figcaption></figure>`;
}
const steps = a => `<ol class="cs-steps">${a.map((s, i) => `<li><i>${i + 1}</i><div><b>${esc(s.t)}</b><p>${esc(s.d)}</p></div></li>`).join("")}</ol>`;

export function courseDetail(c, d, { articles = [], goals = [] } = {}) {
  const A = new Map(articles.map(a => [a.slug, a])), G = new Map(goals.map(g => [g.k, g])), K = new Map(d.courses.map(x => [x.k, x])), g = d.groups.find(x => x.k === c.g);
  const ref = n => { const [t, k] = n.ref.split(":"); const [href, title] = t === "c" ? [`${k}.html`, K.get(k)?.zh] : t === "l" ? [`../l/${k}.html`, G.get(k)?.title] : [`../a/${k}.html`, A.get(k)?.title];
    return title ? `<a class="lr-card lr-card-s" href="${esc(href)}"><small class="cs-by">${REF[t]}</small><h2>${esc(title)}</h2><p>${esc(n.why)}</p></a>` : ""; };
  let i = 0; const h = (id, t) => `<h2 class="cs-h" id="${id}"><i>${String(++i).padStart(2, "0")}</i>${t}</h2>`;
  const facts = [["谁教的", c.by], ["语言", c.lang === "zh" ? "中文" : "英文"], ["多久", c.time], ["要先会", c.need], ["要注册吗", c.signup], ["要钱吗", c.cost], ["证书", c.cert]];
  return `<link rel="stylesheet" href="{{BASE}}assets/learn.css"><link rel="stylesheet" href="{{BASE}}assets/courses.css">
<article class="reader learn cs cs-page" id="reader" data-course="${esc(c.k)}">
  <a href="../courses.html#g-${esc(c.g)}" class="back">${ICON}全部课程</a>
  <div class="tags"><span class="tag">在线课程 · ${esc(g.title)}</span>${tagRow(c)}</div>
  <h1>${esc(c.zh)}</h1>
  <p class="cs-name">${esc(c.name)}</p>
  <p class="lede">${esc(c.get)}</p>
  <div class="cs-cta"><a class="btn lr-next" href="${esc(c.start)}" target="_blank" rel="noopener">打开第一课 ↗</a><a class="btn cs-home" href="${esc(c.url)}" target="_blank" rel="noopener">课程官网 ↗</a><small>第一课：${esc(c.startT)}</small></div>
  <dl class="cs-facts">${facts.map(([k, v]) => `<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>
  <div class="cs-who"><p><b>适合</b>${esc(c.who)}</p><p><b>不太适合</b>${esc(c.notfor)}</p></div>
  ${h("first", "打开以后，先点哪里")}${mapHtml(c.map)}${steps(c.first)}
  ${h("lesson", "一堂课怎么上")}${steps(c.lesson)}
  ${h("plan", "照着这样学")}<p class="body cs-sub">学完一段打一个勾。只记在你自己的浏览器里。来不及就慢一点，次序不要乱。</p>
  <ol class="cs-plan" data-plan>${c.plan.map((p, j) => `<li><label><input type="checkbox" data-i="${j}"><b>${esc(p.w)}</b><span>${esc(p.d)}</span></label></li>`).join("")}</ol>
  ${h("pits", "大家常常卡在这里")}<ul class="cs-pits">${c.pits.map(p => `<li>${esc(p)}</li>`).join("")}</ul>
  ${h("ask", "卡住了，把这句话发给 AI")}<section class="say"><div class="say-h"><span class="say-k">直接发给 AI</span><b>【】里换成你自己的</b></div><ol>${c.ask.map(say).join("")}</ol></section>
  ${h("next", "学完以后")}<div class="lr-grid cs-next">${c.next.map(ref).join("")}</div>
  <p class="lr-note">本站 ${esc(c.checked)} 打开官网核对过网址、按钮名字和费用。学习次序和每周安排是本站建议的，不是官方规定。课程由${esc(c.by)}提供，本站和它没有合作关系。</p>
</article>
<script defer src="{{BASE}}assets/courses.js"></script>`;
}
