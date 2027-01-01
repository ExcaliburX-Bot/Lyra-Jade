/* Mac Studio 的安装脚本：macOS 自带的 bash 在变量后面紧跟中文时会出错，Linux 上试不出来，所以在这里查 */
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";

const DIR = new URL("../studio/", import.meta.url);
const files = fs.readdirSync(DIR).filter(f => f.endsWith(".sh"));

test("studio 脚本：变量后面紧跟中文时要写成 ${变量}", () => {
  assert.ok(files.length >= 3);
  const bad = files.flatMap(f => fs.readFileSync(new URL(f, DIR), "utf8").split("\n")
    .map((l, i) => [f, i + 1, l.match(/\$[A-Za-z_][A-Za-z0-9_]*(?=[^\x00-\x7F])/)?.[0]]).filter(x => x[2]));
  assert.deepEqual(bad, []);
});

test("studio 脚本：语法正确，不用 macOS 自带 bash 3.2 没有的写法", () => {
  for (const f of files) {
    const p = new URL(f, DIR).pathname;
    execFileSync("bash", ["-n", p]);
    assert.doesNotMatch(fs.readFileSync(p, "utf8"), /\b(mapfile|readarray|declare -A|local -A)\b|\$\{\w+(\^\^|,,)|&>>/, f);
  }
});

test("每日运行入口：跑完会删掉锁，第二次照常运行；断电留下的旧锁不会一直挡着", () => {
  const base = fs.mkdtempSync(path.join(os.tmpdir(), "studio-")), bin = path.join(base, "bin"), repo = path.join(base, "repo");
  fs.mkdirSync(path.join(repo, "studio"), { recursive: true }); fs.mkdirSync(bin);
  /* 假命令：不联网、不碰钥匙串。run.sh 自己会设 PATH，所以把那一行换成测试目录 */
  for (const c of ["git", "security", "caffeinate"]) fs.writeFileSync(path.join(bin, c), c === "caffeinate" ? '#!/bin/sh\necho "RUN $*"\n' : "#!/bin/sh\nexit 0\n", { mode: 0o755 });
  const sh = fs.readFileSync(new URL("run.sh", DIR), "utf8").replace(/export PATH="/, `export PATH="${bin}:`);
  fs.writeFileSync(path.join(repo, "studio/run.sh"), sh);
  const run = () => execFileSync("bash", [path.join(repo, "studio/run.sh"), "--doctor"], { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
  const log = () => { const d = path.join(base, "logs"); return fs.readdirSync(d).map(f => fs.readFileSync(path.join(d, f), "utf8")).join(""); };
  const lock = path.join(base, ".run.lock");
  run(); assert.ok(!fs.existsSync(lock));
  run(); assert.equal(log().match(/RUN /g).length, 2);
  fs.mkdirSync(lock); run(); assert.match(log(), /还没跑完，跳过/); assert.equal(log().match(/RUN /g).length, 2);
  const old = new Date(Date.now() - 7 * 3600e3); fs.utimesSync(lock, old, old);
  run(); assert.equal(log().match(/RUN /g).length, 3); assert.ok(!fs.existsSync(lock));
  fs.rmSync(base, { recursive: true });
});

test("本地模型初筛：打出分的照常用；一条都没打出来时按没有初筛处理，不当成全都不及格", async () => {
  const http = await import("node:http");
  const { screenLeads } = await import("../scripts/lib/local-llm.mjs");
  let reply = "", asked = null;
  const srv = http.createServer((req, res) => {
    let b = ""; req.on("data", d => b += d).on("end", () => {
      res.setHeader("content-type", "application/json");
      if (req.url === "/api/tags") return res.end(JSON.stringify({ models: [{ name: "qwen4:35b-a3b" }] }));
      asked = JSON.parse(b); res.end(JSON.stringify({ message: { content: reply } }));
    });
  });
  await new Promise(r => srv.listen(0, "127.0.0.1", r));
  const url = `http://127.0.0.1:${srv.address().port}`, leads = [{ title: "a", url: "u1" }, { title: "b", url: "u2" }], lines = [];
  reply = '```json\n{"items":[{"i":0,"score":8,"band":"now","why":"好"}]}\n```';
  const r = await screenLeads(leads, { url, log: l => lines.push(l) });
  assert.equal(r[0].score, 8); assert.equal(r[1], null);
  assert.match(lines.join(), /2 条只打出 1 条分/);
  assert.equal(asked.model, "qwen4:35b-a3b"); assert.equal(asked.think, false);
  reply = "我不会";
  assert.equal(await screenLeads(leads, { url, log: l => lines.push(l) }), null);
  assert.match(lines.join(), /一条分都没打出来/);
  srv.close();
});

test("安装脚本：设置 git 凭据那几行可以重复运行", () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "studio-git-"));
  execFileSync("git", ["init", "-q", dir]);
  const lines = fs.readFileSync(new URL("install.sh", DIR), "utf8").split("\n").filter(l => l.startsWith("git config "));
  assert.ok(lines.length >= 4);
  for (let i = 0; i < 2; i++) execFileSync("bash", ["-c", `set -euo pipefail\n${lines.join("\n")}`], { cwd: dir });
  const got = execFileSync("git", ["config", "--local", "--get-all", "credential.helper"], { cwd: dir, encoding: "utf8" }).split("\n");
  assert.equal(got[0], ""); assert.match(got[1], /GH_TOKEN/); assert.equal(got.length, 3);   /* 空的一行 + 我们的 + 结尾换行 */
  fs.rmSync(dir, { recursive: true });
});
