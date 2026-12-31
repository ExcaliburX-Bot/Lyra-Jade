/* 技能树：content/skills.json 的每项技能都指得到、不绕圈；页面片段 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { loadSkills, skillProblems, skillTreeHtml, pathTo } from "../scripts/lib/skills.mjs";
import { loadLearn } from "../scripts/lib/learn.mjs";
import { loadSeries } from "../scripts/lib/tutorials.mjs";

const S = loadSkills("content/skills.json"), E = loadSkills("content/skills.en.json");
test("content/skills.json：没有问题，每课都在树上，每个方向都有技能", () => {
  const { goals } = loadLearn("content/learn.json"), series = loadSeries("content/tutorials.json");
  assert.deepEqual(skillProblems(S, { goals, series }), []);
  for (const s of S.skills) { assert.ok(s.can.startsWith("会"), `${s.id}：can 要写成“会……”`); assert.ok(s.can.length <= 30, `${s.id}：can 太长`); }
});
test("中英文的编号、先修和指向完全一样", () => {
  const f = x => ({ id: x.id, g: x.g, lesson: x.lesson, url: x.url, ref: x.ref, pre: x.pre });
  assert.deepEqual(E.skills.map(f), S.skills.map(f));
  assert.deepEqual(E.wants.map(w => w.to), S.wants.map(w => w.to));
});
test("skillProblems 拦下绕圈、不存在的先修和漏掉的课", () => {
  const goals = [{ k: "a", stages: [{ items: [{ url: "https://x.y" }] }] }], series = [{ learn: "a", lessons: ["t1", "t2"] }];
  const p = skillProblems({ skills: [{ id: "x", g: "a", t: "x", can: "会 x", lesson: "t1", pre: ["y"] }, { id: "y", g: "a", t: "y", can: "会 y", url: "https://no.no", pre: ["x", "gone"] }], wants: [{ t: "w", to: "nope" }] }, { goals, series }).join("\n");
  for (const m of [/绕成了圈/, /先修 gone 不存在/, /课 t2 还没放进技能树/, /https:\/\/no\.no 不在方向 a 的资料里/, /技能 nope 不存在/]) assert.match(p, m);
});
test("pathTo：先会的排在前面，自己排最后，不重复", () => {
  const ids = pathTo("ship-pages", S.skills);
  assert.equal(ids.at(-1), "ship-pages"); assert.equal(new Set(ids).size, ids.length);
  for (const id of ids) for (const p of S.skills.find(s => s.id === id).pre) assert.ok(ids.indexOf(p) < ids.indexOf(id));
});
test("skillTreeHtml：叶子是普通链接，没有脚本也能打开；数据里的 < 转义", () => {
  const goals = [{ k: "a", title: "甲", flat: [{ kind: "lesson", key: "a:t1", href: "a/t1.html", title: "课", min: 8 }] }];
  const h = skillTreeHtml({ skills: [{ id: "x", g: "a", t: "</script>", can: "会 x", lesson: "t1", pre: ["gone"] }], wants: [{ t: "w", to: "x" }] }, goals);
  assert.match(h, /<a class="sk-leaf" data-id="x" href="a\/t1\.html"/);
  assert.equal(h.match(/<\/script>/g).length, 1);
  assert.match(h, /"pre":\[\]/);
});
