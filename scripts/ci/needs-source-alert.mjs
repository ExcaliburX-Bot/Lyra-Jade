#!/usr/bin/env node
/* 重要的官方发布读不到原文时，开一个 Issue 提醒仓库主人；写成之后自动关掉。由「补跑写稿」每次检查时顺带运行。
   清单来自 data/needs-source.json（写稿时记的）。同一个候选只开一次：Issue 正文里有标记 <!-- needs-source:<ID> -->。
   用法：GH_TOKEN=… GITHUB_REPOSITORY=<仓库> node scripts/ci/needs-source-alert.mjs [--dry-run] */
import { execFileSync } from "node:child_process";
import { readJson, dataFile } from "../lib/store.mjs";
import { needsAlert } from "../lib/thin.mjs";

export const LABEL = "需要人决定";
const MARK = /<!-- needs-source:([0-9a-f]+) -->/;
export const markOf = issue => String(issue?.body || "").match(MARK)?.[1] || null;

export function issueFor(x) {
  const title = `缺原文：${x.title.replace(/\s+/g, " ").slice(0, 80)}`;
  const body = [
    `一条重要的官方发布没能写成文章，因为读不到足够的原文。`, "",
    `- 标题：${x.title}`, `- 官方页面：${x.url}`, `- 发布方：${x.publisher}（${x.score} 分）`, `- 原因：${x.reason}`, "",
    x.blocked ? "这个网站不让程序读，写稿不会再自动重试。" : "每次写稿都会再试一次，发布超过 72 小时后不再写。", "",
    "**怎么处理（任选一种）**", "",
    "1. 在浏览器里打开官方页面，把正文复制成文本文件，按 `docs/开发指南.md`「缺原文的候选」一节存档，再手动启动「写稿」。",
    `2. 觉得不用写：运行 \`node scripts/bot.mjs skip ${x.id} --reason "…"\`，或直接关掉这个 Issue。`, "",
    `<!-- needs-source:${x.id} -->`
  ].join("\n");
  return { title, body };
}

/* 要开哪些、要关哪些。issues：带「需要人决定」标签的全部 Issue（开着的和关掉的） */
export function plan(needs, issues, drafted = []) {
  const known = new Set(issues.map(markOf).filter(Boolean)), done = new Set(drafted);
  return {
    open: needs.filter(x => needsAlert(x) && !known.has(x.id) && !done.has(x.id)),
    close: issues.filter(i => i.state === "open" && done.has(markOf(i)))
  };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const repo = process.env.GITHUB_REPOSITORY, dry = process.argv.includes("--dry-run");
  const gh = (args, input) => execFileSync("gh", ["api", ...args], { encoding: "utf8", ...(input ? { input: JSON.stringify(input) } : {}) });
  const needs = readJson(dataFile("needs-source.json"), []);
  const issues = JSON.parse(gh([`repos/${repo}/issues?state=all&per_page=100&labels=${encodeURIComponent(LABEL)}`]));
  const p = plan(needs, issues, readJson(dataFile("drafted.json"), []));
  for (const x of p.open) {
    const { title, body } = issueFor(x);
    console.log(`开 Issue：${title}`);
    if (!dry) gh(["-X", "POST", `repos/${repo}/issues`, "--input", "-"], { title, body, labels: [LABEL], assignees: [repo.split("/")[0]] });
  }
  for (const i of p.close) {
    console.log(`关 Issue #${i.number}：已经写成`);
    if (!dry) {
      gh(["-X", "POST", `repos/${repo}/issues/${i.number}/comments`, "--input", "-"], { body: "原文已经读到，稿子也写成了，自动关闭。" });
      gh(["-X", "PATCH", `repos/${repo}/issues/${i.number}`, "--input", "-"], { state: "closed" });
    }
  }
  if (!p.open.length && !p.close.length) console.log("没有缺原文的重要发布");
}
