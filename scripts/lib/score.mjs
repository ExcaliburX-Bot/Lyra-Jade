/* 把同一件事的多条素材合并成「事件」，再给事件打分，分高的进候选清单 */
import { grams, gramSimilarity, sha } from "./text.mjs";

export const TIER_WEIGHT = { official: 3, primary: 2.5, eval: 1.5, discovery: 1, media: 0.8 };
/* 高质量个人长文：机器人按 AGENTS.md 第 5 节判断后用 --essay 标记，层级仍是 discovery，打分时按一手研究的权重算 */
export const ESSAY_WEIGHT = 2.5;
export const isEssay = it => it?.essay === true && it?.tier === "discovery";
export const tierWeight = it => (isEssay(it) ? ESSAY_WEIGHT : (TIER_WEIGHT[it?.tier] ?? 1));
/* 主材料能不能写稿：官方或一手；或者标记为高质量个人长文的 discovery。其它线索（HN、播客、短帖、聚合站）不写 */
export const draftableMain = c => ["official", "primary"].includes(c?.tier) || isEssay(c);
const BOOST = /(launch|introduc|release|announc|open[- ]?sourc|now available|发布|推出|开源|上线|模型|model|agent)/i;
const DAMP = /(hiring|webinar|customer story|case study|podcast recap|招聘|活动报名|客户案例)/i;

/* 合并成事件：两条素材链接相同，或时间相近且标题相似，就算同一件事；有传递性（A~B、B~C 则 A、B、C 一起）。
   用并查集做，结果和素材的先后顺序无关 */
export function cluster(items, { threshold = 0.55, windowHours = 72 } = {}) {
  const list = [...items].sort((a, b) => (b.published || b.fetched_at).localeCompare(a.published || a.fetched_at));
  const t = list.map(it => Date.parse(it.published || it.fetched_at));
  const g = list.map(it => grams(it.title));
  const parent = list.map((_, i) => i);
  const find = i => (parent[i] === i ? i : (parent[i] = find(parent[i])));
  const union = (a, b) => { a = find(a); b = find(b); if (a !== b) parent[b] = a; };
  const byKey = new Map();
  list.forEach((it, i) => { if (byKey.has(it.key)) union(byKey.get(it.key), i); else byKey.set(it.key, i); });
  const win = windowHours * 3600e3;
  for (let i = 0; i < list.length; i++)
    for (let j = i + 1; j < list.length && t[i] - t[j] < win; j++)
      if (find(i) !== find(j) && gramSimilarity(g[i], g[j]) >= threshold) union(i, j);
  const groups = new Map();
  list.forEach((it, i) => { const r = find(i); if (!groups.has(r)) groups.set(r, []); groups.get(r).push(it); });
  return [...groups.values()].map(evItems => ({ t: Date.parse(evItems[0].published || evItems[0].fetched_at), title: evItems[0].title, items: evItems }));
}

/* 客户案例按规则不写（AGENTS.md 第 5 节）。标题常看不出来（「How Brex is testing Daybreak…」），看网址最准 */
export const CASE_PENALTY = 3;
const CASE_URL = /\/(customer-stor(y|ies)|customers|case-stud(y|ies))\//i;
export const isCaseStudy = it => CASE_URL.test(it?.url || "");
/* 渠道上线短讯：别家平台的 X 帖说「某某模型现在能在我们这里用了」，模型本身早就写过。
   只认「模型名 + now available / live + on / in」，而且发帖的不是模型的厂商；平台自家的新功能不算 */
export const CHANNEL_PENALTY = 1.5;
const MODEL_OWNER = [[/\b(GPT|Codex|Sora)\b/i, /openai/i], [/\bClaude\b/i, /claude|anthropic/i], [/\b(Gemini|Gemma|Nano Banana|Veo)\b/i, /google|gemini|deepmind/i], [/\bGrok\b/i, /xai|spacex|grok|build/i],
  [/\b(Muse|Llama)\b/i, /meta/i], [/\bQwen/i, /qwen|alibaba|阿里/i], [/\bDeepSeek/i, /deepseek/i], [/\bKimi/i, /kimi|moonshot/i], [/\bGLM/i, /zai|zhipu|智谱/i], [/\bMiniMax/i, /minimax/i], [/\b(Mistral|Voxtral)\b/i, /mistral/i]];
