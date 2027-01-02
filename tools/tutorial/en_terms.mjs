#!/usr/bin/env node
/* 统一 38 课英文版的术语、固定小节标题和难度名，并改正通读时发现的误译。
   只改译文文字，不动 translated_from，所以不会触发重翻；可以重复运行。
   以后新翻的课由 prompts/translator.md 的 Lesson terms 一节约束，这里的规则和它保持一致。 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "../..");
const EN = path.join(ROOT, "content/en"), ZH = path.join(ROOT, "content/articles");
export const LEVEL = { 入门: "Beginner", 进阶: "Intermediate", 专业: "Advanced" };
export const HEAD = { "卡住时：直接发给 AI 的几句话": "When you're stuck: prompts to send to the AI", "练手和自测": "Practice and self-check" };

/* [课（正则，匹配 slug）, 原文（正则）, 改成] */
export const RULES = [
  /* 误译 */
  [/fde-production/, /FDE grades results after launch, so closing that gap is also FDE's job\./g, "FDEs are measured on usage and results after launch, so closing that gap is part of the job too."],
  [/fde-swimlane/, /consider moving that step further right\./g, "consider handing it a little more from the right-hand column."],
  [/fde-swimlane/, /Priority and urgency, order and shipping summary/g, "Category and urgency, order and shipping summary"],
  /* FDE 系列：同一样东西用同一个名字 */
  [/fde-swimlane/, /\bprocess inventory\b/g, "workflow map"],
  [/fde-swimlane/, /Take the inventory from Lesson 3/g, "Take the workflow map from Lesson 3"],
  [/fde-scope/, /\bprocess map\b/g, "workflow map"],
  [/fde-chain/, /\bworkflow mapping table\b/g, "workflow map"],
  [/fde-chain/, /\bmapping table\b/g, "workflow map"],
  [/fde-scale/, /Workflow inventory/g, "Workflow map"],
  [/fde-scope/, /\bassign severity\b/g, "set priority"],
  [/fde-demo/, /\brate severity\b/g, "set priority"],
  [/fde-demo/, /Category, severity, summary/g, "Category, priority, summary"],
  [/fde-demo/, /assign a severity/g, "set its priority"],
  [/fde-demo/, /^(\s*)Severity:/gm, "$1Priority:"],
  [/fde-swimlane/, /\bManager\b/g, "Supervisor"],
  [/fde-swimlane/, /\bmanager\b/g, "supervisor"],
  [/fde-production/, /\boperations manual\b/g, "runbook"],
  [/fde-production/, /\bOperations manual\b/g, "Runbook"],
  [/fde-production/, /\ban runbook\b/g, "a runbook"],
  [/fde-production/, /first run in the background without taking effect and compare against human work/g, "first run in shadow mode, where nothing takes effect and output is compared with human work"],
  [/fde-production/, /background trial and comparison/g, "shadow mode"],
  [/fde-scale/, /run it in the background/g, "run it in shadow mode"],
  [/fde-(adoption|scope)/, /\bthree layers\b/g, "three levels"],
  [/fde-(adoption|scope)/, /\bThree layers\b/g, "Three levels"],
  [/fde-scope/, /build an evaluation\b/g, "build evals"],
  [/fde-chain/, /\bthis publication\b/g, "this site"],
  /* 图片、视频、声音 */
  [/image-text/, /\bpreservation line\b/g, "keep clause"],
  [/image-cutout/, /Zero-basics first: three things to know/g, "New to this? Three things to know first"],
  [/video-/, /Alibaba Cloud Bailian/g, "Alibaba Cloud Model Studio"],
  [/video-consistent|ship-after/, /\bby Lyra-Jade\b/g, "by this site"],
  /* 写代码系列：项目说明文件统一叫 instruction file（和词典一致） */
  [/tut-/, /\b([Ii])nstructions file(s?)\b/g, "$1nstruction file$2"],
  [/code-verify/, /project's documentation file \(covered in Lesson 7\)/g, "project's instruction file (covered in Lesson 7)"],
  /* 引用别的系列时写清系列名 */
  [/ship-after/, /Coding Lesson 3/g, "lesson 3 of Coding with AI"],
  [/fde-frontier/, /see Lesson 8 on coding/g, "see lesson 8 of Coding with AI"],
  [/fde-swimlane/, /Lesson 8 of the coding track/g, "lesson 8 of Coding with AI"],
  [/fde-demo/, /the coding series, Lesson 2, covered/g, "lesson 2 of Coding with AI covered"],
  /* 大模型 */
  [/tut-/, /\blarge models\b/g, "large language models"],
  [/tut-/, /\ba large model\b/g, "a large language model"]
];
/* 练手框标题必须以 “Practice” 开头：浏览器靠它认出来，才显示打卡按钮（见 site/assets/quest.js） */
const SKIP = new Set(["quote", "url", "source_url", "slug", "category", "date", "translated_from", "lang", "type", "kind", "tone", "value", "as_written"]);

export function fixTerms(en, zh) {
  const hit = RULES.map(() => 0), rules = RULES.map((r, i) => [r, i]).filter(([r]) => r[0].test(en.slug));
  const walk = (o, z) => {
    for (const k of Object.keys(o)) {
      if (SKIP.has(k)) continue;
      if (typeof o[k] === "string") {
        if (k === "level" && LEVEL[z?.[k]]) { o[k] = LEVEL[z[k]]; continue; }
        if (k === "h" && HEAD[z?.[k]]) { o[k] = HEAD[z[k]]; continue; }
        if (k === "title" && /^练手[：:]/.test(z?.[k] || "") && !/^Practice\b/.test(o[k])) o[k] = "Practice: " + o[k].replace(/^[^:]{0,20}:\s*/, "");
        for (const [[, re, to], i] of rules) o[k] = o[k].replace(re, (...m) => { hit[i]++; return to.replace(/\$(\d)/g, (_, d) => m[+d] ?? ""); });
      } else if (o[k] && typeof o[k] === "object") walk(o[k], z?.[k]);
    }
  };
  walk(en, zh);
  return hit;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const total = RULES.map(() => 0); let changed = 0;
  for (const f of fs.readdirSync(EN).filter(f => f.startsWith("tut-")).sort()) {
    const raw = fs.readFileSync(path.join(EN, f), "utf8"), en = JSON.parse(raw), zh = JSON.parse(fs.readFileSync(path.join(ZH, f), "utf8"));
    fixTerms(en, zh).forEach((n, i) => { total[i] += n; });
    const ind = (raw.match(/\n( +)"/) || [, "  "])[1].length, out = JSON.stringify(en, null, ind) + (raw.endsWith("\n") ? "\n" : "");
    if (out !== raw) { fs.writeFileSync(path.join(EN, f), out); changed++; }
  }
  console.log(`改了 ${changed} 课`);
  RULES.forEach((r, i) => console.log(String(total[i]).padStart(4), r[1].source.slice(0, 80)));
}
