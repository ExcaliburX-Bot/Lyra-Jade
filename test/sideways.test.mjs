/* 手机、平板上整页不能左右晃：几处容易把页面撑宽的地方，排版规则要在（真正的量法见 tools/check/mobile_overflow.py） */
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { figure } from "../site/assets/components.js";

const css = ["site", "learn"].map(f => readFileSync(new URL(`../site/assets/${f}.css`, import.meta.url), "utf8")).join("\n");
const rule = sel => [...css.matchAll(new RegExp(`(?:^|[}\\n{])\\s*${sel.replace(/[.*+?^${}()|[\]\\>]/g, "\\$&")}\\{([^}]*)\\}`, "g"))].map(m => m[1]).join(";");

test("课程顶上那排课号放不下就换行", () => {
  assert.match(rule(".qbar-dots"), /flex-wrap:wrap/);
});

test("容量图的虚线标签：把位置交给样式，靠右时往左挪", () => {
  const h = figure({ type: "capacity", title: "t", unit: "GB", max: 100, items: [{ label: "甲", value: 40 }], thresholds: [{ label: "免费上限", value: 100 }, { label: "一半", value: 50 }] });
  assert.ok(h.includes("--p:1") && h.includes("--p:0.5"), "每条虚线都要带 --p");
  assert.match(rule(".cap-lines"), /container-type:inline-size/);
  assert.match(css, /\.cap-line span\{transform:translateX\(min\(-50%/);
});

test("长词、长变量名、长网址在格子里能断开", () => {
  assert.match(css, /\.reader,[^{]*\{overflow-wrap:break-word\}/);
  for (const [sel, re] of [[".srcbox>div", /minmax\(0,1fr\)/], [".st", /minmax\(0,1fr\)/], [".pl-nodes", /flex-wrap:wrap/], [".co-h", /flex-wrap:wrap/]]) assert.match(rule(sel), re, sel);
});
