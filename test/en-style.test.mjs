/* 英文版的两项写法检查：断句的缩写自动还原；中文的加粗英文里也要有 */
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { expandBroken, brokenContractions, boldSpans, lostBold } from "../scripts/lib/en-style.mjs";
import { checkTranslation, collectSegments, translateArticle } from "../scripts/lib/translate.mjs";
import { forEnglish } from "../scripts/lib/en-units.mjs";

test("缩写：放在句末、形容词后、句首动名词后是病句，还原成完整写法；正常的不动", () => {
  for (const [a, b] of [
    ["It is as cheap as it's.", "It is as cheap as it is."],
    ["Nobody knows where they’re, but", "Nobody knows where they are, but"],
    ["The longer the file, the harder it's for the model to follow.", "The longer the file, the harder it is for the model to follow."],
    ["Learning it's your job. Learning it's the point.", "Learning it is your job. Learning it is the point."],
    ["They can do more than you've.", "They can do more than you have."]
  ]) assert.equal(expandBroken(a), b);
  for (const ok of ["It's easier than it looks.", "If it's for work, say so.", "That's why it's fast.", "Here's what you'll need: a plan.", "Let's go.", "Its own page", "It's been a year.", "which kind it's most likely to misjudge", "Don't. You can't."])
    assert.equal(expandBroken(ok), ok, ok);
  assert.equal(brokenContractions("as good as it's.").length, 1);
});

test("加粗：英文少了几处就报，通配符 ** 不算", () => {
  assert.deepEqual(boldSpans("先**看一遍**，再**动手**"), ["看一遍", "动手"]);
  assert.deepEqual(lostBold("先**看一遍**，再动手", "Read it first, then start"), ["看一遍"]);
  assert.equal(lostBold("先**看一遍**，再动手", "**Read it** first, then start"), null);
  assert.equal(lostBold("不要改 data/** 里的文件", "Don't touch data/**"), null);
});

const article = { slug: "x", title: "标题", publisher: "P", category: "product", date: "2026-12-01", sections: [{ h: "一", blocks: [{ p: "要**先核对**再发，越短越容易 3 分钟看完。" }] }] };
const run = (answers, log = []) => translateArticle(article, { polish: false, mock: (stage, segs, user) => { log.push([stage, user]); return Object.fromEntries(segs.map(s => [s.id, answers[stage]?.(s) ?? "Title"]).filter(([, v]) => v !== null)); } }).then(r => ({ ...r, log }));
const isP = s => s.path.at(-1) === "p";

test("翻译：丢了加粗让模型补一次；补不上也照样发，不为它扣下整篇", async () => {
  const ok = await run({ translate: s => isP(s) ? "Check it before sending; the shorter it is, the easier it's to read in 3 minutes." : "Title", fix: s => isP(s) ? "**Check it** before sending; 3 minutes." : null });
  assert.match(ok.log[1][1], /bold is missing.*「先核对」/);
  assert.equal(ok.article.sections[0].blocks[0].p, "**Check it** before sending; 3 minutes.");
  const no = await run({ translate: s => isP(s) ? "Check it first; the easier it's to read in 3 minutes." : "Title", fix: () => null });
  assert.equal(no.problems.length, 0);
  assert.equal(no.article.sections[0].blocks[0].p, "Check it first; the easier it is to read in 3 minutes.", "没有加粗也发；缩写照样还原");
});

test("翻译：补加粗时把数字改坏了，那一段退回原来的", async () => {
  const r = await run({ translate: s => isP(s) ? "Check it before sending; read it in 3 minutes." : "Title", fix: s => isP(s) ? "**Check it** before sending; read it in 5 minutes." : null });
  assert.equal(r.article.sections[0].blocks[0].p, "Check it before sending; read it in 3 minutes.");
  assert.deepEqual(r.problems, []);
});

const dir = new URL("../content/en/", import.meta.url), zhDir = new URL("../content/articles/", import.meta.url);
const get = (o, p) => p.reduce((x, k) => x?.[k], o);
test("已发布的英文版：没有断句的缩写；课程和论文精读的加粗都在", () => {
  const slips = [], bolds = [];
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith(".json"))) {
    const en = JSON.parse(fs.readFileSync(new URL(f, dir), "utf8"));
    const walk = (o, k) => { if (typeof o === "string") { if (!["quote", "code"].includes(k)) for (const b of brokenContractions(o)) slips.push(`${f}：${b}`); } else if (o && typeof o === "object") for (const [kk, v] of Object.entries(o)) walk(v, Array.isArray(o) ? k : kk); };
    walk(en, "");
    if (!["tutorial", "paper"].includes(en.category) || !fs.existsSync(new URL(f, zhDir))) continue;
    const zh = JSON.parse(fs.readFileSync(new URL(f, zhDir), "utf8"));
    for (const s of collectSegments(forEnglish(zh))) { const w = get(en, s.path); if (s.line === undefined && typeof w === "string" && lostBold(s.text, w)) bolds.push(`${f} ${s.path.join(".")}：${w.slice(0, 60)}`); }
  }
  assert.deepEqual(slips, []);
  /* 翻译流水线补不上加粗也会照发，偶尔漏几处不该让别的 PR 变红；超过 20 处说明又成片丢了（2027-01 补过 254 处） */
  assert.ok(bolds.length <= 20, `丢了 ${bolds.length} 处加粗：\n${bolds.slice(0, 30).join("\n")}`);
});

test("核对：丢加粗是软问题，数字错仍是硬问题", () => {
  const segs = [{ id: "s1", path: ["sections", "0", "blocks", "0", "p"], text: "**涨了** 3 倍" }];
  assert.deepEqual(checkTranslation(segs, { s1: "It grew 3 times" }).map(p => !!p.soft), [true]);
  assert.deepEqual(checkTranslation(segs, { s1: "**It grew** 5 times" }).map(p => !!p.soft), [false]);
});
