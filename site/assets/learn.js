/* 边做边学：按读者浏览器里记下的「打开过的文章和资料」（localStorage「lj-read」）打勾、算进度。
   站内文章由 app.js 在打开时写入；外部资料在这里点开时写入 u:<编号> */
(function () {
  var KEY = "lj-read", read = {}, list = [];
  try { list = JSON.parse(localStorage.getItem(KEY)) || []; list.forEach(function (k) { read[k] = 1; }); } catch (e) {}
  function save(k) {
    if (read[k]) return; read[k] = 1; list.push(k);
    try { localStorage.setItem(KEY, JSON.stringify(list.slice(-800))); } catch (e) {}
  }
  function prog(box, refs) {
    var n = refs.filter(function (r) { return read[r]; }).length, m = refs.length;
    var bar = box && box.querySelector(".lr-bar b"), txt = box && box.querySelector("[data-prog]");
    if (bar) bar.style.width = Math.round(100 * n / m) + "%";
    if (txt) txt.textContent = n === 0 ? "还没开始" : n === m ? "全部看过 ✓" : "学过 " + n + " / " + m + " 项";
    return n;
  }
  document.querySelectorAll(".lr-card[data-refs]").forEach(function (c) { prog(c, c.dataset.refs.split(" ")); });
  /* 总览页的方向目录：一个方向全部学过就打勾，学了一部分就标个点 */
  document.querySelectorAll(".lr-toc a[data-refs]").forEach(function (a) {
    var r = a.dataset.refs.split(" "), n = r.filter(function (k) { return read[k]; }).length;
    a.classList.toggle("done", n > 0 && n === r.length); a.classList.toggle("doing", n > 0 && n < r.length);
  });
  var page = document.querySelector(".learn[data-refs]");
  if (!page) return;
  var refs = page.dataset.refs.split(" "), go = page.querySelector(".lr-go");
  function paint() {
    var n = prog(go, refs);
    page.querySelectorAll("li[data-ref]").forEach(function (li) { li.classList.toggle("read", !!read[li.dataset.ref]); });
    var btn = page.querySelector("[data-next]");
    if (!btn || n === 0) return;
    var first = null;
    page.querySelectorAll("li[data-ref]").forEach(function (li) { if (!first && !read[li.dataset.ref]) first = li; });
    if (first) {
      var a = first.querySelector("a");
      btn.href = a.getAttribute("href");
      if (a.target) { btn.target = "_blank"; btn.rel = "noopener"; } else { btn.removeAttribute("target"); }
      btn.textContent = "接着学第 " + first.querySelector(".lr-n").textContent + " 项 →";
    } else btn.textContent = "全部看过了，从头再看 →";
  }
  page.querySelectorAll("li[data-ref] a").forEach(function (a) {
    a.addEventListener("click", function () { var k = a.parentNode.dataset.ref; if (k && k.indexOf("u:") === 0) { save(k); setTimeout(paint, 0); } });
  });
  var nb = page.querySelector("[data-next]");
  if (nb) nb.addEventListener("click", function () {
    page.querySelectorAll("li[data-ref] a").forEach(function (a) { if (a.getAttribute("href") === nb.getAttribute("href") && a.target) save(a.parentNode.dataset.ref); });
    setTimeout(paint, 0);
  });
  paint();
})();
