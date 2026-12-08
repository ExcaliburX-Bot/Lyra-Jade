/* 模型价格速查页：按厂商筛选、搜索、点表头排序；发布时没取到价格就在读者浏览器里向 OpenRouter 现取 */
(function () {
  "use strict";
  var t = document.getElementById("prT");
  if (!t) return;
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var tb = t.querySelector("tbody"), q = document.getElementById("prQ"), n = document.getElementById("prN"), empty = document.getElementById("prEmpty");
  var lang = t.getAttribute("data-lang") || "zh", vendor = "";
  var VENDORS = { openai: "OpenAI", anthropic: "Anthropic", google: "Google", "x-ai": "xAI", deepseek: "DeepSeek", qwen: lang === "en" ? "Qwen" : "通义千问",
    mistralai: "Mistral", moonshotai: lang === "en" ? "Moonshot" : "Kimi", "z-ai": lang === "en" ? "Z.ai" : "智谱", minimax: "MiniMax", "meta-llama": "Meta" };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var usd = function (v) { return v >= 10 ? "$" + v.toFixed(0) : v >= 1 ? "$" + v.toFixed(2).replace(/\.?0+$/, "") : "$" + v.toFixed(3).replace(/0+$/, "").replace(/\.$/, ""); };
  var ctx = function (x) { return x >= 1e6 ? (+(x / 1e6).toFixed(1)) + "M" : x >= 1000 ? Math.round(x / 1000) + "K" : String(x || "—"); };

  function filter() {
    var words = (q.value || "").trim().toLowerCase().split(/\s+/).filter(Boolean), shown = 0;
    $$("tr", tb).forEach(function (r) {
      var ok = (!vendor || r.getAttribute("data-v") === vendor) && words.every(function (w) { return r.getAttribute("data-q").indexOf(w) >= 0; });
      r.hidden = !ok; if (ok) shown++;
    });
    n.textContent = shown + (lang === "en" ? " models" : " 个");
  }
  $$(".pr-chips button").forEach(function (b) {
    b.addEventListener("click", function () {
      vendor = b.getAttribute("data-v");
      $$(".pr-chips button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      filter();
    });
  });
  q.addEventListener("input", filter);

  $$("th[data-sort]", t).forEach(function (th) {
    th.tabIndex = 0;
    var go = function () {
      var k = th.getAttribute("data-sort"), asc = th.getAttribute("aria-sort") !== "ascending";
      if (th.getAttribute("aria-sort") === "none") asc = k !== "date";   /* 价格、上下文默认从小到大，日期默认新的在前 */
      $$("th[data-sort]", t).forEach(function (x) { x.setAttribute("aria-sort", "none"); });
      th.setAttribute("aria-sort", asc ? "ascending" : "descending");
      var rows = $$("tr", tb).sort(function (a, b) {
        var x = a.getAttribute("data-" + k), y = b.getAttribute("data-" + k);
        var c = k === "date" ? x.localeCompare(y) : (+x) - (+y);
        return asc ? c : -c;
      });
      rows.forEach(function (r) { tb.appendChild(r); });
    };
    th.addEventListener("click", go);
    th.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });

  /* 发布时没取到：现取 */
  if (!tb.children.length) {
    fetch("https://openrouter.ai/api/v1/models").then(function (r) { return r.json(); }).then(function (j) {
      var rows = (j.data || []).map(function (m) {
        var v = String(m.id).split("/")[0], pin = +((m.pricing || {}).prompt), pout = +((m.pricing || {}).completion);
        var outs = (m.architecture && m.architecture.output_modalities) || ["text"];
        if (!VENDORS[v] || m.id.indexOf(":") >= 0 || !(pin > 0) || !(pout > 0) || outs.length !== 1 || outs[0] !== "text") return null;
        return { id: m.id, v: v, name: String(m.name || m.id).replace(/^[^:]+:\s*/, ""), date: m.created ? new Date(m.created * 1000).toISOString().slice(0, 10) : "", inp: pin * 1e6, out: pout * 1e6, ctx: m.context_length || 0 };
      }).filter(Boolean).sort(function (a, b) { return b.date.localeCompare(a.date); });
      tb.innerHTML = rows.map(function (m) {
        return '<tr data-v="' + esc(m.v) + '" data-q="' + esc((m.name + " " + m.id + " " + VENDORS[m.v]).toLowerCase()) + '" data-in="' + m.inp + '" data-out="' + m.out + '" data-ctx="' + m.ctx + '" data-date="' + esc(m.date) + '">' +
          '<td class="pr-name"><b>' + esc(m.name) + "</b><small>" + esc(m.id) + "</small></td><td>" + esc(VENDORS[m.v]) + '</td><td class="num">' + usd(m.inp) + '</td><td class="num">' + usd(m.out) +
          '</td><td class="num pr-ctx">' + ctx(m.ctx) + '</td><td class="num pr-date">' + esc(m.date) + "</td></tr>";
      }).join("");
      empty.hidden = rows.length > 0;
      if (!rows.length) empty.textContent = lang === "en" ? "Prices are unavailable right now." : "暂时取不到价格。";
      filter();
    }).catch(function () { empty.textContent = lang === "en" ? "Prices are unavailable right now." : "暂时取不到价格。"; });
  } else filter();
})();
