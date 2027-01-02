import { test } from "node:test";
import assert from "node:assert/strict";
import { repairPrompt } from "../scripts/lib/repair.mjs";

test("写稿自修：把第一版和每条必须修改都交回模型，并重申只能照抄原文", () => {
  const p = repairPrompt({ title: "某稿", claims: [] }, ["标题必填，且不超过 60 字", "第 2 节第 3 块的图：时间段 12-17–12-17 超出坐标轴"]);
  assert.ok(p.includes('<draft>\n{"title":"某稿","claims":[]}\n</draft>'));
  assert.ok(p.includes("1. 标题必填，且不超过 60 字") && p.includes("2. 第 2 节第 3 块的图"));
  assert.ok(p.includes("逐字照抄") && p.includes("不要编"));
});
