/* 定时触发「抓取」和「写稿」，代替不可靠的 GitHub 定时任务。由 Mac Studio 的 studio/tick.sh 每半小时调一次。
   用法：GH_TOKEN=… node scripts/tick.mjs             看一眼、需要时触发一个工作流
         GH_TOKEN=… node scripts/tick.mjs --dry-run   只打印这一轮会做什么，不触发、不改状态
   令牌需要 Lyra-Jade 仓库的 Actions 读写和 Contents 只读。
   配置（环境变量，studio/config.env 里改）：
     TICK_STATE           状态文件，默认 ~/LyraJadeStudio/tick-state.json
     TICK_FETCH_MINUTES   多久抓一次，默认 30
     TICK_DRAFT_SLOTS     写稿时间点（UTC），默认 00:17,04:17,10:17,12:17（北京时间 8:17、12:17、18:17、20:17）
     TICK_DRAFT_TOP       每个时间点写几篇；不填就用仓库变量 WG_DRAFT_TOP
     TICK_URGENT_SCORE    官方或一手候选达到这个分数就立刻单独写，默认 6.5；填 0 关闭 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { decide, DATA_WRITERS } from "./lib/tick.mjs";

const REPO = process.env.IDEAS_REPO || "ExcaliburX-Bot/Lyra-Jade";
const DRY = process.argv.includes("--dry-run");
const TOKEN = process.env.GH_TOKEN;
const STATE = process.env.TICK_STATE || path.join(os.homedir(), "LyraJadeStudio", "tick-state.json");
const API = `https://api.github.com/repos/${REPO}`;
const log = (...a) => console.log(new Date().toISOString(), ...a);

if (!TOKEN) { log("没有 GH_TOKEN，跳过"); process.exit(1); }

async function gh(p, opt = {}) {
  const r = await fetch(API + p, { ...opt, headers: { Authorization: `Bearer ${TOKEN}`, Accept: opt.accept || "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", ...(opt.body ? { "Content-Type": "application/json" } : {}) } });
  if (!r.ok) throw new Error(`${opt.method || "GET"} ${p} → HTTP ${r.status} ${(await r.text()).slice(0, 200)}`);
  return r.status === 204 ? null : opt.accept?.includes("raw") ? r.text() : r.json();
}

/* data 分支上的文件，直接从接口读，不碰本机检出（每日流水线会重置那份检出） */
async function dataJson(file, fallback) {
  try { return JSON.parse(await gh(`/contents/${file}?ref=data`, { accept: "application/vnd.github.raw+json" })); }
  catch (e) { log(`读不到 data/${file}：${e.message}`); return fallback; }
}

async function activeRuns() {
  const out = [];
  for (const status of ["queued", "in_progress", "waiting", "pending", "requested"]) {
    const j = await gh(`/actions/runs?status=${status}&per_page=50`);
    out.push(...(j.workflow_runs || []).filter(r => DATA_WRITERS.some(w => String(r.path || "").endsWith(`/${w}`))));
  }
  return out;
}

const state = (() => { try { return JSON.parse(fs.readFileSync(STATE, "utf8")); } catch { return {}; } })();
const cfg = {
  fetchMinutes: Number(process.env.TICK_FETCH_MINUTES || 30),
  slots: (process.env.TICK_DRAFT_SLOTS || "00:17,04:17,10:17,12:17").split(",").map(s => s.trim()).filter(Boolean),
  top: process.env.TICK_DRAFT_TOP || "",
  urgentScore: process.env.TICK_URGENT_SCORE === "0" ? Infinity : Number(process.env.TICK_URGENT_SCORE || 6.5),
};

const runs = await activeRuns();
const [candidates, drafted, skip] = await Promise.all([dataJson("candidates.json", []), dataJson("drafted.json", []), dataJson("skip.json", [])]);
const d = decide({ now: new Date(), runs, state, cfg, data: { candidates, drafted, skipped: skip.map(s => s.id) } });
log(`${d.action}：${d.reason}${Object.keys(d.inputs || {}).length ? " " + JSON.stringify(d.inputs) : ""}`);
if (DRY || d.action === "none") process.exit(0);

const wf = d.action === "fetch" ? "fetch.yml" : "draft.yml";
await gh(`/actions/workflows/${wf}/dispatches`, { method: "POST", body: JSON.stringify({ ref: "main", ...(Object.keys(d.inputs).length ? { inputs: d.inputs } : {}) }) });
fs.mkdirSync(path.dirname(STATE), { recursive: true });
fs.writeFileSync(STATE, JSON.stringify(d.state, null, 2));
log(`已触发 ${wf}`);
