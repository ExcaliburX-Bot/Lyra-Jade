#!/usr/bin/env node
/* 取首页右侧栏的「热门开源项目」和「模型价格」数据，写到指定文件（发布工作流在构建前运行；失败不影响发布）
   用法：node scripts/side-data.mjs /tmp/side.json */
import fs from "node:fs";
import { fetchSideData } from "./lib/side-data.mjs";

const out = process.argv[2] || "side.json";
const d = await fetchSideData({ log: console.log });
fs.writeFileSync(out, JSON.stringify(d));
console.log(`热门开源项目 ${d.trending.length} 个、模型价格 ${d.models.length} 个 → ${out}`);
