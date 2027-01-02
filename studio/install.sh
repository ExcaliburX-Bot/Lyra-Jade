#!/bin/bash
# 在 Mac Studio 上一次性安装灵感引擎流水线（可以重复运行：已装好的会跳过）
# 用法：curl -fsSL https://raw.githubusercontent.com/ExcaliburX-Bot/Lyra-Jade/main/studio/install.sh | bash
#   或：bash install.sh
# 变量后面紧跟中文时一定写成 ${变量}：macOS 自带的 bash 会把中文标点的字节当成变量名的一部分，报 unbound variable 后中断
set -euo pipefail
BASE="$HOME/LyraJadeStudio"
REPO_SLUG="${IDEAS_REPO:-ExcaliburX-Bot/Lyra-Jade}"
LABEL="ai.lyrajade.ideas"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
say() { printf "\n\033[1m▶ %s\033[0m\n" "$*"; }

[ "$(uname -s)" = "Darwin" ] || { echo "只支持 macOS"; exit 1; }
[ "$(uname -m)" = "arm64" ] || echo "提示：不是 Apple 芯片，本地模型会很慢"

say "1/6 检查 Homebrew"
if ! command -v brew >/dev/null 2>&1; then
  [ -x /opt/homebrew/bin/brew ] && eval "$(/opt/homebrew/bin/brew shellenv)"
fi
if ! command -v brew >/dev/null 2>&1; then
  echo "还没装 Homebrew。先在终端运行下面这行（官方安装命令），装好后重新运行本脚本："
  echo '  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
  exit 1
fi

say "2/6 安装工具：node git ffmpeg yt-dlp rclone ollama"
for p in node git ffmpeg yt-dlp rclone ollama; do
  if brew list --formula "$p" >/dev/null 2>&1; then echo "  已装 $p"; else brew install "$p"; fi
done
node -e 'process.exit(Number(process.versions.node.split(".")[0])>=22?0:1)' || { echo "Node 版本低于 22，运行 brew upgrade node"; exit 1; }

say "3/6 下载仓库到 $BASE/repo"
mkdir -p "$BASE/logs"
if [ ! -d "$BASE/repo/.git" ]; then
  git clone -q "https://github.com/$REPO_SLUG.git" "$BASE/repo"
  cd "$BASE/repo"
else
  # 以前装过（或装到一半停了）：先换成最新的脚本和默认配置
  cd "$BASE/repo"
  git fetch -q origin main && git checkout -q main && git reset -q --hard origin/main
fi
# 推送用钥匙串里的 GH_TOKEN（run.sh 运行时读出来放进环境变量），不在磁盘上存令牌
git config --local --unset-all credential.helper 2>/dev/null || true   # 重复运行时先清掉上次设的，否则 git 报错、安装中断
git config --local --add credential.helper ""
git config --local --add credential.helper '!f() { echo username=x-access-token; echo "password=$GH_TOKEN"; }; f'
git config --local user.name "lyra-jade-studio"
git config --local user.email "lyra-jade-studio@users.noreply.github.com"
git fetch -q origin data
[ -e data/.git ] || git worktree add -q data data
echo "  仓库就绪：$(git log --oneline -1)"

say "4/6 配置文件 $BASE/config.env"
[ -f "$BASE/config.env" ] || cp studio/config.example.env "$BASE/config.env"
set -a; . "$BASE/config.env"; set +a
echo "  打开改一下（R2 等）：open -e $BASE/config.env"

