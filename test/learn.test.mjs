/* 边做边学：content/learn.json 的每条资料都合规（不收新闻）；页面片段和文章底部导航 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { loadLearn, resolveLearn, learnProblems, groupGoals, listingHtml, detailHtml, learnNavHtml, urlKey, redirectHtml, tutorialsRedirectHtml, OLD_ROUTES } from "../scripts/lib/learn.mjs";
import { loadSeries, resolveSeries } from "../scripts/lib/tutorials.mjs";

const ROOT = path.resolve(import.meta.dirname, "..");
const articles = fs.readdirSync(path.join(ROOT, "content/articles")).filter(f => f.endsWith(".json"))
  .map(f => JSON.parse(fs.readFileSync(path.join(ROOT, "content/articles", f), "utf8"))).filter(a => a.status === "published");

test("content/learn.json：没有问题，每个方向都在一个板块里、至少两段六份资料，站内只引论文精读和教程", () => {
  const { goals, groups, checked } = loadLearn(path.join(ROOT, "content/learn.json"));
  const series = loadSeries(path.join(ROOT, "content/tutorials.json"));
  assert.match(checked, /^\d{4}-\d{2}-\d{2}$/);
  assert.ok(goals.length >= 6 && groups.length >= 2);
  assert.deepEqual(learnProblems(goals, { articles, groups, series }), []);
  for (const g of goals) {
    const n = g.stages.reduce((s, st) => s + st.items.length, 0);
    assert.ok(g.stages.length >= 2 && n >= 6, `${g.k} 太薄：${g.stages.length} 段 ${n} 份`);
    assert.ok(g.stages.flatMap(s => s.items).some(x => x.url), `${g.k} 至少要有一份外部资料`);
  }
  for (const k of Object.values(OLD_ROUTES)) if (k) assert.ok(goals.some(g => g.k === k), `旧路线跳到的 ${k} 不存在`);
});

test("learnProblems 拦下新闻、缺字段和重复", () => {
  const A = [{ slug: "p1", title: "论文", category: "paper" }, { slug: "n1", title: "新闻", category: "product" }];
  const goals = [{ k: "demo", title: "t", goal: "g", who: "w", desc: "d", stages: [{ name: "一", items: [
    { ref: "a:p1", why: "好" }, { ref: "a:n1", why: "新闻" }, { ref: "a:p1", why: "重复" },
    { url: "http://x.org", title: "x", by: "x", kind: "官方文档", lang: "zh", why: "y" },
    { url: "https://y.org", title: "y", by: "y", kind: "瞎写", lang: "fr", why: "y" }] }] }];
  const p = learnProblems(goals, { articles: A }).join("\n");
  assert.match(p, /a:n1 是「product」/);
  assert.match(p, /a:p1 重复/);
  assert.match(p, /要用 https/);
  assert.match(p, /kind「瞎写」/);
  assert.match(p, /lang 只能是/);
});

test("learnProblems 拦下：方向没进板块、系列课又塞进自己方向的 stages、系列指向不存在的方向", () => {
  const A = [{ slug: "t1", title: "课", category: "tutorial" }];
  const goals = [{ k: "a", title: "t", goal: "g", who: "w", desc: "d", stages: [{ name: "一", items: [{ ref: "a:t1", why: "重复了" }] }] },
                 { k: "b", title: "t", goal: "g", who: "w", desc: "d", stages: [] }];
  const p = learnProblems(goals, { articles: A, groups: [{ k: "x", title: "X", goals: ["a"] }], series: [{ k: "s", learn: "a", lessons: ["t1"] }, { k: "s2", learn: "zz", lessons: [] }] }).join("\n");
  assert.match(p, /b: 没放进任何板块/);
  assert.match(p, /a:t1 是这个方向自己的系列课/);
  assert.match(p, /learn「zz」不是边做边学里的方向/);
});

test("页面片段：方向目录、单个方向（课程在前）、底部导航、跳转页", () => {
  const A = [{ slug: "p1", title: "第一篇精读", category: "paper" }, { slug: "n1", title: "新闻", category: "product" },
             { slug: "t1", title: "第 1 课", summary: "课一", category: "tutorial" }, { slug: "t2", title: "第 2 课", summary: "课二", category: "tutorial" }];
  const raw = [{ k: "demo", title: "示例方向", goal: "目标", who: "谁", desc: "简介", stages: [
    { name: "入门", items: [{ url: "https://e.org/a", title: "官方指南", by: "某厂", kind: "官方指南", lang: "en", why: "为什么", do: "练一下", coi: true }] },
    { name: "原理", items: [{ ref: "a:p1", why: "原理" }, { ref: "a:n1", why: "不该出现" }] }] },
    { k: "two", title: "第二个方向", goal: "目标二", who: "谁", desc: "简介", stages: [{ name: "入门", items: [{ url: "https://e.org/b", title: "b", by: "b", kind: "官方文档", lang: "zh", why: "b" }] }] }];
  const S = resolveSeries([{ k: "s", title: "示例系列", goal: "g", desc: "系列简介", learn: "demo", lessons: ["t1", "t2"] }], { articles: A });
  const groups = [{ k: "basics", title: "打好基础", desc: "先学这个", goals: ["two", "demo"] }];
  const G = resolveLearn(raw, { articles: A, series: S });
  assert.equal(G[0].n, 4); assert.equal(G[0].nLessons, 2); assert.equal(G[0].nRes, 2);
  assert.deepEqual(groupGoals(G, groups)[0].goals.map(g => [g.k, g.no]), [["two", 1], ["demo", 2]]);
  const l = listingHtml(G, { groups, checked: "2026-12-10" });
  assert.ok(l.includes('class="lr-toc"') && l.includes('href="#g-basics"') && l.includes("打好基础") && l.includes('id="g-basics"'));
  assert.ok(l.indexOf("第二个方向") < l.indexOf("示例方向"), "目录按板块里的顺序排");
  assert.ok(l.includes("2 课 · 2 份资料") && l.includes("本站课程") && l.includes('href="l/demo.html#course"') && l.includes("2026-12-10"));
  const d = detailHtml(G[0], { goals: G, groups });
  assert.ok(d.includes(`data-refs="a:t1 a:t2 ${urlKey("https://e.org/a")} a:p1"`));
  assert.ok(d.includes('id="course"') && d.indexOf('href="../a/t1.html"') < d.indexOf('href="https://e.org/a"'), "本站课程排在资料前面");
  assert.ok(d.includes("开始闯关：第 1 关") && d.includes('href="#stage-2"') && d.includes('id="stages"'));
  assert.ok(d.includes("data-seal") && d.includes("通关") && d.includes("怎么拿星") && d.includes('data-slug="t1"') && d.includes("data-hud"), "关卡地图：HUD、三星规则、通关印章");
  assert.ok(d.includes("<b>课一</b>") === false && d.includes("第 1 关 · 约"), "课名旁标第几关");
  assert.ok(d.includes('href="https://e.org/a" target="_blank"') && d.includes('href="../a/p1.html"'));
  assert.ok(d.includes("练手") && d.includes("Anthropic 出品") && d.includes("利益相关说明") && !d.includes("不该出现"));
  const nav = learnNavHtml("a:p1", G);
  assert.ok(nav.includes("第 2 / 2 步") && nav.includes('href="https://e.org/a"') && nav.includes("这个方向学完了"));
  assert.equal(learnNavHtml("a:t1", G), "", "课程页用系列导航，不重复出边做边学导航");
  assert.equal(learnNavHtml("a:n1", G), "");
  assert.ok(redirectHtml("../l/demo.html", "x").includes('url=../l/demo.html'));
  const tr = tutorialsRedirectHtml([{ k: "s", learn: "demo" }], "x");
  assert.ok(tr.includes('"s":"l/demo.html#course"') && tr.includes('url=learn.html'));
});

test("跳转页：中英文各用自己的话", async () => {
  const { redirectHtml } = await import("../scripts/lib/learn.mjs");
  assert.match(redirectHtml("b.html", "B", "这篇已并入另一篇解读"), /lang="zh-CN".*url=b\.html.*正在跳转/s);
  const en = redirectHtml("b.html", "B", "This article has moved", "en");
  assert.match(en, /lang="en".*Redirecting to/s);
  assert.ok(!/[\u4e00-\u9fff]/.test(en));
});
