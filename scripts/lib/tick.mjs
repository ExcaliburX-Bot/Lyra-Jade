/* 定时触发的决策（studio/tick.sh 每半小时调一次 scripts/tick.mjs）。
   GitHub 的定时任务经常被推迟或干脆不跑（抓取一天只跑两三次、写稿一天一次），
   所以改由 Mac Studio 按时用 workflow_dispatch 触发；这里只放不联网、可测试的判断逻辑。 */

/* 和 data 分支打交道的工作流共用 data-writer 并发组：同一组里新排队的会把旧的排队顶掉，
   所以只要还有一个在排队或在跑，这一轮就什么都不触发 */
export const DATA_WRITERS = ["fetch.yml", "draft.yml", "xwatch.yml"];
const BUSY = new Set(["queued", "in_progress", "waiting", "pending", "requested"]);

export function isBusy(runs = []) {
  return runs.some(r => BUSY.has(r.status) && DATA_WRITERS.some(w => String(r.path || "").endsWith(`/${w}`)));
}

/* 写稿时间点（UTC，"HH:MM"）。返回已经到点、还没触发过的最近一个时间点；超过 graceMin 分钟的就不补了 */
export function dueSlot(now, slots, last, graceMin = 180) {
  const t = now.getTime();
  let best = null;
  for (const dayOff of [0, -1]) {
    for (const s of slots) {
      const [h, m] = s.split(":").map(Number);
      const d = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + dayOff, h, m));
      if (d.getTime() <= t && t - d.getTime() <= graceMin * 60000 && (!best || d > best)) best = d;
    }
  }
  if (!best) return null;
  const key = best.toISOString().slice(0, 16);
  return last && key <= last ? null : key;
}

/* 紧急稿：官方或一手、分数够高、最近发布、还没写过也没被跳过、之前没有为它触发过的候选，取分数最高的一个 */
export function pickUrgent({ candidates = [], drafted = [], skipped = [], dispatched = [], minScore = 6.5, maxAgeHours = 48, now = new Date() }) {
  const no = new Set([...drafted, ...skipped, ...dispatched]);
  const fresh = c => !c.published || now.getTime() - Date.parse(c.published) <= maxAgeHours * 3600000;
  return candidates
    .filter(c => (c.tier === "official" || c.tier === "primary") && Number(c.score) >= minScore && !no.has(c.id) && fresh(c))
    .sort((a, b) => b.score - a.score)[0] || null;
}

/* 这一轮做什么：忙就等；有紧急稿先写紧急稿；到写稿时间点就写稿；否则距上次抓取够久就抓取 */
export function decide({ now = new Date(), runs = [], state = {}, data = {}, cfg = {} }) {
  const s = { lastFetch: null, lastSlot: null, dispatched: [], ...state };
  if (isBusy(runs)) return { action: "none", reason: "data-writer 组里还有工作流在排队或运行", state: s };
  const urgent = pickUrgent({ ...data, dispatched: s.dispatched, minScore: cfg.urgentScore ?? 6.5, now });
  if (urgent) {
    return { action: "draft", inputs: { id: urgent.id }, reason: `紧急稿：${urgent.title}（${urgent.score} 分）`,
      state: { ...s, dispatched: [...s.dispatched, urgent.id].slice(-200) } };
  }
  const slot = dueSlot(now, cfg.slots || [], s.lastSlot);
  if (slot) {
    return { action: "draft", inputs: cfg.top ? { top: String(cfg.top) } : {}, reason: `写稿时间点 ${slot} UTC`, state: { ...s, lastSlot: slot } };
  }
  const every = (cfg.fetchMinutes ?? 30) * 60000;
  if (!s.lastFetch || now.getTime() - Date.parse(s.lastFetch) >= every - 120000) {
    return { action: "fetch", inputs: {}, reason: "定时抓取", state: { ...s, lastFetch: now.toISOString() } };
  }
  return { action: "none", reason: "还没到时间", state: s };
}
