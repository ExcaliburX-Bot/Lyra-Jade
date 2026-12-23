import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { fixTerms, LEVEL, HEAD } from "../tools/tutorial/en_terms.mjs";

const read = (d, f) => JSON.parse(fs.readFileSync(new URL(`../content/${d}/${f}`, import.meta.url), "utf8"));
const files = fs.readdirSync(new URL("../content/en", import.meta.url)).filter(f => f.startsWith("tut-"));

test("英文课：难度、固定小节标题、练手框写法统一", () => {
  for (const f of files) {
    const en = read("en", f), zh = read("articles", f);
    assert.equal(en.tutorial.level, LEVEL[zh.tutorial.level], `${f} 的难度`);
    zh.sections.forEach((s, i) => {
      if (HEAD[s.h]) assert.equal(en.sections[i].h, HEAD[s.h], `${f} 第 ${i + 1} 节标题`);
      s.blocks.forEach((b, j) => { if (/^练手/.test(b.callout?.title || "")) assert.match(en.sections[i].blocks[j].callout.title, /^Practice/, `${f} 的练手框要以 Practice 开头，否则不显示打卡按钮`); });
    });
  }
});

test("英文课：术语已统一（再跑一遍 en_terms 不会有改动）", () => {
  for (const f of files) {
    const en = read("en", f), before = JSON.stringify(en);
    fixTerms(en, read("articles", f));
    assert.equal(JSON.stringify(en), before, `${f} 还有没统一的说法，运行 node tools/tutorial/en_terms.mjs`);
  }
});
