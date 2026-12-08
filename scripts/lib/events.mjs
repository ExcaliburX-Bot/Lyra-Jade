/* AI 大事日历：数据自动来，见 lib/event-sources.mjs（ai-deadlines、官网核对、手工补充三路合并）
   - 侧栏卡片：本周（北京时间周一到周日）进行中或要开始的，再补上接下来最近的，共 5 条
   - events.html：从今天往后的全部事件，按月分组；刚结束 7 天内的放在最后 */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";
import { mergeEvents } from "./event-sources.mjs";

export const KINDS = {
  conf: { zh: "学术会议", en: "Conference" },
  expo: { zh: "产业大会", en: "Industry" },
  policy: { zh: "政策治理", en: "Policy" },
  date: { zh: "截止 / 公布", en: "Deadline" }
};
const DAY = 864e5;
const ISO = /^\d{4}-\d{2}-\d{2}$/;

/* 校验一条事件，返回问题列表 */
export function checkEvent(e) {
  const bad = [];
  if (!/^[a-z0-9-]+$/.test(e.id || "")) bad.push("id 只能用小写字母、数字和连字符");
  if (!ISO.test(e.start || "") || !ISO.test(e.end || "")) bad.push("start / end 要写成 YYYY-MM-DD");
  else if (e.end < e.start) bad.push("end 早于 start");
  if (!KINDS[e.kind]) bad.push(`kind 只能是 ${Object.keys(KINDS).join(" / ")}`);
  if (!/^https:\/\//.test(e.url || "")) bad.push("url 要填主办方官网（https）");
  for (const l of ["zh", "en"]) if (!e[l]?.title || !e[l]?.place) bad.push(`${l}.title 和 ${l}.place 必填`);
  return bad;
}

export function loadEvents(file) {
  try {
    const list = JSON.parse(fs.readFileSync(file, "utf8")).events || [];
    return list.filter(e => !checkEvent(e).length).sort((a, b) => a.start.localeCompare(b.start) || a.id.localeCompare(b.id));
  } catch { return []; }
}

/* 发布时用：手工条目 + 官网核对（data 分支）+ ai-deadlines（发布时现取），按 id 合并 */
export function loadAllEvents({ manual, watch, conf }) {
  const [m, w, c] = [manual, watch, conf].map(f => f && fs.existsSync(f) ? loadEvents(f) : []);
  return mergeEvents({ manual: m, watch: w, conf: c });
}

/* 北京时间的「今天」和本周一、周日 */
export function bjToday(now = new Date()) { return new Date(now.getTime() + 8 * 3600e3).toISOString().slice(0, 10); }
export function weekRange(today) {
  const d = new Date(`${today}T00:00:00Z`), dow = (d.getUTCDay() + 6) % 7;   /* 周一 = 0 */
  const mon = new Date(d - dow * DAY), sun = new Date(mon.getTime() + 6 * DAY);
  return [mon.toISOString().slice(0, 10), sun.toISOString().slice(0, 10)];
}
const days = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / DAY);

/* 状态：ongoing 进行中 / week 本周 / soon N 天后 / past 已结束 */
export function status(e, today) {
  const [, sun] = weekRange(today);
  if (e.end < today) return { k: "past" };
  if (e.start <= today) return { k: "ongoing" };
  if (e.start <= sun) return { k: "week", n: days(today, e.start) };
  return { k: "soon", n: days(today, e.start) };
}

export function railEvents(events, today, n = 5) {
  const [, sun] = weekRange(today);
  const live = events.filter(e => e.end >= today);
  const week = live.filter(e => e.start <= sun);
  const rest = live.filter(e => !week.includes(e));
  return [...week, ...rest].slice(0, Math.max(n, week.length));
}

