/* 材料太薄时怎么办：先找同一次发布的其他官方页面补上；还是不够，就记进「缺原文」清单（data/needs-source.json），
   下次写稿再试，重要的由「补跑写稿」开 Issue 提醒人。不再直接记进 skip.json 永远跳过
   （2026-12-30 Qwen-Image-3.5 就是这样漏掉的：官方页面要靠脚本才显示正文，抓到 107 个字，被当成「材料太短」） */
import { draftableMain } from "./score.mjs";

/* 够不够「重要」：官方或一手，分数到 6 分。2026 年 12 月下旬两周只有 7 条到这条线 */
export const IMPORTANT_SCORE = 6;
export const isImportant = c => ["official", "primary"].includes(c?.tier) && c.score >= IMPORTANT_SCORE && !c.stale;

/* 存档文件头（网址、抓取时间、备注）不算正文 */
export const archiveBody = text => String(text ?? "").replace(/^(?:(?:URL|FETCHED|PUBLISHED|NOTE):[^\n]*\n)+\n?/, "").trim();

/* 成句的正文有多少字：菜单、按钮、页脚这类短行不算。英文一行满 40 个字符、中文满 18 个字才算。
   浏览器读回来的页面用它判断：只读到菜单的，不能当成读到了正文 */
export function proseChars(text) {
  return String(text ?? "").split("\n").map(l => l.trim())
    .filter(l => (l.match(/\p{Script=Han}/gu) || []).length >= 18 || l.length >= 40)
    .reduce((n, l) => n + l.length, 0);
}

/* 标题里的「名字 + 版本号」，如 Qwen-Image-3.5、Hy4.1 flash、Claude Opus 5.6 → opus56。用来认出同一次发布的不同页面 */
const VARIANT = "flash|pro|mini|max|ultra|lite|nano|plus|turbo|preview|image|audio|video|vl|coder|air";
const NAME = new RegExp(`[A-Za-z]+(?:-[A-Za-z]+)*[- ]?\\d+(?:\\.\\d+)*(?:[- ](?:${VARIANT})\\b)?`, "gi");
const NOT_NAME = /^(top|day|part|week|version|v|chapter|season|phase|level|step|year|q|h|vol|no|in|of|for|to|with|by|and|the|over|under|up to|january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|oct|nov|dec)$/i;
const squash = s => String(s ?? "").toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "");
export function releaseNames(title) {
  const out = new Set();
  for (const m of String(title ?? "").match(NAME) || []) {
    const [, word, num] = m.match(/^([A-Za-z-]+?)[- ]?(\d[\d.]*)/) || [];
    if (!word || NOT_NAME.test(word) || /^(19|20)\d\d$/.test(num)) continue;
    if (word.replace(/-/g, "").length < 3 && !num.includes(".")) continue;   /* 「A5」「F1」这类太短，容易撞 */
    out.add(squash(m));
  }
  return [...out];
}

/* 素材库里同一次发布的其他官方 / 一手页面：名字和版本号都对得上，时间相差不超过 72 小时 */
export function sameRelease(c, items, { hours = 72, max = 3 } = {}) {
  const names = releaseNames(c.title);
  if (!names.length) return [];
  const t = Date.parse(c.published), used = new Set([c.url, ...(c.related || []).map(r => r.url)]);
  const out = [];
  for (const it of Object.values(items || {})) {
    if (used.has(it.url) || !["official", "primary"].includes(it.tier)) continue;
    if (!(Math.abs(Date.parse(it.published || it.fetched_at) - t) <= hours * 3600e3)) continue;
    const title = squash(it.title);
    /* 名字后面紧跟别的数字就不是同一个版本：qwenimage3 不能对上 qwenimage35 */
    if (!names.some(n => { const i = title.indexOf(n); return i >= 0 && !/\d/.test(title[i + n.length] || ""); })) continue;
    used.add(it.url);
    out.push({ title: it.title, url: it.url, publisher: it.publisher, tier: it.tier, ...(it.text ? { text: it.text } : {}) });
  }
  /* 网页优先于帖子 */
  const isX = r => (/^https:\/\/(x|twitter)\.com\//.test(r.url) ? 1 : 0);
  return out.sort((a, b) => isX(a) - isX(b)).slice(0, max);
}

/* 「缺原文」清单：记一条（同一条再试时累计次数），并清掉已写成的、人工标了不写的、超过 14 天的 */
export function noteNeedsSource(list, c, { chars = null, reason, blocked = false, now = new Date().toISOString() }) {
  const old = list.find(x => x.id === c.id);
  return [...list.filter(x => x.id !== c.id), {
    id: c.id, title: c.title, url: c.url, publisher: c.publisher, tier: c.tier, score: Math.max(old?.score ?? 0, c.score ?? 0),
    ...(chars != null ? { chars } : {}), reason, ...(blocked ? { blocked: true } : {}), at: old?.at || now, last: now, tries: (old?.tries || 0) + 1
  }];
}
export function pruneNeedsSource(list, { drafted = [], skipped = [], now = Date.now() } = {}) {
  const done = new Set(drafted), no = new Set(skipped);
  return list.filter(x => !done.has(x.id) && (x.blocked || !no.has(x.id)) && now - Date.parse(x.at) < 14 * 864e5);
}

/* 要不要提醒人：重要的才提醒。blocked（原站拒绝程序访问）的也提醒，因为只有人能补 */
export const needsAlert = x => draftableMain(x) && x.score >= IMPORTANT_SCORE;
