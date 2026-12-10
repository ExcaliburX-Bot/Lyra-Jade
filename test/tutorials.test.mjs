/* 教程：系列配置和文章对得上；总览页、系列导航；教程不算新闻 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { loadSeries, resolveSeries, seriesProblems, hubHtml, seriesNavHtml } from "../scripts/lib/tutorials.mjs";
import { validateArticle } from "../scripts/lib/validate.mjs";

const ROOT = path.resolve(import.meta.dirname, "..");
const articles = fs.readdirSync(path.join(ROOT, "content/articles")).filter(f => f.endsWith(".json"))
  .map(f => JSON.parse(fs.readFileSync(path.join(ROOT, "content/articles", f), "utf8"))).filter(a => a.status === "published");

test("content/tutorials.json：每课都是已发布的教程，每篇教程都在某个系列里，且属于自己写的那个系列", () => {
  const series = loadSeries(path.join(ROOT, "content/tutorials.json"));
  assert.ok(series.length >= 1);
  assert.deepEqual(seriesProblems(series, { articles }), []);
  for (const s of series) for (const k of s.lessons) assert.equal(articles.find(a => a.slug === k).tutorial.series, s.k, `${k} 的 tutorial.series 应为 ${s.k}`);
});

test("教程文章通过校验：有练手、有自测、没有错误", () => {
  for (const a of articles.filter(x => x.category === "tutorial")) {
    const r = validateArticle(a);
    assert.deepEqual(r.errors, [], `${a.slug}: ${r.errors.join("；")}`);
    assert.ok(!r.warnings.some(w => /练手|自测/.test(w)), `${a.slug}: ${r.warnings.join("；")}`);
  }
});

test("总览页和系列导航", () => {
  const A = [{ slug: "t1", title: "第 1 课", summary: "s1", category: "tutorial" }, { slug: "t2", title: "第 2 课", summary: "s2", category: "tutorial" }, { slug: "n1", title: "新闻", category: "product" }];
  const raw = [{ k: "demo", title: "示例系列", goal: "g", desc: "d", learn: "image", lessons: ["t1", "t2", "gone"], next: ["第 3 课"] }];
  assert.match(seriesProblems(raw, { articles: A }).join("\n"), /gone 找不到/);
  const S = resolveSeries(raw, { articles: A });
  assert.equal(S[0].n, 2);
  const h = hubHtml(S, { learn: [{ k: "image", title: "做图和海报" }] });
  assert.ok(h.includes('href="a/t1.html"') && h.includes("接下来写") && h.includes('href="l/image.html"'));
  const nav = seriesNavHtml("t1", S);
  assert.ok(nav.includes("第 1 / 2 课") && nav.includes('href="t2.html"'));
  assert.ok(seriesNavHtml("t2", S).includes("这套课学完了"));
  assert.equal(seriesNavHtml("n1", S), "");
});
