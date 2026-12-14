/* 主材料是 PDF 时，取出正文文字，而不是把「文件页」当成原文
   起因：Meta Universal Brain Model 的主材料是 GitHub 上的论文 PDF（github.com/…/blob/…/x.pdf）。
   直接抓这个链接，拿到的是 GitHub 的文件页外壳，只有文件名和大小；写稿模型据此写成「正文读不到」（勘误 #333）。
   现在的做法：
   1. GitHub 文件页链接（/blob/）换成同一文件的原始下载地址（raw.githubusercontent.com），存档仍记原链接；
   2. 拿到的内容是 PDF（看文件头 %PDF-，或 Content-Type）就用 pdftotext 取文字；
   3. 本机没有 pdftotext、或取不出文字（扫描版），就报「跳过」，绝不把空壳交给模型写稿。 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";

/* github.com/<owner>/<repo>/blob/<ref>/<path> → raw.githubusercontent.com/<owner>/<repo>/<ref>/<path>
   只换 PDF：其他文件的 GitHub 页面本身就渲染了正文（README、Markdown），保持原样 */
export function fetchUrlFor(url) {
  const m = String(url).match(/^https:\/\/github\.com\/([^/]+)\/([^/]+)\/blob\/(.+\.pdf)(?:[?#].*)?$/i);
  return m ? `https://raw.githubusercontent.com/${m[1]}/${m[2]}/${m[3]}` : url;
}

export function looksLikePdf(buf, contentType = "") {
  if (/application\/pdf/i.test(contentType || "")) return true;
  return Buffer.isBuffer(buf) && buf.length >= 5 && buf.subarray(0, 5).toString("latin1") === "%PDF-";
}

/* 用 poppler 的 pdftotext 取文字（Ubuntu：apt-get install poppler-utils；macOS：brew install poppler）。
   不加 -layout：双栏论文按阅读顺序输出，模型更好读 */
export function pdfToText(buf, { bin = process.env.PDFTOTEXT || "pdftotext" } = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "lj-pdf-"));
  const file = path.join(dir, "source.pdf");
  try {
    fs.writeFileSync(file, buf);
    let out;
    try { out = execFileSync(bin, ["-enc", "UTF-8", "-q", file, "-"], { maxBuffer: 64 * 1024 * 1024, timeout: 120_000 }).toString("utf8"); }
    catch (e) {
      if (e.code === "ENOENT") throw Object.assign(new Error("主材料是 PDF，但运行环境没有 pdftotext（poppler-utils），取不出正文，跳过；不写空壳稿"), { blocked: true });
      throw Object.assign(new Error(`主材料是 PDF，pdftotext 读取失败：${String(e.message).slice(0, 160)}`), { blocked: true });
    }
    const text = out.replace(/\f/g, "\n").replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
    /* 扫描版 PDF 没有文字层：取出来几乎是空的 */
    if (text.replace(/\s/g, "").length < 200) throw Object.assign(new Error(`主材料是 PDF，但只取出 ${text.length} 个字符（可能是扫描版），跳过；不写空壳稿`), { blocked: true });
    return text;
  } finally { fs.rmSync(dir, { recursive: true, force: true }); }
}
