/* 加载速度：网页字体不挡首屏；文章索引不内联进每一页，而是单独成一个可缓存的文件 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const ROOT = path.resolve(import.meta.dirname, "..");
const tpl = fs.readFileSync(path.join(ROOT, "site/templates/page.html"), "utf8");
const build = fs.readFileSync(path.join(ROOT, "scripts/build.mjs"), "utf8");

test("Google Fonts 用 preload + onload 异步加载，不再是会挡住渲染的 stylesheet", () => {
  assert.doesNotMatch(tpl, /<link href="https:\/\/fonts\.googleapis\.com\/css2[^>]*rel="stylesheet">/);
  assert.match(tpl, /rel="preload" as="style" href="https:\/\/fonts\.googleapis\.com\/css2[^"]*" onload="this\.onload=null;this\.rel='stylesheet'"/);
  assert.match(tpl, /<noscript><link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com/);
});

test("文章索引写进 assets/data/articles.<语言>.<哈希>.js，页面只引用", () => {
  assert.match(tpl, /\{\{DATAJS\}\}\s*<script>window\.SITE_BASE=/);
  assert.match(tpl, /if\(!window\.SITE_DATA\.articles\)window\.SITE_DATA\.articles=window\.SITE_ARTICLES\|\|\[\]/);
  assert.match(build, /L\.dataFile = `articles\.\$\{L\.lang\}\.\$\{/);
  assert.match(build, /data\.articles === L\.index/);
});
