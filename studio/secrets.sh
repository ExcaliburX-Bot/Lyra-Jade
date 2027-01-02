#!/bin/bash
# 把密钥存进 macOS 钥匙串（服务名 lyra-jade-ideas）。输入时屏幕不显示；已有的会被覆盖。
# 用法：bash secrets.sh            依次询问全部密钥（直接回车跳过某一项）
#       bash secrets.sh GH_TOKEN   只设这一项
set -euo pipefail
SERVICE=lyra-jade-ideas
NAMES=(GH_TOKEN XAI_API_KEY ANTHROPIC_API_KEY DEEPSEEK_API_KEY R2_ACCESS_KEY_ID R2_SECRET_ACCESS_KEY)
DESC_GH_TOKEN="GitHub 令牌（只授权 Lyra-Jade 仓库：Contents、Pull requests、Actions 读写）"
DESC_XAI_API_KEY="xAI（Grok）密钥，写稿模型用 xai 时需要"
DESC_ANTHROPIC_API_KEY="Anthropic（Claude）密钥，写稿模型用 anthropic 时需要"
DESC_DEEPSEEK_API_KEY="DeepSeek 密钥，写稿模型用 deepseek 时需要"
DESC_R2_ACCESS_KEY_ID="Cloudflare R2 的 Access Key ID"
DESC_R2_SECRET_ACCESS_KEY="Cloudflare R2 的 Secret Access Key"

[ $# -gt 0 ] && NAMES=("$@")
for n in "${NAMES[@]}"; do
  d="DESC_$n"; echo; echo "▶ ${n}：${!d:-}"
  have=""; security find-generic-password -s "$SERVICE" -a "$n" >/dev/null 2>&1 && have="（已存过，回车跳过保持不变）"
  read -r -p "  要设置吗？[y/N]$have " yn
  [[ "$yn" =~ ^[Yy]$ ]] || continue
  # -w 放在最后不带值：由 security 自己提示输入两次，密钥不会出现在命令行和进程列表里
  security add-generic-password -U -s "$SERVICE" -a "$n" -w
  echo "  ✓ 已存入钥匙串"
done
echo; echo "完成。查看已存的名字：security dump-keychain | grep -A4 lyra-jade-ideas | grep acct"
