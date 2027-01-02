/* 把 data 检出里的改动提交并推送。写稿要跑很久，这期间「抓取」也会往 data 分支提交，
   直接推会被拒绝；所以每次先接上远端的最新提交再推，最多试 3 次 */
import { execFileSync } from "node:child_process";

export function pushData(dir, msg, paths, { branch = "data", tries = 3, wait = 5 } = {}) {
  const git = (...a) => execFileSync("git", a, { cwd: dir, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] }).trim();
  git("add", ...paths);
  if (!git("diff", "--cached", "--name-only")) return false;
  git("commit", "-q", "-m", msg);
  for (let i = 1; ; i++) {
    try { git("pull", "--rebase", "-q", "origin", branch); git("push", "-q", "origin", `HEAD:${branch}`); return true; }
    catch (e) {
      try { git("rebase", "--abort"); } catch { /* 没有进行中的 rebase */ }
      if (i >= tries) throw new Error(`推送 ${branch} 分支失败：${String(e.stderr || e.message).trim().split("\n")[0]}`);
      execFileSync("sleep", [String(i * wait)]);
    }
  }
}
