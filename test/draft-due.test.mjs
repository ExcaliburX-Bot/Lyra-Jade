import { test } from "node:test";
import assert from "node:assert/strict";
import { draftDue, inPeak } from "../scripts/ci/draft-due.mjs";

const run = (created_at, conclusion = "success", status = "completed") => ({ created_at, conclusion, status });
const at = s => Date.parse(s);

test("补跑写稿：超过 5 小时才补；在跑、刚跑过、高峰时段都不补", () => {
  const now = at("2026-12-23T11:45:00Z");
  assert.equal(draftDue([run("2026-12-23T06:03:00Z")], now).due, true);
  assert.equal(draftDue([run("2026-12-23T08:00:00Z")], now).due, false);
  assert.equal(draftDue([run("2026-12-23T11:40:00Z", null, "queued"), run("2026-12-23T01:00:00Z")], now).due, false);
  assert.equal(draftDue([run("2026-12-23T11:00:00Z", "cancelled"), run("2026-12-23T04:00:00Z")], now).due, true, "被取消的不算写过");
  assert.equal(draftDue([run("2026-12-23T10:30:00Z", "failure")], now).due, false, "失败的也算一次，不连续重试");
  assert.equal(draftDue([run("2026-12-22T12:00:00Z")], at("2026-12-23T07:00:00Z")).due, false, "高峰时段");
  assert.equal(draftDue([], now).due, true);
});

test("DeepSeek 高峰：只在工作日，写稿前留半小时", () => {
  assert.equal(inPeak(at("2026-12-23T05:20:00Z")), false);
  assert.equal(inPeak(at("2026-12-23T05:40:00Z")), true);
  assert.equal(inPeak(at("2026-12-23T04:05:00Z")), false);
  assert.equal(inPeak(at("2026-12-26T07:00:00Z")), false, "周末没有高峰");
});
