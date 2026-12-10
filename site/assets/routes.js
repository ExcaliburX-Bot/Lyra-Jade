/* 学用路线：按读者浏览器里记下的「打开过的文章和灵感」（localStorage「lj-read」，app.js 写入）给路线打勾、算进度 */
(function () {
  var read = {};
  try { (JSON.parse(localStorage.getItem("lj-read")) || []).forEach(function (k) { read[k] = 1; }); } catch (e) {}
  function prog(box, refs) {
    var n = refs.filter(function (r) { return read[r]; }).length, m = refs.length;
    var bar = box.querySelector(".rt-bar b"), txt = box.querySelector("[data-prog]");
    if (bar) bar.style.width = Math.round(100 * n / m) + "%";
    if (txt) txt.textContent = n === 0 ? "还没开始" : n === m ? "全部看过 ✓" : "看过 " + n + " / " + m + " 篇";
    return n;
  }
  document.querySelectorAll(".rt-card[data-refs]").forEach(function (c) { prog(c, c.dataset.refs.split(" ")); });
  var page = document.querySelector(".route[data-refs]");
  if (!page) return;
  var refs = page.dataset.refs.split(" "), n = prog(page.querySelector(".rt-go"), refs);
  page.querySelectorAll("li[data-ref]").forEach(function (li) { if (read[li.dataset.ref]) li.classList.add("read"); });
  var btn = page.querySelector("[data-next]");
  if (!btn || n === 0) return;
  var first = null;
  page.querySelectorAll("li[data-ref]").forEach(function (li) { if (!first && !read[li.dataset.ref]) first = li; });
  if (first) { btn.href = first.querySelector("a").getAttribute("href"); btn.textContent = "接着看第 " + first.querySelector(".rt-n").textContent + " 篇 →"; }
  else btn.textContent = "全部看过了，从头再看 →";
})();
