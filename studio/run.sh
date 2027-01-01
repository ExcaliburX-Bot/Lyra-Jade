#!/bin/bash
# 灵感引擎每日运行入口（launchd 每天调用；也可以手动跑：bash ~/LyraJadeStudio/repo/studio/run.sh --dry-run）
# 做的事：读配置和钥匙串里的密钥 → 把专用仓库同步到最新的 main 和 data → 跑 scripts/ideas-daily.mjs → 写日志
# 整个脚本包在函数里：运行中仓库更新了这个文件也不影响本次执行
main() {
  set -euo pipefail
  local REPO BASE LOG LOCK
  REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
  BASE="$(dirname "$REPO")"
  export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
  mkdir -p "$BASE/logs"
  LOG="$BASE/logs/ideas-$(date +%Y-%m-%d).log"

  # 同一时间只跑一个
  LOCK="$BASE/.run.lock"
  # 上次中途断电或被强制结束，锁会留下来；超过 6 小时就当作废
  [ -d "$LOCK" ] && [ -n "$(find "$LOCK" -maxdepth 0 -mmin +360)" ] && rmdir "$LOCK"
  if ! mkdir "$LOCK" 2>/dev/null; then echo "$(date '+%F %T') 上一次还没跑完，跳过" >> "$LOG"; return 0; fi
  # 现在就把路径写进去：退出时函数已经结束，$LOCK 读不到，锁删不掉，以后每天都会被跳过
  trap "rmdir '$LOCK' 2>/dev/null || true" EXIT

  # 配置（不含密钥）
  set -a; [ -f "$BASE/config.env" ] && . "$BASE/config.env"; set +a

  # 密钥：从钥匙串读，只放进这次运行的环境变量
  local k v
  for k in GH_TOKEN XAI_API_KEY ANTHROPIC_API_KEY DEEPSEEK_API_KEY R2_ACCESS_KEY_ID R2_SECRET_ACCESS_KEY; do
    v="$(security find-generic-password -s lyra-jade-ideas -a "$k" -w 2>/dev/null || true)"
    [ -n "$v" ] && export "$k=$v"
  done

  {
    echo "===== $(date '+%F %T') 开始 $* ====="
    cd "$REPO"
    # 这是流水线专用的检出：每次都强制回到远端最新状态，不要在这里手工改文件
    git fetch -q origin main data
    git checkout -q main
    git reset -q --hard origin/main
    git clean -fdq content/ideas
    git -C data reset -q --hard origin/data
    git -C data clean -fdq sources ideas
    # 跑的时候不让电脑睡着
    caffeinate -i node scripts/ideas-daily.mjs "$@"
    echo "===== $(date '+%F %T') 结束 ====="
  } >> "$LOG" 2>&1
}
main "$@"
