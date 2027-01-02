/* =========================================================
   图形组件库 + 文章正文渲染
   同一份代码两处用：
   - build.mjs 在 Node 里调用 renderArticleBody() 生成静态 HTML
   - 浏览器里调用 initFigures() 播放动画、绘制 Canvas
   新增图型：在 FIGS 里加一个函数，在 FIGURE_SPEC 里写清必填字段
   ========================================================= */

import { glyph, GLYPHS, GLYPH_SPEC } from "./glyphs.js";
export { glyph, GLYPHS, GLYPH_SPEC };

export const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
/* 时间线的时间值：数字照用；日期写法换成「天」：2026-11-18、2026-11（当月 1 日）、11/18、11-18（没写年份的，用坐标轴里的年份） */
const MON_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
export const refYear = ax => { const m = `${ax?.from ?? ""} ${ax?.unit ?? ""}`.match(/\b(19|20)\d{2}\b/); return m ? +m[0] : 2001; };
export function timeVal(v, year = 2001) {
  if (typeof v === "number") return v;
  const s = String(v ?? "").trim(); let m;
  const day = (y, mo, d) => Date.UTC(y, mo - 1, d) / 864e5;
  if ((m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/))) return day(+m[1], +m[2], +m[3]);
  if ((m = s.match(/^(\d{4})-(\d{1,2})$/))) return day(+m[1], +m[2], 1);
  if ((m = s.match(/^(\d{1,2})[/-](\d{1,2})$/))) return day(year, +m[1], +m[2]);
  return s !== "" && Number.isFinite(+s) ? +s : NaN;
}
export function timeLabel(v, lang = "zh") {
  const s = String(v ?? "").trim(); let m;
  if ((m = s.match(/^\d{4}-(\d{1,2})-(\d{1,2})$/)) || (m = s.match(/^(\d{1,2})[/-](\d{1,2})$/))) return `${+m[1]}/${+m[2]}`;
  if ((m = s.match(/^(\d{4})-(\d{1,2})$/))) return lang === "en" ? `${MON_EN[+m[2] - 1]} ${m[1]}` : `${m[1]} 年 ${+m[2]} 月`;
  return s;
}
const pct = (v, max) => Math.max(0, Math.min(100, (v / max) * 100)).toFixed(2) + "%";

/* 每种图的必填字段（validate.mjs 用它检查 AI 的输出） */
export const FIGURE_SPEC = {
  kpi: ["items"],
  timeline: ["axis", "lanes"],
  capacity: ["unit", "max", "items"],
  route: ["root", "branches"],
  steps: ["steps"],
  pipeline: ["rows"],
  beforeafter: ["left", "right"],
  bars: ["groups"],
  /* 2026-11 新增 */
  code: ["code"],
  table: ["columns", "rows"],
  cards: ["items"],
  columns: ["items"],
  compare: ["left", "right"],
  quote: ["text", "who", "source_url"],
  /* 示意小图零件（见 glyphs.js） */
  schematic: ["items"],
  storyboard: ["panels"],
  illustration: ["glyph"],
  /* 论文精读 */
  heatmap: ["rows", "cols", "values"],
  /* 互动小工坊 */
  lab: ["kind"]
};

/* 颜色语义（全站统一，图的副标题里要说明本图用到的颜色）：
   hi = 这次的变化 / 重点（琥珀色）   def = 默认档（蓝色）   base = 普通   ref = 参照对象（灰）   dim = 不适用 / 没有 */
const TONE = t => ["hi", "def", "base", "ref", "dim", "main", "good", "warn", "bad", "local", "cloud", "laptop", "gray"].includes(t) ? t : "base";

