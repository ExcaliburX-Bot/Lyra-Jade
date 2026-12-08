#!/usr/bin/env node
/* AI 大事日历：每周读一遍 content/data/event-watch.json 里的官网，抽出最近一届的日期
   - 模型只看页面文字，给出日期和一段逐字原文；原文必须在页面上找得到、并且含开始那天，才收（verifyExtraction）
   - 这次没核对上的，上次的结果只要还没过去就保留
   - 网站拒绝访问（401/403/451）的不绕过，记下来
   用法：node scripts/events-watch.mjs [输出文件，默认 data/events/watch.json]
   需要 DEEPSEEK_API_KEY；WG_EVENTS_MODEL 可换模型 */
import fs from "node:fs";
import path from "node:path";
import { ROOT, DATA } from "./lib/paths.mjs";
import { pageText, dateLines, watchPrompt, verifyExtraction, watchEvent, watchUrls } from "./lib/event-sources.mjs";
import { bjToday } from "./lib/events.mjs";

const OUT = process.argv[2] || path.join(DATA, "events", "watch.json");
const MODEL = process.env.WG_EVENTS_MODEL || "deepseek-v4-pro";
const KEY = process.env.DEEPSEEK_API_KEY;
if (!KEY) { console.error("缺少 DEEPSEEK_API_KEY"); process.exit(1); }
const today = bjToday();
const items = JSON.parse(fs.readFileSync(path.join(ROOT, "content", "data", "event-watch.json"), "utf8")).items;
let prev = { events: [] };
try { prev = JSON.parse(fs.readFileSync(OUT, "utf8")); } catch {}

async function ask(prompt) {
  const res = await fetch("https://api.deepseek.com/chat/completions", { method: "POST", signal: AbortSignal.timeout(180_000),
    headers: { "content-type": "application/json", authorization: `Bearer ${KEY}` },
    body: JSON.stringify({ model: MODEL, messages: [{ role: "system", content: prompt.system }, { role: "user", content: prompt.user }], response_format: { type: "json_object" }, thinking: { type: "disabled" }, max_tokens: 800 }) });
  if (!res.ok) throw new Error(`模型 HTTP ${res.status}`);
  const j = await res.json();
  return JSON.parse(j.choices?.[0]?.message?.content || "{}");
}

const found = [], log = [];
for (const item of items) {
  let ok = null, why = [];
  for (const url of watchUrls(item, today)) {
    try {
      const r = await fetch(url, { redirect: "follow", signal: AbortSignal.timeout(30_000), headers: { "user-agent": "Mozilla/5.0 (compatible; LyraJadeEventsBot/1.0; +https://excaliburx-bot.github.io/Lyra-Jade/)", accept: "text/html,text/plain;q=0.9,*/*;q=0.5" } });
      if (!r.ok) { why.push(`${url} HTTP ${r.status}${[401, 403, 451].includes(r.status) ? "（拒绝访问，不绕过）" : ""}`); continue; }
      const text = pageText(await r.text());
      const y = Number(today.slice(0, 4)), ex = dateLines(text, [y, y + 1]);
      if (!ex) { why.push(`${url} 页面上没有日期`); continue; }
      const x = await ask(watchPrompt(item, ex, today));
      const bad = verifyExtraction(x, text, today);
      if (bad) { why.push(`${url} ${bad}`); continue; }
      ok = watchEvent({ ...item, url_used: url }, { ...x, checked: today }, x.start.slice(0, 4));
      break;
    } catch (e) { why.push(`${url} ${String(e.message || e).slice(0, 80)}`); }
  }
  if (ok) { found.push(ok); log.push({ key: item.key, ok: true, id: ok.id, start: ok.start, end: ok.end, url: ok.url, quote: ok.quote }); }
  else log.push({ key: item.key, ok: false, why });
  console.log(ok ? `✓ ${item.key} ${ok.start}–${ok.end}  「${ok.quote}」` : `· ${item.key} 没核对上：${why.join("；")}`);
}

/* 没核对上的，沿用上次还没结束的结果 */
const have = new Set(found.map(e => e.id.replace(/-\d{4}$/, "")));
const kept = (prev.events || []).filter(e => !have.has(e.id.replace(/-\d{4}$/, "")) && e.end >= today);
const events = [...found, ...kept].sort((a, b) => a.start.localeCompare(b.start));
fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, JSON.stringify({ updated: new Date().toISOString(), model: MODEL, events, log }, null, 2) + "\n");
console.log(`核对上 ${found.length}/${items.length}，沿用上次 ${kept.length} 条，共 ${events.length} 条 → ${OUT}`);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `## AI 大事日历 · 官网核对\n\n核对上 ${found.length}/${items.length}，沿用上次 ${kept.length} 条\n\n${log.map(l => l.ok ? `- ✓ ${l.key}：${l.start}–${l.end}（「${l.quote}」）` : `- · ${l.key}：${l.why.join("；")}`).join("\n")}\n`);
