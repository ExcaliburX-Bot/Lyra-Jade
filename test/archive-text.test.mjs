import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { htmlToText, stripLinkMarkers, publishedDate, sha } from "../scripts/lib/text.mjs";

test("存档：去掉「(opens in new tab)」这类链接提示，原话不再被拆开", () => {
  const html = `<p>There's one listing for Excel, PowerPoint, and Word <a href="#">here<span class="sr">(opens in new tab)</span></a> and another for Outlook.</p>`;
  assert.ok(!/opens in/i.test(htmlToText(html)));
  assert.equal(stripLinkMarkers("Word (opens in new tab) and another (Opens in a new window) for Outlook"), "Word and another for Outlook");
  assert.equal(stripLinkMarkers("see (note) here"), "see (note) here");
});

test("存档：从页面元数据取发布日期", () => {
  assert.equal(publishedDate(`<meta property="article:published_time" content="2026-12-16T00:00:00.000Z">`), "2026-12-16");
  assert.equal(publishedDate(`<script type="application/ld+json">{"datePublished": "2026-12-16T00:00:00.000Z"}</script>`), "2026-12-16");
  assert.equal(publishedDate(`<time datetime="2026-12-15">Dec 15, 2026</time>`), "2026-12-15");
  assert.equal(publishedDate(`<p>no date</p>`), null);
});

test("校验读旧存档时也去掉链接提示", async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "wg-arch-"));
  process.env.WG_DATA = dir;
  const url = "https://example.com/a";
  fs.mkdirSync(path.join(dir, "sources"), { recursive: true });
  fs.writeFileSync(path.join(dir, "sources", `${sha(url)}.txt`), "URL: x\n\nWord (opens in new tab) and another for Outlook .");
  const { loadSourceTexts } = await import("../scripts/lib/archive.mjs?" + Date.now());
  const t = loadSourceTexts({ claims: [{ source_url: url }] })[url];
  assert.ok(t.includes("Word and another for Outlook"));
});
