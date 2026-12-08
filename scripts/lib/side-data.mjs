/* 首页右侧栏的另外两张卡片用的数据（发布时取一次，发布工作流每小时跑）
   - 热门开源项目：GitHub 趋势榜（本周）里和 AI 有关的仓库
   - 模型价格：OpenRouter 公开的模型列表（标价，每百万 token，美元） */
import { parseTrending } from "./idea-leads.mjs";

/* ---------- 热门开源项目 ---------- */
const AI_RE = /\b(ai|a\.i\.|llms?|agents?|agentic|gpt|claude|gemini|codex|models?|mcp|rag|diffusion|transformers?|inference|embeddings?|copilot|chatbots?|prompts?|neural|machine learning|deep learning|whisper|tts|speech|vision|ollama|qwen|deepseek|skills?|fine-?tun\w*|lora|gguf|mlx|vllm|langchain|generative|genai|robotics?)\b/i;
export const isAiRepo = r => AI_RE.test(`${r.title} ${r.desc}`) && !/^awesome[-_]/i.test(r.title.split("/")[1] || "");

export function pickTrending(rows, n = 5) {
  return rows.filter(isAiRepo).sort((a, b) => (b.signal || 0) - (a.signal || 0)).slice(0, n)
    .map(r => ({ repo: r.title, url: r.url, desc: r.desc.slice(0, 160), stars: r.signal || 0 }));
}

/* ---------- 模型价格 ---------- */
export const VENDORS = {
  openai: "OpenAI", anthropic: "Anthropic", google: "Google", "x-ai": "xAI", deepseek: "DeepSeek", qwen: "通义千问",
  mistralai: "Mistral", moonshotai: "Kimi", "z-ai": "智谱", minimax: "MiniMax", "meta-llama": "Meta"
};
const VENDORS_EN = { qwen: "Qwen", "z-ai": "Z.ai", moonshotai: "Moonshot" };
export const vendorName = (v, lang = "zh") => (lang === "en" && VENDORS_EN[v]) || VENDORS[v] || v;
/* 不收的：批量 / 可信执行环境等变体（id 带冒号）、免费、只出图出声的模型、明显的行业专用版 */
const SKIP_NAME = /\b(cyber|legal|medical|guard|embed|tts|transcribe|moderation)\b/i;

export function parseModels(json) {
  const out = [];
  for (const m of json?.data || []) {
    const v = String(m.id || "").split("/")[0];
    if (!VENDORS[v] || m.id.includes(":")) continue;
    const pin = Number(m.pricing?.prompt), pout = Number(m.pricing?.completion);
    if (!(pin > 0) || !(pout > 0)) continue;
    const outs = m.architecture?.output_modalities || ["text"];
    if (outs.length !== 1 || outs[0] !== "text") continue;   /* 只收只输出文字的模型，出图、出视频的另算 */
    if (SKIP_NAME.test(m.name || m.id)) continue;
    out.push({ id: m.id, vendor: v, name: String(m.name || m.id).replace(/^[^:]+:\s*/, ""), date: m.created ? new Date(m.created * 1000).toISOString().slice(0, 10) : "",
      in: round(pin * 1e6), out: round(pout * 1e6), ctx: m.context_length || m.top_provider?.context_length || 0, open: !!m.is_open_weight,
      tiered: Array.isArray(m.pricing?.overrides) && m.pricing.overrides.length > 0 });
  }
  return out.sort((a, b) => b.date.localeCompare(a.date) || a.id.localeCompare(b.id));
}
const round = x => Math.round(x * 1000) / 1000;

/* 卡片：每家只取最新一个，再按上架时间取前 n 家 */
export function latestPerVendor(models, n = 6) {
  const seen = new Set(), out = [];
  for (const m of models) { if (seen.has(m.vendor)) continue; seen.add(m.vendor); out.push(m); if (out.length >= n) break; }
  return out;
}

export const fmtUsd = v => v >= 10 ? `$${v.toFixed(0)}` : v >= 1 ? `$${v.toFixed(2).replace(/\.?0+$/, "")}` : `$${v.toFixed(3).replace(/0+$/, "").replace(/\.$/, "")}`;
export const fmtCtx = n => n >= 1e6 ? `${+(n / 1e6).toFixed(1)}M` : n >= 1000 ? `${Math.round(n / 1000)}K` : String(n || "—");

const UA = { "user-agent": "Lyra-Jade/1.0 (+https://github.com/ExcaliburX-Bot/Lyra-Jade)" };
export async function fetchSideData({ log = () => {}, fetchImpl = fetch } = {}) {
  const out = { updated: new Date().toISOString(), trending: [], models: [] };
  try {
    const res = await fetchImpl("https://github.com/trending?since=weekly", { headers: UA, signal: AbortSignal.timeout(20_000) });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    out.trending = pickTrending(parseTrending(await res.text()));
  } catch (e) { log(`  GitHub 趋势榜失败：${e.message}`); }
  try {
    const res = await fetchImpl("https://openrouter.ai/api/v1/models", { headers: { ...UA, accept: "application/json" }, signal: AbortSignal.timeout(20_000) });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    out.models = parseModels(await res.json());
  } catch (e) { log(`  OpenRouter 模型列表失败：${e.message}`); }
  return out;
}
