/* 防止同一件事写两遍：写稿前，把候选的原文和最近文章的原文存档比对。
   标题和网址都可能不同（2026-12-16 Google 在两个网站发了同一篇 Gemini Live 公告），但正文几乎一字不差。
   2026-12-24 用 177 篇旧文实测：真正重复的那一对重合 99%，其余最高 19%，所以门槛取 60% 很宽裕。
   只认「正文大半相同」；同一产品的不同消息、换了角度的报道不会被拦 */
import fs from "node:fs";
import path from "node:path";
import { dataFile, readJson } from "./store.mjs";
import { normalizeUrl, sha } from "./text.mjs";

export const SAME_STORY = 0.6;
const WINDOW_DAYS = 30;
const MIN_GRAMS = 40;      /* 太短的材料（一两句话的帖子）偶然重合多，不判断 */
const COMMON = 4;          /* 在超过这么多篇里都出现的片段是导航、页脚这类套话，不算 */

/* 连续 5 个词（中文按字）为一个片段 */
export function shingles(text) {
  const body = String(text).replace(/^(URL|FETCHED|PUBLISHED|NOTE):.*$/gm, "");
  const w = body.toLowerCase().match(/[a-z0-9.]+|[\u4e00-\u9fff]/g) || [];
  const s = new Set();
  for (let i = 0; i + 4 < w.length; i++) s.add(w.slice(i, i + 5).join(" "));
  return s;
}

/* 最近文章的主材料存档。刚写好、还没合并的也在 dir 里，同一批之间也能互相比 */
export function recentStories(dir, now = Date.now()) {
  if (!fs.existsSync(dir)) return [];
  const out = [];
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith(".json"))) {
    const a = readJson(path.join(dir, f), null), url = a?.sources?.main?.url;
    if (!url || ["tutorial", "paper", "pick"].includes(a.category)) continue;
    if (!(now - Date.parse(a.date) < WINDOW_DAYS * 864e5)) continue;
    const file = dataFile(`sources/${sha(url)}.txt`);
    out.push({ slug: a.slug, title: a.title, url, grams: fs.existsSync(file) ? shingles(fs.readFileSync(file, "utf8")) : new Set() });
  }
  return out;
}

/* 返回 { slug, title, share } 或 null。share：候选正文里有多少片段已经出现在那篇文章的原文里。
   只从候选一侧算：候选比旧文多出大量新内容（后续更新）时不拦 */
export function findSameStory(url, text, stories) {
  const key = normalizeUrl(url);
  const exact = stories.find(s => normalizeUrl(s.url) === key);
  if (exact) return { slug: exact.slug, title: exact.title, share: 1 };
  const seen = new Map();
  for (const s of stories) for (const g of s.grams) seen.set(g, (seen.get(g) || 0) + 1);
  const mine = [...shingles(text)].filter(g => (seen.get(g) || 0) <= COMMON);
  if (mine.length < MIN_GRAMS) return null;
  let best = null;
  for (const s of stories) {
    if (s.grams.size < MIN_GRAMS) continue;
    const share = mine.filter(g => s.grams.has(g)).length / mine.length;
    if (share >= SAME_STORY && (!best || share > best.share)) best = { slug: s.slug, title: s.title, share };
  }
  return best;
}
