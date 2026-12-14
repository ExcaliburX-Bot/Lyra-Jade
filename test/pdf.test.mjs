/* 主材料是 PDF：GitHub 文件页换成原始下载地址、按文件头认出 PDF、用 pdftotext 取正文；取不出就跳过（勘误 #333） */
import { test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { fetchUrlFor, looksLikePdf, pdfToText } from "../scripts/lib/pdf.mjs";

/* 现场拼一个最小的、带文字层的 PDF（一页，Helvetica） */
function tinyPdf(lines) {
  const content = "BT /F1 10 Tf 40 760 Td 12 TL " + lines.map(l => `(${l.replace(/[()\\]/g, "")}) Tj T*`).join(" ") + " ET";
  const objs = [
    "<< /Type /Catalog /Pages 2 0 R >>",
    "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
    "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
    `<< /Length ${content.length} >>\nstream\n${content}\nendstream`,
    "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
  ];
  let out = "%PDF-1.4\n";
  const offs = objs.map((o, i) => { const at = out.length; out += `${i + 1} 0 obj\n${o}\nendobj\n`; return at; });
  const xref = out.length;
  out += `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n` + offs.map(o => String(o).padStart(10, "0") + " 00000 n \n").join("");
  out += `trailer\n<< /Size ${objs.length + 1} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`;
  return Buffer.from(out, "latin1");
}
const hasPdftotext = (() => { try { execFileSync("pdftotext", ["-v"], { stdio: "ignore" }); return true; } catch { return false; } })();

test("PDF：GitHub 文件页链接换成原始下载地址，其他链接不动", () => {
  assert.equal(fetchUrlFor("https://github.com/facebookresearch/universal-brain/blob/main/paper/universal_brain_model.pdf"),
    "https://raw.githubusercontent.com/facebookresearch/universal-brain/main/paper/universal_brain_model.pdf");
  assert.equal(fetchUrlFor("https://github.com/o/r/blob/v1.2/docs/Tech%20Report.PDF?raw=1"), "https://raw.githubusercontent.com/o/r/v1.2/docs/Tech%20Report.PDF");
  for (const u of ["https://github.com/o/r/blob/main/README.md", "https://github.com/o/r", "https://arxiv.org/pdf/2501.00001", "https://example.com/a.pdf"]) assert.equal(fetchUrlFor(u), u);
});

test("PDF：按文件头或 Content-Type 认出 PDF，网页不算", () => {
  assert.equal(looksLikePdf(Buffer.from("%PDF-1.7\n…")), true);
  assert.equal(looksLikePdf(Buffer.from("<!doctype html>"), "application/pdf"), true);
  assert.equal(looksLikePdf(Buffer.from("<!doctype html><title>x.pdf at main · GitHub</title>"), "text/html; charset=utf-8"), false);
});

test("PDF：取出正文文字；取不出（扫描版）就报跳过，不交给模型写空壳稿", { skip: !hasPdftotext && "本机没有 pdftotext" }, () => {
  const body = ["Universal Brain Model: a unified architecture to scale with human brain activity",
    "We trained a single architecture on more than 100,000 hours of recordings from over 35,000 individuals.",
    "We compare it with 60 foundation and task-specific models on NeuralBench, with 74 tasks.",
    "It obtains the highest overall score on every device and is in the top-3 on 73 % of task-device pairs."];
  const text = pdfToText(tinyPdf(body));
  assert.match(text, /more than 100,000 hours/);
  assert.match(text, /top-3 on 73 %/);
  assert.throws(() => pdfToText(tinyPdf(["Figure 1"])), e => e.blocked === true && /扫描版/.test(e.message));
});

test("PDF：运行环境没有 pdftotext 时报跳过，不硬写", () => {
  assert.throws(() => pdfToText(Buffer.from("%PDF-1.4\n"), { bin: "/nonexistent/pdftotext" }), e => e.blocked === true && /poppler-utils/.test(e.message));
});
