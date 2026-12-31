/* 技能树：learn.html 上的一段。数据在 content/skills.json（英文 skills.en.json，同结构）。
   一个方向是一根枝，一项技能是一片叶子，写成一句“会做什么”。pre 是建议先会的技能，只是建议，不上锁。
   每项技能指向一课（lesson）或 learn.json 里同一个方向的一份资料（url / ref）；读者的状态记在自己的浏览器里（见 site/assets/skills.js）。
   没有脚本时，叶子就是普通链接，照样能点开那一课 */
import fs from "node:fs";
import { esc } from "../../site/assets/components.js";
import { groupGoals } from "./learn.mjs";

export const loadSkills = file => { const none = { skills: [], wants: [] };
  if (!fs.existsSync(file)) return none;
  try { const j = JSON.parse(fs.readFileSync(file, "utf8")); return { skills: j.skills || [], wants: j.wants || [] }; } catch { return none; } };

/* 从一项技能往回找，排出“先会这个，再学那个”的顺序，最后一项就是它自己 */
export function pathTo(id, skills) {
  const by = new Map(skills.map(s => [s.id, s])), out = [], seen = new Set();
  const go = k => { if (seen.has(k) || !by.has(k)) return; seen.add(k); by.get(k).pre.forEach(go); out.push(k); };
  go(id); return out;
}

export function skillProblems({ skills, wants }, { goals = [], series = [] } = {}) {
  const out = [], ids = new Set(), G = new Map(goals.map(g => [g.k, g])), own = new Map();
  for (const s of series) for (const l of s.lessons || []) own.set(typeof l === "string" ? l : l.slug, s.learn);
  const used = new Set();
  for (const s of skills) {
    if (!/^[a-z0-9-]+$/.test(s.id || "")) out.push(`技能 ${s.id}: 编号只能用小写字母、数字和短横线`);
    if (ids.has(s.id)) out.push(`技能 ${s.id}: 编号重复`); ids.add(s.id);
    if (!G.has(s.g)) { out.push(`技能 ${s.id}: 方向 ${s.g} 不存在`); continue; }
    if (!s.t || !s.can) out.push(`技能 ${s.id}: 缺 t 或 can`);
    if ([s.lesson, s.url, s.ref].filter(Boolean).length !== 1) out.push(`技能 ${s.id}: lesson、url、ref 要写一个，也只能写一个`);
    const to = s.lesson || s.url || s.ref;
    if (used.has(to)) out.push(`技能 ${s.id}: ${to} 已经给别的技能用了`); used.add(to);
    if (s.lesson && own.get(s.lesson) !== s.g) out.push(`技能 ${s.id}: 课 ${s.lesson} 不在方向 ${s.g} 里`);
    if (!s.lesson && !(G.get(s.g).stages || []).some(st => st.items.some(x => (x.url || x.ref) === to))) out.push(`技能 ${s.id}: ${to} 不在方向 ${s.g} 的资料里`);
  }
  for (const l of own.keys()) if (!skills.some(s => s.lesson === l)) out.push(`课 ${l} 还没放进技能树`);
  for (const g of goals) if (!skills.some(s => s.g === g.k)) out.push(`方向 ${g.k} 在技能树里没有技能`);
  const by = new Map(skills.map(s => [s.id, s])), state = new Map();
  const walk = k => { state.set(k, 1);
    for (const p of by.get(k).pre || []) {
      if (!by.has(p)) out.push(`技能 ${k}: 先修 ${p} 不存在`);
      else if (state.get(p) === 1) out.push(`技能 ${k}: 先修绕成了圈（${p}）`);
      else if (!state.has(p)) walk(p);
    }
    state.set(k, 2); };
  for (const s of skills) if (!state.has(s.id)) walk(s.id);
  for (const w of wants) if (!w.t || !by.has(w.to)) out.push(`想做的事「${w.t || "?"}」: 技能 ${w.to} 不存在`);
  return out;
}

