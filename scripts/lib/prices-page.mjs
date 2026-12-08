/* 模型价格速查页（prices.html / en/prices.html）：OpenRouter 上各家模型的标价
   发布时取的快照直接写进表格；快照取不到时，页面脚本（site/assets/prices.js）在读者浏览器里现取 */
import { esc } from "../../site/assets/components.js";
import { VENDORS, vendorName, fmtUsd, fmtCtx } from "./side-data.mjs";

const bjTime = iso => { const d = new Date(new Date(iso).getTime() + 8 * 3600e3); const p = n => String(n).padStart(2, "0"); return `${d.getUTCFullYear()}-${p(d.getUTCMonth() + 1)}-${p(d.getUTCDate())} ${p(d.getUTCHours())}:${p(d.getUTCMinutes())}`; };

export function pricesPageHtml({ models = [], updated = "", lang = "zh" }) {
  const zh = lang === "zh";
  const vendors = Object.keys(VENDORS).filter(v => models.some(m => m.vendor === v));
  const rows = models.map(m => `<tr data-v="${esc(m.vendor)}" data-q="${esc(`${m.name} ${m.id} ${vendorName(m.vendor, lang)}`.toLowerCase())}" data-in="${m.in}" data-out="${m.out}" data-ctx="${m.ctx}" data-date="${esc(m.date)}">
      <td class="pr-name"><b>${esc(m.name)}</b><small>${esc(m.id)}${m.open ? ` · <i>${zh ? "开放权重" : "open weights"}</i>` : ""}</small></td>
      <td>${esc(vendorName(m.vendor, lang))}</td><td class="num">${esc(fmtUsd(m.in))}</td><td class="num">${esc(fmtUsd(m.out))}${m.tiered ? "<sup>*</sup>" : ""}</td>
      <td class="num pr-ctx">${esc(fmtCtx(m.ctx))}</td><td class="num pr-date">${esc(m.date)}</td></tr>`).join("");
  return `<link rel="stylesheet" href="{{BASE}}assets/ideas.css">
<div class="wrap pr-page">
  <header class="pr-head">
    <div class="ib-eyebrow"><span>${zh ? "模型价格速查" : "Model prices"}</span><i></i><span>${zh ? "每百万 token · 美元" : "per 1M tokens · USD"}</span></div>
    <h1>${zh ? "各家大模型，<em>一张表比价</em>" : "Every major model, <em>one price table</em>"}</h1>
    <p class="ib-lede">${zh ? `OpenAI、Anthropic、Google、DeepSeek、通义千问等 ${vendors.length} 家的模型在 OpenRouter 上的标价：输入、输出价格、上下文长度和上架时间。点表头可以排序。` : `List prices on OpenRouter for ${vendors.length} vendors including OpenAI, Anthropic, Google, DeepSeek and Qwen: input and output price, context length and listing date. Click a column header to sort.`}</p>
  </header>
  <div class="pr-tools">
    <div class="pr-chips" role="group" aria-label="${zh ? "按厂商筛选" : "Filter by vendor"}"><button data-v="" aria-pressed="true">${zh ? "全部" : "All"}</button>${vendors.map(v => `<button data-v="${esc(v)}" aria-pressed="false">${esc(vendorName(v, lang))}</button>`).join("")}</div>
    <label class="ib-search"><svg class="i"><use href="#i-search"/></svg><input id="prQ" type="search" placeholder="${zh ? "搜索模型" : "Search models"}" autocomplete="off"><small id="prN"></small></label>
  </div>
  <div class="pr-scroll"><table class="pr-t" id="prT" data-lang="${lang}">
    <thead><tr><th>${zh ? "模型" : "Model"}</th><th>${zh ? "厂商" : "Vendor"}</th><th class="num" data-sort="in" aria-sort="none">${zh ? "输入" : "Input"}</th><th class="num" data-sort="out" aria-sort="none">${zh ? "输出" : "Output"}</th><th class="num pr-ctx" data-sort="ctx" aria-sort="none">${zh ? "上下文" : "Context"}</th><th class="num pr-date" data-sort="date" aria-sort="descending">${zh ? "上架" : "Listed"}</th></tr></thead>
    <tbody>${rows}</tbody></table></div>
  <p class="pr-empty" id="prEmpty"${models.length ? " hidden" : ""}>${zh ? "正在从 OpenRouter 取最新价格…" : "Loading the latest prices from OpenRouter…"}</p>
  <p class="pr-note">${zh ? `价格是 OpenRouter 上的标价（美元 / 每百万 token），可能和厂商官方价、批量价、缓存价不同；标 * 的模型在超长上下文时单价更高。${updated ? `更新于 ${bjTime(updated)}（北京时间），每小时随网站发布更新。` : ""}以厂商官网为准。` : `Prices are OpenRouter list prices (USD per 1M tokens) and may differ from the vendor's own, batch or cached pricing; * marks models that cost more at very long context. ${updated ? `Updated ${bjTime(updated)} (UTC+8), refreshed hourly. ` : ""}Check the vendor's site for official pricing.`}</p>
</div>
<script defer src="{{BASE}}assets/prices.js"></script>`;
}
