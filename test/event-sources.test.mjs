/* AI 大事日历的自动来源：ai-deadlines、官网核对、合并 */
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { parseYaml } from "../scripts/lib/yaml-lite.mjs";
import { conferencesFromYaml, fetchConferences, mergeEvents, pageText, dateLines, verifyExtraction, watchEvent, watchUrls, watchPrompt } from "../scripts/lib/event-sources.mjs";
import { checkEvent } from "../scripts/lib/events.mjs";

const YML = `- title: NeurIPS
  year: 2026
  id: neurips26
  full_name: Conference on Neural Information
    Processing Systems
  link: https://neurips.cc/
  deadlines:
    - type: abstract
      date: '2026-05-04 23:59:59'
      timezone: AoE
    - type: paper
      date: '2026-05-06 23:59:59'
    - type: notification
      date: '2026-09-24 23:59:59'
  city: Sydney
  country: Australia
  start: '2026-12-06'
  end: '2026-12-12'
  tags:
  - machine-learning
- title: KDD
  year: 2027
  id: kdd27
  link: https://kdd2027.kdd.org/
  deadlines: []
  city: Jeju
  country: South Korea
  start: 2027-08-01
  end: 2027-08-05
`;

test("YAML：映射、列表、跨行字符串、[]", () => {
  const v = parseYaml(YML);
  assert.equal(v.length, 2);
  assert.equal(v[0].full_name, "Conference on Neural Information Processing Systems");
  assert.equal(v[0].deadlines.length, 3);
  assert.equal(v[0].deadlines[1].date, "2026-05-06 23:59:59");
  assert.deepEqual(v[0].tags, ["machine-learning"]);
  assert.deepEqual(v[1].deadlines, []);
  assert.equal(v[1].year, 2027);
});

test("ai-deadlines → 日历事件：会议本身；顶会再加投稿截止和录用公布", () => {
  const ev = [...conferencesFromYaml(YML.split("- title: KDD")[0], "neurips"), ...conferencesFromYaml("- title: KDD" + YML.split("- title: KDD")[1], "kdd")];
  assert.deepEqual(ev.map(e => e.id), ["neurips-2026", "neurips-2026-paper", "neurips-2026-notify", "kdd-2027"]);
  for (const e of ev) assert.deepEqual(checkEvent(e), [], e.id);
  assert.equal(ev[0].zh.place, "澳大利亚悉尼");
  assert.equal(ev[3].zh.place, "韩国济州");
  assert.equal(ev[0].en.place, "Sydney, Australia");
  assert.equal(ev[1].start, "2026-05-06");
});

test("发布时取数：一个会议取不到不影响其他", async () => {
  const fake = async url => url.endsWith("/neurips.yml") ? { ok: true, text: async () => YML.split("- title: KDD")[0] } : { ok: false, status: 404 };
  const r = await fetchConferences({ fetchImpl: fake, slugs: ["neurips", "kdd"] });
  assert.equal(r.events.length, 3); assert.equal(r.errors.length, 1);
});

test("合并：pin > 官网核对 > 人工核对过的 > ai-deadlines > 其余手工", () => {
  const base = { kind: "conf", url: "https://x.org", zh: { title: "t", place: "p" }, en: { title: "t", place: "p" } };
  const E = (id, start, extra) => ({ ...base, id, start, end: start, ...extra });
  const m = mergeEvents({
    manual: [E("a-2027", "2027-01-01", {}), E("b-2027", "2027-01-02", { verified: "2026-12-08" }), E("c-2027", "2027-01-03", { pin: true })],
    watch: [E("b-2027", "2027-02-02", { src: "official" }), E("c-2027", "2027-02-03", { src: "official" })],
    conf: [E("a-2027", "2027-03-01", { src: "ai-deadlines" }), E("b-2027", "2027-03-02", { src: "ai-deadlines" })]
  });
  assert.deepEqual(Object.fromEntries(m.map(e => [e.id, e.start])), { "a-2027": "2027-03-01", "b-2027": "2027-02-02", "c-2027": "2027-01-03" });
});

const PAGE = `<html><head><script>var x="2030-01-01"</script></head><body><header><p>CES 2027: Jan. 6-9, 2027 · Las Vegas</p></header>
<p>Thanks for joining CES 2026, Jan 6–9, 2026.</p><p>Plan your trip</p></body></html>`;

test("官网核对：只把带日期的行给模型；引文必须逐字在页面上、含开始那天", () => {
  const text = pageText(PAGE);
  assert.ok(!text.includes("2030"), "脚本里的内容要去掉");
  const ex = dateLines(text, [2026, 2027]);
  assert.ok(ex.includes("CES 2027: Jan. 6-9, 2027") && ex.length < 200);
  const ok = { found: true, start: "2027-01-06", end: "2027-01-09", city_en: "Las Vegas", city_zh: "拉斯维加斯", quote: "CES 2027: Jan. 6-9, 2027" };
  assert.equal(verifyExtraction(ok, text, "2026-12-08"), "");
  assert.equal(verifyExtraction({ ...ok, quote: "CES 2027: January 6-9, 2027" }, text, "2026-12-08"), "引文在页面上找不到");
  assert.equal(verifyExtraction({ ...ok, start: "2027-01-07" }, text, "2026-12-08"), "引文里没有开始那天");
  assert.equal(verifyExtraction({ ...ok, start: "2026-01-06", end: "2026-01-09", quote: "CES 2026, Jan 6–9, 2026" }, text, "2026-12-08"), "已经过去了");
  assert.equal(verifyExtraction({ ...ok, end: "2027-02-09" }, text, "2026-12-08"), "跨度超过两周");
  assert.equal(verifyExtraction({ found: false }, text, "2026-12-08"), "没找到");
  const item = { key: "ces", kind: "expo", url_used: "https://www.ces.tech/", zh: { title: "CES {year}", country: "美国", note: "n" }, en: { title: "CES {year}", country: "USA" } };
  const e = watchEvent(item, { ...ok, checked: "2026-12-08" }, "2027");
  assert.equal(e.id, "ces-2027"); assert.equal(e.zh.place, "美国拉斯维加斯"); assert.equal(e.en.place, "Las Vegas, USA"); assert.equal(e.src, "official");
  assert.deepEqual(checkEvent(e), []);
  assert.ok(watchPrompt(item, ex, "2026-12-08").user.includes("逐字照抄"));
});

test("清单：地址里的 {year}/{yy} 换成今年和明年；每条都能用", () => {
  assert.deepEqual(watchUrls({ urls: ["https://aaai.org/aaai-{yy}/", "https://x.org/"] }, "2026-12-08"), ["https://aaai.org/aaai-26/", "https://aaai.org/aaai-27/", "https://x.org/"]);
  const items = JSON.parse(fs.readFileSync("content/data/event-watch.json", "utf8")).items;
  assert.equal(new Set(items.map(i => i.key)).size, items.length, "key 不能重复");
  for (const i of items) {
    assert.match(i.key, /^[a-z0-9-]+$/);
    assert.ok(["conf", "expo", "policy", "date"].includes(i.kind), i.key);
    assert.ok(i.urls?.length && i.urls.every(u => u.startsWith("https://")), i.key);
    assert.ok(i.zh?.title?.includes("{year}") && i.en?.title?.includes("{year}"), `${i.key} 的标题要带 {year}`);
    assert.ok(!/xiaohu\.ai/.test(JSON.stringify(i)), i.key);
  }
});
