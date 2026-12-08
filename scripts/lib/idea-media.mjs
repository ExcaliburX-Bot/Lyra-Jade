/* 灵感引擎：封面画面。下载 → 转码 → 上传对象存储（Cloudflare R2，通过 rclone）→ 返回 cover 字段
   - X 帖子的视频用 yt-dlp 下载；其他直接下载
   - 视频和动图统一转成静音、循环用的 H.264 mp4（最长 20 秒、宽不超过 1280），再截首帧做 poster
   - 图片统一转成 jpg（宽不超过 1600）
   没有配置 R2 时：视频跳过（用字卡），图片直接引用原地址
   画面署名（credit）一律指向原帖或原仓库，详情页会显示 */
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { execFile } from "node:child_process";
import { promisify } from "node:util";

const run = promisify(execFile);

/* ffmpeg 参数：单独导出方便测试 */
export const videoArgs = (inp, out) => ["-y", "-loglevel", "error", "-i", inp, "-t", "20", "-an",
  "-vf", "scale='min(1280,iw)':-2:flags=lanczos,fps=30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
  "-pix_fmt", "yuv420p", "-movflags", "+faststart", out];
export const posterArgs = (inp, out) => ["-y", "-loglevel", "error", "-i", inp, "-frames:v", "1", "-q:v", "3", out];
export const imageArgs = (inp, out) => ["-y", "-loglevel", "error", "-i", inp, "-frames:v", "1", "-vf", "scale='min(1600,iw)':-2", "-q:v", "3", out];

/* rclone 用环境变量定义远端，不写配置文件，密钥只在这次运行的进程里 */
export function rcloneEnv(cfg) {
  return { ...process.env, RCLONE_CONFIG_R2_TYPE: "s3", RCLONE_CONFIG_R2_PROVIDER: "Cloudflare",
    RCLONE_CONFIG_R2_ACCESS_KEY_ID: cfg.accessKey, RCLONE_CONFIG_R2_SECRET_ACCESS_KEY: cfg.secretKey,
    RCLONE_CONFIG_R2_ENDPOINT: `https://${cfg.accountId}.r2.cloudflarestorage.com`, RCLONE_CONFIG_R2_NO_CHECK_BUCKET: "true" };
}
export const r2Ready = cfg => !!(cfg && cfg.accountId && cfg.accessKey && cfg.secretKey && cfg.bucket && cfg.publicBase);

export async function probe(file) {
  const { stdout } = await run("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "json", file], { timeout: 60_000 });
  const s = JSON.parse(stdout).streams?.[0] || {};
  if (!s.width || !s.height) throw new Error("读不出画面尺寸");
  const ratio = Math.round(s.width / s.height * 100) / 100;
  if (ratio < 0.5 || ratio > 2.8) throw new Error(`画面比例 ${ratio} 太极端，不适合当封面`);
  if (s.width < 320) throw new Error("画面太小");
  return { w: s.width, h: s.height, ratio };
}

async function download(m, dir, { cookiesFromBrowser = "" } = {}) {
  if (m.kind === "x-video") {
    const out = path.join(dir, "src.%(ext)s");
    await run("yt-dlp", ["-q", "--no-warnings", "-f", "bv*[height<=1080]+ba/b[height<=1080]/b", "--merge-output-format", "mp4", ...(cookiesFromBrowser ? ["--cookies-from-browser", cookiesFromBrowser] : []), "-o", out, m.url], { timeout: 300_000 });
    const f = fs.readdirSync(dir).find(n => n.startsWith("src."));
    if (!f) throw new Error("yt-dlp 没有下载到视频");
    return path.join(dir, f);
  }
  const res = await fetch(m.url, { headers: { "user-agent": "Lyra-Jade-ideas/1.0" }, redirect: "follow", signal: AbortSignal.timeout(120_000) });
  if (!res.ok) throw new Error(`下载 ${m.url} 返回 ${res.status}`);
  const buf = Buffer.from(await res.arrayBuffer());
  if (buf.length > 200 * 1024 * 1024) throw new Error("文件太大");
  const ct = res.headers.get("content-type") || "";
  if (m.kind !== "video" && m.kind !== "gif" && /^video\//.test(ct)) m.kind = "video";
  const f = path.join(dir, "src.bin"); fs.writeFileSync(f, buf); return f;
}

async function upload(file, key, cfg) {
  await run("rclone", ["copyto", "--s3-no-check-bucket", file, `r2:${cfg.bucket}/${key}`], { env: rcloneEnv(cfg), timeout: 300_000 });
  return `${cfg.publicBase.replace(/\/$/, "")}/${key}`;
}

/* 依次试候选画面，第一个成功的当封面；都不行就用字卡 */
export async function prepareCover(id, media, { r2, workdir, cookiesFromBrowser = "", log = () => {} }) {
  for (const m of media || []) {
    const isMotion = m.kind === "video" || m.kind === "gif" || m.kind === "x-video";
    if (!r2Ready(r2) && !(m.kind === "image" || m.kind === "gif")) continue;   /* 没有对象存储时，视频没法放 */
    const dir = fs.mkdtempSync(path.join(workdir, `${id}-`));
    try {
      const src = await download({ ...m }, dir, { cookiesFromBrowser });
      if (!r2Ready(r2)) {   /* 没有对象存储：图片直接引用原地址，只在本地量一下比例 */
        const { ratio } = await probe(src);
        return { type: "image", src: m.url, ratio, credit: m.credit, alt: "演示画面" };
      }
      const tag = crypto.randomBytes(6).toString("hex");
      if (isMotion) {
        const mp4 = path.join(dir, "out.mp4"), jpg = path.join(dir, "poster.jpg");
        await run("ffmpeg", videoArgs(src, mp4), { timeout: 600_000 });
        await run("ffmpeg", posterArgs(mp4, jpg), { timeout: 120_000 });
        const { ratio } = await probe(mp4);
        if (fs.statSync(mp4).size > 15 * 1024 * 1024) throw new Error("转码后仍超过 15 MB");
        const srcUrl = await upload(mp4, `ideas/${id}/${tag}.mp4`, r2);
        const poster = await upload(jpg, `ideas/${id}/${tag}.jpg`, r2);
        return { type: "video", src: srcUrl, poster, ratio, credit: m.credit };
      }
      const jpg = path.join(dir, "out.jpg");
      await run("ffmpeg", imageArgs(src, jpg), { timeout: 120_000 });
      const { ratio } = await probe(jpg);
      return { type: "image", src: await upload(jpg, `ideas/${id}/${tag}.jpg`, r2), ratio, credit: m.credit, alt: "演示画面" };
    } catch (e) {
      log(`    画面 ${m.url} 没用上：${String(e.message).split("\n")[0].slice(0, 160)}`);
    } finally { fs.rmSync(dir, { recursive: true, force: true }); }
  }
  return { type: "none" };
}
