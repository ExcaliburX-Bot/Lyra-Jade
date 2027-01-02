import { needsCoi } from "../../site/assets/components.js";
/* 文章导出成 Markdown：给读者「复制 Markdown / 下载 .md」用，方便贴进笔记或交给自己的 AI。
   只用文章 JSON 里的文字和数据；动态示意图没法变成文字的，写一句「示意图见网页版」。
   正文里的 **加粗** 和 `代码` 本来就是 Markdown 写法，原样保留 */

const CO = {
  zh: { prereq: "前置知识", intuition: "直觉", note: "注意", myth: "常见误解", takeaway: "要点" },
  en: { prereq: "Background", intuition: "Intuition", note: "Note", myth: "Common misconception", takeaway: "Key point" }
};
const T = {
  zh: { sep: "：", com: "，", semi: "；", lp: "（", rp: "）", fig: "图", illus: "示意图，见网页版", lab: "互动示意，见网页版", note: "注", plain: "小白版", say: "直接发给 AI", quiz: "自测", ans: "答案", src: "来源", more: "延伸阅读", srcNote: "本站说明", coi: "利益相关", coiText: "本文涉及 Anthropic 或 Claude；本站由 Anthropic 的 Claude 参与整理。事实均以原文为准。",
        brief: "一分钟速览", pub: "发布", from: "来源", site: "本文网址", ai: "AI 总结",
        foot: n => `> 本文由 AI 辅助撰写，依据上方列出的原文${n ? `，文中 ${n} 个数字已逐条对照原文` : "，关键数字已与原文核对"}；如有出入，以原文为准。` },
  en: { sep: ": ", com: ", ", semi: "; ", lp: " (", rp: ")", fig: "Figure", illus: "Illustration; see the web version", lab: "Interactive demo; see the web version", note: "Note", plain: "In plain words", say: "Say this to the AI", quiz: "Check yourself", ans: "Answer", src: "Source", more: "Further reading", srcNote: "Editor's note", coi: "Disclosure", coiText: "This article involves Anthropic or Claude, and this site is put together with help from Anthropic's Claude. Facts follow the original sources.",
        brief: "In one minute", pub: "Published", from: "Source", site: "Article URL", ai: "AI summary",
        foot: n => `> Written with AI assistance from the sources listed above${n ? `; all ${n} figures cited were checked against the original` : "; key figures were checked against the original"}. If anything differs, the original prevails.` }
};

const oneLine = s => String(s ?? "").replace(/\s*\n\s*/g, " ").trim();
const cell = s => oneLine(s).replace(/\|/g, "\\|");
const quote = s => String(s ?? "").split("\n").map(l => `> ${l}`).join("\n");
const num = v => typeof v === "number" ? v.toLocaleString("en-US") : String(v ?? "");

function table(columns, rows) {
  if (!columns?.length) return "";
  return [`| ${columns.map(cell).join(" | ")} |`, `| ${columns.map(() => "---").join(" | ")} |`,
    ...(rows || []).map(r => `| ${columns.map((_, i) => cell(r?.[i] ?? "")).join(" | ")} |`)].join("\n");
}

/* 通用条目：各种图里的 items 字段长得不一样，挑能读的字段拼成一行 */
function itemLine(x, t = T.zh) {
  if (typeof x !== "object" || x === null) return `- ${oneLine(x)}`;
  const name = x.label || x.title || x.name || x.q || "";
  const val = x.display ?? (x.value !== undefined ? `${num(x.value)}${x.unit ? ` ${x.unit}` : ""}` : "");
  const rest = [x.sub, x.desc, x.tool, x.tag, x.note].filter(Boolean).map(oneLine).join(t.semi);
  return `- ${[name && `**${oneLine(name)}**`, val && oneLine(val)].filter(Boolean).join(t.sep)}${rest ? `${name || val ? t.lp : ""}${rest}${name || val ? t.rp : ""}` : ""}`;
}

