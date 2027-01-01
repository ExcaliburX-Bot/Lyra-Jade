/* 本地模型初筛：用 Mac 上的 Ollama（或任何 OpenAI 兼容的本地服务，比如 oMLX、LM Studio）给线索打分
   LOCAL_LLM_URL：Ollama 默认 http://localhost:11434；以 /v1 结尾就按 OpenAI 兼容接口调用
   LOCAL_LLM_MODEL：默认 qwen4:35b-a3b（要 Ollama 0.40.21 以上）
   本地模型不可用时返回 null，由调用方退回按热度排序 */

export const SCREEN_SYSTEM = `你是「灵感引擎」栏目的初筛编辑。栏目只收：AI 刚让它变得可行的事——以前要很多人工、很贵或者根本做不到，现在能做。
给每条线索打 0–10 分：
- 9–10：明确的新能力，普通人或开发者今天就能用上，或者是会改变做法的研究结果
- 6–8：有新意、有用，但影响面窄或还要折腾
- 0–5：同类工具多一个、纯基础设施升级、营销、招聘、与 AI 无关、看不出新在哪
同时判断它离读者多远：now（今天能上手）、soon（有代码或内测，离日常可用还差一步）、far（实验、评测、预言）。
分数看它让什么变得可行、影响多大，不看今天能不能用上：一篇会改变做法的论文或评测，和一个今天就能装的工具同样可以拿高分。
只输出 JSON：{"items":[{"i":序号,"score":分数,"band":"now|soon|far","why":"一句中文理由"}]}`;

export function screenPrompt(leads) {
  return leads.map((l, i) => `#${i} ${l.title}${l.desc ? ` — ${l.desc}` : ""}\n链接：${l.url}${l.signal ? `（热度 ${l.signal}）` : ""}`).join("\n\n");
}

/* 模型回的 JSON 可能夹在思考文字或代码块里：取最后一个完整的 {...} */
export function parseScreen(text, n) {
  const s = String(text || "").replace(/<think>[\s\S]*?<\/think>/g, "");
  const start = s.indexOf("{"), end = s.lastIndexOf("}");
  if (start < 0 || end <= start) return [];
  let j; try { j = JSON.parse(s.slice(start, end + 1)); } catch { return []; }
  return (j.items || []).filter(x => Number.isInteger(x.i) && x.i >= 0 && x.i < n)
    .map(x => ({ i: x.i, score: Math.max(0, Math.min(10, Number(x.score) || 0)), band: ["now", "soon", "far"].includes(x.band) ? x.band : "now", why: String(x.why || "").slice(0, 120) }));
}

async function chat(system, user, { url, model, timeoutMs = 300_000 }) {
  const openai = /\/v1\/?$/.test(url);
  const endpoint = openai ? `${url.replace(/\/$/, "")}/chat/completions` : `${url.replace(/\/$/, "")}/api/chat`;
  const body = openai
    ? { model, messages: [{ role: "system", content: system }, { role: "user", content: user }], temperature: 0.2, response_format: { type: "json_object" } }
    : { model, messages: [{ role: "system", content: system }, { role: "user", content: user }], stream: false, format: "json", think: false, options: { temperature: 0.2, num_ctx: 16384 } };
  const res = await fetch(endpoint, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body), signal: AbortSignal.timeout(timeoutMs) });
  if (!res.ok) throw new Error(`本地模型返回 ${res.status}：${(await res.text()).slice(0, 200)}`);
  const j = await res.json();
  return openai ? j.choices?.[0]?.message?.content : j.message?.content;
}

export async function localReady({ url, model }) {
  try {
    if (/\/v1\/?$/.test(url)) { const r = await fetch(`${url.replace(/\/$/, "")}/models`, { signal: AbortSignal.timeout(5000) }); return r.ok; }
    const r = await fetch(`${url.replace(/\/$/, "")}/api/tags`, { signal: AbortSignal.timeout(5000) });
    if (!r.ok) return false;
    const tags = (await r.json()).models || [];
    return tags.some(t => t.name === model || t.model === model || t.name === `${model}:latest`);
  } catch { return false; }
}

/* 每批 15 条，返回每条线索的 {score, band, why}；本地模型不可用时返回 null */
export async function screenLeads(leads, { url = "http://localhost:11434", model = "qwen4:35b-a3b", log = () => {} } = {}) {
  if (!(await localReady({ url, model }))) { log(`  本地模型不可用（${url}，${model}），改按热度排序`); return null; }
  const out = leads.map(() => null);
  for (let b = 0; b < leads.length; b += 15) {
    const batch = leads.slice(b, b + 15);
    try {
      const text = await chat(SCREEN_SYSTEM, screenPrompt(batch), { url, model });
      const got = parseScreen(text, batch.length);
      for (const r of got) out[b + r.i] = r;
      if (got.length < batch.length) log(`  初筛第 ${b / 15 + 1} 批：${batch.length} 条只打出 ${got.length} 条分${got.length ? "" : `，模型回的是：${String(text || "（空）").slice(0, 120)}`}`);
    } catch (e) { log(`  初筛第 ${b / 15 + 1} 批失败：${e.message}`); }
  }
  /* 一条都没打出来：不能当成「全都不及格」，按没有初筛处理 */
  if (leads.length && out.every(x => !x)) { log("  本地模型一条分都没打出来，改按热度排序"); return null; }
  return out;
}
