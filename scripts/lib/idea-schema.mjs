/* 灵感引擎：写条目时交给模型的结构（工具参数的 JSON Schema），以及模型交回来之后的整理 */
import fs from "node:fs";
import path from "node:path";

const str = (description, extra = {}) => ({ type: "string", description, ...extra });
export const IDEA_SCHEMA = {
  type: "object",
  properties: {
    id: str("英文小写和连字符，3–6 个词"),
    band: { type: "string", enum: ["now", "soon", "far"] },
    kind: { type: "string", enum: ["tool", "skill", "product", "research"] },
    title: str("一句话说清现在能做什么，不超过 34 字"),
    hl: str("标题里要高亮的一段，必须是标题的子串"),
    before: str("以前怎样，不超过 48 字"),
    after: str("现在怎样，不超过 48 字"),
    summary: str("速览，不超过 120 字"),
    what: str("它做了什么，80–250 字"),
    why_now: str("以前卡在哪、现在为什么可行，80–250 字"),
    trust: str("信得过吗：信息来自哪里、谁说的，50–200 字"),
    watch: str("要当心，20–120 字"),
    for_you: { type: "array", minItems: 2, maxItems: 3, items: { type: "object", properties: { who: str("哪类人"), text: str("对他们有什么用") }, required: ["who", "text"] } },
    start: { type: "object", properties: { time: str("大概多久能用上，例如「十分钟」"), level: { type: "string", enum: ["easy", "mid", "hard"] }, need: str("需要什么") } },
    steps: { type: "array", maxItems: 5, items: str("一步，命令原样写") },
    gap: str("band 为 soon 或 far 时填：离普通人日常用上还差什么，不超过 24 字，例如「工作流细节没有公开」「要 8 张数据中心显卡」；now 留空"),
    who: { type: "object", properties: { name: str("发布者名字"), role: str("发布者身份：作者本人、官方团队还是转发推荐的人") }, required: ["name", "role"] },
    links: { type: "array", maxItems: 3, items: { type: "object", properties: { t: str("链接文字"), url: str("https 链接，只用原文里出现过的") }, required: ["t", "url"] } },
    claims: { type: "array", items: { type: "object", properties: { text: str("这个数字说的是什么"), value: str("原文里的写法"), quote: str("原文逐字的一句，不确定就留空"), as_written: str("正文里的中文写法") }, required: ["text", "value"] } },
    covers: { type: "array", maxItems: 3, items: { type: "integer" }, description: "封面：从 <media> 列表里挑合适的编号，最合适的放最前；都不合适或没有列表就给空数组" },
    cover_alt: str("最前面那张封面里是什么，一句话，不超过 40 字，按图片说明写；没挑就留空"),
    coi: str("涉及 Anthropic 或 Claude 时的利益相关说明，不涉及就留空")
  },
  required: ["id", "band", "kind", "title", "hl", "before", "after", "summary", "what", "why_now", "trust", "watch", "for_you", "who", "claims", "covers"]
};

export const slug = s => String(s || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60);

/* 模型交回来的条目 + 流水线确定的字段 → 可以保存的条目 */
export function normalizeIdea(raw, { date, source, cover, via, ideasDir }) {
  const it = { ...raw };
  let id = slug(it.id || it.title) || `idea-${date.replace(/-/g, "")}`;
  if (id.length < 3) id = `idea-${id}`;
  let n = 2, base = id;
  while (ideasDir && fs.existsSync(path.join(ideasDir, `${id}.json`))) id = `${base}-${n++}`;
  const out = {
    id, date, status: "published", band: it.band, kind: it.kind,
    title: String(it.title || "").trim(), hl: String(it.hl || "").trim(),
    before: it.before, after: it.after,
    ...(it.start && (it.start.time || it.start.level) ? { start: it.start } : {}),
    who: { name: it.who?.name || source.who?.name || "", role: it.who?.role || "", ...(source.who?.url ? { url: source.who.url } : {}) },
    source: { url: source.sourceUrl, type: source.sourceType, title: source.title || "" },
    cover: cover || { type: "none" },
    summary: it.summary, what: it.what, why_now: it.why_now, trust: it.trust, watch: it.watch,
    for_you: (it.for_you || []).slice(0, 3),
    ...(it.band === "now" && it.steps?.length ? { steps: it.steps.slice(0, 6) } : {}),
    ...(it.band !== "now" && it.gap && String(it.gap).trim() ? { gap: String(it.gap).trim() } : {}),
    links: (it.links || []).filter(l => /^https:\/\//.test(l.url || "") && !/xiaohu\.ai|xnews\.qiaomu\.ai/.test(l.url)).slice(0, 3),
    claims: (it.claims || []).map(c => ({ text: c.text, value: String(c.value), ...(c.quote ? { quote: c.quote } : {}), ...(c.as_written ? { as_written: c.as_written } : {}), source_url: source.sourceUrl })),
    ...(it.coi && String(it.coi).trim() ? { coi: String(it.coi).trim() } : {}),
    ...(via ? { via } : {})
  };
  if (out.hl && !out.title.includes(out.hl)) delete out.hl;
  if (!out.links.length) out.links = [{ t: source.sourceType === "github" ? "GitHub 仓库" : "原始出处", url: source.sourceUrl }];
  return out;
}
