/* 在线课程：content/courses.json 每门课都写全了「怎么上」；页面能生成；筛选和进度用的标记都在 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { loadCourses, courseProblems, coursesListing, courseDetail } from "../scripts/lib/courses.mjs";
import { loadLearn } from "../scripts/lib/learn.mjs";

const ROOT = path.resolve(import.meta.dirname, "..");
const data = loadCourses(path.join(ROOT, "content/courses.json"));
const { goals } = loadLearn(path.join(ROOT, "content/learn.json"));
const articles = fs.readdirSync(path.join(ROOT, "content/articles")).filter(f => f.endsWith(".json"))
  .map(f => JSON.parse(fs.readFileSync(path.join(ROOT, "content/articles", f), "utf8"))).filter(a => a.status === "published");

test("content/courses.json：没有问题，每个分组都有课，接着学的都找得到", () => {
  assert.deepEqual(courseProblems(data, { articles, goals }), []);
  assert.ok(data.courses.length >= 25);
  assert.ok(data.routes.items.length >= 3);
  for (const g of data.groups) assert.ok(data.courses.some(c => c.g === g.k), `分组 ${g.k} 没有课`);
  assert.match(data.checked, /^\d{4}-\d{2}-\d{2}$/);
});

test("courseProblems 拦下缺步骤、示意图对不上、链接找不到", () => {
  const c = structuredClone(data.courses[0]);
  c.first = c.first.slice(0, 2); c.start = "http://x.org"; c.next = [{ ref: "a:nope", why: "x" }]; c.map.menu = ["9|乱写"]; c.ask[0].text = "长".repeat(201); c.tags = ["zh", "瞎写"];
  const p = courseProblems({ ...data, courses: [c], pick: { rows: [{ q: "?", c: "nope" }] }, routes: { items: [{ t: "乱", d: "x", steps: ["nope", "nada"] }] } }, { articles, goals }).join("\n");
  for (const re of [/至少三步/, /start 要用 https/, /a:nope 找不到/, /示意图里的 9、3 没有对应的步骤/, /不超过 200 字/, /标签「瞎写」/, /英文课不能有/, /选课表里的 nope/, /路线「乱」里的 nada 不存在/]) assert.match(p, re);
});

test("页面：总览列出每门课，课程页有直达第一课的按钮、示意图、计划和可复制的话", () => {
  const list = coursesListing(data);
  for (const c of data.courses) assert.ok(list.includes(`href="c/${c.k}.html"`), c.k);
  assert.ok(list.includes("data-filter"));
  for (const c of data.courses) {
    const h = courseDetail(c, data, { articles, goals });
    assert.ok(h.includes("打开第一课") && h.includes("class=\"cm ") && h.includes("data-plan") && h.includes("data-cs-copy"), c.k);
    assert.equal((h.match(/type="checkbox"/g) || []).length, c.plan.length);
    assert.equal((h.match(/class="lr-card lr-card-s"/g) || []).length, c.next.length, `${c.k} 的「学完以后」少了链接`);
    assert.doesNotMatch(h, /undefined|\[object/);
  }
});
