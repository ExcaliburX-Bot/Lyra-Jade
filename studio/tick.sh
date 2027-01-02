#!/bin/bash
# 按时触发「抓取」（launchd 每 30 分钟调用一次；也可以手动看一眼：bash ~/LyraJadeStudio/repo/studio/tick.sh --dry-run）
# 不碰本机的仓库文件，和每天的灵感引擎互不影响。判断逻辑在 scripts/tick.mjs
main() {
  set -euo pipefail
  local REPO BASE LOG v
  REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
  BASE="$(dirname "$REPO")"
  export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
  mkdir -p "$BASE/logs"
  LOG="$BASE/logs/tick-$(date +%Y-%m).log"
  set -a; [ -f "$BASE/config.env" ] && . "$BASE/config.env"; set +a
  if [ "${TICK_ON:-on}" != "on" ]; then return 0; fi
  v="$(security find-generic-password -s lyra-jade-ideas -a GH_TOKEN -w 2>/dev/null || true)"
  if [ -n "$v" ]; then export GH_TOKEN="$v"; fi
  node "$REPO/scripts/tick.mjs" "$@" >> "$LOG" 2>&1
}
main "$@"
