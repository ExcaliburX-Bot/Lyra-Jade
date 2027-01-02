/* 边做边学 · 课程页的闯关：每一关三颗星，都对应真实的学习行为，记在读者自己的浏览器里（localStorage「lj-read」，和边做边学共用）。
   r:<slug> 读完：过关卡进入屏幕（读到课末尾）
   q:<slug> 自测全对：页里每道自测题都答对过
   p:<slug> 练手打卡：在练手框里点“我做完了”（读者自报）
   另外记下最近在学的课（「lj-last」），总览页用它显示“继续上次”。不上传任何东西。 */
(function () {
  var bar = document.querySelector(".qbar[data-quest]"), end = document.querySelector(".qend[data-qend]");
  if (!bar && !end) return;
  var slug = (bar || end).getAttribute(bar ? "data-quest" : "data-qend");
  var KEY = "lj-read", read = {}, list = [];
  var rm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  try { list = JSON.parse(localStorage.getItem(KEY)) || []; list.forEach(function (k) { read[k] = 1; }); } catch (e) {}
  try { localStorage.setItem("lj-last", JSON.stringify({ slug: slug, t: Date.now() })); } catch (e) {}
  var EN = document.documentElement.lang === "en";
  var NAME = EN ? { r: "Read this lesson", q: "Quiz all correct", p: "Practice done" } : { r: "读完这一课", q: "自测全对", p: "练手打卡" };
  function has(s) { return !!read[s + ":" + slug]; }
  function save(s) {
    var k = s + ":" + slug; if (read[k]) return false;
    read[k] = 1; list.push(k);
    try { localStorage.setItem(KEY, JSON.stringify(list.slice(-800))); } catch (e) {}
    return true;
  }
  function count() { return ["r", "q", "p"].filter(has).length; }

  /* 获星提示：屏幕下方一条小提示，读屏会念出来 */
  var toast = document.createElement("div");
  toast.className = "qtoast"; toast.setAttribute("role", "status"); toast.setAttribute("aria-live", "polite");
  document.body.appendChild(toast);
  var tt = 0;
  function say(s) {
    var n = count();
    toast.innerHTML = '<i aria-hidden="true">★</i><b>+1 ' + NAME[s] + "</b><span>" + (EN ? "This level: " + n + " / 3 stars" + (n === 3 ? ". All stars!" : "") : "这一关 " + n + " / 3 颗星" + (n === 3 ? "，满星！" : "")) + "</span>";
    toast.classList.remove("on"); void toast.offsetWidth; toast.classList.add("on");
    clearTimeout(tt); tt = setTimeout(function () { toast.classList.remove("on"); }, 2600);
  }
  function earn(s) { if (save(s)) { paint(s); say(s); } }

  function paint(just) {
    var n = count();
    document.querySelectorAll("[data-stars] [data-s], .qend-stars [data-s]").forEach(function (el) {
      var s = el.getAttribute("data-s"), on = has(s);
      el.classList.toggle("on", on);
      if (on && s === just && !rm) { el.classList.remove("pop"); void el.offsetWidth; el.classList.add("pop"); }
    });
    if (bar) bar.querySelectorAll(".qbar-dots li[data-ref]").forEach(function (li) { li.classList.toggle("done", !!read["r:" + li.getAttribute("data-ref").slice(2)]); });
    if (end) {
      end.classList.toggle("passed", has("r"));
      end.classList.toggle("perfect", n === 3);
      var h = end.querySelector("[data-qend-h]");
      if (h && has("r")) {
        var last = end.classList.contains("qend-last");
        h.textContent = EN ? (n === 3 ? (last ? "Perfect clear! You finished the whole series" : "Level cleared with all stars!") : (last ? "Main track cleared! " : "Level cleared! ") + (3 - n) + " more star" + (3 - n === 1 ? "" : "s") + " for a perfect score") : (n === 3 ? (last ? "满星通关！这套课全部拿下" : "满星过关！") : (last ? "主线通关！" : "过关！") + "还差 " + (3 - n) + " 颗星就满星");
      }
    }
    if (prac) prac.classList.toggle("done", has("p"));
  }

  /* 练手框（标题里带「练手」的要点框）：加一个“我做完了”打卡按钮 */
  var prac = null;
  document.querySelectorAll(".callout.co-takeaway").forEach(function (c) {
    var t = c.querySelector(".co-h b");
    if (prac || !t || !/练手|^\s*Practice/i.test(t.textContent)) return;
    prac = c; c.id = c.id || "practice"; c.classList.add("qprac");
    var b = document.createElement("button");
    b.type = "button"; b.className = "qprac-btn";
    b.innerHTML = EN ? '<span class="qprac-a">I did it, check in <i aria-hidden="true">★</i></span><span class="qprac-b">Checked in ✓ practice star earned</span>' : '<span class="qprac-a">我做完了，打卡 <i aria-hidden="true">★</i></span><span class="qprac-b">已打卡 ✓ 拿到练手星</span>';
    b.addEventListener("click", function () { earn("p"); });
    c.appendChild(b);
  });
  if (!prac) document.querySelectorAll("[data-jump-practice]").forEach(function (a) { a.parentNode.textContent = EN ? "No practice task in this lesson" : "这一课没有练手框"; });

  /* 自测：每道题都答对过，就拿自测星 */
  var quizzes = Array.prototype.slice.call(document.querySelectorAll(".quiz"));
  if (quizzes.length) {
    quizzes[0].id = quizzes[0].id || "quiz-start";
    quizzes.forEach(function (q) { q.addEventListener("click", function () { setTimeout(function () { if (quizzes.every(function (x) { return x.classList.contains("done"); })) earn("q"); }, 0); }); });
  } else document.querySelectorAll("[data-jump-quiz]").forEach(function (a) { a.parentNode.textContent = EN ? "No quiz in this lesson" : "这一课没有自测题"; });

  /* 读完：过关卡进入屏幕 */
  if (end && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { earn("r"); io.disconnect(); } }); }, { threshold: 0.35 });
    io.observe(end);
  } else if (end) earn("r");

  paint();
})();
