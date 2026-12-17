#!/bin/bash
# 定时触发「抓取」和「写稿」（launchd 每半小时调用一次；也可以手动跑：bash ~/LyraJadeStudio/repo/studio/tick.sh --dry-run）
# GitHub 自带的定时任务经常被推迟或跳过，这里改用 workflow_dispatch 按时触发；判断逻辑在 scripts/lib/tick.mjs
main() {
  set -euo pipefail
  local REPO BASE LOG k v
  REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
  BASE="$(dirname "$REPO")"
  export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
  mkdir -p "$BASE/logs"
  LOG="$BASE/logs/tick-$(date +%Y-%m-%d).log"
  set -a; [ -f "$BASE/config.env" ] && . "$BASE/config.env"; set +a
  [ "${TICK_ON:-on}" = "on" ] || { echo "$(date '+%F %T') TICK_ON=${TICK_ON}，不触发" >> "$LOG"; return 0; }
  v="$(security find-generic-password -s lyra-jade-ideas -a GH_TOKEN -w 2>/dev/null || true)"
  [ -n "$v" ] && export GH_TOKEN="$v"
  export TICK_STATE="${TICK_STATE:-$BASE/tick-state.json}"
  cd "$REPO" && node scripts/tick.mjs "$@" >> "$LOG" 2>&1
}
main "$@"
