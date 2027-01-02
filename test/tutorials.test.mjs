/* 教程：系列配置和文章对得上；系列导航（系列课没有单独的总览页，排在边做边学对应方向的最前面）；教程不算新闻 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { loadSeries, resolveSeries, seriesProblems, seriesNavHtml, questBarHtml } from "../scripts/lib/tutorials.mjs";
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

test("系列导航：上一课 / 下一课，标题和收尾都指回边做边学的方向页", () => {
  const A = [{ slug: "t1", title: "第 1 课", summary: "s1", category: "tutorial" }, { slug: "t2", title: "第 2 课", summary: "s2", category: "tutorial" }, { slug: "n1", title: "新闻", category: "product" }];
  const raw = [{ k: "demo", title: "示例系列", goal: "g", desc: "d", learn: "image", lessons: ["t1", "t2", "gone"], next: ["第 3 课"] }];
  assert.match(seriesProblems(raw, { articles: A }).join("\n"), /gone 找不到/);
  const S = resolveSeries(raw, { articles: A });
  assert.equal(S[0].n, 2);
  const goals = [{ k: "image", title: "做图和海报", stages: [{ name: "一" }] }];
  const nav = seriesNavHtml("t1", S, { goals });
  assert.ok(nav.includes("第 1 / 2 课") && nav.includes('href="../a/t2.html"') && nav.includes('href="../l/image.html#course"') && nav.includes("边做边学 · 做图和海报"));
  const end = seriesNavHtml("t2", S, { goals });
  assert.ok(end.includes("主线通关") && end.includes('href="../l/image.html#stages"') && end.includes('data-s="q"') && end.includes("回关卡地图"));
  assert.ok(nav.includes("下一关：") && nav.includes('data-qend="t1"'));
  const bar = questBarHtml("t2", S, { goals });
  assert.ok(bar.includes("第 2 关") && bar.includes("/ 2") && bar.includes('data-quest="t2"') && bar.includes('href="../a/t1.html"') && bar.includes('data-s="p"'));
  assert.equal(questBarHtml("n1", S, { goals }), "");
  assert.ok(!nav.includes("tutorials.html") && !end.includes("tutorials.html"));
  assert.equal(seriesNavHtml("n1", S, { goals }), "");
});

test("每套系列课都挂在边做边学的一个方向上", () => {
  const series = loadSeries(path.join(ROOT, "content/tutorials.json"));
  const learn = JSON.parse(fs.readFileSync(path.join(ROOT, "content/learn.json"), "utf8"));
  for (const s of series) assert.ok(learn.goals.some(g => g.k === s.learn), `${s.k} 的 learn「${s.learn}」不是边做边学里的方向`);
});

test("英文课程标题统一前缀：<系列短名>, lesson N: <标题>", async () => {
  const { tutorialTitleEn } = await import("../scripts/lib/tutorials.mjs");
  const S = [{ k: "ai-ship", lessons: ["a", "b"] }, { k: "zz", title: "Other series", lessons: ["c"] }];
  assert.equal(tutorialTitleEn("Launch lesson 2: Save every version", "b", S), "Ship and share, lesson 2: Save every version");
  assert.equal(tutorialTitleEn("Lesson 1: after launch", "a", S), "Ship and share, lesson 1: After launch");
  assert.equal(tutorialTitleEn("No prefix here", "c", S), "Other series, lesson 1: No prefix here");
  assert.equal(tutorialTitleEn("Not a lesson", "x", S), "Not a lesson");
});
