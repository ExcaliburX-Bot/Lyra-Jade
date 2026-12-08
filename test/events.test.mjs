/* AI 大事日历：数据校验、本周判断、卡片和页面 */
import test from "node:test";
import assert from "node:assert/strict";
import path from "node:path";
import { checkEvent, loadEvents, weekRange, status, railEvents, eventsCard, eventsPageHtml, bjToday } from "../scripts/lib/events.mjs";
import { railHtml } from "../scripts/lib/rail.mjs";

const E = (id, start, end, kind = "conf") => ({ id, start, end, kind, url: `https://example.org/${id}`, zh: { title: `会-${id}`, place: "某地" }, en: { title: `Ev-${id}`, place: "Somewhere" } });

test("仓库里的日历数据每条都合格，并且按开始日期排好", () => {
  const raw = JSON.parse(require_("content/data/events.json")).events;
  for (const e of raw) assert.deepEqual(checkEvent(e), [], `${e.id}: ${checkEvent(e).join("；")}`);
  assert.equal(new Set(raw.map(e => e.id)).size, raw.length, "id 不能重复");
  const list = loadEvents(path.join(process.cwd(), "content/data/events.json"));
  assert.equal(list.length, raw.length);
  assert.deepEqual(list.map(e => e.start), [...list.map(e => e.start)].sort());
});
function require_(p) { return process.getBuiltinModule("node:fs").readFileSync(p, "utf8"); }

test("校验能挑出坏数据", () => {
  assert.ok(checkEvent({ ...E("a", "2026-12-10", "2026-12-09") }).some(x => x.includes("早于")));
  assert.ok(checkEvent({ ...E("a", "2026-12-10", "2026-12-10"), url: "http://x" }).some(x => x.includes("官网")));
  assert.ok(checkEvent({ ...E("a", "2026-12-10", "2026-12-10"), kind: "party" }).length);
});

test("本周按北京时间的周一到周日算", () => {
  assert.equal(bjToday(new Date("2026-12-08T17:00:00Z")), "2026-12-09");   /* 北京时间已过午夜 */
  assert.deepEqual(weekRange("2026-12-08"), ["2026-12-07", "2026-12-13"]);
  assert.deepEqual(weekRange("2026-12-13"), ["2026-12-07", "2026-12-13"]);
  assert.deepEqual(weekRange("2026-12-14"), ["2026-12-14", "2026-12-20"]);
  const t = "2026-12-08";
  assert.deepEqual(status(E("a", "2026-12-06", "2026-12-13"), t), { k: "ongoing" });
  assert.deepEqual(status(E("b", "2026-12-11", "2026-12-11"), t), { k: "week", n: 3 });
  assert.deepEqual(status(E("c", "2026-12-14", "2026-12-18"), t), { k: "soon", n: 6 });
  assert.deepEqual(status(E("d", "2026-12-01", "2026-12-05"), t), { k: "past" });
});

test("侧栏卡片：去掉已结束的，本周的全放上，不够 5 条用后面的补", () => {
  const evs = [E("old", "2026-12-01", "2026-12-05"), E("now", "2026-12-06", "2026-12-13"), E("w", "2026-12-12", "2026-12-12"), ...["1", "2", "3", "4", "5"].map((x, i) => E(`n${x}`, `2027-01-0${i + 1}`, `2027-01-0${i + 1}`))];
  assert.deepEqual(railEvents(evs, "2026-12-08").map(e => e.id), ["now", "w", "n1", "n2", "n3"]);
  const zh = eventsCard(evs, "zh", "2026-12-08");
  assert.ok(zh.includes("AI 大事日历") && zh.includes("进行中") && zh.includes("本周 · 4 天后") && zh.includes('href="events.html"') && zh.includes("查看更多") && !zh.includes("会-old"));
  assert.ok(zh.includes("12/6–13"));
  const en = eventsCard(evs, "en", "2026-12-08");
  assert.ok(en.includes("Dec 6–13") && en.includes("See more"));
  assert.ok(!eventsCard([E("old", "2026-12-01", "2026-12-05")], "zh", "2026-12-08"), "没有将来的事件就不出卡片");
  assert.ok(eventsCard(evs.slice(3), "zh", "2026-12-08").includes("本周没有大事"));
  assert.ok(railHtml({ lang: "zh", events: evs, today: "2026-12-08" }).includes("rc-ev"));
});

test("日历页：按月分组，刚结束的放最后，每条都有官网链接", () => {
  const evs = [E("old", "2026-12-01", "2026-12-05"), E("now", "2026-11-30", "2026-12-09"), E("jan", "2027-01-06", "2027-01-09", "expo")];
  const h = eventsPageHtml(evs, "zh", "2026-12-08");
  assert.ok(h.indexOf("2026 年 12 月") < h.indexOf("2027 年 1 月") && h.indexOf("2027 年 1 月") < h.indexOf("刚结束"));
  assert.ok(h.includes("产业大会") && (h.match(/>官网</g) || []).length === 3);
  assert.ok(!eventsPageHtml(evs, "zh", "2026-12-20").includes("会-old"), "结束超过 7 天的不再显示");
});
