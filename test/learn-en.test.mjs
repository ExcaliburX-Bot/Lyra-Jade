/* 边做边学英文版：*.en.json 要和中文版同结构，只有文字不同（编号、链接、引用、数字都一样），并且没有残留中文 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const CJK = /[\u4e00-\u9fff]/;
/* 这些字段在两边必须完全一样；kind（资料类型）在渲染时换成英文，所以也留中文 */
const SAME = new Set(["k", "url", "ref", "lang", "lesson", "goal", "page", "series", "learn", "coi", "checked", "lessons", "papers", "see", "g", "kind", "type", "impact", "effort", "p", "items_k", "id", "to"]);
/* 这些字段两边可以不一样：自动链接认的写法、英文名、说明 */
const FREE = new Set(["match", "en", "note", "cfg"]);
function shape(zh, en, p = "") {
  if (FREE.has(p.split(".").pop())) return;
  if (typeof zh === "string") {
    const key = p.split(".").pop();
    if (SAME.has(key) && !(key === "kind" && CJK.test(zh) && zh === "概念小词典") && !(key === "goal" && CJK.test(zh))) assert.equal(en, zh, `${p} 两边应该一样`);
    else if (!SAME.has(key) || CJK.test(zh)) assert.equal(typeof en, "string", `${p} 缺英文`);
    return;
  }
  if (Array.isArray(zh)) { assert.ok(Array.isArray(en) && en.length === zh.length, `${p} 条数不一样`); zh.forEach((x, i) => shape(x, en[i], `${p}.${i}`)); return; }
  if (zh && typeof zh === "object") { for (const k of Object.keys(zh)) { assert.ok(k in en, `${p}.${k} 英文版缺这个字段`); shape(zh[k], en[k], `${p}.${k}`); } return; }
  assert.equal(en, zh, `${p} 数值应该一样`);
}
const read = f => JSON.parse(fs.readFileSync(f, "utf8"));
const leftovers = (o, p = "", out = []) => {
  if (typeof o === "string") { if (CJK.test(o) && !["kind"].includes(p.split(".").pop())) out.push(p); }
  else if (Array.isArray(o)) o.forEach((x, i) => leftovers(x, `${p}.${i}`, out));
  else if (o && typeof o === "object") for (const [k, v] of Object.entries(o)) if (k !== "note") leftovers(v, `${p}.${k}`, out);
  return out;
};

for (const [zhF, enF] of [["content/learn.json", "content/learn.en.json"], ["content/tutorials.json", "content/tutorials.en.json"], ["content/glossary.json", "content/glossary.en.json"], ["content/skills.json", "content/skills.en.json"]]) {
  test(`${enF}：和 ${zhF} 同结构，没有残留中文`, () => {
    const zh = read(zhF), en = read(enF);
    shape(zh, en);
    assert.deepEqual(leftovers(en), []);
  });
}
