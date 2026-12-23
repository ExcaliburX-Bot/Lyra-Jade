import { test } from "node:test";
import assert from "node:assert/strict";
import { validateArticle } from "../scripts/lib/validate.mjs";

test("时间线：坐标可以写日期，同一天的事件也算在轴内", async () => {
  const { timeVal, timeLabel, renderArticleBody } = await import("../site/assets/components.js");
  assert.equal(timeVal("2026-11-19") - timeVal("2026-11-18"), 1);
  assert.equal(timeVal("2026-12") - timeVal("2026-11"), 30);
  assert.equal(timeVal("9/10", 2026) - timeVal("9/8", 2026), 2);
  assert.equal(timeLabel("2026-11-18"), "11/18");
  const fig = { type: "timeline", title: "t", subtitle: "示意", axis: { from: "2026-11-30", to: "2026-12-05", ticks: ["2026-11-30", "2026-12-03"], unit: "day" },
    lanes: [{ label: "a", tone: "main", segments: [{ from: "2026-12-03", to: "2026-12-03", n: 1, label: "当天" }] }] };
  const a = { slug: "tl-test", claims: [], sections: [{ h: "x", blocks: [{ fig }] }] };
  assert.ok(!validateArticle(a).errors.some(e => e.includes("坐标轴")));
  assert.ok(!renderArticleBody(a, { lang: "zh" }).includes("NaN"));
  fig.lanes[0].segments[0].to = "2026-12-09";
  assert.ok(validateArticle(a).errors.some(e => e.includes("超出坐标轴")));
});
