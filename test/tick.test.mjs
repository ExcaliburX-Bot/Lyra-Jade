/* 定时触发：GitHub 定时任务不可靠，改由 Mac Studio 每半小时决定触发「抓取」还是「写稿」 */
import { test } from "node:test";
import assert from "node:assert/strict";
import { isBusy, dueSlot, pickUrgent, decide } from "../scripts/lib/tick.mjs";

const now = new Date("2026-12-15T08:40:00Z");
const slots = ["00:17", "04:17", "10:17", "12:17"];
const cand = (o) => ({ id: "a", title: "Meet Skydive", tier: "official", score: 6.9, published: "2026-12-14T18:00:00Z", ...o });

test("data-writer 组里有排队或运行中的工作流就算忙；别的工作流不算", () => {
  assert.equal(isBusy([{ path: ".github/workflows/fetch.yml", status: "queued" }]), true);
  assert.equal(isBusy([{ path: ".github/workflows/draft.yml", status: "in_progress" }]), true);
  assert.equal(isBusy([{ path: ".github/workflows/deploy.yml", status: "in_progress" }]), false);
  assert.equal(isBusy([{ path: ".github/workflows/fetch.yml", status: "completed" }]), false);
});

test("写稿时间点：到点且没触发过才触发；同一个点不重复；太久以前的不补", () => {
  assert.equal(dueSlot(new Date("2026-12-15T04:20:00Z"), slots, null), "2026-12-15T04:17");
  assert.equal(dueSlot(new Date("2026-12-15T04:50:00Z"), slots, "2026-12-15T04:17"), null);
  assert.equal(dueSlot(new Date("2026-12-15T09:40:00Z"), slots, "2026-12-15T04:17"), null);   // 04:17 已过三小时以上
  assert.equal(dueSlot(new Date("2026-12-15T00:30:00Z"), slots, "2026-12-14T12:17"), "2026-12-15T00:17");
  assert.equal(dueSlot(new Date("2026-12-14T23:00:00Z"), slots, null), null);
});

test("紧急稿：只挑官方或一手、够分、新鲜、没写过没跳过没触发过的，取最高分", () => {
  const c = [cand({ id: "low", score: 5.9 }), cand({ id: "media", tier: "media", score: 8 }), cand({ id: "old", published: "2026-12-10T00:00:00Z", score: 7.5 }), cand({ id: "a" }), cand({ id: "b", score: 7.1 })];
  assert.equal(pickUrgent({ candidates: c, now }).id, "b");
  assert.equal(pickUrgent({ candidates: c, drafted: ["b"], now }).id, "a");
  assert.equal(pickUrgent({ candidates: c, drafted: ["b"], skipped: ["a"], now }), null);
  assert.equal(pickUrgent({ candidates: c, dispatched: ["a", "b"], now }), null);
});

test("一轮的决定：忙就等 → 紧急稿 → 写稿时间点 → 定时抓取", () => {
  const data = { candidates: [cand({})], drafted: [], skipped: [] };
  const cfg = { slots, urgentScore: 6.5, fetchMinutes: 30 };
  assert.equal(decide({ now, runs: [{ path: ".github/workflows/fetch.yml", status: "in_progress" }], data, cfg }).action, "none");
  const u = decide({ now, data, cfg });
  assert.deepEqual([u.action, u.inputs, u.state.dispatched], ["draft", { id: "a" }, ["a"]]);
  const again = decide({ now, data, cfg, state: u.state });
  assert.equal(again.action, "fetch");
  const slot = decide({ now: new Date("2026-12-15T10:20:00Z"), data, cfg, state: again.state });
  assert.deepEqual([slot.action, slot.state.lastSlot], ["draft", "2026-12-15T10:17"]);
  const quiet = decide({ now: new Date("2026-12-15T08:50:00Z"), data, cfg, state: again.state });
  assert.equal(quiet.action, "none");
});
