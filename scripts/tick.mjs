#!/usr/bin/env node
/* 按时触发「抓取」。GitHub 自带的定时任务常被推迟：「抓取」排的是每 30 分钟一次，实际一天只跑 4 次左右。
   Mac Studio 每 30 分钟运行一次 studio/tick.sh，离上次抓取够久就用 GitHub 接口触发一次。
   只触发「抓取」。写不写稿由 draft-catchup.yml 在抓取跑完后判断（离上次写稿满 5 小时、避开高峰），不会因为抓得勤就多写。
   用法：GH_TOKEN=… node scripts/tick.mjs [--dry-run]     --dry-run 只说这一轮会不会触发
   令牌要有 Lyra-Jade 仓库的 Actions 读写权限。配置：TICK_MINUTES（多久抓一次，默认 30） */
import { pathToFileURL } from "node:url";

/* 这几个工作流共用 data-writer 并发组。GitHub 每组只留一个排队的，新来的会把它挤掉；
   「写稿」在排队时再触发「抓取」，那次写稿就没了。所以有一个没跑完就等下一轮 */
export const DATA_WRITERS = ["fetch.yml", "draft.yml", "xwatch.yml"];
const STUCK = 3 * 3600e3;   /* 三小时还没结束的当作卡死，不再等它 */

export function shouldFetch(runs, { now = Date.now(), minutes = 30 } = {}) {
  const is = (r, f) => String(r.path || "").split("@")[0].endsWith(`/${f}`), at = r => Date.parse(r.created_at);
  const busy = runs.find(r => r.status !== "completed" && now - at(r) < STUCK && DATA_WRITERS.some(f => is(r, f)));
  if (busy) return { go: false, why: `「${busy.name}」还没跑完，等下一轮` };
  const last = Math.max(0, ...runs.filter(r => is(r, "fetch.yml") && r.conclusion !== "cancelled").map(at));
  const ago = Math.floor((now - last) / 60e3);
  if (last && ago < minutes - 5) return { go: false, why: `${ago} 分钟前刚抓过` };   /* 留 5 分钟余量：两次之间差几秒不算没到点 */
  return { go: true, why: last ? `离上次抓取 ${ago} 分钟` : "没有抓取记录" };
}

async function main() {
  const repo = process.env.IDEAS_REPO || "ExcaliburX-Bot/Lyra-Jade", token = process.env.GH_TOKEN;
  const log = m => console.log(`${new Date().toISOString().slice(0, 16)}Z ${m}`);
  if (!token) { log("没有 GH_TOKEN，先运行 studio/secrets.sh GH_TOKEN"); process.exit(1); }
  const gh = async (p, opt = {}) => {
    const r = await fetch(`${process.env.GITHUB_API_URL || "https://api.github.com"}/repos/${repo}/actions/workflows/${p}`, { ...opt, signal: AbortSignal.timeout(30_000),
      headers: { authorization: `Bearer ${token}`, accept: "application/vnd.github+json", "user-agent": "Lyra-Jade-tick" } });
    if (!r.ok) throw Object.assign(new Error(`${p} 返回 ${r.status}`), { status: r.status });
    return r.status === 204 ? null : r.json();
  };
  const runs = (await Promise.all(DATA_WRITERS.map(f => gh(`${f}/runs?per_page=10`)))).flatMap(j => j.workflow_runs || []);
  const d = shouldFetch(runs, { minutes: Number(process.env.TICK_MINUTES) || 30 });
  if (!d.go || process.argv.includes("--dry-run")) return log(`${d.go ? "会触发抓取" : "不触发"}：${d.why}`);
  try { await gh("fetch.yml/dispatches", { method: "POST", body: JSON.stringify({ ref: "main" }) }); }
  catch (e) {
    if (e.status === 403 || e.status === 404) throw new Error(`令牌没有 Actions 读写权限（${e.status}），按 studio/README.md「升级」第 1 步加上`);
    throw e;
  }
  log(`已触发抓取：${d.why}`);
}

if (import.meta.url === pathToFileURL(process.argv[1] || "").href) {
  main().catch(e => { console.log(`${new Date().toISOString().slice(0, 16)}Z 出错：${e.message}`); process.exit(1); });
}
