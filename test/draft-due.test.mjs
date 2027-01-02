import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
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

test("补跑写稿：差几分钟时，日志写到分钟，不写成「5.0 小时」", () => {
  const r = draftDue([run("2026-12-24T06:08:52Z")], at("2026-12-24T11:06:42Z"));
  assert.equal(r.due, false);
  assert.match(r.why, /4 小时 57 分，不到 5 小时/);
});

test("补跑写稿：盯着的工作流都真的存在（改名会让触发静悄悄地失效）", () => {
  const dir = new URL("../.github/workflows/", import.meta.url);
  const names = fs.readdirSync(dir).map(f => fs.readFileSync(new URL(f, dir), "utf8").match(/^name:\s*(.+)$/m)?.[1].trim());
  const watched = fs.readFileSync(new URL("draft-catchup.yml", dir), "utf8").match(/workflows:\s*\[([^\]]+)\]/)[1].split(",").map(s => s.trim());
  assert.deepEqual(watched, ["抓取", "发布"]);
  for (const w of watched) assert.ok(names.includes(w), `没有叫「${w}」的工作流`);
});
