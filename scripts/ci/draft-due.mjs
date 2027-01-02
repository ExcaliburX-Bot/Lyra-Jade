#!/usr/bin/env node
/* 要不要补跑「写稿」：GitHub 的定时任务常常漏跑（写稿每天排 4 次，实际约 2 次）。
   每次「抓取」或「发布」跑完后检查一下：离上次写稿超过 5 小时、又不在 DeepSeek 的高峰时段，就补一次。
   例外：上次写稿之后来了重要的官方发布（分数到 6 分），不等 5 小时，也不避高峰，马上写。
   用法：gh api "repos/<仓库>/actions/workflows/draft.yml/runs?per_page=20" | node scripts/ci/draft-due.mjs
   候选从 data 分支读（data/candidates.json 等，可用 WG_DATA 指到别处；没有也行，只按时间判断）。
   输出 due=true 或 due=false，以及 top=（高峰时段只写重要的那几篇；平时为空，按 WG_DRAFT_TOP 写一批），原因写到 stderr */
import fs from "node:fs";
import { readJson, dataFile } from "../lib/store.mjs";
import { isImportant } from "../lib/thin.mjs";

export const GAP_HOURS = 5;

/* DeepSeek 高峰是工作日 UTC 01–04、06–10 点，按双倍计费；写一批约半小时，所以提前半小时就不开始 */
export function inPeak(now) {
  const d = new Date(now), day = d.getUTCDay(), h = d.getUTCHours() + d.getUTCMinutes() / 60;
  if (day === 0 || day === 6) return false;
  return (h >= 0.5 && h < 4) || (h >= 5.5 && h < 10);
}

/* 4.96 小时若写成「5.0 小时」，看日志的人会以为判断错了，所以写到分钟 */
const dur = h => `${Math.floor(h)} 小时 ${Math.floor((h % 1) * 60)} 分`;

/* 上次写稿之后才进素材库的重要候选。只看「之后来的」：同一条写失败了不会每 30 分钟重试一次，等正常的下一批 */
export const freshImportant = (cands, since) => cands.filter(c => isImportant(c) && Date.parse(c.seen) > since);

export function draftDue(runs, now = Date.now(), cands = []) {
  if (runs.some(r => r.status !== "completed")) return { due: false, why: "已有写稿在跑或在排队" };
  /* 被取消的不算；失败的算一次，免得一直重试 */
  const last = Math.max(0, ...runs.filter(r => r.conclusion !== "cancelled").map(r => Date.parse(r.created_at)));
  const hot = freshImportant(cands, last);
  if (hot.length) {
    const why = `有 ${hot.length} 条重要的官方发布：${hot.map(c => `${c.title.slice(0, 40)}（${c.score} 分）`).join("；")}`;
    return inPeak(now) ? { due: true, top: hot.length, why: `${why}。在高峰时段，只写这 ${hot.length} 篇` } : { due: true, why };
  }
  if (inPeak(now)) return { due: false, why: "DeepSeek 高峰时段，等下一次" };
  const h = (now - last) / 3600e3;
  if (h < GAP_HOURS) return { due: false, why: `离上次写稿才 ${dur(h)}，不到 ${GAP_HOURS} 小时` };
  return { due: true, why: last ? `离上次写稿已 ${dur(h)}` : "没有写稿记录" };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  /* 候选清单在「抓取」时算好；刚写完、还没再抓取时里面仍有已写过的，所以再对一遍。
     「缺原文」的也不算：刚试过、读不到正文，马上再写一次没有用，等正常的下一批再试 */
  const ids = name => readJson(dataFile(name), []).map(x => x.id ?? x);
  const done = new Set([...ids("drafted.json"), ...ids("skip.json"), ...ids("needs-source.json")]);
  const cands = readJson(dataFile("candidates.json"), []).filter(c => !done.has(c.id));
  const r = draftDue(JSON.parse(fs.readFileSync(0, "utf8")).workflow_runs || [], Date.now(), cands);
  console.error(r.why);
  console.log(`due=${r.due}`);
  console.log(`top=${r.top ?? ""}`);
}