/* 卡片图标：只用这一组，名字以外的一律不画 */
const ICONS = {
  code: '<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>', video: '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3"/>',
  audio: '<path d="M3 12h2l2-6 3 12 3-9 2 6 2-3h4"/>', doc: '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6"/>',
  table: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16M15 4v16"/>', chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  chat: '<path d="M4 5h16v11H9l-5 4z"/>', bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>', shield: '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/>',
  money: '<circle cx="12" cy="12" r="9"/><path d="M15 9a3 3 0 0 0-3-1.5c-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2a3.4 3.4 0 0 1-3-1.6M12 6v12"/>',
  globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>', user: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
  image: '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-8 8"/>', search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  layers: '<path d="m12 3 9 5-9 5-9-5zM3 13l9 5 9-5"/>', clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  cpu: '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>', robot: '<rect x="4" y="8" width="16" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9 16h6"/>'
};
const icon = n => ICONS[n] ? `<svg class="fic" viewBox="0 0 24 24" aria-hidden="true">${ICONS[n]}</svg>` : "";
/* 一行里的 `xxx` 渲染成参数标签 */
const inlineCode = s => esc(s).replace(/`([^`]+)`/g, "<code>$1</code>");
const fmt = v => typeof v === "number" ? v.toLocaleString("en-US") : esc(v);

/* ---------------- 互动小工坊（图型 lab）：拖一拖、点一点，看数字怎么变 ----------------
   kind：ctx 上下文书桌 · passk 跑 k 次的成功率 · scope 影响 × 投入四象限 · temp 温度和抽样。
   全是示意：只做算术（比例、累加、概率），不放需要核对的事实数字；静态页先显示初始状态，浏览器里再接上交互（见 setupLab） */
const LAB_CTX = { rules: 3000, turn: 1500, log: 20000, files: 40000, summary: 3000 };
const LAB_SCOPE = [
  { label: "自动查订单和物流并汇总", impact: 4, effort: 3 }, { label: "自动分类定级", impact: 3, effort: 2 },
  { label: "拟回复初稿", impact: 4, effort: 2 }, { label: "AI 判断责任并给赔付方案", impact: 5, effort: 5 }];
const LAB_TEMP = { prompt: "今天天气很", words: [["好", 3.2], ["热", 2.4], ["冷", 2], ["不错", 1.6], ["闷", 0.8], ["适合晒被子", -0.2]] };
const LAB_TEMP_EN = { prompt: "The weather today is", words: [["nice", 3.2], ["hot", 2.4], ["cold", 2], ["lovely", 1.6], ["muggy", 0.8], ["perfect for laundry", -0.2]] };
const LAB_T = {
  zh: { rounds: '同一个对话聊了 <b data-o="r">10</b> 轮', roundsAria: "对话轮数", log: "中途粘贴了一大段报错日志", files: "让它读进了整个项目的文件", compact: "压缩对话", clear: "开新对话",
    lgRules: "规则和说明文件", lgChat: "对话历史", lgLog: "报错日志", lgFiles: "读进来的文件", now: "这一轮回答前要读", share: "规则在这一桌里占", sum: "从第 1 轮到现在累计处理", sumNote: "token（每轮都重读整段）",
    shOk: "一眼就能看到", shMid: "开始被摊薄", shBad: "淹没在一大堆内容里",
    mBad: "规则只占一小角了。试试「压缩对话」或「开新对话」，看看规则的占比怎么变。", mBig: "日志和整个项目的文件很占地方：只给这次要用的那几个文件，日志交给子智能体去看。", mGrow: "每多聊一轮，下一轮要重读的内容就多一截。",
    mCompact: "压缩后对话变成一份摘要，规则又显眼了。但摘要可能丢掉早期的细节：开头叮嘱过的规矩，最好写进说明文件。", mClear: "新对话从干净的桌面开始。需要接着上次干，就让它先读进度文件，而不是靠旧对话的记忆。",
    pLabel: "单次成功率", pAria: "单次成功率", kLabel: k => `跑 <b data-o="k">${k}</b> 次`, kAria: "次数", atT: "pass@k：至少成功一次", atN: "适合出几个备选、挑一个能用的", hatT: "pass^k：每一次都成功", hatN: "适合直接面对客户、每次都得可靠", chartAria: "k 从 1 到 10 时两条曲线的变化",
    k1Msg: "只跑一次时，两个数一样，就是单次成功率。往右拖“跑几次”，看它们怎么分开。", kMsg: (p, k, h) => `单次 ${p} 听起来不错，但连跑 ${k} 次每次都对的概率只有 ${h}。面对客户的系统，要看的是这个数。`,
    impact: "影响", effort: "投入", ofImpact: l => `${l}的影响`, ofEffort: l => `${l}的投入`, quadAria: "影响和投入四象限",
    q1: "快速见效：适合起步", q2: "大机会：有了基础再做", q3: "员工自己用 AI 解决", q4: "先放下", ql1: "快速见效", ql2: "大机会", ql3: "员工自己用", ql4: "先放下", axE: "投入 →", axI: "影响 →",
    next: "模型要接着写：", temp: "温度", draw: "抽一次", draw10: "连抽 10 次", reset: "清空", drawn: "抽到的：", none: "还没抽", sep: "、", ns: "这是一个互动示意，需要开启 JavaScript。" },
  en: { rounds: 'Same chat, <b data-o="r">10</b> turns so far', roundsAria: "Turns", log: "Pasted a long error log midway", files: "Had it read every file in the project", compact: "Compact the chat", clear: "Start a new chat",
    lgRules: "Rules and instruction files", lgChat: "Chat history", lgLog: "Error log", lgFiles: "Files it read", now: "To read before this reply", share: "Rules' share of the desk", sum: "Processed since turn 1", sumNote: "tokens (the whole desk is re-read every turn)",
    shOk: "easy to spot", shMid: "starting to thin out", shBad: "buried under everything else",
    mBad: "The rules are now a small corner of the desk. Try Compact or New chat and watch their share change.", mBig: "Logs and whole-project files take a lot of room: give it only the files this task needs, and hand logs to a subagent.", mGrow: "Every extra turn adds more for the next turn to re-read.",
    mCompact: "After compacting, the chat becomes a summary and the rules stand out again. But a summary can drop early details: rules you set at the start belong in an instruction file.", mClear: "A new chat starts with a clean desk. To pick up where you left off, have it read a progress file instead of relying on the old chat.",
    pLabel: "Single-run success rate", pAria: "Single-run success rate", kLabel: k => `Run it <b data-o="k">${k}</b> times`, kAria: "Number of runs", atT: "pass@k: at least one success", atN: "Good when you generate options and keep one", hatT: "pass^k: every run succeeds", hatN: "What matters when customers rely on every run", chartAria: "How both curves change as k goes from 1 to 10",
    k1Msg: "With a single run, both numbers are the same: the single-run success rate. Drag the runs slider right and watch them split.", kMsg: (p, k, h) => `${p} per run sounds good, but the chance of getting all ${k} runs right is only ${h}. For customer-facing systems, this is the number to watch.`,
    impact: "Impact", effort: "Effort", ofImpact: l => `Impact of ${l}`, ofEffort: l => `Effort of ${l}`, quadAria: "Impact vs effort quadrant",
    q1: "Quick win: start here", q2: "Big bet: once you have a base", q3: "Staff can solve it with AI themselves", q4: "Set aside", ql1: "Quick wins", ql2: "Big bets", ql3: "Self-serve", ql4: "Set aside", axE: "Effort →", axI: "Impact →",
    next: "The model continues: ", temp: "Temperature", draw: "Sample once", draw10: "Sample 10 times", reset: "Clear", drawn: "Sampled: ", none: "Nothing yet", sep: ", ", ns: "This is an interactive demo and needs JavaScript." }
};
const LT = () => LAB_T[LANG] || LAB_T.zh;
const k1 = n => LANG === "en" ? (n >= 1e4 ? `${(n / 1e3).toFixed(0)}k` : n.toLocaleString("en-US")) : n >= 1e4 ? `${(n / 1e4).toFixed(n >= 1e5 ? 0 : 1)} 万` : n.toLocaleString("en-US");
const pctS = (x, d = 0) => `${(x * 100).toFixed(d)}%`;
const LAB_HTML = {
  ctx: f => `<div class="lab lab-ctx" data-lab="ctx" data-cfg="${esc(JSON.stringify({ ...LAB_CTX, ...(f.cfg || {}) }))}">
    <div class="lab-ctl">
      <label class="lab-range"><span>${LT().rounds}</span><input type="range" min="1" max="60" value="10" data-i="r" aria-label="${LT().roundsAria}"></label>
      <label class="lab-chk"><input type="checkbox" data-i="log"> ${LT().log}</label>
      <label class="lab-chk"><input type="checkbox" data-i="files"> ${LT().files}</label>
      <div class="lab-btns"><button type="button" data-a="compact">${LT().compact}</button><button type="button" data-a="clear">${LT().clear}</button></div>
    </div>
    <div class="lab-out">
      <div class="lab-stack" data-o="stack" aria-hidden="true"></div>
      <ul class="lab-legend"><li><i class="s-rules"></i>${LT().lgRules}</li><li><i class="s-chat"></i>${LT().lgChat}</li><li><i class="s-log"></i>${LT().lgLog}</li><li><i class="s-files"></i>${LT().lgFiles}</li></ul>
      <div class="lab-nums">
        <div><small>${LT().now}</small><b data-o="now">—</b><em>token</em></div>
        <div><small>${LT().share}</small><b data-o="share">—</b><em data-o="shareNote"></em></div>
        <div><small>${LT().sum}</small><b data-o="sum">—</b><em>${LT().sumNote}</em></div>
      </div>
      <p class="lab-msg" data-o="msg" aria-live="polite"></p>
    </div></div>`,
  passk: f => `<div class="lab lab-passk" data-lab="passk">
    <div class="lab-ctl">
      <label class="lab-range"><span>${LT().pLabel} <b data-o="p">75%</b></span><input type="range" min="50" max="99" value="${Number(f.p) || 75}" data-i="p" aria-label="${LT().pAria}"></label>
      <label class="lab-range"><span>${LT().kLabel(3)}</span><input type="range" min="1" max="10" value="${Number(f.k) || 3}" data-i="k" aria-label="${LT().kAria}"></label>
    </div>
    <div class="lab-out">
      <div class="lab-nums lab-nums2">
        <div class="lab-at"><small>${LT().atT}</small><b data-o="at">—</b><em>${LT().atN}</em></div>
        <div class="lab-hat"><small>${LT().hatT}</small><b data-o="hat">—</b><em>${LT().hatN}</em></div>
      </div>
      <svg class="lab-chart" viewBox="0 0 320 150" data-o="chart" role="img" aria-label="${LT().chartAria}"></svg>
      <p class="lab-msg" data-o="msg" aria-live="polite"></p>
    </div></div>`,
  scope: f => { const items = f.items?.length ? f.items : LAB_SCOPE;
    return `<div class="lab lab-scope" data-lab="scope">
    <div class="lab-ctl lab-rows">${items.map((it, i) => `<div class="lab-row" data-row="${i}"><b><i>${i + 1}</i>${esc(it.label)}</b>
      <label><span>${LT().impact}</span><input type="range" min="1" max="5" value="${Number(it.impact) || 3}" data-i="impact" aria-label="${LT().ofImpact(esc(it.label))}"><em data-o="impact">${Number(it.impact) || 3}</em></label>
      <label><span>${LT().effort}</span><input type="range" min="1" max="5" value="${Number(it.effort) || 3}" data-i="effort" aria-label="${LT().ofEffort(esc(it.label))}"><em data-o="effort">${Number(it.effort) || 3}</em></label>
      <small data-o="q"></small></div>`).join("")}</div>
    <div class="lab-out"><svg class="lab-quad" viewBox="0 0 300 300" data-o="quad" role="img" aria-label="${LT().quadAria}"></svg></div></div>`; },
  temp: f => { const c = f.cfg || (LANG === "en" ? LAB_TEMP_EN : LAB_TEMP);
    return `<div class="lab lab-temp" data-lab="temp" data-cfg="${esc(JSON.stringify(c))}">
    <div class="lab-ctl">
      <p class="lab-prompt">${LT().next}<b>${esc(c.prompt)}</b><span class="lab-blank">＿＿</span></p>
      <label class="lab-range"><span>${LT().temp} <b data-o="t">1.0</b></span><input type="range" min="1" max="20" value="10" data-i="t" aria-label="${LT().temp}"></label>
      <div class="lab-btns"><button type="button" data-a="draw">${LT().draw}</button><button type="button" data-a="draw10">${LT().draw10}</button><button type="button" data-a="reset">${LT().reset}</button></div>
    </div>
    <div class="lab-out">
      <div class="lab-probs" data-o="probs">${c.words.map(([w]) => `<div class="lab-pr"><span>${esc(w)}</span><i><b></b></i><em></em></div>`).join("")}</div>
      <p class="lab-draws"><small>${LT().drawn}</small><span data-o="draws">${LT().none}</span></p>
    </div></div>`; }
};
function setupLab(fig) {
  const box = fig.querySelector(".lab"); if (!box || box._on) return; box._on = true;
  const $o = (k, el = box) => el.querySelector(`[data-o="${k}"]`), $i = (k, el = box) => el.querySelector(`[data-i="${k}"]`);
  const kind = box.dataset.lab;
  if (kind === "ctx") {
    const C = JSON.parse(box.dataset.cfg); let base = 0, compacted = false;
    const run = msg => {
      const r = +$i("r").value, log = $i("log").checked, files = $i("files").checked;
      const chatAt = i => compacted ? C.summary + Math.max(0, i - base) * C.turn : i * C.turn;
      const at = i => C.rules + chatAt(i) + (log ? C.log : 0) + (files ? C.files : 0);
      const parts = [["rules", C.rules], ["chat", chatAt(r)], ["log", log ? C.log : 0], ["files", files ? C.files : 0]], now = at(r);
      let sum = 0; for (let i = 1; i <= r; i++) sum += at(i);
      $o("stack").innerHTML = parts.filter(p => p[1]).map(([k, v]) => `<span class="s-${k}" style="flex:${v}"></span>`).join("");
      $o("r").textContent = r; $o("now").textContent = k1(now); $o("sum").textContent = k1(sum);
      const sh = C.rules / now; $o("share").textContent = pctS(sh, sh < .1 ? 1 : 0);
      $o("shareNote").textContent = sh > .3 ? LT().shOk : sh > .1 ? LT().shMid : LT().shBad;
      box.dataset.level = sh > .3 ? "ok" : sh > .1 ? "mid" : "bad";
      $o("msg").textContent = msg || (sh <= .1 ? LT().mBad : log || files ? LT().mBig : LT().mGrow);
    };
    box.addEventListener("input", () => run());
    box.addEventListener("click", e => { const a = e.target.closest("[data-a]")?.dataset.a; if (!a) return;
      if (a === "compact") { compacted = true; base = +$i("r").value; $i("log").checked = $i("files").checked = false; run(LT().mCompact); }
      if (a === "clear") { compacted = false; base = 0; $i("r").value = 1; $i("log").checked = $i("files").checked = false; run(LT().mClear); } });
    run();
  }
  if (kind === "passk") {
    const svg = $o("chart"), X = k => 28 + (k - 1) * 31, Y = v => 130 - v * 116;
    const run = () => {
      const p = +$i("p").value / 100, k = +$i("k").value, at = 1 - (1 - p) ** k, hat = p ** k;
      $o("p").textContent = pctS(p); $o("k").textContent = k; $o("at").textContent = at >= .9995 ? "≈100%" : pctS(at, at > .995 ? 1 : 0); $o("hat").textContent = pctS(hat);
      const line = fn => Array.from({ length: 10 }, (_, i) => `${X(i + 1)},${Y(fn(i + 1)).toFixed(1)}`).join(" ");
      svg.innerHTML = `${[0, .5, 1].map(v => `<line class="g" x1="28" x2="307" y1="${Y(v)}" y2="${Y(v)}"/><text class="t" x="22" y="${Y(v) + 3}" text-anchor="end">${v * 100}%</text>`).join("")}
        ${Array.from({ length: 10 }, (_, i) => `<text class="t" x="${X(i + 1)}" y="146" text-anchor="middle">${i + 1}</text>`).join("")}
        <line class="cur" x1="${X(k)}" x2="${X(k)}" y1="10" y2="132"/>
        <polyline class="l-at" points="${line(n => 1 - (1 - p) ** n)}"/><polyline class="l-hat" points="${line(n => p ** n)}"/>
        <circle class="d-at" cx="${X(k)}" cy="${Y(at)}" r="4.5"/><circle class="d-hat" cx="${X(k)}" cy="${Y(hat)}" r="4.5"/>`;
      $o("msg").textContent = k === 1 ? LT().k1Msg : LT().kMsg(pctS(p), k, pctS(hat));
    };
    box.addEventListener("input", run); run();
  }
  if (kind === "scope") {
    const svg = $o("quad"), rows = [...box.querySelectorAll(".lab-row")];
    const Q = (im, ef) => im >= 3 ? (ef <= 3 ? [LT().q1, "q1"] : [LT().q2, "q2"]) : (ef <= 3 ? [LT().q3, "q3"] : [LT().q4, "q4"]);
    /* 影响 3 分算高、投入 3 分算低（和课里的分法一致），所以 3 分画在中线靠“高影响 / 低投入”的一侧 */
    const PX = [0, 30, 80, 128, 205, 265], PY = [0, 270, 215, 128, 80, 32];
    const run = () => {
      const pts = rows.map((r, i) => { const im = +$i("impact", r).value, ef = +$i("effort", r).value, [q, c] = Q(im, ef);
        $o("impact", r).textContent = im; $o("effort", r).textContent = ef; const s = $o("q", r); s.textContent = q; s.className = c; return { i, x: PX[ef], y: PY[im], c }; });
      const seen = {};
      svg.innerHTML = `<rect class="qa q1" x="0" y="0" width="150" height="150"/><rect class="qa q2" x="150" y="0" width="150" height="150"/><rect class="qa q3" x="0" y="150" width="150" height="150"/><rect class="qa q4" x="150" y="150" width="150" height="150"/>
        <text class="ql" x="8" y="18">${LT().ql1}</text><text class="ql" x="292" y="18" text-anchor="end">${LT().ql2}</text><text class="ql" x="8" y="292">${LT().ql3}</text><text class="ql" x="292" y="292" text-anchor="end">${LT().ql4}</text>
        <text class="ax" x="150" y="296" text-anchor="middle">${LT().axE}</text><text class="ax" x="6" y="150" transform="rotate(-90 6 150)" text-anchor="middle" dy="6">${LT().axI}</text>
        ${pts.map(p => { const key = p.x + "," + p.y, n = seen[key] = (seen[key] || 0) + 1, dx = (n - 1) * 16; return `<g class="pt ${p.c}"><circle cx="${p.x + dx}" cy="${p.y}" r="11"/><text x="${p.x + dx}" y="${p.y + 4}" text-anchor="middle">${p.i + 1}</text></g>`; }).join("")}`;
    };
    box.addEventListener("input", run); run();
  }
  if (kind === "temp") {
    const C = JSON.parse(box.dataset.cfg), bars = [...box.querySelectorAll(".lab-pr")]; let draws = [];
    const probs = () => { const t = +$i("t").value / 10, e = C.words.map(([, l]) => Math.exp(l / t)), s = e.reduce((a, b) => a + b, 0); return e.map(x => x / s); };
    const run = () => { const t = +$i("t").value / 10, ps = probs(), mx = Math.max(...ps);
      $o("t").textContent = t.toFixed(1);
      bars.forEach((b, i) => { b.querySelector("b").style.width = pctS(ps[i] / mx, 1); b.querySelector("em").textContent = pctS(ps[i], ps[i] < .01 ? 1 : 0); b.classList.toggle("lab-max", ps[i] === mx); });
      $o("draws").textContent = draws.length ? draws.join(LT().sep) : LT().none; };
    const draw = () => { const ps = probs(); let r = Math.random(), i = 0; while (i < ps.length - 1 && (r -= ps[i]) > 0) i++; draws.push(C.words[i][0]); if (draws.length > 30) draws = draws.slice(-30); };
    box.addEventListener("input", run);
    box.addEventListener("click", e => { const a = e.target.closest("[data-a]")?.dataset.a; if (!a) return;
      if (a === "draw") draw(); if (a === "draw10") for (let n = 0; n < 10; n++) draw(); if (a === "reset") draws = []; run(); });
    run();
  }
}

export const FIGS = {
  kpi: f => `<div class="kpis">${f.items.map((k, i) => `<div class="kpi" style="--i:${i}"><b>${esc(k.value)}<small>${esc(k.unit || "")}</small></b><span>${esc(k.label)}</span>${k.note ? `<em>${esc(k.note)}</em>` : ""}</div>`).join("")}</div>`,

  timeline: f => {
    const { ticks, unit } = f.axis, ref = refYear(f.axis), T = v => timeVal(v, ref);
    const from = T(f.axis.from), to = T(f.axis.to), span = to - from, dated = typeof f.axis.from === "string"; let k = 0;
    /* 日期轴：刻度和图例显示成「11/18」「12 月」，不再拼单位；数字轴照旧显示「数值 单位」 */
    const show = v => dated ? esc(timeLabel(v, LANG)) : `${esc(v)} ${esc(unit)}`;
    /* 刻度应为数组；写成数字 n 时按 n 个等分点处理，免得一篇稿子拖垮整站构建。认不出的刻度（如「Jan」）按顺序均分 */
    const raw = Array.isArray(ticks) ? ticks : Number.isInteger(ticks) && ticks > 1 && !dated ? Array.from({ length: ticks }, (_, i) => +(from + i * span / (ticks - 1)).toFixed(2)) : [f.axis.from, f.axis.to];
    const tks = raw.map((x, i) => ({ x, at: Number.isFinite(T(x)) ? T(x) - from : raw.length > 1 ? span * i / (raw.length - 1) : 0 }));
    const minW = span / 60;   /* 同一天的事件（from＝to）也画出一小段 */
    const lanes = f.lanes.map(l => `<div class="row2"><div class="lab"><b>${esc(l.label)}</b><span>${esc(l.sub || "")}</span></div>
      <div class="ftrack">${l.segments.map(s => `<div class="tseg t-${esc(l.tone)}" style="left:${pct(T(s.from) - from, span)};width:${pct(Math.max(T(s.to) - T(s.from), minW), span)};--i:${k++}">${s.n || ""}</div>`).join("")}</div></div>`).join("");
    const legend = f.lanes.flatMap(l => l.segments.filter(s => s.label)).map(s => `<div><i>${s.n ?? ""}</i><b>${dated ? (String(s.from) === String(s.to) ? show(s.from) : `${show(s.from)}–${show(s.to)}`) : `${esc(s.from)}–${esc(s.to)} ${esc(unit)}`}</b><span>${esc(s.label)}</span></div>`).join("");
    return `<div class="tl">${lanes}<div class="row2"><span></span><div class="ticks">${tks.map(t => `<span style="left:${pct(t.at, span)}">${Number.isFinite(T(t.x)) ? show(t.x) : esc(t.x)}</span>`).join("")}</div></div>${legend ? `<div class="tl-legend">${legend}</div>` : ""}</div>`;
  },

  capacity: f => `<div class="cap"><div class="cap-lines">${(f.thresholds || []).map(th => `<div class="cap-line" style="left:${pct(th.value, f.max)};--p:${+Math.min(1, Math.max(0, th.value / f.max)).toFixed(4)}"><span>${esc(th.label)}</span></div>`).join("")}</div>
    ${f.items.map((it, i) => `<div class="row2"><div class="lab"><b>${esc(it.label)}</b><span>${esc(it.sub || "")}</span></div><div class="ftrack"><div class="fill t-${esc(it.tone || "main")}" style="--w:${pct(it.value, f.max)};--i:${i}">${esc(it.display ?? `${it.value} ${f.unit}`)}</div></div></div>${it.calc ? `<div class="row2 calc-row"><span></span><div class="calc">${esc(it.calc)}</div></div>` : ""}`).join("")}</div>`,

  route: f => {
    let k = 0;
    return `<div class="rt-root">${esc(f.root.label)}<small>${esc(f.root.sub || "")}</small></div>
    <svg class="rt-svg" viewBox="0 0 100 28" preserveAspectRatio="none" aria-hidden="true"><path d="M50 0V14M25 14H75M25 14V28M75 14V28"/></svg>
    <div class="rt-cols">${f.branches.map(b => `<div class="rt-col ${esc(b.tone)}"><h5>${esc(b.label)}</h5>${b.items.map(x => `<div class="chip2" style="--i:${k++}">${esc(x)}</div>`).join("")}<div class="rt-note">${esc(b.note || "")}</div></div>`).join("")}</div>`;
  },

  steps: f => `<ol class="st-list">${f.steps.map((s, i) => `<li class="st" style="--i:${i}"><i>${i + 1}</i><div><b>${esc(s.name)}<small>${esc(s.tool || "")}</small></b><p>${esc(s.desc || "")}</p></div></li>`).join("")}</ol>`,

  pipeline: f => `${f.rows.map(r => `<div class="pl-row"><div class="pl-head"><b>${esc(r.label)}</b><span>${esc(r.note || "")}</span></div><div class="pl-nodes">${r.nodes.map(n => `<div class="pl-node${n.hi ? " hi" : ""}">${esc(n.label)}</div>`).join(`<span class="pl-arrow"></span>`)}</div></div>`).join("")}
    ${f.compare ? `<div class="pl-cmp"><h6>${esc(f.compare.label)}</h6>${f.compare.items.map((it, i) => `<div class="row2"><div class="lab"><b>${esc(it.label)}</b></div><div class="ftrack"><div class="fill t-${esc(it.tone || "main")}" style="--w:${pct(it.value, f.compare.max)};--i:${i}">${esc(it.display ?? it.value)}</div></div></div>`).join("")}</div>` : ""}`,

  beforeafter: f => `<div class="ba"><div><canvas aria-label="${esc(f.left.label)}"></canvas><div class="ba-lab"><b>${esc(f.left.label)}</b><span data-n>${L().sample(1)}</span></div></div>
    <div><canvas aria-label="${esc(f.right.label)}"></canvas><div class="ba-lab"><b>${esc(f.right.label)}</b><span>${esc(f.right.note || "")}</span></div></div></div>`,

  bars: f => {
    const all = f.groups.flatMap(g => g.items).filter(x => x.value != null);
    const max = (f.max || Math.max(...all.map(x => x.value))) * 1.08; let k = 0;
    return `<div class="bars">${f.legend ? `<div class="legend">${f.legend.map(l => `<span><i class="t-${esc(l.tone)}"></i>${esc(l.label)}</span>`).join("")}</div>` : ""}
      ${f.groups.map(g => `<div class="bars-g">${esc(g.label)}</div>${g.items.map(it => `<div class="row2"><div class="lab"><b>${esc(it.label)}</b><span>${esc(it.sub || "")}</span></div>` +
      (it.value != null ? `<div class="ftrack"><div class="fill t-${esc(it.tone || "main")}" style="--w:${pct(it.value, max)};--i:${k++}">${esc(it.display ?? Number(it.value).toLocaleString("en-US"))}</div></div>` : `<div class="ftrack unknown"><em>${esc(it.status || "")}</em></div>`) + `</div>` +
      (it.calc ? `<div class="row2 calc-row"><span></span><div class="calc">${esc(it.calc)}</div></div>` : "")).join("")}`).join("")}</div>`;
  },

  /* 互动小工坊：见上面的 LAB_HTML 和 setupLab */
  lab: f => (LAB_HTML[f.kind] || (() => ""))(f) + `<noscript><p class="lab-ns">${LT().ns}</p></noscript>`,

  /* 代码块：highlight 是要高亮的行号（从 1 数） */
  code: f => {
    const hl = new Set(f.highlight || []);
    /* 给人读的文字（示例提示词、说明文件）放不下就换行；文件夹树（有 │├└）和真的代码不换行 */
    const prose = /^(|text|txt|plain|markdown|md|prompt)$/i.test(f.lang || "") && !/[│├└]/.test(f.code);
    const lines = String(f.code).replace(/\n$/, "").split("\n");
    return `<div class="codeblk${prose ? " cb-prose" : ""}"><div class="code-bar">${f.lang ? `<span class="code-lang">${esc(f.lang)}</span>` : ""}${copyBtn()}</div><pre><code>${lines.map((l, i) => `<span class="cl${hl.has(i + 1) ? " hl" : ""}">${esc(l) || " "}</span>`).join("")}</code></pre></div>`;
  },

  /* 对照表：highlight {col: n} 或 {row: n}（从 0 数，表头那行不算） */
  table: f => {
    const hc = f.highlight?.col, hr = f.highlight?.row;
    return `<div class="tblwrap"><table class="ftbl"><thead><tr>${f.columns.map((c, j) => `<th class="${j === hc ? "hc" : ""}">${math(esc(c))}</th>`).join("")}</tr></thead>
      <tbody>${f.rows.map((r, i) => `<tr class="${i === hr ? "hr" : ""}">${r.map((c, j) => `<td class="${j === hc ? "hc" : ""}${j === 0 ? " k" : ""}">${math(esc(c))}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  },

  /* 卡片网格：每张卡 icon（见 ICONS）、title、desc、tags（参数或关键词，等宽字体） */
  cards: f => `<div class="fcards${f.items.length === 3 ? " c3" : ""}">${f.items.map((c, i) => `<div class="fcard t-${TONE(c.tone)}" style="--i:${i}">${c.glyph ? `<div class="fcard-g">${glyph(c.glyph)}</div>` : icon(c.icon)}<b>${esc(c.title)}</b>${c.desc ? `<p>${esc(c.desc)}</p>` : ""}${c.tags?.length ? `<div class="ftags">${c.tags.map(t => `<code>${esc(t)}</code>`).join("")}</div>` : ""}</div>`).join("")}</div>`,

  /* 竖向柱状图：items [{label, sub, value, display, tone, calc}] */
  columns: f => {
    const max = (f.max || Math.max(...f.items.map(x => x.value || 0))) * 1.12;
    return `<div class="fcols" style="--n:${f.items.length}">${f.items.map((it, i) => `<div class="fcol">
      <div class="fcol-bar-wrap"><div class="fcol-bar t-${TONE(it.tone)}" style="--h:${pct(it.value || 0, max)};--i:${i}"><span>${esc(it.display ?? fmt(it.value))}</span></div></div>
      <div class="fcol-lab"><b>${esc(it.label)}</b>${it.sub ? `<span>${esc(it.sub)}</span>` : ""}${it.calc ? `<em>${esc(it.calc)}</em>` : ""}</div></div>`).join("")}</div>`;
  },

  /* 左右两栏对照：每栏 label、sub、items [{label, tag, state: hi/def/dim/base}]；footer 一句结论 */
  compare: f => {
    const col = c => `<div class="fcmp-col"><h5>${esc(c.label)}${c.sub ? `<small>${esc(c.sub)}</small>` : ""}</h5>${c.items.map((it, i) => `<div class="fcmp-it s-${["hi", "def", "dim"].includes(it.state) ? it.state : "base"}" style="--i:${i}"><span>${esc(it.label)}</span>${it.tag ? `<code>${esc(it.tag)}</code>` : ""}</div>`).join("")}</div>`;
    return `<div class="fcmp">${col(f.left)}${f.arrow === false ? "" : `<div class="fcmp-arrow" aria-hidden="true">→</div>`}${col(f.right)}</div>${f.footer ? `<div class="fcmp-foot">${esc(f.footer)}</div>` : ""}`;
  },

  /* 规格示意：左边一张小图，右边标题 + 几行「旋钮」：items [{glyph, title, sub, rows: [{k, v}]}]，v 里用 `参数名` 标参数 */
  schematic: f => `<div class="fsch">${f.items.map((it, i) => `<div class="fsch-it" style="--i:${i}"><div class="fsch-g">${glyph(it.glyph)}</div><div class="fsch-t"><b>${esc(it.title)}</b>${it.sub ? `<span>${esc(it.sub)}</span>` : ""}${(it.rows || []).length ? `<dl>${it.rows.map(r => `<dt>${esc(r.k)}</dt><dd>${inlineCode(r.v)}</dd>`).join("")}</dl>` : ""}</div></div>`).join("")}</div>`,

  /* 分镜：2–4 格，每格一张小图 + 编号 + 一句话：panels [{glyph, title, text, tone}] */
  storyboard: f => `<div class="fsb" style="--n:${Math.min(f.panels.length, 4)}">${f.panels.slice(0, 4).map((p, i) => `<div class="fsb-p t-${TONE(p.tone)}" style="--i:${i}"><div class="fsb-g">${glyph(p.glyph)}</div><b><i>${i + 1}</i>${esc(p.title)}</b>${p.text ? `<p>${inlineCode(p.text)}</p>` : ""}</div>`).join("")}</div>`,

  /* 单张大示意图：glyph + 可选的图例 legend [{tone, label}] */
  illustration: f => `<div class="fill-g">${glyph(f.glyph)}</div>${f.legend?.length ? `<div class="legend">${f.legend.map(l => `<span><i class="t-${TONE(l.tone)}"></i>${esc(l.label)}</span>`).join("")}</div>` : ""}`,

  /* 官方引语：text 必须逐字来自原文；zh 是中文意思 */
  quote: f => `<blockquote class="fquote"><p class="q-orig">${esc(f.text)}</p>${f.zh ? `<p class="q-zh">${esc(f.zh)}</p>` : ""}<footer><b>${esc(f.who)}</b>${f.role ? ` · ${esc(f.role)}` : ""} · <a href="${esc(f.source_url)}" target="_blank" rel="noopener">${L().cite}</a></footer></blockquote>`
};

