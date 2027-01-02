/* 边做边学：按读者浏览器里的记录（localStorage「lj-read」）点亮关卡、算进度和星星。
   a:<slug> 打开过的站内文章（app.js 写入）· u:<编号> 点开过的外部资料（这里写入）
   r: / q: / p:<slug> 课程的三颗星：读完、自测全对、练手打卡（quest.js 写入）· 「lj-last」最近在学的课。
   主线一关算“过了” = 拿到“读完”这颗星；支线一站算“到过” = 点开过。 */
(function () {
  var KEY = "lj-read", read = {}, list = [];
  var rm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  try { list = JSON.parse(localStorage.getItem(KEY)) || []; list.forEach(function (k) { read[k] = 1; }); } catch (e) {}
  function save(k) {
    if (read[k]) return; read[k] = 1; list.push(k);
    try { localStorage.setItem(KEY, JSON.stringify(list.slice(-800))); } catch (e) {}
  }
  var EN = document.documentElement.lang === "en";
  function stars(slug) { return ["r", "q", "p"].filter(function (s) { return read[s + ":" + slug]; }).length; }
  /* 一项算“完成”：课要读完（r:），外部资料和论文精读点开过就算 */
  function done(ref) { return ref.indexOf("a:") === 0 && lessonSet[ref.slice(2)] ? !!read["r:" + ref.slice(2)] : !!read[ref]; }
  var lessonSet = {};
  document.querySelectorAll("[data-lessons]").forEach(function (el) { el.dataset.lessons.split(" ").filter(Boolean).forEach(function (s) { lessonSet[s] = 1; }); });
  document.querySelectorAll(".qm-lv[data-slug]").forEach(function (li) { lessonSet[li.dataset.slug] = 1; });

  function prog(box, refs) {
    var n = refs.filter(done).length, m = refs.length;
    var bar = box && box.querySelector(".lr-bar b"), txt = box && box.querySelector("[data-prog]");
    if (bar) bar.style.width = Math.round(100 * n / m) + "%";
    if (txt) txt.textContent = EN ? (n === 0 ? "Not started" : n === m ? "All done ✓" : n + " / " + m + " done") : (n === 0 ? "还没开始" : n === m ? "全部完成 ✓" : "完成 " + n + " / " + m + " 项");
    return n;
  }

  /* ===== 总览页：新手顺序。课按“读完”算完成，方向页和词典点开过就算；第一个没完成的标“下一步” ===== */
  var start = document.querySelector("[data-start]");
  if (start) {
    var items = [].slice.call(start.querySelectorAll("li[data-ref]"));
    var paintStart = function () {
      var refs = items.map(function (li) { return li.dataset.ref; }), nextSet = false;
      prog(start, refs);
      items.forEach(function (li) { var d = done(li.dataset.ref); li.classList.toggle("done", d); li.classList.toggle("next", !d && !nextSet); if (!d) nextSet = true; });
    };
    start.addEventListener("click", function (e) { var a = e.target.closest("[data-start-ref]"); if (a && a.dataset.startRef.indexOf("s:") === 0) { save(a.dataset.startRef); paintStart(); } });
    paintStart();
  }

  /* ===== 总览页：方向卡片、目录、继续上次 ===== */
  function lessonStats(el) {
    var ls = (el.dataset.lessons || "").split(" ").filter(Boolean);
    var st = ls.reduce(function (s, x) { return s + stars(x); }, 0), passed = ls.filter(function (x) { return read["r:" + x]; }).length;
    return { n: ls.length, st: st, passed: passed, clear: ls.length && passed === ls.length, perfect: ls.length && st === ls.length * 3 };
  }
  document.querySelectorAll(".lr-card[data-refs]").forEach(function (c) {
    prog(c, c.dataset.refs.split(" "));
    var s = lessonStats(c), t = c.querySelector("[data-card-stars]");
    if (t && s.n) t.textContent = "★ " + s.st + "/" + s.n * 3;
    c.classList.toggle("clear", !!s.clear); c.classList.toggle("perfect", !!s.perfect);
  });
  document.querySelectorAll(".lr-toc a[data-refs]").forEach(function (a) {
    var r = a.dataset.refs.split(" "), n = r.filter(done).length, s = lessonStats(a);
    a.classList.toggle("done", s.n ? !!s.clear : n > 0 && n === r.length);
    a.classList.toggle("doing", n > 0 && !a.classList.contains("done"));
    var sm = a.querySelector("small");
    if (sm && s.n && s.st) sm.textContent = sm.textContent.split(" · ★")[0] + " · ★ " + s.st + "/" + s.n * 3;
  });
  var resume = document.querySelector("[data-resume]");
  if (resume) {
    var last = null; try { last = JSON.parse(localStorage.getItem("lj-last")); } catch (e) {}
    var total = Object.keys(lessonSet).reduce(function (s, x) { return s + stars(x); }, 0);
    var card = last && document.querySelector('.lr-toc a[data-lessons~="' + last.slug + '"]');
    if (card) {
      var ls = card.dataset.lessons.split(" "), i = ls.indexOf(last.slug);
      var nextI = read["r:" + last.slug] ? ls.findIndex(function (x) { return !read["r:" + x]; }) : i;
      var title = card.querySelector("span").textContent;
      resume.querySelector("[data-resume-t]").textContent = EN ? (nextI < 0 ? "Main track cleared: " + title : "Pick up where you left off: " + title + " · level " + (nextI + 1)) : (nextI < 0 ? "「" + title + "」主线已通关" : "继续上次：" + title + " · 第 " + (nextI + 1) + " 关");
      resume.querySelector("[data-resume-s]").textContent = EN ? "You have ★ " + total + " star" + (total === 1 ? "" : "s") + (nextI < 0 ? ". Try the side quests, or pick the next path." : "") : "你一共拿到 ★ " + total + " 颗星" + (nextI < 0 ? "，去支线看看精选资料，或者挑下一个方向" : "");
      var go = resume.querySelector("[data-resume-go]");
      go.href = nextI < 0 ? card.getAttribute("href") + "#stages" : "a/" + ls[nextI] + ".html";
      go.textContent = EN ? (nextI < 0 ? "Side quests →" : "Continue →") : (nextI < 0 ? "去支线 →" : "继续闯关 →");
      resume.hidden = false;
    }
  }

  /* ===== 方向页：关卡地图 ===== */
  var page = document.querySelector(".learn[data-refs]");
  if (!page) return;
  var refs = page.dataset.refs.split(" ");
  var paths = Array.prototype.slice.call(page.querySelectorAll("[data-path]"));

  /* 用 SVG 把每条路上的节点连成一条蜿蜒的玉阶，走过的部分点亮 */
  function drawPath(ol) {
    var old = ol.querySelector(".qm-line"); if (old) old.remove();
    var nodes = Array.prototype.slice.call(ol.querySelectorAll(":scope > li > .qm-node, :scope > li > .qm-seal"));
    if (nodes.length < 2) return;
    var box = ol.getBoundingClientRect();
    var pts = nodes.map(function (n) { var r = n.getBoundingClientRect(); return [r.left + r.width / 2 - box.left, r.top + r.height / 2 - box.top]; });
    function d(ps) {
      var s = "M" + ps[0][0] + " " + ps[0][1];
      for (var i = 1; i < ps.length; i++) { var a = ps[i - 1], b = ps[i], my = (a[1] + b[1]) / 2; s += " C" + a[0] + " " + my + " " + b[0] + " " + my + " " + b[0] + " " + b[1]; }
      return s;
    }
    var lis = nodes.map(function (n) { return n.parentNode; });
    var k = 0; while (k < lis.length && lis[k].classList.contains("done")) k++;
    var NS = "http://www.w3.org/2000/svg", svg = document.createElementNS(NS, "svg");
    svg.setAttribute("class", "qm-line"); svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("width", box.width); svg.setAttribute("height", box.height);
    var base = document.createElementNS(NS, "path"); base.setAttribute("d", d(pts)); base.setAttribute("class", "qm-line-base"); svg.appendChild(base);
    if (k > 0) { var lit = document.createElementNS(NS, "path"); lit.setAttribute("d", d(pts.slice(0, Math.min(k + 1, pts.length)))); lit.setAttribute("class", "qm-line-lit"); svg.appendChild(lit); }
    ol.insertBefore(svg, ol.firstChild);
  }

  function paint() {
    var nextLi = null;
    page.querySelectorAll(".qm-lv[data-ref]").forEach(function (li) {
      var ref = li.dataset.ref, ok = done(ref);
      li.classList.toggle("done", ok); li.classList.remove("next");
      if (!ok && !nextLi) nextLi = li;
      if (li.dataset.slug) {
        var n = stars(li.dataset.slug), box = li.querySelector("[data-stars]");
        li.classList.toggle("perfect", n === 3);
        if (box) {
          box.querySelectorAll("i").forEach(function (s, j) { s.classList.toggle("on", !!read[["r", "q", "p"][j] + ":" + li.dataset.slug]); });
          var t = box.querySelector("[data-stars-t]");
          if (t) t.textContent = EN ? (n === 3 ? "All stars" : read["a:" + li.dataset.slug] || n ? n + " / 3 stars" : "Not started") : (n === 3 ? "满星" : read["a:" + li.dataset.slug] || n ? n + " / 3 颗星" : "还没开始");
        }
      }
    });
    if (nextLi) nextLi.classList.add("next");
    /* 通关印章：主线每关都读完就盖上，满星另有标记 */
    page.querySelectorAll("[data-seal]").forEach(function (seal) {
      var lv = Array.prototype.slice.call(seal.parentNode.querySelectorAll(".qm-lv[data-slug]"));
      var clear = lv.length && lv.every(function (li) { return li.classList.contains("done"); });
      var perfect = clear && lv.every(function (li) { return li.classList.contains("perfect"); });
      var was = seal.classList.contains("done");
      seal.classList.toggle("done", !!clear); seal.classList.toggle("perfect", !!perfect);
      if (clear && !was && !rm) seal.classList.add("stamp");
      var st = lv.reduce(function (s, li) { return s + stars(li.dataset.slug); }, 0);
      var t = seal.querySelector("[data-seal-t]"), p = seal.querySelector("[data-seal-p]");
      if (clear && t) t.textContent = EN ? (perfect ? "Perfect clear!" : "Main track cleared!") : (perfect ? "满星通关！" : "主线通关！");
      if (clear && p) p.textContent = EN ? (perfect ? "You have all three stars on every level." : "You have ★ " + st + " / " + lv.length * 3 + ". Finish the quizzes and practice tasks for a perfect clear.") : (perfect ? "每一关的三颗星都拿到了。" : "已拿到 ★ " + st + " / " + lv.length * 3 + "，回头补齐自测和练手就是满星。");
    });
    /* 顶部 HUD */
    var n = refs.filter(done).length, pct = Math.round(100 * n / refs.length);
    var hud = page.querySelector("[data-hud]");
    if (hud) {
      hud.querySelector(".qm-ring-v").setAttribute("stroke-dasharray", pct + " 100");
      hud.querySelector("[data-hud-pct]").textContent = pct + "%";
      var lv = page.querySelectorAll(".qm-lv[data-slug]"), side = page.querySelectorAll(".qm-res");
      var m = hud.querySelector("[data-hud-main]"), s = hud.querySelector("[data-hud-star]"), sd = hud.querySelector("[data-hud-side]");
      if (m) m.textContent = Array.prototype.filter.call(lv, function (li) { return li.classList.contains("done"); }).length;
      if (s) s.textContent = Array.prototype.reduce.call(lv, function (t, li) { return t + stars(li.dataset.slug); }, 0);
      if (sd) sd.textContent = Array.prototype.filter.call(side, function (li) { return li.classList.contains("done"); }).length;
      var btn = hud.querySelector("[data-next]");
      if (btn && n > 0) {
        if (nextLi) {
          var a = nextLi.querySelector(".qm-card");
          btn.href = a.getAttribute("href");
          if (a.target) { btn.target = "_blank"; btn.rel = "noopener"; } else { btn.removeAttribute("target"); btn.removeAttribute("rel"); }
          var nn = nextLi.querySelector(".qm-node b").textContent;
          btn.textContent = EN ? (nextLi.dataset.slug ? "Continue: level " + nn + " →" : "Continue: stop " + nn + " →") : (nextLi.dataset.slug ? "继续闯关：第 " + nn + " 关 →" : "继续：第 " + nn + " 站 →");
        } else { btn.textContent = EN ? "All done. Start over →" : "全部完成，从头再看 →"; btn.href = "#course"; btn.removeAttribute("target"); }
      }
    }
    paths.forEach(drawPath);
  }
  page.querySelectorAll(".qm-lv[data-ref] a").forEach(function (a) {
    a.addEventListener("click", function () { var k = a.closest(".qm-lv").dataset.ref; if (k && k.indexOf("u:") === 0) { save(k); setTimeout(paint, 0); } });
  });
  var nb = page.querySelector("[data-next]");
  if (nb) nb.addEventListener("click", function () {
    if (!nb.target) return;
    page.querySelectorAll(".qm-lv[data-ref] .qm-card").forEach(function (a) { if (a.getAttribute("href") === nb.getAttribute("href")) save(a.closest(".qm-lv").dataset.ref); });
    setTimeout(paint, 0);
  });
  var rt = 0;
  window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { paths.forEach(drawPath); }, 120); });
  window.addEventListener("pageshow", function (e) { if (e.persisted) { try { list = JSON.parse(localStorage.getItem(KEY)) || []; read = {}; list.forEach(function (k) { read[k] = 1; }); } catch (x) {} paint(); } });
  paint();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { paths.forEach(drawPath); });
})();