const LIVE_ON = /\b(?:(?:now|is|are) (?:available|live)|now supported)\b.{0,20}?\b(?:on|in|via)\b/i;
export function isChannelNote(it) {
  if (!/^https:\/\/(x|twitter)\.com\//.test(it?.url || "")) return false;
  const m = String(it.title || "").match(LIVE_ON);
  if (!m) return false;
  const subject = it.title.slice(0, m.index);
  const owner = MODEL_OWNER.find(([re]) => re.test(subject));
  return !!owner && !owner[1].test(it.publisher || "");
}

export function scoreEvent(ev, now = Date.now()) {
  const best = ev.items.reduce((a, b) => tierWeight(b) * (b.weight ?? 1) > tierWeight(a) * (a.weight ?? 1) ? b : a);
  const sources = new Set(ev.items.map(x => x.source)).size;
  const ageH = (now - ev.t) / 3600e3;
  let s = tierWeight(best) * (best.weight ?? 1);
  s += 0.6 * Math.log2(1 + sources);
  s += ageH < 12 ? 1.5 : ageH < 24 ? 1 : ageH < 72 ? 0.5 : 0;
  if (BOOST.test(ev.title)) s += 0.8;
  if (DAMP.test(ev.title)) s -= 1.5;
  if (ev.items.every(isCaseStudy)) s -= CASE_PENALTY;
  if (ev.items.every(isChannelNote)) s -= CHANNEL_PENALTY;
  return Math.round(s * 100) / 100;
}

/* 时效：选题只写 72 小时内发布的事（AGENTS.md 第 5 节第 4 条）。
   事件的年龄按其中最早一条「有发布时间」的素材算：旧事被人转发、被聚合站重发，不会因此变新。
   没有发布时间（只有抓取时间）的素材不参与判断，交给机器人打开页面确认 */
/* 测试和回放旧数据时可以用 WG_NOW 指定「现在」（ISO 时间），否则用真实时间 */
export const nowMs = () => (process.env.WG_NOW ? Date.parse(process.env.WG_NOW) : Date.now());
export const STALE_HOURS = 72;
export const STALE_PENALTY = 2;
export function isStale(ev, now = nowMs()) {
  const t = ev.items.map(i => Date.parse(i.published || "")).filter(Number.isFinite);
  return t.length > 0 && (now - Math.min(...t)) / 3600e3 > STALE_HOURS;
}

/* 候选：每个事件选「信源层级最高」的那条当主材料 */
export function toCandidates(items, now = nowMs()) {
  return cluster(items).map(ev => {
    /* 层级高的优先（个人长文按一手研究的权重算，同权重时让给官方和一手）；同层级时，直接抓到的一手页面优先于 X 帖子转述，再按先发布 */
    const main = [...ev.items].sort((a, b) =>
      (tierWeight(b) - tierWeight(a)) || ((isEssay(a) ? 1 : 0) - (isEssay(b) ? 1 : 0)) || ((a.via ? 1 : 0) - (b.via ? 1 : 0)) ||
      (a.published || a.fetched_at).localeCompare(b.published || b.fetched_at))[0];
    return {
      id: sha(main.key, 10),
      title: main.title,
      url: main.url,
      publisher: main.publisher,
      tier: main.tier,
      published: main.published || main.fetched_at,
      /* 这件事最近一次有新素材进库的时间：「补跑写稿」用它判断是不是上次写稿之后才来的 */
      seen: ev.items.map(x => x.fetched_at || "").sort().pop() || null,
      /* 只有 X 帖子、没有任何直接抓到的一手页面：材料通常太薄，打 7.5 折；选题入口（如小互）选中的帖子不打折，人家已经筛过。
         超过 72 小时的旧事（按事件里最早的真实发布时间算，不看抓取时间）：减 STALE_PENALTY 分，落到写稿门槛以下 */
      ...(() => {
        const stale = isStale(ev, now);
        const base = scoreEvent(ev, now) * (/^https:\/\/(x|twitter)\.com\//.test(main.url) && ev.items.every(i => i.via) && !ev.items.some(i => i.discovered_by) ? 0.75 : 1);
        return { score: Math.round(Math.max(0, base - (stale ? STALE_PENALTY : 0)) * 10) / 10, ...(stale ? { stale: true } : {}) };
      })(),
      category_hint: main.category_hint || null,
      ...(main.text ? { text: main.text } : {}),
      ...(main.via ? { via: main.via } : {}),
      ...(main.discovered_by ? { discovered_by: main.discovered_by } : {}),
      ...(isEssay(main) ? { essay: true } : {}),
      related: ev.items.filter(x => x !== main).map(x => ({ title: x.title, url: x.url, publisher: x.publisher, tier: x.tier, ...(x.text ? { text: x.text } : {}) }))
    };
  }).sort((a, b) => b.score - a.score);
}
