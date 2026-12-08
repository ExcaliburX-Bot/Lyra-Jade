/* 首页「市场速览」的实时刷新
   - 页面先显示发布时的快照；卡片出现在屏幕上、页面在前台时，每 15 秒向东方财富行情接口取一次（指数、商品、汇率）
   - 比特币走 Coinbase 的实时推送（WebSocket），每秒最多刷新一次显示
   - 哪个接口失败，对应的行就停在快照上；切到别的标签页、卡片滑出屏幕就停，回来再接着刷
   - 价格变动时数字闪一下（读者开了「减少动态效果」就不闪），迷你走势图跟着往后延 */
(function () {
  "use strict";
  var card = document.querySelector(".rc-mk");
  if (!card) return;
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var lang = card.getAttribute("data-lang") || "zh";
  var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var rows = $$("li[data-key]", card);
  /* 没有快照的行：数字是「—」，等实时数据 */
  var st = card.querySelector(".mk-st"), stText = st && st.querySelector("span");
  var POLL = 15000, MAXPTS = 40;

  /* ---------- 小标签切换 ---------- */
  $$(".mk-tabs button", card).forEach(function (b) {
    b.addEventListener("click", function () {
      $$(".mk-tabs button", card).forEach(function (x) { x.setAttribute("aria-selected", String(x === b)); });
      var k = b.getAttribute("data-tab");
      rows.forEach(function (r) { r.hidden = r.getAttribute("data-tab") !== k; });
    });
  });

  /* ---------- 显示 ---------- */
  function fmt(r, v) {
    var dp = +r.getAttribute("data-dp") || 0;
    return (r.getAttribute("data-pre") || "") + v.toLocaleString(lang === "en" ? "en-US" : "zh-CN", { minimumFractionDigits: dp, maximumFractionDigits: dp });
  }
  function path(xs) {
    if (xs.length < 2) return "";
    var lo = Math.min.apply(null, xs), hi = Math.max.apply(null, xs), span = hi - lo || 1;
    return xs.map(function (v, i) { return (i ? "L" : "M") + (i * 72 / (xs.length - 1)).toFixed(1) + " " + (20 - (v - lo) / span * 18).toFixed(1); }).join(" ");
  }
  function update(r, price, pct) {
    if (typeof price !== "number" || !isFinite(price)) return;
    var b = r.querySelector(".mk-v b"), em = r.querySelector(".mk-v em");
    var old = b.textContent, txt = fmt(r, price);
    b.textContent = txt;
    if (typeof pct === "number" && isFinite(pct)) {
      em.textContent = (pct > 0 ? "+" : "") + pct.toFixed(2) + "%";
      r.classList.toggle("up", pct > 0); r.classList.toggle("down", pct < 0);
    }
    var pts = (r.getAttribute("data-spark") || "").split(",").filter(Boolean).map(Number);
    if (!pts.length || pts[pts.length - 1] !== price) { pts.push(price); if (pts.length > MAXPTS) pts.shift(); }
    r.setAttribute("data-spark", pts.join(","));
    r.querySelector(".mk-s path").setAttribute("d", path(pts));
    r.classList.add("live");
    if (old !== txt && !still) { r.classList.remove("flash"); void r.offsetWidth; r.classList.add("flash"); }
  }
  function mark(live) {
    if (!st) return;
    st.classList.toggle("on", live);
    var d = new Date(), p = function (n) { return (n < 10 ? "0" : "") + n; };
    stText.textContent = live ? st.getAttribute("data-live") + " · " + p(d.getHours()) + ":" + p(d.getMinutes()) + ":" + p(d.getSeconds()) : stText.textContent;
  }

  /* ---------- 东方财富：指数、商品、汇率（轮询）---------- */
  var emRows = rows.filter(function (r) { return r.getAttribute("data-em"); });
  var secids = emRows.map(function (r) { return r.getAttribute("data-em"); }).join(",");
  var timer = null, fails = 0;
  function poll() {
    if (!secids) return;
    var url = "https://push2.eastmoney.com/api/qt/ulist.np/get?fltt=2&fields=f2,f3,f12,f13,f124&secids=" + secids + "&_=" + Date.now();
    var ctl = window.AbortController ? new AbortController() : null;
    var to = setTimeout(function () { if (ctl) ctl.abort(); }, 8000);
    fetch(url, { signal: ctl ? ctl.signal : undefined, cache: "no-store" }).then(function (res) {
      if (!res.ok) throw new Error(res.status);
      return res.json();
    }).then(function (j) {
      clearTimeout(to);
      var list = (j && j.data && j.data.diff) || [];
      list.forEach(function (d) {
        var id = d.f13 + "." + d.f12;
        emRows.forEach(function (r) { if (r.getAttribute("data-em") === id) update(r, d.f2, d.f3); });
      });
      if (list.length) { fails = 0; mark(true); }
    }).catch(function () {
      clearTimeout(to);
      if (++fails >= 3) {   /* 连续失败三次就停，停在快照上；连快照都没有就说明取不到 */
        stop();
        if (st && !st.classList.contains("on") && !rows.some(function (r) { return r.classList.contains("live") || r.getAttribute("data-spark"); })) stText.textContent = st.getAttribute("data-fail");
      }
    });
  }
  function start() { if (timer || fails >= 3) return; poll(); timer = setInterval(poll, POLL); }
  function stop() { clearInterval(timer); timer = null; }

  /* ---------- Coinbase：比特币实时推送 ---------- */
  var ws = null, wsRows = rows.filter(function (r) { return r.getAttribute("data-live"); }), wsLast = 0, wsTries = 0;
  function wsOpen() {
    if (ws || !wsRows.length || !window.WebSocket || wsTries >= 3) return;
    wsTries++;
    try { ws = new WebSocket("wss://ws-feed.exchange.coinbase.com"); } catch (e) { ws = null; return; }
    ws.onopen = function () { ws.send(JSON.stringify({ type: "subscribe", product_ids: wsRows.map(function (r) { return r.getAttribute("data-live"); }), channels: ["ticker"] })); };
    ws.onmessage = function (e) {
      var m; try { m = JSON.parse(e.data); } catch (_) { return; }
      if (m.type !== "ticker" || Date.now() - wsLast < 1000) return;
      wsLast = Date.now(); wsTries = 0;
      var price = +m.price, open = +m.open_24h;
      wsRows.forEach(function (r) { if (r.getAttribute("data-live") === m.product_id) update(r, price, open ? (price / open - 1) * 100 : null); });
      mark(true);
    };
    ws.onclose = function () { ws = null; };
    ws.onerror = function () { try { ws.close(); } catch (_) {} ws = null; };
  }
  function wsClose() { if (ws) { try { ws.close(); } catch (_) {} ws = null; } }

  /* ---------- 没有快照走势的行：第一次刷新时补一次当天的分时，迷你走势图才有形状 ---------- */
  var seeded = false;
  function seed() {
    if (seeded) return; seeded = true;
    rows.forEach(function (r) {
      if (r.getAttribute("data-spark")) return;
      var em = r.getAttribute("data-em"), live = r.getAttribute("data-live");
      var url = em ? "https://push2his.eastmoney.com/api/qt/stock/trends2/get?fields1=f1,f2&fields2=f51,f53&ndays=1&iscr=0&secid=" + em
        : live ? "https://api.exchange.coinbase.com/products/" + live + "/candles?granularity=900" : "";
      if (!url) return;
      fetch(url).then(function (res) { return res.json(); }).then(function (j) {
        var xs = em ? ((j.data && j.data.trends) || []).map(function (t) { return +String(t).split(",")[1]; })
          : (Array.isArray(j) ? j.slice(0, 96).reverse().map(function (c) { return +c[4]; }) : []);
        xs = xs.filter(function (v) { return isFinite(v) && v > 0; });
        if (xs.length < 2) return;
        var step = Math.max(1, Math.ceil(xs.length / MAXPTS)), pts = [];
        for (var i = 0; i < xs.length; i += step) pts.push(xs[i]);
        if (pts[pts.length - 1] !== xs[xs.length - 1]) pts.push(xs[xs.length - 1]);
        var cur = (r.getAttribute("data-spark") || "").split(",").filter(Boolean).map(Number);   /* 已经来了的实时点接在后面 */
        pts = pts.concat(cur).slice(-MAXPTS);
        r.setAttribute("data-spark", pts.join(","));
        r.querySelector(".mk-s path").setAttribute("d", path(pts));
      }).catch(function () {});
    });
  }

  /* ---------- 只在看得见的时候刷新 ---------- */
  var onScreen = false;
  function sync() {
    var go = onScreen && document.visibilityState === "visible";
    if (go) { seed(); start(); wsOpen(); } else { stop(); wsClose(); }
  }
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { onScreen = es[0].isIntersecting; sync(); }, { rootMargin: "200px" }).observe(card);
  } else { onScreen = true; sync(); }
  document.addEventListener("visibilitychange", sync);
})();
