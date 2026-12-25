#!/usr/bin/env node
/* 要不要补跑「写稿」：GitHub 的定时任务常常漏跑（写稿每天排 4 次，实际约 2 次）。
   每次「抓取」或「发布」跑完后检查一下：离上次写稿超过 5 小时、又不在 DeepSeek 的高峰时段，就补一次。
   用法：gh api "repos/<仓库>/actions/workflows/draft.yml/runs?per_page=20" | node scripts/ci/draft-due.mjs
   输出 due=true 或 due=false（给 $GITHUB_OUTPUT 用），原因写到 stderr */
import fs from "node:fs";

export const GAP_HOURS = 5;

/* DeepSeek 高峰是工作日 UTC 01–04、06–10 点，按双倍计费；写一批约半小时，所以提前半小时就不开始 */
export function inPeak(now) {
  const d = new Date(now), day = d.getUTCDay(), h = d.getUTCHours() + d.getUTCMinutes() / 60;
  if (day === 0 || day === 6) return false;
  return (h >= 0.5 && h < 4) || (h >= 5.5 && h < 10);
}

/* 4.96 小时若写成「5.0 小时」，看日志的人会以为判断错了，所以写到分钟 */
const dur = h => `${Math.floor(h)} 小时 ${Math.floor((h % 1) * 60)} 分`;

export function draftDue(runs, now = Date.now()) {
  if (runs.some(r => r.status !== "completed")) return { due: false, why: "已有写稿在跑或在排队" };
  if (inPeak(now)) return { due: false, why: "DeepSeek 高峰时段，等下一次" };
  /* 被取消的不算；失败的算一次，免得一直重试 */
  const last = Math.max(0, ...runs.filter(r => r.conclusion !== "cancelled").map(r => Date.parse(r.created_at)));
  const h = (now - last) / 3600e3;
  if (h < GAP_HOURS) return { due: false, why: `离上次写稿才 ${dur(h)}，不到 ${GAP_HOURS} 小时` };
  return { due: true, why: last ? `离上次写稿已 ${dur(h)}` : "没有写稿记录" };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const r = draftDue(JSON.parse(fs.readFileSync(0, "utf8")).workflow_runs || []);
  console.error(r.why);
  console.log(`due=${r.due}`);
}
