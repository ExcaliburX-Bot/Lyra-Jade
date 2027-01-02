/* 灵感引擎：回到原始出处读原文、找演示画面
   - GitHub 仓库：用 GitHub 接口取 README 原文和仓库信息
   - X 帖子：用 yt-dlp 读帖子文字和视频信息（不需要 X 的接口），读不到时用 Grok 的 X 搜索逐字转录（需要 XAI_API_KEY）
   - 其他网页：抓 HTML 转成文字
   帖子里如果链到 GitHub 仓库，就把仓库 README 也一起读进来当原文 */
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { htmlToText, decodeEntities } from "./text.mjs";
import { GH_REPO_RE, X_STATUS_RE, canonicalUrl } from "./idea-leads.mjs";

const run = promisify(execFile);
const UA = { "user-agent": "Lyra-Jade-ideas/1.0 (+https://github.com/ExcaliburX-Bot/Lyra-Jade)" };
export const MAX_TEXT = 40_000;

export const repoOf = url => { const m = String(url).match(GH_REPO_RE); return m ? `${m[1]}/${m[2].replace(/\.git$/, "")}` : null; };

/* README 里的演示画面：视频优先，其次动图、图片；相对路径换成 raw 地址；跳过徽章。
   alt（图片说明）和 under（在哪个小标题下面）一起记下来，写稿模型靠它们挑封面：
   同一个仓库常放着好几代模型的图，只按「动图优先」挑会用错 */
const clean = s => decodeEntities(String(s ?? "").replace(/<[^>]+>/g, " ")).replace(/[*`#]+/g, "").replace(/\s+/g, " ").trim().slice(0, 160);
export function readmeMedia(md, repo, branch = "HEAD") {
  const raw = p => p.startsWith("http") ? p : `https://raw.githubusercontent.com/${repo}/${branch}/${p.replace(/^\.?\//, "")}`;
  const noCode = String(md).replace(/```[\s\S]*?```/g, b => " ".repeat(b.length));   /* 代码块里的 # 注释不是标题 */
  const heads = [...noCode.matchAll(/^#{1,4}\s+(.+)$|<h[1-4][^>]*>([\s\S]*?)<\/h[1-4]>/gim)].map(h => ({ at: h.index, t: clean(h[1] || h[2]) }));
  const found = [];
  for (const m of String(md).matchAll(/(?:!\[[^\]]*\]\(\s*<?([^)\s>]+)>?[^)]*\)|<(?:img|video|source)\b[^>]*\bsrc=["']([^"']+)["']|(https:\/\/github\.com\/user-attachments\/assets\/[0-9a-f-]{36}))/gi)) {
    const tag = m[2] ? String(md).slice(m.index).match(/^<[^>]*>/)?.[0] || m[0] : m[0];   /* 上面的匹配停在 src，alt 可能写在它后面 */
    const alt = clean(tag.match(/^!\[([^\]]*)\]/)?.[1] || tag.match(/\balt="([^"]*)"/i)?.[1] || tag.match(/\balt='([^']*)'/i)?.[1] || "");
    const under = heads.filter(h => h.at < m.index).at(-1)?.t || "";
    found.push({ u: m[1] || m[2] || m[3], note: { ...(alt ? { alt } : {}), ...(under ? { under } : {}) } });
  }
  const out = [];
  for (let { u, note } of found) {
    if (!u || /shields\.io|badge|star-history|contrib\.rocks|codecov|\.svg(\?|$)|logo|icon|avatar|button|banner/i.test(u)) continue;
    u = raw(decodeEntities(u)).replace(/^https:\/\/github\.com\/([^/]+\/[^/]+)\/(?:blob|raw)\//, "https://raw.githubusercontent.com/$1/");
    const kind = /user-attachments\/assets\/|\.(mp4|webm|mov)(\?|$)/i.test(u) ? "video" : /\.gif(\?|$)/i.test(u) ? "gif" : /\.(png|jpe?g|webp)(\?|$)/i.test(u) ? "image" : null;
    if (kind && !out.some(x => x.url === u)) out.push({ kind, url: u, ...note });
  }
  const rank = { video: 0, gif: 1, image: 2 };
  return out.sort((a, b) => rank[a.kind] - rank[b.kind]).slice(0, 8);
}

async function gh(path, token, accept = "application/vnd.github+json") {
  const res = await fetch(`https://api.github.com${path}`, { headers: { ...UA, accept, ...(token ? { authorization: `Bearer ${token}` } : {}) }, signal: AbortSignal.timeout(30_000) });
  if (!res.ok) throw new Error(`GitHub 接口 ${path} 返回 ${res.status}`);
  return accept.includes("raw") ? res.text() : res.json();
}

export async function readGithub(url, { token } = {}) {
  const repo = repoOf(url);
  const meta = await gh(`/repos/${repo}`, token);
  const md = await gh(`/repos/${repo}/readme`, token, "application/vnd.github.raw");
  const head = [`${meta.full_name}`, meta.description || "", meta.homepage ? `Homepage: ${meta.homepage}` : "", meta.license?.spdx_id ? `License: ${meta.license.spdx_id}` : "", `Stars: ${meta.stargazers_count}`].filter(Boolean).join("\n");
  return {
    sourceUrl: `https://github.com/${meta.full_name}`, sourceType: "github", title: meta.full_name,
    text: `${head}\n\n${md}`.slice(0, MAX_TEXT),
    who: { name: meta.owner?.login, url: meta.owner?.html_url },
    media: readmeMedia(md, meta.full_name, meta.default_branch).map(m => ({ ...m, credit: { name: meta.full_name, url: `https://github.com/${meta.full_name}` } }))
  };
}

