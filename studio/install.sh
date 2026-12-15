#!/bin/bash
# 在 Mac Studio 上一次性安装灵感引擎流水线（可以重复运行：已装好的会跳过）
# 用法：curl -fsSL https://raw.githubusercontent.com/ExcaliburX-Bot/Lyra-Jade/main/studio/install.sh | bash
#   或：bash install.sh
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
fi
cd "$BASE/repo"
# 推送用钥匙串里的 GH_TOKEN（run.sh 运行时读出来放进环境变量），不在磁盘上存令牌
git config --local credential.helper ""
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

say "5/6 本地模型：$LOCAL_LLM_MODEL（约 24 GB，第一次下载要一会儿）"
brew services start ollama >/dev/null 2>&1 || true
sleep 3
if [[ "$LOCAL_LLM_URL" == *11434* ]]; then ollama pull "$LOCAL_LLM_MODEL"; else echo "  用的不是 Ollama（$LOCAL_LLM_URL），跳过下载"; fi

say "6/6 每天 ${RUN_HOUR}:$(printf %02d "$RUN_MINUTE") 自动运行；每半小时触发抓取、写稿（launchd）"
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

# 定时触发「抓取」「写稿」：GitHub 自带的定时任务经常被推迟或跳过，由这台机器每 ${TICK_EVERY_MINUTES:-30} 分钟按时触发一次
TLABEL="ai.lyrajade.tick"
TPLIST="$HOME/Library/LaunchAgents/$TLABEL.plist"
cat > "$TPLIST" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$TLABEL</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$BASE/repo/studio/tick.sh</string></array>
  <key>StartInterval</key><integer>$(( ${TICK_EVERY_MINUTES:-30} * 60 ))</integer>
  <key>StandardOutPath</key><string>$BASE/logs/launchd-tick.log</string>
  <key>StandardErrorPath</key><string>$BASE/logs/launchd-tick.log</string>
  <key>RunAtLoad</key><true/>
</dict>
</plist>
PLIST
launchctl bootout "gui/$(id -u)/$TLABEL" >/dev/null 2>&1 || true
launchctl bootstrap "gui/$(id -u)" "$TPLIST"
echo "  已登记定时触发 $TLABEL（每 ${TICK_EVERY_MINUTES:-30} 分钟触发抓取、写稿）"

cat <<EOF

✅ 安装完成。接下来：
  1. 存密钥：          bash $BASE/repo/studio/secrets.sh
  2. 改配置（R2 等）：  open -e $BASE/config.env
  3. 检查环境：        bash $BASE/repo/studio/run.sh --doctor ; tail -30 $BASE/logs/ideas-\$(date +%F).log
  4. 试跑一次（不推送）：bash $BASE/repo/studio/run.sh --dry-run --max 2
  5. 手动正式跑一次：   launchctl kickstart "gui/\$(id -u)/$LABEL"
  6. 看定时触发：      bash $BASE/repo/studio/tick.sh --dry-run ; tail -5 $BASE/logs/tick-\$(date +%F).log
EOF
