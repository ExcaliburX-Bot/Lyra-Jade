/* 边做边学：新手顺序（learn.json 的 start） */
import test from "node:test";
import assert from "node:assert/strict";
import path from "node:path";
import fs from "node:fs";
import { startProblems, loadLearn } from "../scripts/lib/learn.mjs";

const articles = [{ slug: "tut-a", category: "tutorial" }, { slug: "p-a", category: "paper" }];
const goals = [{ k: "prompt" }];

test("新手顺序：每步只能是课、方向、页面之一，引用要存在，不能重复", () => {
  const ok = { title: "t", steps: [{ lesson: "tut-a", why: "w" }, { goal: "prompt", ref: "s:prompt", title: "t", why: "w" }, { page: "glossary.html", ref: "s:glossary", title: "t", why: "w" }] };
  assert.deepEqual(startProblems(ok, { articles, goals }), []);
  const bad = { title: "t", steps: [{ lesson: "p-a", why: "w" }, { goal: "nope", ref: "s:x", title: "t", why: "w" }, { page: "x.html", title: "t", why: "w" }, { lesson: "tut-a", goal: "prompt", why: "w" }, { goal: "prompt", ref: "s:x", title: "t" }] };
  const out = startProblems(bad, { articles, goals }).join("\n");
  for (const m of ["课 p-a", "方向 nope", "要写 ref", "只能写一个", "缺 why", "重复"]) assert.ok(out.includes(m), m);
});

test("仓库里的新手顺序没有问题", () => {
  const L = loadLearn(path.resolve("content/learn.json"));
  const arts = fs.readdirSync("content/articles").map(f => JSON.parse(fs.readFileSync(path.join("content/articles", f), "utf8")));
  assert.ok(L.start?.steps?.length >= 5);
  assert.deepEqual(startProblems(L.start, { articles: arts, goals: L.goals }), []);
});