const UI = {
  zh: { h: "技能树", p: n => `${n} 项技能，一眼看全。每一片叶子写的是学完你会做什么。会了的点亮它，不用从头来。`, want: "你想做什么？", have: n => `会了 <b data-sk-n>0</b> / ${n}`,
    todo: "还没学", know: "我会了", pass: "自测通过", ready: "可以学了", foot: "叶子不上锁，想先点哪片都行。记录只留在你自己的浏览器里。", tree: "按方向看全部技能" },
  en: { h: "Skill tree", p: n => `All ${n} skills at a glance. Each leaf says what you'll be able to do. Light up the ones you already know, so you don't have to start over.`, want: "What do you want to do?", have: n => `You know <b data-sk-n>0</b> of ${n}`,
    todo: "Not yet", know: "I know this", pass: "Quiz passed", ready: "Ready to learn", foot: "Nothing is locked, so start with any leaf. Your progress stays in your own browser.", tree: "All skills by path" }
};

export function skillTreeHtml(data, goals, { groups = [], lang = "zh" } = {}) {
  const t = UI[lang] || UI.zh, items = new Map();
  for (const g of goals) for (const x of g.flat) items.set(x.kind === "ext" ? x.url : x.key, x);
  const S = data.skills.map(s => { const x = items.get(s.lesson ? `a:${s.lesson}` : s.url || s.ref);
    return x && { id: s.id, g: s.g, t: s.t, can: s.can, pre: s.pre, href: x.href, ext: x.kind === "ext" ? 1 : 0, key: x.key, src: s.lesson ? "" : x.title, label: x.label || "", coi: x.coi ? 1 : 0, slug: s.lesson || "", min: x.min || 0 }; }).filter(Boolean);
  if (!S.length) return "";
  const has = new Set(S.map(s => s.id));
  S.forEach(s => { s.pre = s.pre.filter(p => has.has(p)); });
  const G = groupGoals(goals, groups).flatMap(gr => gr.goals).filter(g => S.some(s => s.g === g.k));
  const wants = data.wants.filter(w => has.has(w.to));
  const json = JSON.stringify(S).replace(/</g, "\\u003c");
  return `<section class="sk" id="skills" data-sk>
    <div class="sk-h"><div><h2>${t.h}</h2><p>${t.p(S.length)}</p></div><div class="sk-have"><span>${t.have(S.length)}</span><div class="lr-bar"><b data-sk-bar></b></div></div></div>
    ${wants.length ? `<div class="sk-want" data-sk-want hidden><b>${t.want}</b><div>${wants.map(w => `<button type="button" data-to="${esc(w.to)}" aria-pressed="false">${esc(w.t)}</button>`).join("")}</div></div>` : ""}
    <ul class="sk-key" aria-hidden="true"><li class="todo"><i></i>${t.todo}</li><li class="ready"><i></i>${t.ready}</li><li class="know"><i></i>${t.know}</li><li class="pass"><i></i>${t.pass}</li></ul>
    <div class="sk-tree" data-sk-tree role="group" aria-label="${t.tree}">${G.map(g => `<div class="sk-branch"><a class="sk-bud" href="l/${esc(g.k)}.html"><b>${esc(g.title)}</b><small data-sk-g="${esc(g.k)}">${S.filter(s => s.g === g.k).length}</small></a>
      <ul>${S.filter(s => s.g === g.k).map(s => `<li><a class="sk-leaf" data-id="${esc(s.id)}" href="${esc(s.href)}"${s.ext ? ' target="_blank" rel="noopener"' : ""} title="${esc(s.can)}"><i aria-hidden="true"></i>${esc(s.t)}</a></li>`).join("")}</ul></div>`).join("")}</div>
    <p class="sk-foot">${t.foot}</p>
    <script type="application/json" data-sk-data>${json}</script>
  </section>`;
}