say "5/6 本地模型：${LOCAL_LLM_MODEL}（Qwen4 约 37 GB，第一次下载要一会儿）"
brew services start ollama >/dev/null 2>&1 || true
if [[ "$LOCAL_LLM_URL" == *11434* ]]; then
  # 第一次启动要等几秒；下载失败也继续往下装，以后补下就行
  ollama_wait() { for _ in $(seq 1 15); do curl -fsS -o /dev/null --max-time 2 "$LOCAL_LLM_URL/api/version" 2>/dev/null && return 0; sleep 2; done; return 0; }
  ollama_ver() { curl -fsS --max-time 2 "$LOCAL_LLM_URL/api/version" 2>/dev/null | sed -E 's/.*"version" *: *"([0-9.]+).*/\1/' || true; }
  ollama_old() { node -e 'const [a,b]=process.argv.slice(1).map(v=>v.split(".").map(Number));for(let i=0;i<3;i++)if((a[i]||0)!==(b[i]||0))process.exit((a[i]||0)<(b[i]||0)?0:1);process.exit(1)' "${1:-0}" "$OLLAMA_MIN"; }
  OLLAMA_MIN=0; if [[ "$LOCAL_LLM_MODEL" == qwen4* ]]; then OLLAMA_MIN=0.40.21; fi
  ollama_wait; VER="$(ollama_ver)"
  if ollama_old "$VER"; then
    echo "  Qwen4 要 Ollama $OLLAMA_MIN 以上，现在是 ${VER:-没在运行}，先升级"
    brew upgrade ollama || true
    brew services restart ollama >/dev/null 2>&1 || true
    sleep 3; ollama_wait; VER="$(ollama_ver)"
    if ollama_old "$VER"; then echo "  ⚠ 正在运行的 Ollama 还是旧版（${VER:-没在运行}），多半是 Ollama 桌面版占着端口：更新它或退出它，再重新运行本脚本"; fi
  fi
  ollama pull "$LOCAL_LLM_MODEL" || echo "  ⚠ 模型没下载成功，其他步骤照常。稍后运行：brew upgrade ollama; brew services restart ollama; ollama pull $LOCAL_LLM_MODEL"
else
  echo "  用的不是 Ollama（${LOCAL_LLM_URL}），跳过下载"
fi

say "6/6 定时任务（launchd）：每天 ${RUN_HOUR}:$(printf %02d "$RUN_MINUTE") 跑灵感引擎，按时触发新闻抓取"
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$BASE/repo/studio/run.sh</string></array>
  <key>StartCalendarInterval</key><dict><key>Hour</key><integer>$RUN_HOUR</integer><key>Minute</key><integer>$RUN_MINUTE</integer></dict>
  <key>StandardOutPath</key><string>$BASE/logs/launchd.log</string>
  <key>StandardErrorPath</key><string>$BASE/logs/launchd.log</string>
  <key>RunAtLoad</key><false/>
</dict>
</plist>
EOF
launchctl bootout "gui/$(id -u)/$LABEL" >/dev/null 2>&1 || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "  已登记定时任务 $LABEL"

# 按时触发网站的「抓取」：GitHub 自带的定时任务常被推迟，由这台电脑来叫（studio/tick.sh）
TICK_LABEL="ai.lyrajade.tick"
TICK_PLIST="$HOME/Library/LaunchAgents/$TICK_LABEL.plist"
TICK_MIN="${TICK_MINUTES:-30}"
launchctl bootout "gui/$(id -u)/$TICK_LABEL" >/dev/null 2>&1 || true
if [ "${TICK_ON:-on}" = "on" ]; then
  cat > "$TICK_PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$TICK_LABEL</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$BASE/repo/studio/tick.sh</string></array>
  <key>StartInterval</key><integer>$((TICK_MIN * 60))</integer>
  <key>StandardOutPath</key><string>$BASE/logs/launchd.log</string>
  <key>StandardErrorPath</key><string>$BASE/logs/launchd.log</string>
  <key>RunAtLoad</key><true/>
</dict>
</plist>
EOF
  launchctl bootstrap "gui/$(id -u)" "$TICK_PLIST"
  echo "  已登记定时触发 ${TICK_LABEL}：每 ${TICK_MIN} 分钟叫一次「抓取」"
else
  rm -f "$TICK_PLIST"
  echo "  TICK_ON 不是 on，不登记定时触发"
fi

cat <<EOF

✅ 安装完成。接下来：
  1. 存密钥：          bash $BASE/repo/studio/secrets.sh
  2. 改配置（R2 等）：  open -e $BASE/config.env
  3. 检查环境：        bash $BASE/repo/studio/run.sh --doctor ; tail -30 $BASE/logs/ideas-\$(date +%F).log
  4. 试跑一次（不推送）：bash $BASE/repo/studio/run.sh --dry-run --max 2
  5. 手动正式跑一次：   launchctl kickstart "gui/\$(id -u)/$LABEL"
EOF
