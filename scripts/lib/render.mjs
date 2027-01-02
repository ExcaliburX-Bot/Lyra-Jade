/* 用无界面 Chrome 读「要靠脚本才显示正文」的网页（2026-12 起 qwen.ai、hy.tencent.ai 等官方页直接抓只有几十个字）。
   只用于普通抓取已经返回 200、但几乎没有正文的页面；浏览器照样报机器人自己的名字，并遵守 robots.txt。
   401/403/451 和人机验证页一律不碰：那是对方不想让程序读，照旧交给人（见 AGENTS.md 第 4 节） */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFile, execFileSync } from "node:child_process";

export const BOT_UA = "LyraJadeBot/0.1 (+https://github.com/ExcaliburX-Bot/Lyra-Jade)";
const BOT_NAME = "lyrajadebot";

/* robots.txt：优先看点名 LyraJadeBot 的组，没有就看 * 组；最长的规则说了算，一样长时放行（RFC 9309） */
export function robotsAllow(txt, pathname, name = BOT_NAME) {
  const groups = [];
  let cur = null, open = false;
  for (const raw of String(txt || "").split(/\r?\n/)) {
    const m = raw.replace(/#.*$/, "").match(/^\s*([a-z-]+)\s*:\s*(.*?)\s*$/i);
    if (!m) continue;
    const key = m[1].toLowerCase(), val = m[2];
    if (key === "user-agent") {
      if (!open) { cur = { agents: [], rules: [] }; groups.push(cur); open = true; }
      cur.agents.push(val.toLowerCase());
    } else if (key === "allow" || key === "disallow") {
      open = false;
      if (cur && val) cur.rules.push({ allow: key === "allow", val });
    }
  }
  const mine = groups.filter(g => g.agents.some(a => a !== "*" && name.startsWith(a)));
  const rules = (mine.length ? mine : groups.filter(g => g.agents.includes("*"))).flatMap(g => g.rules);
  const hit = r => new RegExp("^" + r.val.replace(/[.+?^${}()|[\]\\]/g, "\\$&").replace(/\*/g, ".*").replace(/\\\$$/, "$")).test(pathname);
  const best = rules.filter(hit).sort((a, b) => b.val.length - a.val.length || Number(b.allow) - Number(a.allow))[0];
  return best ? best.allow : true;
}

/* 人机验证、登录墙：浏览器里出现这些就当没读到，不存档 */
const GATE = /just a moment|verify (?:that )?you are (?:a )?human|checking your browser|enable javascript and cookies|unusual traffic|are you a robot|人机验证|安全验证|请完成验证|访问过于频繁/i;
export const looksGated = text => String(text || "").length < 3000 && GATE.test(text);

export function chromePath() {
  if (process.env.WG_CHROME) return process.env.WG_CHROME === "off" ? null : process.env.WG_CHROME;
  for (const c of ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]) {
    try { return execFileSync("which", [c], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim(); } catch { /* 试下一个 */ }
  }
  return null;
}

async function allowed(url) {
  const u = new URL(url);
  try {
    const res = await fetch(new URL("/robots.txt", u), { headers: { "user-agent": BOT_UA }, signal: AbortSignal.timeout(20_000) });
    if (res.status >= 500) return false;                       /* 服务器出错时按不允许算 */
    if (!res.ok || /text\/html/i.test(res.headers.get("content-type") || "")) return true;   /* 没有 robots.txt */
    return robotsAllow(await res.text(), u.pathname + u.search);
  } catch { return false; }
}

/* 返回渲染后的整页 HTML；没有 Chrome、robots.txt 不允许、超时都返回 null，由调用方按原来的办法处理 */
export async function renderHtml(url, { log = () => {}, checkRobots = true } = {}) {
  if (!/^https?:\/\//.test(url)) return null;
  const chrome = chromePath();
  if (!chrome) { log("  没有 Chrome，不能渲染页面"); return null; }
  if (checkRobots && !(await allowed(url))) { log("  robots.txt 不允许程序读这个页面，不渲染"); return null; }
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), "wg-chrome-"));
  const args = ["--headless=new", "--disable-gpu", "--no-first-run", "--disable-extensions", "--disable-sync", "--mute-audio", "--hide-scrollbars",
    "--blink-settings=imagesEnabled=false", `--user-data-dir=${profile}`, `--user-agent=${BOT_UA}`, "--window-size=1280,2400",
    "--virtual-time-budget=20000", "--dump-dom",
    ...(process.getuid?.() === 0 ? ["--no-sandbox"] : []),     /* root 下 Chrome 不带这个参数就不启动；GitHub 的运行器不是 root，保留沙盒 */
    url];
  try {
    return await new Promise(resolve => {
      execFile(chrome, args, { timeout: 90_000, killSignal: "SIGKILL", maxBuffer: 64 * 1024 * 1024 }, (e, out) => {
        if (e && !out) { log(`  渲染页面失败：${String(e.message).split("\n")[0].slice(0, 160)}`); return resolve(null); }
        resolve(out || null);
      });
    });
  } finally { fs.rmSync(profile, { recursive: true, force: true, maxRetries: 3 }); }
}
