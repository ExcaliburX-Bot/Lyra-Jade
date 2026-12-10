/* 边做边学：content/learn.json 的每条资料都合规（不收新闻）；页面片段和文章底部导航 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { loadLearn, resolveLearn, learnProblems, listingHtml, detailHtml, learnNavHtml, urlKey, redirectHtml, OLD_ROUTES } from "../scripts/lib/learn.mjs";

const ROOT = path.resolve(import.meta.dirname, "..");
const articles = fs.readdirSync(path.join(ROOT, "content/articles")).filter(f => f.endsWith(".json"))
  .map(f => JSON.parse(fs.readFileSync(path.join(ROOT, "content/articles", f), "utf8"))).filter(a => a.status === "published");

test("content/learn.json：没有问题，每个目标至少两段、六份资料，站内只引论文精读和教程", () => {
  const { goals, checked } = loadLearn(path.join(ROOT, "content/learn.json"));
  assert.match(checked, /^\d{4}-\d{2}-\d{2}$/);
  assert.ok(goals.length >= 6);
  assert.deepEqual(learnProblems(goals, { articles }), []);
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

test("页面片段：总览、单个目标、底部导航、跳转页", () => {
  const A = [{ slug: "p1", title: "第一篇精读", category: "paper" }, { slug: "n1", title: "新闻", category: "product" }];
  const raw = [{ k: "demo", title: "示例目标", goal: "目标", who: "谁", desc: "简介", stages: [
    { name: "入门", items: [{ url: "https://e.org/a", title: "官方指南", by: "某厂", kind: "官方指南", lang: "en", why: "为什么", do: "练一下", coi: true }] },
    { name: "原理", items: [{ ref: "a:p1", why: "原理" }, { ref: "a:n1", why: "不该出现" }] }] }];
  const G = resolveLearn(raw, { articles: A });
  assert.equal(G[0].n, 2);
  const l = listingHtml(G, { checked: "2026-12-10" });
  assert.ok(l.includes('href="l/demo.html"') && l.includes("<span>入门</span><i>→</i><span>原理</span>") && l.includes("2026-12-10"));
  const d = detailHtml(G[0], { goals: G });
  assert.ok(d.includes(`data-refs="${urlKey("https://e.org/a")} a:p1"`));
  assert.ok(d.includes('href="https://e.org/a" target="_blank"') && d.includes('href="../a/p1.html"'));
  assert.ok(d.includes("练手") && d.includes("Anthropic 出品") && d.includes("利益相关说明") && !d.includes("不该出现"));
  const nav = learnNavHtml("a:p1", G);
  assert.ok(nav.includes("第 2 / 2 步") && nav.includes('href="https://e.org/a"') && nav.includes("这个目标学完了"));
  assert.equal(learnNavHtml("a:n1", G), "");
  assert.ok(redirectHtml("../l/demo.html", "x").includes('url=../l/demo.html'));
});