/* 热力图（注意力权重等）：rows / cols 是标签，values[i][j] 是 0–1 的权重；highlight.row 高亮一行；show 显示数字 */
FIGS.heatmap = f => {
  const max = Math.max(...f.values.flat().map(Number).filter(Number.isFinite), 1e-9), hr = f.highlight?.row;
  return `<div class="tblwrap"><table class="fheat"><thead><tr><th></th>${f.cols.map(c => `<th>${esc(c)}</th>`).join("")}</tr></thead><tbody>${f.rows.map((r, i) =>
    `<tr class="${i === hr ? "hr" : ""}"><th>${esc(r)}</th>${f.cols.map((c, j) => { const v = Number(f.values[i]?.[j]) || 0;
      return `<td style="--a:${(v / max).toFixed(3)}" title="${esc(r)} → ${esc(c)}：${v}"><span>${f.show === false ? "" : esc(f.display?.[i]?.[j] ?? (Math.round(v * 100) / 100))}</span></td>`; }).join("")}</tr>`).join("")}</tbody></table></div>`;
};

export function figure(f) {
  const body = (FIGS[f.type] || (() => ""))(f);
  return `<figure class="fig" data-type="${esc(f.type)}">${f.title ? `<div class="fig-h">${math(esc(f.title))}</div>` : ""}${f.subtitle ? `<div class="fig-s">${ddl(math(esc(f.subtitle)))}</div>` : ""}${body}${f.note ? `<figcaption>${ddl(math(esc(f.note)))}</figcaption>` : ""}</figure>`;
}

