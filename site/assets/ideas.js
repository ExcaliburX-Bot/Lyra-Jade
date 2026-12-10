/* 灵感引擎的前端交互（列表页 ideas.html 和详情页 i/<id>.html 共用）：
   1）视频封面：滚到露出 35% 以上才播放，滑出去就暂停；读者开了「减少动态效果」或省流量模式就只显示首帧
   2）列表页：搜索、跳转条跟随、点卡片先弹速览（可以上一件 / 下一件，再决定进不进详情）
   3）详情页：视频可以打开声音 */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var still = (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) || (navigator.connection && navigator.connection.saveData);
  var BAND = { now: "上手就能用", soon: "正在路上", far: "远处的信号" };
  var KIND = { tool: "工具", skill: "Skill", product: "产品", research: "研究" };
  var DATA = (window.SITE_DATA && window.SITE_DATA.ideas) || [];
  var BASE = window.SITE_BASE || "./";

  /* ---------- 1. 视频 ---------- */
  var io = !still && "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var v = e.target;
      if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      else v.pause();
    });
  }, { threshold: 0.35 }) : null;
  function watch(root) {
    $$("video[data-auto]", root).forEach(function (v) {
      if (still) { v.removeAttribute("autoplay"); v.pause(); v.preload = "none"; return; }
      if (io) io.observe(v);
    });
  }
  watch(document);

  /* 详情页：打开 / 关闭声音（浏览器只允许静音自动播放，出声要读者点一下） */
  $$("[data-sound]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var v = b.closest("figure").querySelector("video");
      if (!v) return;
      v.muted = !v.muted;
      if (!v.muted) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      b.textContent = v.muted ? "打开声音" : "关闭声音";
      b.setAttribute("aria-pressed", String(!v.muted));
    });
  });

  var list = $(".ib");
  if (!list) return;

  /* ---------- 2a. 搜索 ---------- */
  var q = $("#ideaQ"), nEl = $("#ideaN"), empty = $("#ideaEmpty");
  function filter() {
    var words = (q.value || "").trim().toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;
    $$(".ib-band").forEach(function (sec) {
      var n = 0;
      $$(".ic", sec).forEach(function (c) {
        var ok = !words.length || words.every(function (w) { return (c.dataset.q || "").indexOf(w) >= 0; });
        c.hidden = !ok; if (ok) n++;
      });
      sec.hidden = !n; shown += n;
    });
    var today = $(".ib-today"); if (today) today.hidden = !!words.length;
    nEl.textContent = words.length ? shown + " 件" : "";
    empty.hidden = !words.length || shown > 0;
  }
  if (q) { q.addEventListener("input", filter); }

  /* ---------- 2b. 跳转条：标出现在看到哪一段 ---------- */
  if ("IntersectionObserver" in window) {
    var marks = {};
    $$(".ib-jump a").forEach(function (a) { marks[a.getAttribute("href").slice(1)] = a; });
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { $$(".ib-jump a").forEach(function (a) { a.classList.remove("on"); }); var m = marks[e.target.id]; if (m) m.classList.add("on"); } });
    }, { rootMargin: "-45% 0px -50% 0px" });
    $$(".ib-band").forEach(function (s) { so.observe(s); });
  }

  /* ---------- 2c. 速览弹窗 ---------- */
  var scrim = $("#iqScrim"), box = $("#iq"), order = [], cur = -1, opener = null;
  var byId = {}; DATA.forEach(function (d) { byId[d.id] = d; });
  function visibleIds() {
    var seen = {}, ids = [];
    $$(".ib-band .ic").forEach(function (c) { if (!c.hidden && !seen[c.dataset.idea]) { seen[c.dataset.idea] = 1; ids.push(c.dataset.idea); } });
    return ids;
  }
  function paint() {
    var d = byId[order[cur]]; if (!d) return;
    var card = $('.ic[data-idea="' + d.id + '"]');
    var media = card ? card.querySelector(".ic-m").cloneNode(true) : null;
    var url = BASE + "i/" + d.id + ".html";
    box.innerHTML = '<button class="iq-x" data-iq="close" aria-label="关闭"><svg class="i"><use href="#i-x"/></svg></button><div class="iq-media"></div>' +
      '<div class="iq-b"><span class="muted" style="font-size:12.5px">' + esc(BAND[d.band]) + " · " + esc(KIND[d.kind] || "") + (d.start ? " · " + esc(d.start) : "") + (d.gap ? " · 还差：" + esc(d.gap) : "") + "</span>" +
      '<h3 id="iqT">' + esc(d.title) + "</h3>" +
      '<dl class="iq-flip"><dt>以前</dt><dd><s>' + esc(d.before) + "</s></dd><dt>现在</dt><dd>" + esc(d.after) + "</dd></dl>" +
      '<p class="lede">' + esc(d.summary) + "</p>" +
      '<div class="iq-meta">' + esc(d.who) + (d.role ? "，" + esc(d.role) : "") + " · " + esc(d.src) + (d.n ? " · " + d.n + " 个数字已对照原文" : "") + "</div>" +
      '<div class="iq-row"><a class="iq-go" href="' + url + '">看完整解读</a>' +
      '<span class="iq-nav"><button data-iq="prev" aria-label="上一件"' + (cur <= 0 ? " disabled" : "") + '><svg class="i"><use href="#i-chev-l"/></svg></button>' +
      '<button data-iq="next" aria-label="下一件"' + (cur >= order.length - 1 ? " disabled" : "") + '><svg class="i"><use href="#i-chev-r"/></svg></button></span></div></div>';
    if (media) {
      media.style.aspectRatio = "16/10";
      $$(".ic-band,.ic-st", media).forEach(function (x) { x.remove(); });
      $(".iq-media", box).appendChild(media);
      watch(media);
    }
  }
  function open(id, from) {
    order = visibleIds(); cur = order.indexOf(id);
    if (cur < 0) { order = [id]; cur = 0; }
    opener = from || null;
    paint(); scrim.hidden = false; document.body.style.overflow = "hidden";
    var go = $(".iq-go", box); if (go) go.focus();
  }
  function close() {
    scrim.hidden = true; box.innerHTML = ""; document.body.style.overflow = "";
    if (opener) opener.focus();
  }
  function step(n) { var j = cur + n; if (j < 0 || j >= order.length) return; cur = j; paint(); }
  document.addEventListener("click", function (e) {
    var c = e.target.closest && e.target.closest(".ib .ic");
    if (c && byId[c.dataset.idea] && !(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button)) { e.preventDefault(); open(c.dataset.idea, c); return; }
    var b = e.target.closest && e.target.closest("[data-iq]");
    if (b) { e.preventDefault(); var k = b.dataset.iq; if (k === "close") close(); else step(k === "prev" ? -1 : 1); return; }
    if (e.target === scrim) close();
  });
  document.addEventListener("keydown", function (e) {
    if (scrim.hidden) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") step(-1);
    else if (e.key === "ArrowRight") step(1);
  });
})();