function figMd(f, t) {
  const head = [`**${t.fig}${t.sep}${oneLine(f.title || "")}**`, f.subtitle ? `*${oneLine(f.subtitle)}*` : ""].filter(Boolean).join("\n\n");
  let body = "";
  switch (f.type) {
    case "table": body = table(f.columns, f.rows); break;
    case "heatmap": body = table(["", ...(f.cols || [])], (f.rows || []).map((r, i) => [r, ...((f.values || [])[i] || [])])); break;
    case "bars": body = (f.groups || []).map(g => `- **${oneLine(g.label)}**${t.sep}${(g.items || []).map(x => `${oneLine(x.label)} ${num(x.display ?? x.value)}`).join(t.com)}`).join("\n"); break;
    case "compare": body = [f.left, f.right].filter(Boolean).map(s => `**${oneLine(s.label)}**${s.sub ? `${t.lp}${oneLine(s.sub)}${t.rp}` : ""}\n${(s.items || []).map(x => itemLine(x, t)).join("\n")}`).join("\n\n"); break;
    case "steps": body = (f.steps || []).map((s, i) => `${i + 1}. **${oneLine(s.name)}**${s.tool ? `${t.lp}${oneLine(s.tool)}${t.rp}` : ""}${s.desc ? `${t.sep}${oneLine(s.desc)}` : ""}`).join("\n"); break;
    case "route": body = [f.root ? `**${oneLine(f.root.label)}**${f.root.sub ? `${t.lp}${oneLine(f.root.sub)}${t.rp}` : ""}` : "",
      ...(f.branches || []).map(b => `- **${oneLine(b.label)}**${t.sep}${(b.items || []).map(oneLine).join(t.semi)}${b.note ? `${t.lp}${oneLine(b.note)}${t.rp}` : ""}`)].filter(Boolean).join("\n"); break;
    case "quote": body = `${quote(oneLine(f.text))}${f.zh ? `\n>\n${quote(oneLine(f.zh))}` : ""}\n>\n> —— ${oneLine(f.who)}${f.role ? `${t.com}${oneLine(f.role)}` : ""}`; break;
    case "code": body = "```" + (f.lang || "") + "\n" + String(f.code || "").replace(/```/g, "``​`") + "\n```"; break;
    case "timeline": body = (f.lanes || []).map(l => `- **${oneLine(l.label)}**${t.sep}${(l.segments || []).map(s => `${s.from}–${s.to}${f.axis?.unit ? ` ${f.axis.unit}` : ""} ${oneLine(s.label)}`).join(t.semi)}`).join("\n"); break;
    case "lab": body = `*${t.lp.trim()}${t.lab}${t.rp}*`; break;
    case "capacity": body = (f.items || []).map(x => itemLine(x, t)).join("\n"); break;
    default: body = Array.isArray(f.items) && f.items.length ? f.items.map(x => itemLine(x, t)).join("\n") : `*${t.lp.trim()}${t.illus}${t.rp}*`;
  }
  return [head, body, f.note ? `${t.note}${t.sep}${oneLine(f.note)}` : ""].filter(Boolean).join("\n\n");
}

function blockMd(b, t, lang) {
  let out = "";
  if (b.p !== undefined) out = String(b.p);
  else if (b.list) out = b.list.map(x => `- ${oneLine(x)}`).join("\n");
  else if (b.callout) {
    const c = b.callout, k = CO[lang][c.kind] || CO[lang].note;
    out = quote([`**${k}${c.title ? `${t.sep}${oneLine(c.title)}` : ""}**`, c.text ? oneLine(c.text) : "", ...(c.list || []).map(x => `- ${oneLine(x)}`)].filter(Boolean).join("\n"));
  } else if (b.formula) {
    const f = b.formula;
    out = ["`" + f.expr + "`", ...(f.parts || []).map(p => `- \`${p.sym}\`${t.sep}${oneLine(p.desc)}`), f.note ? `${t.note}${t.sep}${oneLine(f.note)}` : ""].filter(Boolean).join("\n");
  } else if (b.quiz) {
    const q = b.quiz, L = "ABCDEFGH";
    out = [`**${t.quiz}${t.sep}${oneLine(q.q)}**`, (q.options || []).map((o, i) => `- ${L[i]}. ${oneLine(o)}`).join("\n"),
      `${t.ans}${t.sep}${L[q.answer] ?? ""}${lang === "en" ? ". " : "。"}${oneLine(q.why || "")}`].join("\n\n");
  } else if (b.say) {
    const c = b.say;
    out = [`**${t.say}${c.title ? `${t.sep}${oneLine(c.title)}` : ""}**`, ...(c.items || []).map(x => `- ${oneLine(x.when || "")}\n\n  > ${oneLine(x.text || "")}`)].join("\n");
  } else if (b.fig) out = figMd(b.fig, t);
  if (b.plain?.text) out += `\n\n${quote(`**${t.plain}${b.plain.title ? `${t.sep}${oneLine(b.plain.title)}` : ""}**\n${oneLine(b.plain.text)}`)}`;
  return out.trim();
}

export function articleMarkdown(a, { url = "", lang = "zh", nchk = (a.claims || []).length } = {}) {
  const t = T[lang] || T.zh, s = a.sources || {};
  const meta = [a._day ? `${t.pub} ${a._day}` : "", a.publisher ? `${t.from} ${a.publisher}` : "", url ? `${t.site} ${url}` : ""].filter(Boolean).join(" · ");
  const parts = [`# ${oneLine(a.title)}`, meta ? `*${meta}*` : "", a.ai_summary ? quote(`**${t.ai}**${t.sep}${oneLine(a.ai_summary)}`) : "",
    a.summary ? oneLine(a.summary) : "", a.brief?.length ? `**${t.brief}**\n\n${a.brief.map(x => `- ${oneLine(x)}`).join("\n")}` : ""];
  (a.sections || []).forEach((sec, i) => {
    parts.push(`## ${String(i + 1).padStart(2, "0")} ${oneLine(sec.h)}`);
    for (const b of sec.blocks || []) { const m = blockMd(b, t, lang); if (m) parts.push(m); }
  });
  const src = [s.main ? `- **${t.src}**${t.sep}[${oneLine(s.main.title)}](${s.main.url})${s.main.publisher ? ` · ${oneLine(s.main.publisher)}` : ""}${s.main.date ? ` · ${s.main.date}` : ""}` : "",
    ...(s.more || []).map(m => `- ${t.more}${t.sep}[${oneLine(m.label)}](${m.url})`), s.note ? `- **${t.srcNote}**${t.sep}${oneLine(s.note)}` : "",
    needsCoi(a) ? `- **${t.coi}**${t.sep}${t.coiText}` : ""].filter(Boolean);
  if (src.length) parts.push("---", src.join("\n"));
  parts.push(t.foot(nchk));
  return parts.filter(Boolean).join("\n\n") + "\n";
}
