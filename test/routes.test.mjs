/* 学用路线：引用都能找到；页面片段和文章底部导航 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { loadRoutes, resolveRoutes, missingRefs, listingHtml, detailHtml, routeNavHtml } from "../scripts/lib/routes.mjs";
import { loadIdeas } from "../scripts/lib/ideas.mjs";

const ROOT = path.resolve(import.meta.dirname, "..");
const articles = fs.readdirSync(path.join(ROOT, "content/articles")).filter(f => f.endsWith(".json"))
  .map(f => JSON.parse(fs.readFileSync(path.join(ROOT, "content/articles", f), "utf8"))).filter(a => a.status === "published");
const ideas = loadIdeas(path.join(ROOT, "content/ideas"));

test("content/routes.json 里引用的文章和灵感都已发布，同一条路线不重复", () => {
  const raw = loadRoutes(path.join(ROOT, "content/routes.json"));
  assert.ok(raw.length > 0);
  assert.deepEqual(missingRefs(raw, { articles, ideas }), []);
  for (const r of raw) {
    assert.match(r.k, /^[a-z0-9-]+$/);
    assert.ok(r.title && r.goal && r.who && r.desc, `${r.k} 缺标题、目标、适合谁或简介`);
    const refs = r.stages.flatMap(s => s.items.map(x => x.ref));
    assert.equal(new Set(refs).size, refs.length, `${r.k} 有重复条目`);
    assert.ok(r.stages.every(s => s.name && s.items.every(x => x.why && x.why.length <= 40)), `${r.k} 每篇要写一句不超过 40 字的理由`);
  }
});

test("页面片段：总览、单条路线和文章底部导航", () => {
  const A = [{ slug: "x1", title: "第一篇", category: "paper" }, { slug: "x2", title: "第二篇", category: "product" }];
  const I = [{ id: "y1", title: "一件灵感", band: "now", start: { time: "十分钟" } }];
  const raw = [{ k: "demo", title: "示例路线", goal: "目标", who: "谁", desc: "简介", stages: [
    { name: "原理", items: [{ ref: "a:x1", why: "为什么" }] },
    { name: "上手", items: [{ ref: "a:x2", why: "为什么" }, { ref: "i:y1", why: "为什么" }, { ref: "a:gone", why: "已删" }] }] }];
  assert.deepEqual(missingRefs(raw, { articles: A, ideas: I }), ["demo: a:gone"]);
  const R = resolveRoutes(raw, { articles: A, ideas: I, catName: { product: "产品发布" } });
  assert.equal(R[0].n, 3);
  assert.ok(listingHtml(R).includes('href="r/demo.html"') && listingHtml(R).includes("<span>原理</span><i>→</i><span>上手</span>"));
  const d = detailHtml(R[0], { routes: R });
  assert.ok(d.includes('data-refs="a:x1 a:x2 i:y1"') && d.includes("论文精读") && d.includes("产品发布") && d.includes("灵感引擎") && !d.includes("gone"));
  const nav = routeNavHtml("a:x2", R);
  assert.ok(nav.includes("第 2 / 3 篇") && nav.includes('href="../a/x1.html"') && nav.includes('href="../i/y1.html"'));
  assert.ok(routeNavHtml("i:y1", R).includes("这条路线读完了"));
  assert.equal(routeNavHtml("a:none", R), "");
});
