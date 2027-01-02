/* Mac Studio 按时触发「抓取」，以及灵感引擎往 data 分支推送时和「抓取」撞上的处理 */
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFile, execFileSync } from "node:child_process";
import { shouldFetch } from "../scripts/tick.mjs";
import { pushData } from "../scripts/lib/push-data.mjs";

const now = Date.parse("2027-01-02T12:00:00Z");
const run = (file, minAgo, status = "completed", conclusion = "success") => ({ name: file, path: `.github/workflows/${file}`, status, conclusion, created_at: new Date(now - minAgo * 60e3).toISOString() });

test("要不要触发抓取：到点才触发，写稿或抓取还在排队就等", () => {
  assert.equal(shouldFetch([], { now }).go, true);
  assert.equal(shouldFetch([run("fetch.yml", 29)], { now }).go, true);   /* 留了 5 分钟余量 */
  assert.equal(shouldFetch([run("fetch.yml", 10)], { now }).go, false);
  assert.equal(shouldFetch([run("fetch.yml", 10, "completed", "cancelled"), run("fetch.yml", 40)], { now }).go, true);   /* 被取消的不算抓过 */
  assert.equal(shouldFetch([run("fetch.yml", 200), run("draft.yml", 20, "in_progress", null)], { now }).go, false);
  assert.equal(shouldFetch([run("fetch.yml", 200), run("draft.yml", 2, "pending", null)], { now }).go, false);
  assert.equal(shouldFetch([run("fetch.yml", 200), run("draft.yml", 240, "queued", null)], { now }).go, true);   /* 卡死三小时的不再等 */
  assert.equal(shouldFetch([run("fetch.yml", 50)], { now, minutes: 60 }).go, false);
});

test("触发抓取：真的去叫一次；试运行不叫；缺权限时说清楚怎么办", async () => {
  const http = await import("node:http");
  const posts = []; let status = 204;
  const srv = http.createServer((req, res) => {
    if (req.method === "POST") { posts.push(req.url); res.statusCode = status; return res.end(); }
    res.setHeader("content-type", "application/json"); res.end(JSON.stringify({ workflow_runs: [] }));
  });
  await new Promise(r => srv.listen(0, "127.0.0.1", r));
  const go = (...a) => new Promise(ok => execFile(process.execPath, ["scripts/tick.mjs", ...a], { env: { ...process.env, GH_TOKEN: "t", IDEAS_REPO: "a/b", GITHUB_API_URL: `http://127.0.0.1:${srv.address().port}`, NO_PROXY: "127.0.0.1", no_proxy: "127.0.0.1" } }, (e, out) => ok([e?.code || 0, out])));
  assert.match((await go("--dry-run"))[1], /会触发抓取/); assert.equal(posts.length, 0);
  const r = await go(); assert.deepEqual([r[0], posts], [0, ["/repos/a/b/actions/workflows/fetch.yml/dispatches"]]); assert.match(r[1], /已触发抓取/);
  status = 403; const bad = await go(); assert.equal(bad[0], 1); assert.match(bad[1], /没有 Actions 读写权限/);
  srv.close();
});

test("推 data 分支：写稿期间「抓取」也推过，先接上再推，两边的改动都在", () => {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), "push-")), git = (cwd, ...a) => execFileSync("git", a, { cwd, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
  git(d, "init", "-q", "--bare", "-b", "data", "o.git");
  const clone = n => { git(d, "clone", "-q", "o.git", n); const p = path.join(d, n); git(p, "config", "user.name", "t"); git(p, "config", "user.email", "t@t"); git(p, "checkout", "-q", "-B", "data"); return p; };
  const a = clone("a"); fs.writeFileSync(path.join(a, "items.json"), "1"); git(a, "add", "-A"); git(a, "commit", "-qm", "1"); git(a, "push", "-q", "origin", "data");
  const mac = path.join(d, "mac"); git(d, "clone", "-q", "o.git", "mac"); git(mac, "config", "user.name", "m"); git(mac, "config", "user.email", "m@m");
  fs.writeFileSync(path.join(a, "items.json"), "2"); git(a, "commit", "-qam", "抓取"); git(a, "push", "-q", "origin", "data");
  fs.writeFileSync(path.join(mac, "seen.json"), "{}");
  assert.equal(pushData(mac, "ideas", ["seen.json"], { wait: 0 }), true);
  git(a, "pull", "-q", "origin", "data");
  assert.equal(fs.readFileSync(path.join(a, "items.json"), "utf8"), "2"); assert.ok(fs.existsSync(path.join(a, "seen.json")));
  assert.equal(pushData(mac, "没有改动", ["seen.json"], { wait: 0 }), false);
  fs.writeFileSync(path.join(mac, "seen.json"), "{1}"); git(mac, "remote", "set-url", "origin", path.join(d, "没有这个仓库"));
  assert.throws(() => pushData(mac, "x", ["seen.json"], { wait: 0 }), /推送 data 分支失败/);
  fs.rmSync(d, { recursive: true });
});