const T = {
  zh: { title: "AI 大事日历", sub: "本周和接下来", more: "查看更多", ongoing: "进行中", week: n => n === 1 ? "明天" : `本周 · ${n} 天后`, soon: n => `${n} 天后`, past: "已结束", none: "本周没有大事，下面是接下来的安排。",
    md: iso => { const [, m, d] = iso.split("-").map(Number); return `${m}/${d}`; }, month: iso => `${iso.slice(0, 4)} 年 ${Number(iso.slice(5, 7))} 月`, site: "官网" },
  en: { title: "AI calendar", sub: "Coming up", more: "See more", ongoing: "Now", week: n => n === 1 ? "Tomorrow" : `This week · in ${n}d`, soon: n => `in ${n}d`, past: "Ended", none: "Nothing big this week; here is what's next.",
    md: iso => new Date(`${iso}T00:00:00Z`).toLocaleDateString("en-US", { month: "short", day: "numeric", timeZone: "UTC" }), month: iso => new Date(`${iso}T00:00:00Z`).toLocaleDateString("en-US", { month: "long", year: "numeric", timeZone: "UTC" }), site: "Official site" }
};
const span = (e, t) => e.start === e.end ? t.md(e.start) : e.start.slice(0, 7) === e.end.slice(0, 7) ? `${t.md(e.start)}–${Number(e.end.slice(8))}` : `${t.md(e.start)}–${t.md(e.end)}`;
const tag = (s, t) => s.k === "ongoing" ? t.ongoing : s.k === "week" ? t.week(s.n) : s.k === "soon" ? t.soon(s.n) : t.past;

export function eventsCard(events, lang = "zh", today = bjToday()) {
  const list = railEvents(events, today);
  if (!list.length) return "";
  const t = T[lang], anyWeek = list.some(e => ["ongoing", "week"].includes(status(e, today).k));
  return `<section class="rc rc-ev" aria-labelledby="rcEv">
    <a class="rc-h" href="events.html"><span class="rc-k" id="rcEv"><svg class="i"><use href="#i-cal"/></svg>${t.title}</span><small>${t.sub}</small></a>
    ${anyWeek ? "" : `<p class="rc-sub">${t.none}</p>`}
    <ul class="ev-mini">${list.map(e => { const s = status(e, today), x = e[lang];
      return `<li class="ev-${s.k}"><a href="${esc(e.url)}" target="_blank" rel="noopener"><span class="ev-when"><span class="ev-d">${esc(span(e, t))}</span><em>${esc(tag(s, t))}</em></span><span class="ev-tx"><b>${esc(x.title)}</b><small>${esc(x.place)}</small></span></a></li>`; }).join("")}</ul>
    <a class="rc-more" href="events.html">${t.more}<svg class="i"><use href="#i-chev-r"/></svg></a>
  </section>`;
}

export function eventsPageHtml(events, lang = "zh", today = bjToday()) {
  const t = T[lang], zh = lang === "zh";
  const live = events.filter(e => e.end >= today), past = events.filter(e => e.end < today && days(e.end, today) <= 7);
  const months = new Map();
  for (const e of live) { const k = e.start < today ? today.slice(0, 7) : e.start.slice(0, 7); if (!months.has(k)) months.set(k, []); months.get(k).push(e); }
  const item = e => { const s = status(e, today), x = e[lang];
    return `<li class="ev-${s.k}"><span class="ev-d">${esc(span(e, t))}</span><div class="ev-tx"><b>${esc(x.title)}</b><small>${esc(x.place)} · ${esc(KINDS[e.kind][lang])}</small>${x.note ? `<p>${esc(x.note)}</p>` : ""}</div><span class="ev-r"><em>${esc(tag(s, t))}</em><a href="${esc(e.url)}" target="_blank" rel="noopener">${t.site}</a></span></li>`; };
  return `<link rel="stylesheet" href="{{BASE}}assets/ideas.css">
<div class="wrap ev-page">
  <header class="ev-head">
    <div class="ib-eyebrow"><span>${t.title}</span><i></i><span>${zh ? `更新于 ${today}` : `Updated ${today}`}</span></div>
    <h1>${zh ? "AI 圈接下来，<em>哪天有什么</em>" : "What's coming up <em>in AI</em>"}</h1>
    <p class="ib-lede">${zh ? "接下来值得关注的学术会议、产业大会、政策节点和截止日。只收主办方官网已经公布日期的事件，日期按举办地当地时间。" : "Conferences, industry events, policy milestones and deadlines worth watching. Only events whose dates the organizer has published; dates are local to the venue."}</p>
  </header>
  ${[...months].map(([m, l]) => `<section class="ev-m"><h2>${esc(t.month(`${m}-01`))}</h2><ul class="ev-list">${l.map(item).join("")}</ul></section>`).join("")}
  ${past.length ? `<section class="ev-m ev-done"><h2>${zh ? "刚结束" : "Just ended"}</h2><ul class="ev-list">${past.map(item).join("")}</ul></section>` : ""}
  <p class="ev-foot">${zh ? "日期以主办方官网为准，出发前请再核对一次。" : "Check the organizer's site before you travel."}</p>
</div>`;
}
