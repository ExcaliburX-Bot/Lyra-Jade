import { test } from "node:test";
import assert from "node:assert/strict";
import { isoWeek, buildWeeks, weekHtml } from "../scripts/lib/weekly.mjs";

test("isoWeek：按 ISO 8601 算周（周一开头）", () => {
  const w = isoWeek("2026-12-10");
  assert.equal(w.id, "2026-W50");
  assert.equal(w.days[0], "2026-12-07");
  assert.equal(w.days[6], "2026-12-13");
  assert.equal(isoWeek("2027-01-01").id, "2026-W53"); // 2027-01-01 是周五，归上一年第 53 周
  assert.equal(isoWeek("2026-01-01").id, "2026-W01");
  assert.equal(isoWeek("2025-12-29").id, "2026-W01"); // 跨年周
});

const art = (slug, date, extra = {}) => ({ slug, _day: date, _pub: date + "T08:00", title: `T-${slug}`, summary: "s", category: "deep", ...extra });
const mk = () => buildWeeks({
  articles: [art("a", "2026-12-08"), art("b", "2026-12-09", { verified: true }), art("c", "2026-12-01"), art("p", "2026-12-09", { category: "paper" })],
  ideas: [{ id: "i1", date: "2026-12-09", title: "灵感一", band: "now" }],
  minOf: () => 5, catName: {}, today: "2026-12-09", overridesDir: "/nonexistent",
});

test("buildWeeks：按周分组、最新在前、空周不出", () => {
  const ws = mk();
  assert.deepEqual(ws.map(w => w.id), ["2026-W50", "2026-W49"]);
  assert.equal(ws[0].ideas.length, 1);
  assert.ok(ws[0].papers.some(a => a.slug === "p"));
  assert.equal(ws[0].must[0].slug, "b"); // 核过的排前面
});

test("weekHtml：首页有往期，周页链接回上一级", () => {
  const ws = mk();
  const idx = weekHtml(ws[0], { weeks: ws, minOf: () => 5, catName: {}, isIndex: true, up: "" });
  assert.match(idx, /往期周报/);
  assert.match(idx, /href="w\/2026-W49\.html"/);
  assert.match(idx, /href="a\/b\.html"/);
  const wk = weekHtml(ws[1], { weeks: ws, minOf: () => 5, catName: {}, up: "../" });
  assert.match(wk, /href="\.\.\/a\/c\.html"/);
  assert.doesNotMatch(wk, /往期周报/);
});