/* yt-dlp 读 X 帖子：有视频的帖子能拿到正文和视频信息；没有视频时 yt-dlp 会报错，交给下一个办法 */
export async function readXWithYtdlp(url, { cookiesFromBrowser = "" } = {}) {
  const args = ["--dump-json", "--no-warnings", "--skip-download", ...(cookiesFromBrowser ? ["--cookies-from-browser", cookiesFromBrowser] : []), url];
  const { stdout } = await run("yt-dlp", args, { timeout: 90_000, maxBuffer: 20 * 1024 * 1024 });
  const j = JSON.parse(stdout.split("\n").find(l => l.trim().startsWith("{")));
  return { text: j.description || j.title || "", handle: j.uploader_id || j.channel_id || "", name: j.uploader || "", hasVideo: !!(j.duration || j.formats?.length), width: j.width, height: j.height };
}

export async function readX(url, { cookiesFromBrowser = "", xPost = null, log = () => {} } = {}) {
  const m = String(url).match(X_STATUS_RE);
  const handle = m[1];
  let text = "", hasVideo = false, name = handle;
  try { const r = await readXWithYtdlp(url, { cookiesFromBrowser }); text = r.text; hasVideo = r.hasVideo; name = r.name || handle; }
  catch (e) { log(`    yt-dlp 读帖子失败（${String(e.message).split("\n")[0].slice(0, 120)}）`); }
  if (!text && xPost) { try { text = await xPost(url); } catch (e) { log(`    Grok 转录失败：${e.message}`); } }
  if (!text) throw new Error("读不到这条 X 帖子的正文");
  text = await expandShortLinks(text);
  return {
    sourceUrl: canonicalUrl(url), sourceType: "x", title: `@${handle}`, text: text.slice(0, MAX_TEXT),
    who: { name, url: `https://x.com/${handle}` },
    media: hasVideo ? [{ kind: "x-video", url: canonicalUrl(url), credit: { name: `@${handle}`, url: canonicalUrl(url) } }] : []
  };
}

export async function readPage(url) {
  const res = await fetch(url, { headers: { ...UA, accept: "text/html" }, redirect: "follow", signal: AbortSignal.timeout(30_000) });
  if (!res.ok) throw new Error(`${url} 返回 ${res.status}`);
  const html = await res.text();
  const meta = p => decodeEntities((html.match(new RegExp(`<meta[^>]+(?:property|name)=["']${p}["'][^>]+content=["']([^"']+)`, "i")) || [])[1] || "");
  const title = decodeEntities((html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || "").trim();
  const body = html.match(/<(main|article)\b[\s\S]*?<\/\1>/i)?.[0] || html;
  const media = [];
  const v = meta("og:video") || meta("og:video:url"); if (v) media.push({ kind: "video", url: new URL(v, url).href });
  const i = meta("og:image"); if (i) media.push({ kind: "image", url: new URL(i, url).href });
  const host = new URL(url).hostname.replace(/^www\./, "");
  return {
    sourceUrl: canonicalUrl(url), sourceType: "site", title, text: `${title}\n\n${htmlToText(body)}`.slice(0, MAX_TEXT),
    who: { name: meta("og:site_name") || host, url: new URL(url).origin },
    media: media.map(m => ({ ...m, credit: { name: meta("og:site_name") || host, url: canonicalUrl(url) } }))
  };
}

/* X 帖子里的链接都是 t.co 短链：展开成真实地址（最多 5 个），后面才认得出 GitHub 仓库 */
export async function expandShortLinks(text) {
  const links = [...new Set(String(text).match(/https:\/\/t\.co\/[A-Za-z0-9]+/g) || [])].slice(0, 5);
  for (const l of links) {
    try {
      const res = await fetch(l, { method: "HEAD", redirect: "manual", headers: UA, signal: AbortSignal.timeout(10_000) });
      const to = res.headers.get("location");
      if (to && /^https?:\/\//.test(to)) text = text.split(l).join(to);
    } catch { /* 展开不了就留着短链 */ }
  }
  return text;
}

/* 帖子正文里第一个 GitHub 仓库链接 */
export const githubIn = text => { const m = String(text).match(/https?:\/\/(?:www\.)?github\.com\/[A-Za-z0-9_.-]+\/[A-Za-z0-9_.-]+/); return m ? canonicalUrl(m[0]) : null; };

/* 读一条线索的原文。X 帖子链到仓库时：以仓库为原始出处，帖子的视频当封面 */
const ARXIV_ABS_RE = /^https:\/\/arxiv\.org\/abs\/\d{4}\.\d{4,5}/;
let lastArxiv = 0;
export async function readSource(lead, opts = {}) {
  const url = lead.url;
  if (ARXIV_ABS_RE.test(url)) {
    /* arXiv 的 robots.txt 要求抓取间隔 15 秒 */
    const wait = lastArxiv + 15_000 - Date.now();
    if (wait > 0) await new Promise(r => setTimeout(r, wait));
    lastArxiv = Date.now();
    return { ...(await readPage(url)), sourceType: "paper" };
  }
  if (GH_REPO_RE.test(url)) return readGithub(url, opts);
  if (X_STATUS_RE.test(url)) {
    const x = await readX(url, opts);
    const repo = githubIn(x.text);
    if (repo) {
      try {
        const g = await readGithub(repo, opts);
        return { ...g, text: `${g.text}\n\n---\n作者在 X 上的帖子（${x.sourceUrl}）：\n${x.text}`.slice(0, MAX_TEXT), media: [...x.media, ...g.media], also: x.sourceUrl };
      } catch { /* 仓库读不到就只用帖子 */ }
    }
    return x;
  }
  return readPage(url);
}
