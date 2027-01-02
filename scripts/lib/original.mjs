/* 发现渠道（如小互）→ 一手原文：从它的文章页里找出「主材料」链接，并判断这个链接属于哪一层。
   只取链接，不取对方的文字。 */
import fs from "node:fs";
import { decodeEntities, htmlToText } from "./text.mjs";
import { SOURCES, X_ACCOUNTS } from "./paths.mjs";

const MAIN_LABELS = /查看主材料|阅读原文|主材料|原文地址|原文链接|官方原文|Source|Original/i;
const PRIMARY_HOSTS = /(^|\.)(arxiv\.org|github\.com|huggingface\.co|openreview\.net|aclanthology\.org|paperswithcode\.com)$/;
const MEDIA_HOSTS = /(^|\.)(tweaktown\.com|techradar\.com|tomshardware\.com|theverge\.com|techcrunch\.com|venturebeat\.com|wired\.com|arstechnica\.com|engadget\.com|zdnet\.com|cnbc\.com|bloomberg\.com|reuters\.com|theinformation\.com|36kr\.com|qbitai\.com|jiqizhixin\.com|ifanr\.com|sohu\.com|163\.com|qq\.com|youtube\.com|youtu\.be|bilibili\.com|medium\.com|substack\.com|theguardian\.com|nytimes\.com|washingtonpost\.com|wsj\.com|ft\.com|economist\.com|bbc\.com|bbc\.co\.uk|theatlantic\.com|newyorker\.com|time\.com|fortune\.com|forbes\.com|businessinsider\.com|axios\.com|technologyreview\.com|scientificamerican\.com|quantamagazine\.org|404media\.co)$/;

/* X 名单里官方层级的账号（厂商官方号、厂商负责人）；名单外的个人账号不算官方 */
let officialX = null;
function officialXHandles() {
  if (!officialX) {
    try {
      officialX = new Set(JSON.parse(fs.readFileSync(X_ACCOUNTS, "utf8"))
        .filter(g => g.enabled !== false && ["official", "primary"].includes(g.tier))
        .flatMap(g => g.handles || []).map(h => h.toLowerCase()));
    } catch { officialX = new Set(); }
  }
  return officialX;
}

/* 链接属于哪一层：论文、代码、模型页是 primary；科技媒体是 media（不能当主材料）；
   X 帖子只有名单里的官方账号算 official，其他个人账号只算线索（discovery），是不是高质量个人长文由机器人判断后用 --essay 标记；
   其余按厂商官方算 official */
export function tierOfUrl(url, xOfficial = officialXHandles()) {
  const xm = String(url).match(/^https?:\/\/(?:www\.)?(?:x|twitter)\.com\/([A-Za-z0-9_]+)\/status\//i);
  if (xm) return xOfficial.has(xm[1].toLowerCase()) ? "official" : "discovery";
  let h; try { h = new URL(url).hostname.replace(/^www\./, ""); } catch { return null; }
  if (PRIMARY_HOSTS.test(h)) return "primary";
  if (MEDIA_HOSTS.test(h)) return "media";
  return "official";
}

/* 返回 { url, tier } 或 null。优先「查看主材料 / 阅读原文」这类标注的链接；不取本站链接、页脚链接、媒体链接 */
export function extractOriginal(html, pageUrl) {
  let self; try { self = new URL(pageUrl).hostname.replace(/^www\./, "").split(".").slice(-2).join("."); } catch { return null; }
  const links = [];
  for (const m of html.matchAll(/<a\b[^>]*href=["']([^"']+)["'][^>]*>([\s\S]*?)<\/a>/gi)) {
    let u; try { u = new URL(decodeEntities(m[1]), pageUrl); } catch { continue; }
    if (!/^https?:$/.test(u.protocol)) continue;
    const host = u.hostname.replace(/^www\./, "");
    if (host === self || host.endsWith("." + self)) continue;
    links.push({ url: u.href, label: htmlToText(m[2]).replace(/\s+/g, " ").trim() });
  }
  const labelled = links.find(l => MAIN_LABELS.test(l.label) && tierOfUrl(l.url) !== "media");
  if (labelled) return { url: labelled.url, tier: tierOfUrl(labelled.url) };
  return null;   /* 没有明确标注的主材料就不猜：宁可只当线索，也不把页脚或媒体链接当原文 */
}

/* 用原文链接的域名给发布方起个名字 */
const NAMES = { "openai.com": "OpenAI", "anthropic.com": "Anthropic", "claude.com": "Anthropic", "claude.dev": "Anthropic", "deepmind.google": "Google DeepMind", "blog.google": "Google", "research.google": "Google", "ai.google.dev": "Google", "blogs.nvidia.com": "NVIDIA", "nvidia.com": "NVIDIA", "developer.nvidia.com": "NVIDIA", "mistral.ai": "Mistral AI", "x.ai": "xAI", "ai.meta.com": "Meta", "research.meta.ai": "Meta", "microsoft.ai": "Microsoft AI", "microsoft.com": "Microsoft", "huggingface.co": "Hugging Face", "github.com": "GitHub", "arxiv.org": "arXiv", "qwen.ai": "Qwen", "deepseek.com": "DeepSeek", "kimi.ai": "Moonshot AI", "minimax.io": "MiniMax", "z.ai": "Z.ai", "x.com": "X" };
export function publisherOf(url) {
  const xm = String(url).match(/^https?:\/\/(?:www\.)?(?:x|twitter)\.com\/([A-Za-z0-9_]+)\/status\//);
  if (xm) return `@${xm[1]}`;
  let h; try { h = new URL(url).hostname.replace(/^www\./, ""); } catch { return "未知"; }
  return NAMES[h] || NAMES[h.split(".").slice(-2).join(".")] || h;
}

/* 认得的一手站点：上面点过名的厂商，加上 sources.json 里官方和一手源的域名（含子域名） */
let knownHosts = null;
function knownOfficialHosts() {
  if (!knownHosts) {
    knownHosts = new Set(Object.keys(NAMES));
    try {
      for (const s of JSON.parse(fs.readFileSync(SOURCES, "utf8")))
        if (["official", "primary"].includes(s.tier)) knownHosts.add(new URL(s.url).hostname.replace(/^www\./, ""));
    } catch { /* 读不到就只认点过名的 */ }
  }
  return knownHosts;
}

/* 收录个人博客较多的选题入口（knownOfficialOnly）：不认得的网站不当官方，降为 discovery，
   是不是高质量个人长文由机器人判断后用 --essay 标记 */
export function strictTier(url, tier, hosts = knownOfficialHosts()) {
  if (tier !== "official" || /^https?:\/\/(?:www\.)?(?:x|twitter)\.com\//i.test(url)) return tier;
  let h; try { h = new URL(url).hostname.replace(/^www\./, ""); } catch { return "discovery"; }
  return [...hosts].some(k => h === k || h.endsWith("." + k)) ? tier : "discovery";
}