const num = i => String(i + 1).padStart(2, "0");
/* 复制按钮：代码块复制整段代码，「直接发给 AI」复制那一句（initFigures 里统一处理点击） */
const copyBtn = () => `<button class="cp-btn" type="button" data-copy>${L().copy}</button>`;
/* 正文里的 `代码`、**加粗**（只认这两种，其余按纯文本转义） */
/* 数学小标记：x_{下标}、x^{上标}（先处理下标，所以上标里可以再套下标），以及 W^Q 这种单字母上标 */
/* 上下标可以嵌套（E_{(x, y_{w}) ∼ D}）：由内向外替换，最多三层 */
const subsup = h => { for (let i = 0; i < 3; i++) { const n = h.replace(/_\{([^{}]*)\}/g, "<sub>$1</sub>").replace(/\^\{([^{}]*)\}/g, "<sup>$1</sup>"); if (n === h) break; h = n; } return h; };
const math = h => subsup(h).replace(/\b([A-Za-z])\^([A-Za-z0-9])(?![A-Za-z0-9{])/g, "$1<sup>$2</sup>");
/* 「见《CLIP》精读」的链接：构建时由 scripts/lib/deep-dive-links.mjs 用私用区字符做好记号，这里换成 <a>；地址只认站内文章页 */
const ddl = h => h.includes("\uE000") ? h.replace(/\uE000((?:\.\.\/\.\.\/a\/)?[a-z0-9-]+\.html)\uE001([^\uE000-\uE002]*)\uE002/g, '<a class="dd-link" href="$1">$2</a>').replace(/[\uE000-\uE002]/g, "") : h;
const rich = s => ddl(math(esc(s)).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>"));

/* 小白版：任何块都可以带一个 plain（标题、比喻、可选的插图 site/assets/plain/<pic>.svg）。
   窄屏：放在对应块的下面。宽屏：放进正文左侧空白，用连接线指回对应的块；同一小节里挨得很近的几条（中间最多隔一块）合成一张卡 */
let PLN = 0;
/* 插图一般只用英文标注，中英文版共用。少数图里写了中文（构建时由 setPlainZh 告知），英文版里有 <pic>.en.svg 就换用，没有就不放图 */
let PLAIN_ZH = new Set(), PLAIN_EN = new Set();
export const setPlainZh = (zh, en = []) => { PLAIN_ZH = new Set(zh); PLAIN_EN = new Set(en); };
const plainItem = (p, n) => { let pic = /^[a-z0-9-]{1,60}$/.test(p.pic || "") ? p.pic : "";
  if (pic && LANG === "en" && PLAIN_ZH.has(pic)) pic = PLAIN_EN.has(pic) ? `${pic}.en` : "";
  return `<div class="pl-h"><span class="pl-k">${L().plain}</span>${p.title ? `<b>${esc(p.title)}</b>` : ""}</div>${pic ? `<img src="${ASSETS}plain/${pic}.svg" alt="${esc(p.alt || p.title || "")}" loading="lazy" width="240">` : ""}${p.text ? `<p>${rich(p.text)}</p>` : ""}`; };
function block(b, grouped) {
  const h = block0(b);
  if (!b.plain) return h;
  const n = ++PLN;
  return `<div class="pl-wrap${grouped ? " pl-grouped" : ""}" data-pl="${n}"><aside class="plain">${plainItem(b.plain, n)}</aside>${h}</div>`;
}
function blocks(list) {
  const idx = list.map((b, i) => b.plain ? i : -1).filter(i => i >= 0), groups = [];
  for (const i of idx) { const g = groups.at(-1); if (g && i - g.at(-1) <= 2) g.push(i); else groups.push([i]); }
  const first = new Map(groups.filter(g => g.length > 1).map(g => [g[0], g])), inGroup = new Set([...first.values()].flat());
  let out = "";
  list.forEach((b, i) => {
    const g = first.get(i);
    if (g) out += `<aside class="plain pl-merged">${g.map((j, k) => `<div class="pl-item" data-pl="${PLN + 1 + g.slice(0, k).length}">${plainItem(list[j].plain)}</div>`).join("")}</aside>`;
    out += block(b, inGroup.has(i));
  });
  return out;
}
/* 概念小词典：正文段落和列表里，每个词第一次出现时链到 glossary.html#t-<k>（构建时由 build.mjs 传入 gloss，只给中文的课和论文精读）。
   不进 <code>、已有链接和 HTML 标签里；一篇最多链 GL.max 个词 */
let GL = null, GL_USED = new Set();
function glink(h) {
  if (!GL || GL_USED.size >= GL.max) return h;
  let code = 0, link = 0;
  return h.split(/(<[^>]+>)/).map(seg => {
    if (seg[0] === "<") { if (/^<code\b/.test(seg)) code++; else if (seg === "</code>") code--; else if (/^<a\b/.test(seg)) link++; else if (seg === "</a>") link--; return seg; }
    if (!seg || code || link) return seg;
    let out = "", rest = seg;
    for (;;) {
      if (GL_USED.size >= GL.max) break;
      let best = null;
      for (const t of GL.list) { if (GL_USED.has(t.k)) continue; const m = t.re.exec(rest); if (m && (!best || m.index < best.m.index)) best = { t, m }; }
      if (!best) break;
      GL_USED.add(best.t.k);
      out += rest.slice(0, best.m.index) + `<a class="gl-link" href="${GL.href}#t-${best.t.k}" title="${esc(best.t.short)}">${best.m[0]}</a>`;
      rest = rest.slice(best.m.index + best.m[0].length);
    }
    return out + rest;
  }).join("");
}
function block0(b) {
  if (b.p) return `<p class="body">${glink(rich(b.p))}</p>`;
  if (b.list) return `<ul class="body">${b.list.map(x => `<li>${glink(rich(x))}</li>`).join("")}</ul>`;
  if (b.fig) return figure(b.fig);
  /* 提示框：前置知识 / 直觉 / 注意 / 常见误解 / 要点 / 原文怎么说（精选好文转述原文） */
  if (b.callout) { const c = b.callout, k = ["prereq", "intuition", "note", "myth", "takeaway", "orig"].includes(c.kind) ? c.kind : "note";
    return `<aside class="callout co-${k}"><div class="co-h"><span class="co-k">${L().co[k]}</span>${c.title ? `<b>${esc(c.title)}</b>` : ""}</div>${c.text ? `<p>${glink(rich(c.text))}</p>` : ""}${c.list?.length ? `<ul>${c.list.map(x => `<li>${glink(rich(x))}</li>`).join("")}</ul>` : ""}</aside>`; }
  /* 公式：先写式子，再逐个符号说人话 */
  if (b.formula) { const f = b.formula;
    return `<div class="formula"><div class="fx">${String(f.expr).split("\n").map(l => `<div>${math(esc(l))}</div>`).join("")}</div>${f.parts?.length ? `<dl>${f.parts.map(x => `<div><dt>${math(esc(x.sym))}</dt><dd>${rich(x.desc)}</dd></div>`).join("")}</dl>` : ""}${f.note ? `<p>${rich(f.note)}</p>` : ""}</div>`; }
  /* 直接发给 AI：卡住时可以原样复制给 AI 的一句话。items[].when 是什么情况下用，text 是要发的话 */
  if (b.say) { const c = b.say;
    return `<section class="say"><div class="say-h"><span class="say-k">${L().say}</span>${c.title ? `<b>${esc(c.title)}</b>` : ""}</div><ol>${(c.items || []).map(x => `<li><div class="say-when">${rich(x.when || "")}</div><div class="say-box"><p class="say-t">${esc(x.text)}</p>${copyBtn()}</div></li>`).join("")}</ol></section>`; }
  /* 自测题：点选项看对错和解释 */
  if (b.quiz) { const q = b.quiz;
    return `<div class="quiz" data-answer="${Number(q.answer)}"><div class="qz-h"><span>${L().quiz}</span><b>${rich(q.q)}</b></div><div class="qz-opts">${q.options.map((o, i) => `<button class="qz-o" data-i="${i}"><i>${"ABCDEF"[i]}</i><span>${rich(o)}</span></button>`).join("")}</div><div class="qz-why" hidden><b class="qz-ok">${L().right}</b><b class="qz-no">${L().wrong}</b> ${rich(q.why || "")}</div></div>`; }
  return "";
}

/* 论文信息卡：论文精读文章的开头 */
function paperCard(p) {
  const u = L();
  return `<section class="paper-card"><div class="pc-k">${u.paper}</div><b class="pc-t">${esc(p.title)}</b>
    <div class="pc-m">${[p.authors, p.org, p.venue, p.year].filter(Boolean).map(esc).join(" · ")}</div>
    ${p.url ? `<a href="${esc(p.url)}" target="_blank" rel="noopener">${u.readPaper}</a>` : ""}</section>`;
}

/* 原文卡片：精选好文文章的开头。只放题录和链接，不转载原文 */
function originalCard(o) {
  const u = L();
  const row = (k, v) => v ? `<div class="oc-row"><span>${k}</span><b>${esc(v)}</b></div>` : "";
  return `<section class="paper-card orig-card"><i class="oc-hole" aria-hidden="true"></i><span class="oc-stamp" aria-hidden="true">${u.ocStamp}</span>
    <div class="pc-k">${u.original}</div><b class="pc-t">${esc(o.title)}</b>
    <div class="oc-rows">${row(u.ocBy, o.author + (o.author_note ? `（${o.author_note}）` : ""))}${row(u.ocWhere, o.venue)}${row(u.ocWhen, o.date)}${row(u.ocSeen, o.stats)}</div>
    <p class="orig-note">${u.originalNote}</p>
    ${o.url ? `<a class="oc-go" href="${esc(o.url)}" target="_blank" rel="noopener">${u.readOriginal}</a>` : ""}</section>`;
}

/* 原文是 X 帖子时，接一张 X 官方嵌入的帖子卡片（publish.x.com 的标准写法）。
   脚本由 app.js 在卡片快滚到眼前时才加载，并带 data-dnt（不让 X 用于个性化追踪）；加载不了时显示下面这段后备内容 */
const X_STATUS = /^https:\/\/(x|twitter)\.com\/[A-Za-z0-9_]+\/status\/\d+/;
function xEmbed(o) {
  if (!o.url || !X_STATUS.test(o.url)) return "";
  const u = L();
  return `<figure class="x-embed"><blockquote class="twitter-tweet" data-dnt="true" data-lang="${LANG === "en" ? "en" : "zh-cn"}">${o.embed_text ? `<p lang="en" dir="ltr">${esc(o.embed_text)}</p>` : ""}&mdash; ${esc(o.author)} <a href="${esc(o.url)}">${esc(o.date || o.url)}</a></blockquote>
    <figcaption>${u.xEmbedCap}</figcaption></figure>`;
}

/* 正文里的固定文案（中 / 英）。构建时由 renderArticleBody 的 lang 决定，浏览器里看页面的 lang */
const UI = {
  zh: { ai: "AI 总结", brief: "一分钟速览", sumView: "总结的样式", sumList: "要点", sumPara: "一段话", src: "来源", srcLink: "查看主材料 ↗",
    more: "延伸", note: "本站说明", cite: "出处 ↗", coi: "利益相关", coiText: "本文涉及 Anthropic 或 Claude；本站由 Anthropic 的 Claude 参与整理。事实均以原文为准。", sample: n => `第 ${n} 次采样`,
    co: { prereq: "前置知识", intuition: "直觉", note: "注意", myth: "常见误解", takeaway: "要点", orig: "原文怎么说" }, quiz: "自测", right: "答对了。", wrong: "再想想。",
    paper: "精读的论文", readPaper: "读原论文 ↗", plain: "小白版", copy: "复制", copied: "已复制", copyFail: "复制失败", say: "直接发给 AI",
    original: "精读的原文", readOriginal: "读原文 ↗", ocStamp: "转述<br>不转载", xEmbedCap: "X 官方嵌入的原帖卡片，由 X 提供、会连接 X；长文正文请点卡片到 X 上读。", ocBy: "作者", ocWhere: "发表于", ocWhen: "日期", ocSeen: "热度",
    stamp: { solid: "站得住", mixed: "一半一半", discount: "要打折扣", tool: "拿去就用" }, originalNote: "下面每一节先用「原文怎么说」转述作者这一节的要点，再给出我们的精读和核对。原文版权归作者，我们只转述、不转载，完整内容请看原文。" },
  en: { ai: "AI summary", brief: "In one minute", sumView: "Summary view", sumList: "Key points", sumPara: "Paragraph", src: "Source", srcLink: "Read the original ↗",
    more: "Further reading", note: "Editor's note", cite: "Source ↗", coi: "Disclosure", coiText: "This article involves Anthropic or Claude, and this site is put together with help from Anthropic's Claude. Facts follow the original sources.", sample: n => `Sample ${n}`,
    co: { prereq: "Background", intuition: "Intuition", note: "Note", myth: "Common misconception", takeaway: "Key point", orig: "What the original says" }, quiz: "Check yourself", right: "Correct.", wrong: "Not quite.",
    paper: "The paper", readPaper: "Read the paper ↗", plain: "In plain terms", copy: "Copy", copied: "Copied", copyFail: "Copy failed", say: "Say this to the AI",
    original: "The original", readOriginal: "Read the original ↗", ocStamp: "summary<br>not reprint", xEmbedCap: "The original post, embedded by X (loads from X). Open it to read the full piece on X.", ocBy: "Author", ocWhere: "Published on", ocWhen: "Date", ocSeen: "Reach",
    stamp: { solid: "Holds up", mixed: "Half right", discount: "Take with salt", tool: "Use it" }, originalNote: "Each section first summarizes what the author says, then gives our close reading and fact-check. The original is the author's; we summarize rather than reprint it." }
};
/* 涉及 Anthropic / Claude 的文章，本站说明里没写利益相关说明时自动补一句（写稿模型常漏，见 #450、#456、#518） */
const ANTHROPIC_HOST = /^https?:\/\/([^/]*\.)?(anthropic\.com|claude\.(?:com|ai|dev))(\/|$)/i;
export function needsCoi(a) {
  const about = ANTHROPIC_HOST.test(a.sources?.main?.url || "") || /Anthropic|Claude/i.test(`${a.publisher || ""} ${a.title || ""}`);
  return about && !/利益相关|conflict of interest|disclosure/i.test(a.sources?.note || "");
}
let LANG = "zh", ASSETS = "../assets/";
const L = () => UI[LANG] || UI.zh;

/* 文章开头的速览：AI 总结和一分钟速览合成一个框，默认看要点，可切到一段话版本；只有一种时就只显示那一种 */
function quickHtml(a, u) {
  const list = (a.brief || []).filter(Boolean), para = a.ai_summary || "";
  if (!list.length && !para) return "";
  const ul = list.length ? `<ul class="aisum-list" data-sum-panel="list">${list.map(b => `<li>${esc(b)}</li>`).join("")}</ul>` : "";
  const p = para ? `<p data-sum-panel="para"${list.length ? " hidden" : ""}>${esc(para)}</p>` : "";
  const tabs = list.length && para ? `<div class="aisum-tabs" role="group" aria-label="${u.sumView}"><button type="button" class="on" aria-pressed="true" data-sum="list">${u.sumList}</button><button type="button" aria-pressed="false" data-sum="para">${u.sumPara}</button></div>` : "";
  const label = para ? u.ai : u.brief;   /* 只有要点没有 AI 总结的老稿，标题沿用“一分钟速览” */
  return `<section class="aisum" aria-label="${label}"><div class="aisum-h"><span class="aisum-ic">✦</span>${label}${tabs}</div>${ul}${p}</section>`;
}

/* 文章正文：速览、小节目录、各小节（文字 + 图）、来源块 */
/* 单独渲染图（如概念小词典里的小工坊）之前设定语言 */
export const setFigLang = l => { LANG = l === "en" ? "en" : "zh"; };
export function renderArticleBody(a, { lang = "zh", assets = "../assets/", gloss = null } = {}) {
  LANG = lang; ASSETS = assets; PLN = 0; GL = gloss; GL_USED = new Set();
  const s = a.sources || {}, u = L();
  return `${a.original ? originalCard(a.original) + xEmbed(a.original) : a.paper ? paperCard(a.paper) : ""}${quickHtml(a, u)}
    <p class="lede">${esc(a.summary)}</p>
    <div class="rtoc">${a.sections.map((x, i) => `<button data-goto="sec${i}">${num(i)} ${esc(x.h)}</button>`).join("")}</div>
    ${a.sections.map((x, i) => `<h2 class="sec${x.stamp ? " has-stamp" : ""}" id="sec${i}"><span>${num(i)}</span>${esc(x.h)}${x.stamp && u.stamp?.[x.stamp] ? `<em class="stamp st-${x.stamp}">${u.stamp[x.stamp]}</em>` : ""}</h2>${blocks(x.blocks)}`).join("")}
    <div class="srcbox">
      ${s.main ? `<div><label>${u.src}</label><p>${esc(s.main.title)} · ${esc(s.main.publisher)} · ${esc(s.main.date)} · <a href="${esc(s.main.url)}" target="_blank" rel="noopener">${u.srcLink}</a></p></div>` : ""}
      ${s.more?.length ? `<div><label>${u.more}</label><p>${s.more.map(m => `<a href="${esc(m.url)}" target="_blank" rel="noopener">${esc(m.label)} ↗</a>`).join(" · ")}</p></div>` : ""}
      ${s.note ? `<div><label>${u.note}</label><p>${esc(s.note)}</p></div>` : ""}
      ${needsCoi(a) ? `<div><label>${u.coi}</label><p>${u.coiText}</p></div>` : ""}
    </div>`;
}

/* ---------------- 以下只在浏览器里运行 ---------------- */

function makeScene(W, H) {
  const c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d");
  let g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#3b4352"); g.addColorStop(.62, "#2b313b"); x.fillStyle = g; x.fillRect(0, 0, W, H);
  x.fillStyle = "#1f232a"; x.fillRect(0, H * .62, W, H * .38);
  x.fillStyle = "rgba(0,0,0,.45)"; x.beginPath(); x.ellipse(W * .5, H * .8, W * .17, H * .05, 0, 0, Math.PI * 2); x.fill();
  const cx = W * .5, cy = H * .52, r = H * .26; g = x.createRadialGradient(cx - r * .35, cy - r * .4, r * .05, cx, cy, r);
  g.addColorStop(0, "#fff1c9"); g.addColorStop(.18, "#f2a24a"); g.addColorStop(.7, "#b8641f"); g.addColorStop(1, "#4a2408");
  x.fillStyle = g; x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); x.fill();
  return x.getImageData(0, 0, W, H).data;
}

function setupBeforeAfter(fig, rm) {
  const [ca, cb] = fig.querySelectorAll("canvas"), lab = fig.querySelector("[data-n]"), W = 320, H = 200;
  ca.width = cb.width = W; ca.height = cb.height = H;
  const clean = makeScene(W, H), A = ca.getContext("2d"), B = cb.getContext("2d");
  const imB = B.createImageData(W, H); imB.data.set(clean); B.putImageData(imB, 0, 0);
  const imA = A.createImageData(W, H); let n = 1, raf = null, last = 0, hold = 0;
  const draw = n => { const amp = 190 / Math.sqrt(n), d = imA.data; for (let i = 0; i < d.length; i += 4) { const r = (Math.random() - .5) * amp; d[i] = clean[i] + r; d[i + 1] = clean[i + 1] + r * .92; d[i + 2] = clean[i + 2] + r * .85; d[i + 3] = 255; } A.putImageData(imA, 0, 0); lab.textContent = L().sample(n); };
  const frame = t => { raf = requestAnimationFrame(frame); if (t - last < 80) return; last = t; if (n > 40) { if (++hold > 20) { n = 1; hold = 0; } return; } draw(n++); };
  fig._start = () => { if (rm) { draw(4); return; } if (!raf) raf = requestAnimationFrame(frame); };
  fig._stop = () => { if (raf) { cancelAnimationFrame(raf); raf = null; } };
  draw(1);
}

/* 滚进屏幕才播放；离开就停；「减少动态」时直接显示终态 */
let figIO = null;
export function initFigures(root) {
  LANG = String(document.documentElement.lang || "").startsWith("en") ? "en" : "zh";
  root.querySelectorAll(".aisum-tabs").forEach(t => t.addEventListener("click", e => {
    const b = e.target.closest("[data-sum]"); if (!b) return;
    const box = t.closest(".aisum");
    t.querySelectorAll("[data-sum]").forEach(x => { const on = x === b; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on); });
    box.querySelectorAll("[data-sum-panel]").forEach(el => { el.hidden = el.dataset.sumPanel !== b.dataset.sum; });
  }));
  root.querySelectorAll(".quiz").forEach(q => q.addEventListener("click", e => {
    const o = e.target.closest(".qz-o"); if (!o) return;
    const ok = +o.dataset.i === +q.dataset.answer;
    q.querySelectorAll(".qz-o").forEach(b => b.classList.toggle("right", +b.dataset.i === +q.dataset.answer && ok));
    o.classList.toggle("wrong", !ok); q.classList.toggle("done", ok);
    const w = q.querySelector(".qz-why"); w.hidden = false; w.classList.toggle("ok", ok);
  }));
  if (!root._copy) { root._copy = true; root.addEventListener("click", e => {
    const b = e.target.closest("[data-copy]"); if (!b) return;
    const blk = b.closest(".codeblk"), say = b.closest(".say-box");
    const txt = blk ? [...blk.querySelectorAll(".cl")].map(l => l.textContent.replace(/^ $/, "")).join("\n") : say ? say.querySelector(".say-t").textContent : "";
    if (!txt) return;
    const show = ok => { b.textContent = ok ? L().copied : L().copyFail; b.classList.toggle("ok", ok); clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = L().copy; b.classList.remove("ok"); }, 1600); };
    const legacy = () => { const t = document.createElement("textarea"); t.value = txt; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0"; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch (_) {} t.remove(); show(ok); };
    if (navigator.clipboard?.writeText) navigator.clipboard.writeText(txt).then(() => show(true), legacy); else legacy();
  }); }
  const rm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!figIO && "IntersectionObserver" in window) figIO = new IntersectionObserver(es => es.forEach(e => { const f = e.target; if (e.isIntersecting) { f.classList.add("in"); f._start && f._start(); } else f._stop && f._stop(); }), { threshold: .25 });
  root.querySelectorAll(".fig").forEach(f => {
    if (f.dataset.type === "beforeafter") setupBeforeAfter(f, rm);
    if (f.dataset.type === "lab") setupLab(f);
    if (rm || !figIO) { f.classList.add("in"); f._start && f._start(); } else figIO.observe(f);
  });
}
