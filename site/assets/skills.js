/* 技能树：点一片叶子看它会做什么、先会什么、再学什么；点“你想做什么”排出一条路。
   状态和边做边学共用 localStorage「lj-read」：k:<编号> = 读者自己说会了，q:<课> = 自测全对（quest.js 写入）。 */
(function () {
  var box = document.querySelector("[data-sk]"); if (!box) return;
  var KEY = "lj-read", EN = document.documentElement.lang === "en", S = [], by = {}, read = {};
  try { S = JSON.parse(box.querySelector("[data-sk-data]").textContent); } catch (e) { return; }
  S.forEach(function (s) { by[s.id] = s; });
  var T = EN ? { first: "Learn first", then: "Leads to", none: "Nothing. You can start here.", know: "I know this", undo: "Undo", open: "Open the lesson", openX: "Open the resource", openP: "Read the paper guide", min: function (m) { return "about " + m + " min"; }, read: "You've read this lesson. Take the quiz to light it up.", pass: "You got every quiz question right.",
      close: "Close", route: function (n) { return n ? n + " step" + (n === 1 ? "" : "s") + " to go" : "You know all of these"; }, next: "Next", done: "Known", coi: "By Anthropic", st: { todo: "not yet", ready: "ready to learn", know: "known", pass: "quiz passed" }, res: "Resource: " }
    : { first: "先会这个", then: "接着可以学", none: "不用先学别的，可以从这里开始。", know: "我会了", undo: "取消", open: "去上这一课", openX: "打开资料", openP: "看论文精读", min: function (m) { return "约 " + m + " 分钟"; }, read: "这一课你读完了，做完自测就会点亮。", pass: "自测全对，已经点亮。",
      close: "收起", route: function (n) { return n ? "还差 " + n + " 步" : "这条路你都会了"; }, next: "下一步", done: "会了", coi: "Anthropic 出品", st: { todo: "还没学", ready: "可以学了", know: "我会了", pass: "自测通过" }, res: "资料：" };
  var tree = box.querySelector("[data-sk-tree]"), want = box.querySelector("[data-sk-want]"), leaves = {}, cur = null, goal = null;
  box.querySelectorAll(".sk-leaf").forEach(function (a) { leaves[a.dataset.id] = a; });

  function load() { read = {}; try { (JSON.parse(localStorage.getItem(KEY)) || []).forEach(function (k) { read[k] = 1; }); } catch (e) {} }
  function mark(id, on) {
    var k = "k:" + id, l = []; try { l = JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) {}
    l = l.filter(function (x) { return x !== k; }); if (on) l.push(k);
    if (on) read[k] = 1; else delete read[k];
    try { localStorage.setItem(KEY, JSON.stringify(l.slice(-800))); } catch (e) {}
  }
  function passed(s) { return !!(s.slug && read["q:" + s.slug]); }
  function have(id) { var s = by[id]; return passed(s) || !!read["k:" + id]; }
  function state(s) { return passed(s) ? "pass" : read["k:" + s.id] ? "know" : s.pre.every(have) ? "ready" : "todo"; }
  function path(id) { var out = [], seen = {}; (function go(k) { if (seen[k]) return; seen[k] = 1; by[k].pre.forEach(go); out.push(k); })(id); return out; }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function link(s, cls) { var a = el("a", cls, s.slug ? T.open : s.ext ? T.openX + " ↗" : T.openP); a.href = s.href; if (s.ext) { a.target = "_blank"; a.rel = "noopener"; } return a; }

  function paint() {
    var n = 0, route = goal ? path(goal) : null, near = cur ? by[cur].pre.concat(S.filter(function (x) { return x.pre.indexOf(cur) >= 0; }).map(function (x) { return x.id; })) : null;
    S.forEach(function (s) {
      var a = leaves[s.id], st = state(s); if (!a) return;
      if (st === "know" || st === "pass") n++;
      a.className = "sk-leaf " + st + (cur === s.id ? " cur" : "") + ((route && route.indexOf(s.id) < 0) || (near && cur !== s.id && near.indexOf(s.id) < 0) ? " dim" : "");
      var d = tree.querySelector('[data-dot="' + s.id + '"]'); if (d) d.className = st;
      a.setAttribute("aria-label", s.t + (EN ? ", " : "，") + T.st[st]);
      a.setAttribute("aria-expanded", cur === s.id ? "true" : "false");
    });
    box.querySelector("[data-sk-n]").textContent = n;
    box.querySelector("[data-sk-bar]").style.width = Math.round(100 * n / S.length) + "%";
    box.querySelectorAll("[data-sk-g]").forEach(function (e) { var l = S.filter(function (s) { return s.g === e.dataset.skG; }); e.textContent = l.filter(function (s) { return have(s.id); }).length + "/" + l.length; });
    if (want) want.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.to === goal ? "true" : "false"); });
    draw();
  }

  /* 连线：先会的 → 后学的。选中一片叶子时画它前后的线；选了想做的事就画整条路 */
  function draw() {
    var old = tree.querySelector(".sk-lines"); if (old) old.remove();
    var E = [];
    if (goal) path(goal).forEach(function (k) { by[k].pre.forEach(function (p) { E.push([p, k]); }); });
    else if (cur) { by[cur].pre.forEach(function (p) { E.push([p, cur]); }); S.forEach(function (s) { if (s.pre.indexOf(cur) >= 0) E.push([cur, s.id]); }); }
    if (!E.length || matchMedia("(max-width:760px)").matches) return;   // 手机上叶子挤，线会压字，看说明里的“先会这个”就行
    var NS = "http://www.w3.org/2000/svg", svg = document.createElementNS(NS, "svg"), b = tree.getBoundingClientRect();
    svg.setAttribute("class", "sk-lines"); svg.setAttribute("aria-hidden", "true"); svg.setAttribute("width", b.width); svg.setAttribute("height", b.height);
    function dot(id) { var r = leaves[id].querySelector("i").getBoundingClientRect(); return [r.left + r.width / 2 - b.left, r.top + r.height / 2 - b.top]; }
    E.forEach(function (e) {
      var p = dot(e[0]), q = dot(e[1]), same = Math.abs(p[1] - q[1]) < 4, my = (p[1] + q[1]) / 2, d = document.createElementNS(NS, "path");
      d.setAttribute("d", same ? "M" + p + " C" + p[0] + " " + (p[1] - 26) + " " + q[0] + " " + (q[1] - 26) + " " + q : "M" + p + " C" + p[0] + " " + my + " " + q[0] + " " + my + " " + q);
      if (have(e[0])) d.setAttribute("class", "lit"); svg.appendChild(d);
    });
    tree.insertBefore(svg, tree.firstChild);
  }

  var panel = el("div", "sk-panel"); panel.setAttribute("role", "region");
  function chips(title, ids, none) {
    var p = el("div", "sk-rel"); p.appendChild(el("b", "", title));
    if (!ids.length) { p.appendChild(el("span", "", none)); return p; }
    ids.forEach(function (id) { var b = el("button", "sk-mini " + state(by[id]), by[id].t); b.type = "button"; b.addEventListener("click", function () { open(id, true); }); p.appendChild(b); });
    return p;
  }
  function knowBtn(s, after) {
    var on = !!read["k:" + s.id], b = el("button", "sk-know" + (on ? " on" : ""), on ? "✓ " + T.know + " · " + T.undo : T.know); b.type = "button";
    b.addEventListener("click", function () { mark(s.id, !on); after(); }); return b;
  }
  function closeBtn() { var x = el("button", "sk-x", T.close); x.type = "button"; x.addEventListener("click", function () { var back = cur && leaves[cur]; cur = goal = null; drop(); paint(); if (back) back.focus({ preventScroll: true }); }); return x; }

  /* 说明就放在点的那片叶子那一行的下面 */
  var row = el("li", "sk-slot");
  function slot(a) {
    var br = a.closest(".sk-branch"), li = a.parentNode; row.remove(); toggle(br, true);
    var top = li.offsetTop, last = li; while (last.nextElementSibling && last.nextElementSibling.offsetTop === top) last = last.nextElementSibling;
    row.appendChild(panel); last.after(row);
  }
  function drop() { panel.remove(); row.remove(); }
  /* 手机上每根枝先收成一排小叶子，点一下才展开（电脑上一直是展开的） */
  function toggle(br, on) { br.classList.toggle("open", on); br.querySelector(".sk-more").setAttribute("aria-expanded", on ? "true" : "false"); }
  tree.querySelectorAll(".sk-branch").forEach(function (br) {
    var b = el("button", "sk-more"); b.type = "button"; b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-label", (EN ? "Show skills: " : "展开：") + br.querySelector(".sk-bud b").textContent);
    br.querySelectorAll(".sk-leaf").forEach(function (a) { var i = el("i"); i.dataset.dot = a.dataset.id; b.appendChild(i); });
    b.addEventListener("click", function () { var on = !br.classList.contains("open"); toggle(br, on); if (!on && cur && br.contains(leaves[cur])) { cur = null; drop(); paint(); } });
    br.insertBefore(b, br.querySelector("ul"));
  });
  box.classList.add("js");

  function showSkill() {
    var s = by[cur]; panel.textContent = ""; panel.className = "sk-panel"; panel.setAttribute("aria-label", s.t);
    panel.appendChild(closeBtn()); panel.appendChild(el("h3", "", s.can));
    var m = el("p", "sk-meta"); m.textContent = s.slug ? T.min(s.min) : T.res + s.src;
    if (s.coi) m.appendChild(el("span", "lr-coi", T.coi)); panel.appendChild(m);
    if (passed(s)) panel.appendChild(el("p", "sk-tip", T.pass)); else if (s.slug && read["r:" + s.slug]) panel.appendChild(el("p", "sk-tip", T.read));
    panel.appendChild(chips(T.first, s.pre, T.none));
    var nx = S.filter(function (x) { return x.pre.indexOf(s.id) >= 0; }).map(function (x) { return x.id; }); if (nx.length) panel.appendChild(chips(T.then, nx));
    var act = el("div", "sk-act"); act.appendChild(link(s, "lr-next")); if (!passed(s)) act.appendChild(knowBtn(s, refresh)); panel.appendChild(act);
    slot(leaves[s.id]);
  }
  function showRoute() {
    var ids = path(goal), left = ids.filter(function (k) { return !have(k); }), first = left[0];
    panel.textContent = ""; panel.className = "sk-panel sk-route"; panel.setAttribute("aria-label", by[goal].t);
    panel.appendChild(closeBtn()); panel.appendChild(el("h3", "", T.route(left.length)));
    var ol = el("ol");
    ids.forEach(function (k) { var s = by[k], li = el("li", have(k) ? "have" : k === first ? "next" : ""), d = el("div");
      d.appendChild(el("b", "", s.t)); d.appendChild(el("span", "", s.can)); li.appendChild(d);
      var act = el("div", "sk-act"); if (k === first) act.appendChild(link(s, "lr-next")); if (passed(s)) act.appendChild(el("em", "", "✓ " + T.done)); else act.appendChild(knowBtn(s, refresh)); li.appendChild(act); ol.appendChild(li); });
    panel.appendChild(ol); want.appendChild(panel);
  }
  function refresh() { var f = document.activeElement, i = f ? Array.prototype.indexOf.call(panel.querySelectorAll("button"), f) : -1;
    if (goal) showRoute(); else if (cur) showSkill(); paint();
    if (i >= 0) { var b = panel.querySelectorAll("button")[i]; if (b) b.focus({ preventScroll: true }); } }
  function open(id, scroll) { goal = null; cur = id; showSkill(); paint();
    if (scroll) { leaves[id].focus({ preventScroll: true }); leaves[id].scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); } }

  tree.addEventListener("click", function (e) {
    var a = e.target.closest(".sk-leaf"); if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); if (cur === a.dataset.id) { cur = null; drop(); paint(); } else open(a.dataset.id);
  });
  Object.keys(leaves).forEach(function (k) { var a = leaves[k]; a.setAttribute("role", "button"); a.addEventListener("keydown", function (e) { if (e.key === " ") { e.preventDefault(); a.click(); } }); });
  if (want) { want.hidden = false; want.addEventListener("click", function (e) { var b = e.target.closest("[data-to]"); if (!b) return;
    cur = null; drop(); if (goal === b.dataset.to) { goal = null; drop(); } else { goal = b.dataset.to; showRoute(); } paint(); }); }
  var rt = 0; window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(draw, 120); });
  window.addEventListener("pageshow", function (e) { if (e.persisted) { load(); refresh(); } });
  window.addEventListener("storage", function (e) { if (e.key === KEY) { load(); refresh(); } });
  load(); paint();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
})();
