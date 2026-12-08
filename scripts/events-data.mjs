#!/usr/bin/env node
/* 发布时取 ai-deadlines 的会议日期和投稿截止（失败不影响发布）
   用法：node scripts/events-data.mjs <输出文件> */
import fs from "node:fs";
import { fetchConferences } from "./lib/event-sources.mjs";

const out = process.argv[2];
if (!out) { console.error("用法：node scripts/events-data.mjs <输出文件>"); process.exit(2); }
const { events, errors } = await fetchConferences();
fs.writeFileSync(out, JSON.stringify({ updated: new Date().toISOString(), events }, null, 2) + "\n");
console.log(`ai-deadlines：${events.length} 条${errors.length ? `；没取到：${errors.join("，")}` : ""}`);
if (!events.length) process.exit(1);
