/* 英文版图和封面里的大数字：由程序换算，不交给模型；已发布的英文版逐篇核对 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { convertUnit, forEnglish, figureProblems, unitRepeatsNumber } from "../scripts/lib/en-units.mjs";
import { collectSegments, checkTranslation, translateArticle, sourceHash, numbersZh } from "../scripts/lib/translate.mjs";
import { CONTENT, CONTENT_EN } from "../scripts/lib/paths.mjs";

test("换算：万、亿连同数字一起换成英文写法", () => {
  const c = (v, u) => { const r = convertUnit(v, u); return r && `${r.value}|${r.unit}`; };
  for (const [v, u, want] of [
    [16, "亿 token", "1.6|billion tokens"], ["100", "万 token", "1|million tokens"], ["1195", "亿美元", "$119.5|billion"], [89, "亿欧元", "€8.9|billion"],
    [3000, "万美元", "$30|million"], ["1750", "亿参数", "175|billion 参数"], ["2.74", "万亿", "2.74|trillion"], ["11.3", "万小时", "113,000|小时"], ["7,700", "万行", "77|million 行"],
    ["300", "万+", "3|million+"], [2, "万+", "20,000+|"], [3000, "亿 token/月", "300|billion token/月"], ["240–340", "万人", "2.4–3.4|million 人"], ["约 300", "万", "~3|million"], ["427.5", "万", "4.275|million"], [500, "十亿 token", "500|billion tokens"]
  ]) assert.equal(c(v, u), want, `${v} ${u}`);
  for (const [v, u] of [[3, "$ / 百万 token"], ["$4 / $20", "每百万 token"], [150, "千瓦时"], [30, "%"], ["数千", "万"], [5, "项"]]) assert.equal(c(v, u), null, `${v} ${u}`);
});

const art = fig => ({ slug: "x", title: "t", sections: [{ h: "一", blocks: [{ fig }] }], claims: [], sources: {} });

test("换算：单位只写在副标题里的图，整组数一起换；带说明的显示文字和原稿不动", () => {
  const zh = art({ type: "bars", subtitle: "单位：亿美元；均为毛收入", max: 1000, groups: [{ label: "g", items: [{ label: "甲", value: 935 }, { label: "乙", value: 260 }, { label: "丙", status: "未公布" }] }] });
  const f = forEnglish(zh).sections[0].blocks[0].fig;
  assert.deepEqual([f.subtitle, f.max, ...f.groups[0].items.map(x => x.value)], ["单位：billion 美元；均为毛收入", 100, 93.5, 26, undefined]);
  assert.equal(zh.sections[0].blocks[0].fig.groups[0].items[0].value, 935);
  const col = forEnglish(art({ type: "columns", subtitle: "单位：亿参数", items: [{ value: 1, display: "1" }, { value: 1750, display: "1750" }, { value: 80, display: "80 亿" }] })).sections[0].blocks[0].fig;
  assert.deepEqual(col.items.map(x => [x.value, x.display]), [[0.1, "0.1"], [175, "175"], [8, "80 亿"]]);
  const sub = t => forEnglish(art({ type: "kpi", subtitle: t, items: [] })).sections[0].blocks[0].fig.subtitle;
  assert.deepEqual([sub("单位：亿美元、万美元、项；来自公告"), sub("单位：亿美元、万美元、项")], ["来自公告", "单位见各张卡片"]);
});

test("翻译：模型只拿到单位后面的词；重复写数字、自己加数量级都会被拦下", async () => {
  const zh = art({ type: "kpi", title: "规模", items: [{ value: 16, unit: "亿参数", label: "参数" }, { value: "1195", unit: "亿美元", label: "募资" }, { value: 360, unit: "° 全景", label: "全景" }] });
  const segs = collectSegments(forEnglish(zh)), id = t => segs.find(s => s.text === t && s.path.at(-1) === "unit").id;
  assert.ok(!segs.some(s => /[万亿]/.test(s.text)));
  const good = Object.fromEntries(segs.map(s => [s.id, "ok"]));
  const msg = m => checkTranslation(segs, { ...good, ...m }).map(p => p.msg).join();
  assert.equal(msg({}), "");
  assert.match(msg({ [id("参数")]: "billion parameters" }), /do not add million, billion/);
  assert.match(msg({ [id("参数")]: "100M parameters" }), /do not put a number/);
  assert.match(msg({ [id("° 全景")]: "360° panorama" }), /do not put a number/);
  const { article: en } = await translateArticle(zh, { polish: false, mock: (stage, ss) => Object.fromEntries(ss.map(s => [s.id, s.text === "参数" && s.pre ? "parameters" : `EN ${numbersZh(s.text).join(" ")}`.trim()])) });
  const it = en.sections[0].blocks[0].fig.items;
  assert.deepEqual([it[0].value, it[0].unit, it[1].value, it[1].unit], [1.6, "billion parameters", "$119.5", "billion"]);
  assert.equal(en.translated_from, sourceHash(zh));
  assert.deepEqual(figureProblems(zh, en), []);
});

test("翻译：副标题里的数量级要照写；没换算的「（亿）」不能写成 billion", () => {
  const p = (text, en) => checkTranslation([{ id: "s1", text }], { s1: en }).length;
  assert.equal(p("单位：billion 美元", "Units: $ billion"), 0);
  assert.equal(p("单位：billion 美元", "Units: dollars"), 1);
  assert.equal(p("参数（亿）", "Parameters (billions)"), 1);
  assert.equal(p("参数（亿）", "Parameters (100M)"), 0);
});

test("核对：差 10 倍、单位里又写数字都能查出来；CO2e 不误报", () => {
  const zh = art({ type: "kpi", items: [{ value: 16, unit: "亿 token" }] }), en = (value, unit) => figureProblems(zh, art({ type: "kpi", items: [{ value, unit }] })).length;
  assert.deepEqual([en(16, "billion tokens"), en(16, "100M tokens"), en(1.6, "billion tokens"), en("1.6", "B tokens")], [1, 1, 0, 0]);
  assert.equal(unitRepeatsNumber("克 CO₂e", "g CO2e"), false);
});

test("已发布的英文版：图和封面里的大数字和中文一致", () => {
  const read = f => JSON.parse(fs.readFileSync(f, "utf8")), bad = [];
  for (const f of fs.readdirSync(CONTENT_EN).filter(x => x.endsWith(".json"))) {
    const z = path.join(CONTENT, f); if (!fs.existsSync(z)) continue;
    const zh = read(z), en = read(path.join(CONTENT_EN, f));
    if (en.translated_from !== sourceHash(zh)) continue;   /* 中文刚改过、等着重翻的先不管 */
    bad.push(...figureProblems(zh, en).map(p => `${f} ${p}`));
  }
  assert.deepEqual(bad, []);
});

test("「每多 1 毫米」译成 each extra millimetre，不算漏了数字", () => {
  const p = (text, en) => checkTranslation([{ id: "s1", text }], { s1: en }).length;
  assert.equal(p("距离每多 1 毫米，分辨率限粗约 0.4 毫米", "Each extra millimetre of distance coarsens the limit by about 0.4 mm"), 0);
  assert.equal(p("距离每多 1 毫米，分辨率限粗约 0.4 毫米", "Extra distance coarsens the limit by about 0.4 mm"), 1);
  assert.equal(p("每多 1 毫米，要多 1 颗芯片", "Each extra millimetre needs more chips"), 1);
  assert.equal(p("每多 2 毫米，粗 0.8 毫米", "Each extra step coarsens it by 0.8 mm"), 1);
});
