/* 灵感引擎的线索：GitHub 趋势榜、Show HN
   小互灵感库已停用：它的列表和条目数据都走 /m/ 接口，xiaohu.ai/robots.txt 禁止程序抓取 /m/，
   静态条目页里又没有原帖链接，按「不绕过访问限制」的规则不再自动读取
   只收「可能是一件新事」的链接和一点上下文，正文一律回到原始出处去读（idea-source.mjs）。
   解析函数单独导出，方便用固定样本测试 */
import { decodeEntities, htmlToText, normalizeUrl } from "./text.mjs";

export const GH_REPO_RE = /^https?:\/\/(?:www\.)?github\.com\/([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+)/;
export const X_STATUS_RE = /^https?:\/\/(?:www\.|mobile\.)?(?:x|twitter)\.com\/([A-Za-z0-9_]+)\/status\/(\d+)/;
const NOT_REPO = new Set(["orgs", "topics", "trending", "features", "marketplace", "sponsors", "settings", "about", "apps", "collections", "login", "explore"]);

/* 统一链接：GitHub 只留到仓库，X 只留到帖子 */
export function canonicalUrl(u) {
  const g = String(u || "").match(GH_REPO_RE);
  if (g && !NOT_REPO.has(g[1].toLowerCase())) return `https://github.com/${g[1]}/${g[2].replace(/\.git$/, "")}`;
  const x = String(u || "").match(X_STATUS_RE);
  if (x) return `https://x.com/${x[1]}/status/${x[2]}`;
  return normalizeUrl(u);
}

/* github.com/trending 的 HTML：每个仓库是一个 <article class="Box-row"> */
export function parseTrending(html) {
  const out = [];
  for (const m of String(html).matchAll(/<article\b[^>]*class="[^"]*Box-row[^"]*"[^>]*>([\s\S]*?)<\/article>/g)) {
    const block = m[1];
    const href = (block.match(/<h2[^>]*>[\s\S]*?<a[^>]*href="\/([^"\/]+\/[^"\/?#]+)"/) || [])[1];
    if (!href) continue;
    const desc = htmlToText((block.match(/<p\b[^>]*>([\s\S]*?)<\/p>/) || [])[1] || "").replace(/\s+/g, " ").trim();
    const today = (block.match(/([\d,]+)\s+stars?\s+(today|this week)/) || [])[1];
    out.push({ src: "github-trending", url: `https://github.com/${href}`, title: href, desc, signal: today ? Number(today.replace(/,/g, "")) : 0 });
  }
  return out;
}

/* HN Algolia 接口（tags=show_hn）返回的 JSON */
export function parseShowHN(json) {
  return (json?.hits || []).filter(h => h.url).map(h => ({
    src: "show-hn", url: canonicalUrl(h.url), title: decodeEntities(String(h.title || "").replace(/^Show HN:\s*/i, "")),
    desc: "", signal: h.points || 0, hn: `https://news.ycombinator.com/item?id=${h.objectID}`, date: String(h.created_at || "").slice(0, 10)
  }));
}

/* 同一个链接只留一条，信号合并 */
export function mergeLeads(lists) {
  const by = new Map();
  for (const l of lists.flat()) {
    const k = canonicalUrl(l.url);
    const prev = by.get(k);
    if (!prev) { by.set(k, { ...l, url: k, srcs: [l.src] }); continue; }
    prev.srcs = [...new Set([...prev.srcs, l.src])];
    prev.signal = Math.max(prev.signal || 0, l.signal || 0);
    if (!prev.desc && l.desc) prev.desc = l.desc;
    if (!prev.via && l.via) prev.via = l.via;
  }
  return [...by.values()];
}

const UA = { "user-agent": "Lyra-Jade-ideas/1.0 (+https://github.com/ExcaliburX-Bot/Lyra-Jade)" };
async function getText(url, headers = {}) {
  const res = await fetch(url, { headers: { ...UA, ...headers }, signal: AbortSignal.timeout(30_000) });
  if (!res.ok) throw new Error(`${url} 返回 ${res.status}`);
  return res.text();
}

/* 收集全部线索；某个来源失败不影响其他来源 */
export async function collectLeads({ sinceDate, minHnPoints = 20, sources = ["github", "hn"], log = console.log } = {}) {
  const sinceTs = Math.floor(new Date(sinceDate + "T00:00:00Z").getTime() / 1000);
  const jobs = {
    github: async () => parseTrending(await getText("https://github.com/trending?since=daily")),
    hn: async () => parseShowHN(JSON.parse(await getText(`https://hn.algolia.com/api/v1/search_by_date?tags=show_hn&hitsPerPage=100&numericFilters=created_at_i>${sinceTs},points>=${minHnPoints}`))),
  };
  const lists = [];
  for (const s of sources) {
    if (!jobs[s]) { log(s === "xiaohu" ? "  线索 xiaohu：已停用（robots.txt 禁止抓取 /m/），请从 IDEAS_SOURCES 里去掉" : `  线索 ${s}：没有这个来源，跳过`); continue; }
    try { const l = await jobs[s](); log(`  线索 ${s}：${l.length} 条`); lists.push(l); }
    catch (e) { log(`  线索 ${s} 失败：${e.message}`); }
  }
  return mergeLeads(lists);
}
