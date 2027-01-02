/* 在线课程：学到哪里的勾（localStorage「lj-course」）、总览页筛选、复制发给 AI 的话。读写都包 try，隐私模式下不报错。 */
(function () {
  var KEY = "lj-course", all = {};
  try { all = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(all)); } catch (e) {} }

  var page = document.querySelector("[data-course]");
  if (page) {
    var k = page.dataset.course, boxes = [].slice.call(page.querySelectorAll("[data-plan] input"));
    var paint = function () {
      var next = false;
      boxes.forEach(function (b) { var li = b.closest("li"); li.classList.toggle("done", b.checked); li.classList.toggle("next", !b.checked && !next); if (!b.checked) next = true; });
    };
    boxes.forEach(function (b) {
      b.checked = (all[k] || []).indexOf(+b.dataset.i) >= 0;
      b.addEventListener("change", function () {
        all[k] = boxes.filter(function (x) { return x.checked; }).map(function (x) { return +x.dataset.i; });
        if (!all[k].length) delete all[k];
        save(); paint();
      });
    });
    paint();
  }

  document.querySelectorAll(".cs-card[data-k]").forEach(function (c) {
    var n = (all[c.dataset.k] || []).length, m = +c.dataset.n, go = c.querySelector("[data-go]");
    if (n) { c.classList.add(n >= m ? "clear" : "doing"); go.textContent = n >= m ? "学完了 ✓" : "学到 " + n + " / " + m + "，接着学 →"; }
  });

  document.querySelectorAll(".cs-route li[data-k]").forEach(function (li) {
    var n = (all[li.dataset.k] || []).length; if (n) li.classList.add(n >= +li.dataset.n ? "clear" : "doing");
  });

  var f = document.querySelector("[data-filter]");
  if (f) {
    f.hidden = false;
    f.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      f.querySelectorAll("button").forEach(function (x) { var on = x === b; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on); });
      document.querySelectorAll(".cs-g").forEach(function (g) {
        var any = false;
        g.querySelectorAll(".cs-card").forEach(function (c) { var ok = !b.dataset.f || (" " + c.dataset.tags + " ").indexOf(" " + b.dataset.f + " ") >= 0; c.hidden = !ok; if (ok) any = true; });
        g.hidden = !any;
      });
    });
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-cs-copy]"); if (!b) return;
    var t = b.closest(".say-box").querySelector(".say-t").textContent;
    var show = function (ok) { b.textContent = ok ? "已复制" : "复制失败"; b.classList.toggle("ok", ok); setTimeout(function () { b.textContent = "复制"; b.classList.remove("ok"); }, 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { show(true); }, function () { show(false); }); else show(false);
  });
})();
