import { test } from "node:test";
import assert from "node:assert/strict";
import { deepDiveNames, findDeepDive, mentionsIn, linkZh, linkEn, linkDeepDives } from "../scripts/lib/deep-dive-links.mjs";
import { renderArticleBody } from "../site/assets/components.js";

const A = [["clip", "精读《CLIP》：看图说话"], ["vit", "精读《ViT》：把图切块"], ["attention", "精读《Attention Is All You Need》：注意力"], ["gqa", "精读《GQA 分组查询注意力》：共享键值"],
  ["sam", "精读《SAM》：点一下就抠图"], ["sam-2", "精读《SAM 2》：视频也能抠"], ["llama-1", "精读《Llama 1》：开源"], ["llama-2", "精读《Llama 2》：对话"], ["cot", "精读《思维链提示》：先写步骤"], ["news", "OpenAI 发布新模型"]].map(([slug, title]) => ({ slug, title }));
const names = deepDiveNames(A), href = k => `${k}.html`;
/* 记号换成好读的写法：[地址|文字] */
const show = s => s.replace(/\uE000/g, "[").replace(/\uE001/g, "|").replace(/\uE002/g, "]");
const zh = (s, self) => show(linkZh(names, s, { href, self }));
const en = (s, zhText) => show(linkEn(s, mentionsIn(names, zhText), { href }).text);

test("精读链接：名字对应哪一篇，写短一点也认；对得上好几篇就不链", () => {
  assert.equal(names.size, 9, "标题不是「精读《X》」的不算");
  assert.equal(findDeepDive(names, "CLIP").slug, "clip");
  assert.equal(findDeepDive(names, "GQA").slug, "gqa");
  assert.equal(findDeepDive(names, "Transformer").slug, "attention", "习惯叫法");
  assert.equal(findDeepDive(names, "SAM").slug, "sam", "完全相同的优先，不会错到 SAM 2");
  assert.equal(findDeepDive(names, "Llama"), null, "Llama 1 和 Llama 2 都符合");
  assert.equal(findDeepDive(names, "没写过的"), null);
});

test("精读链接（中文）：单篇、连写、两篇共用、精读在前；自己不链自己", () => {
  assert.equal(zh("（见《CLIP》精读）。"), "（见[clip.html|《CLIP》精读]）。");
  assert.equal(zh("见《CLIP》《ViT》精读。"), "见[clip.html|《CLIP》][vit.html|《ViT》精读]。");
  assert.equal(zh("《CLIP》和《ViT》两篇精读讲过"), "[clip.html|《CLIP》]和[vit.html|《ViT》]两篇精读讲过");
  assert.equal(zh("上一篇精读《ViT》问过"), "上一篇[vit.html|精读《ViT》]问过");
  assert.equal(zh("见《没写过的》《ViT》精读"), "见《没写过的》[vit.html|《ViT》精读]");
  assert.equal(zh("见《CLIP》精读", "clip"), "见《CLIP》精读");
  assert.equal(zh("《CLIP》这篇论文"), "《CLIP》这篇论文", "没说是精读的不动");
});

test("精读链接（英文）：对照中文找名字，离 close read 最近的那个", () => {
  assert.equal(en("CLIP is a model (see our CLIP close read).", "见《CLIP》精读"), "CLIP is a model (see our [clip.html|CLIP close read]).");
  assert.equal(en("see our CLIP and ViT close reads.", "见《CLIP》《ViT》精读"), "see our [clip.html|CLIP] and [vit.html|ViT] close reads.");
  assert.equal(en("see the “CLIP” deep dive", "见《CLIP》精读"), "see the [clip.html|“CLIP” deep dive]");
  assert.equal(en("our close reading of chain-of-thought prompting", "见《思维链提示》精读"), "our close reading of [cot.html|chain-of-thought prompting]");
  assert.equal(en("SAM 2 builds on SAM (see the SAM explainer)", "见《SAM》精读"), "SAM 2 builds on SAM (see the [sam.html|SAM explainer])");
  assert.equal(en("It won an award. See our deep read.", "见《CLIP》精读"), "It won an award. See our [clip.html|deep read].", "译文没写名字");
  assert.equal(en("CLIP close read", "没有提到精读"), "CLIP close read", "中文没提，英文就不链");
});

test("精读链接：渲染成站内链接，不留记号，不进按钮，也不和小词典的链接套在一起", () => {
  const a = { slug: "x", title: "T", summary: "S", sources: {}, sections: [{ h: "一", blocks: [
    { p: "**见《CLIP》精读**，CLIP 很有用" }, { callout: { kind: "prereq", title: "t", list: ["见《ViT》精读"] } }, { fig: { type: "steps", title: "t", steps: [{ name: "a" }], note: "见《GQA》精读" } },
    { quiz: { q: "问", options: ["见《CLIP》精读", "b"], answer: 0, why: "见《SAM 2》精读" } }] }] };
  const gloss = { href: "../glossary.html", max: 9, list: [{ k: "clip", short: "看图", re: /CLIP/ }] };
  const h = renderArticleBody(linkDeepDives(a, { names, href }), { gloss });
  assert.match(h, /<b>见<a class="dd-link" href="clip\.html">《CLIP》精读<\/a><\/b>，<a class="gl-link"[^>]*>CLIP<\/a> 很有用/);
  assert.match(h, /<li>见<a class="dd-link" href="vit\.html">/);
  assert.match(h, /<figcaption>见<a class="dd-link" href="gqa\.html">/);
  assert.match(h, /class="qz-why"[\s\S]*<a class="dd-link" href="sam-2\.html">/);
  assert.doesNotMatch(h, /<button class="qz-o"[^>]*>(?:(?!<\/button>)[\s\S])*<a /);
  assert.doesNotMatch(h, /[\uE000-\uE002]/);
  assert.equal(a.sections[0].blocks[0].p, "**见《CLIP》精读**，CLIP 很有用", "原文章不变");
  /* 地址不合规矩的不会变成链接，记号也不留在页面上 */
  const bad = renderArticleBody({ ...a, sections: [{ h: "一", blocks: [{ p: "\uE000javascript:alert(1)\uE001点我\uE002" }] }] });
  assert.doesNotMatch(bad, /dd-link|[\uE000-\uE002]/);
});
