#!/usr/bin/env node
/* 取一次市场快照，写到指定文件（发布工作流在构建前运行；失败不影响发布，首页卡片改由读者浏览器取实时数据）
   用法：node scripts/markets.mjs /tmp/markets.json */
import fs from "node:fs";
import { fetchMarkets } from "./lib/markets.mjs";

const out = process.argv[2] || "markets.json";
const snap = await fetchMarkets({ log: console.log });
if (!snap.items.length) { console.log("没有取到任何行情，跳过"); process.exit(0); }
fs.writeFileSync(out, JSON.stringify(snap));
console.log(`取到 ${snap.items.length} 项行情 → ${out}`);
