# 给 agent 的安装说明：在这台 Mac Studio 上装「灵感引擎」每日流水线

你是在用户的 Mac Studio 上运行的 agent。请按下面的步骤安装，做完一步、检查一步，再做下一步。

装好以后，这台电脑每天 7:20 会自动：收集 AI 新线索 → 用本地模型 Qwen4 打分 → 用写稿模型写成条目 → 在 GitHub 上开一个 PR，等用户合并。

- 仓库：`ExcaliburX-Bot/Lyra-Jade`（公开）
- 安装位置：`~/LyraJadeStudio`
- 它还每 30 分钟叫一次网站的新闻抓取（`ai.lyrajade.tick`），不花钱
- 更细的说明：`~/LyraJadeStudio/repo/studio/README.md`（装完才有）

## 先看：哪些事不能做

1. **不碰密钥。** 不要让用户把密钥或令牌发给你，不要替他输入，也不要运行会把密钥显示出来的命令，比如 `security … -w`、`env`、`printenv`。存密钥由用户自己在「终端」里做（第 5 步）。
2. **不用 `sudo`，不改系统设置。** 需要管理员密码的事，告诉用户怎么做，由他来做。
3. **不改 `~/LyraJadeStudio/repo` 里的文件。** 这份仓库每次运行都会重置，改了也留不住。脚本报错时，把报错原文交给用户，不要自己打补丁。唯一要改的文件是 `~/LyraJadeStudio/config.env`。
4. **没有用户同意，不正式运行。** 正式运行会推送到 GitHub、开 PR，还会花写稿模型的钱。试运行（`--dry-run`）不推送，但也会调用写稿模型。
5. **不合并、不关闭任何 PR，不删用户已有的 Ollama 模型。**
6. 同一步失败两次就停下，把日志最后 30 行交给用户。

带 **【停】** 的地方，要等用户回复再继续。

## 第 1 步：检查电脑

```bash
uname -sm
sw_vers -productVersion
echo "内存 $(( $(sysctl -n hw.memsize) / 1073741824 )) GB"
df -h ~ | tail -1
command -v brew || ls /opt/homebrew/bin/brew
ls -a ~/LyraJadeStudio 2>/dev/null
curl -fsS --max-time 2 http://localhost:11434/api/version
```

| 看什么 | 合格 | 不合格怎么办 |
| --- | --- | --- |
| 系统 | `Darwin arm64` | 停下，告诉用户这台机器不合适 |
| 内存 | 32 GB 以上；48 GB 以上更宽裕 | 不到 32 GB：**【停】** 告诉用户 Qwen4 放不下，问他要不要改用 `qwen3.6:35b-a3b`（约 23 GB）或别的小模型 |
| 空闲硬盘 | 60 GB 以上（模型约 37 GB） | **【停】** 请用户先腾出空间 |
| Homebrew | 能找到 `brew` | **【停】** 请用户自己到 https://brew.sh 复制安装命令运行（要输入开机密码） |
| `~/LyraJadeStudio` | 没有 | 有：以前装过。照常往下做，第 3 步先做「以前装过」那两行 |
| 最后一行 | 连不上，或版本在 0.40.21 以上 | 版本更旧，又不是用 Homebrew 装的（`brew list --formula ollama` 报错）：**【停】** 请用户更新或退出 Ollama 桌面版 |

你要在用户**已登录的桌面环境**里运行，不要通过 SSH：定时任务和钥匙串都依赖登录状态。如果你在沙盒里运行，需要能联网，并且能写 `~/LyraJadeStudio` 和 `~/Library/LaunchAgents`。

## 第 2 步：确认安装脚本是修好的版本

```bash
curl -fsSL https://raw.githubusercontent.com/ExcaliburX-Bot/Lyra-Jade/main/studio/install.sh | grep -c 'OLLAMA_MIN=0.40.21'
```

输出 `1` 才能继续。输出 `0` 说明修复还没合并：**【停】** 告诉用户「请先合并 PR #836」。旧脚本在 macOS 上会装到一半中断。

## 第 3 步：安装

**以前装过**（有 `~/LyraJadeStudio/config.env`）才要先做这两行：旧配置会保留，不改的话会去下载旧模型。

```bash
sed -i '' 's/^LOCAL_LLM_MODEL=.*/LOCAL_LLM_MODEL=qwen4:35b-a3b/' ~/LyraJadeStudio/config.env
rmdir ~/LyraJadeStudio/.run.lock 2>/dev/null
```

要下载约 37 GB，可能要很久，所以放到后台运行：

```bash
nohup /bin/bash -c 'set -o pipefail; curl -fsSL https://raw.githubusercontent.com/ExcaliburX-Bot/Lyra-Jade/main/studio/install.sh | /bin/bash; echo "EXIT $?"' > ~/lyrajade-install.log 2>&1 &
```

每隔几分钟看一次，直到出现 `EXIT`：

```bash
grep -aE "▶|⚠|✅|EXIT|rror" ~/lyrajade-install.log; tail -c 200 ~/lyrajade-install.log
```

`✅ 安装完成` 加 `EXIT 0` 才算成功。有 `⚠` 就按它的提示处理。这个命令可以重复运行，已经装好的部分会跳过。

## 第 4 步：确认装好了，试一下本地模型

```bash
launchctl print "gui/$(id -u)/ai.lyrajade.ideas" | grep -E "state|path"
ollama list | grep qwen4
grep -E "^(LOCAL_LLM_MODEL|WG_PROVIDER|RUN_HOUR|RUN_MINUTE)=" ~/LyraJadeStudio/config.env
bash ~/LyraJadeStudio/repo/studio/run.sh --leads; echo "EXIT $?"
tail -40 ~/LyraJadeStudio/logs/ideas-$(date +%F).log
```

最后两行会收集今天的线索，让 Qwen4 打分，不写稿、不花钱。第一次要载入模型，可能要几分钟。

- 合格：日志里的线索前面有分数，例如 `[8 now]`。
- 不合格：前面是 `[-]`，或者写着「本地模型不可用」「一条分都没打出来」。看文末的表。

## 第 5 步【停】：请用户存密钥

把下面这段话发给用户，然后等他说「存好了」：

> 请你自己做这三件事，密钥不要发给我：
>
> 1. **建 GitHub 令牌：** 打开这个链接，名称、有效期和权限都已经填好：https://github.com/settings/personal-access-tokens/new?name=lyra-jade-studio&description=Mac+Studio+daily+pipeline&target_name=ExcaliburX-Bot&expires_in=365&contents=write&pull_requests=write&actions=write
>    你只要把 Repository access 改成 **Only select repositories → Lyra-Jade**，看一眼 Resource owner 是不是 ExcaliburX-Bot、权限是不是 Contents、Pull requests 和 Actions 都为 Read and write，再点 Generate token，复制下来。
> 2. **准备写稿模型的密钥：** DeepSeek、xAI（Grok）、Anthropic（Claude）选一家。网站现在用的是 DeepSeek，在 https://platform.deepseek.com/api_keys 新建一个。
> 3. **存进钥匙串：** 打开「终端」，运行 `bash ~/LyraJadeStudio/repo/studio/secrets.sh GH_TOKEN DEEPSEEK_API_KEY`（选了别家，就把后一个换成 `XAI_API_KEY` 或 `ANTHROPIC_API_KEY`）。它只问这两项：每项输入 `y`，再粘贴两遍。粘贴时屏幕上不显示，是正常的。
>
> 存好以后告诉我：你选的是哪一家？

Cloudflare R2（存视频和图片）可以先不设：不设时视频跳过，图片引用原地址。用户想设，就照 README 的「一、3」做。

用户回复后，只检查有没有，不看内容：

```bash
for k in GH_TOKEN DEEPSEEK_API_KEY XAI_API_KEY ANTHROPIC_API_KEY; do
  security find-generic-password -s lyra-jade-ideas -a "$k" >/dev/null 2>&1 && echo "$k 已存" || echo "$k 没有"
done
```

## 第 6 步：把写稿模型改成用户选的那家

默认是 `xai`。按用户的选择填 `deepseek`、`xai` 或 `anthropic`，例如：

```bash
sed -i '' 's/^WG_PROVIDER=.*/WG_PROVIDER=deepseek/' ~/LyraJadeStudio/config.env
grep ^WG_PROVIDER= ~/LyraJadeStudio/config.env
```

## 第 7 步：检查环境

```bash
bash ~/LyraJadeStudio/repo/studio/run.sh --doctor; echo "EXIT $?"
tail -20 ~/LyraJadeStudio/logs/ideas-$(date +%F).log
```

每一行都是 `✓`、并且 `EXIT 0` 才继续。有 `✗` 就看文末的表。

## 第 8 步：试写两件（不推送）

```bash
bash ~/LyraJadeStudio/repo/studio/run.sh --dry-run --max 2; echo "EXIT $?"
tail -60 ~/LyraJadeStudio/logs/ideas-$(date +%F).log
git -C ~/LyraJadeStudio/repo status --short content/ideas
```

这一步可能要十几分钟，你的命令有时间限制的话，也放到后台运行。看到「写好 2 件」最好；「写好 0 件」不一定是出错，把日志里的原因告诉用户。

## 第 9 步【停】：问用户要不要正式跑一次

把试写的标题和日志里的重要提示告诉用户，再问：「要现在正式跑一次吗？会推送到 GitHub，并开一个 PR 等你合并。」用户同意后再运行（用户一开始就说过「试写没问题就直接正式跑」，而且试写没有报错，就不用再问）：

```bash
launchctl kickstart "gui/$(id -u)/ai.lyrajade.ideas"
```

它在后台跑。过一会儿看日志，出现「PR：https://…」就成功了，把这个地址交给用户：

```bash
tail -30 ~/LyraJadeStudio/logs/ideas-$(date +%F).log
```

用户不想现在跑也没关系，明天 7:20 会自动跑。

再看一眼新闻抓取的定时触发：

```bash
bash ~/LyraJadeStudio/repo/studio/tick.sh; tail -3 ~/LyraJadeStudio/logs/tick-$(date +%Y-%m).log
```

最后一行是「已触发抓取」或「不触发：… 分钟前刚抓过」就对了。写着「令牌没有 Actions 读写权限」，请用户按 README 的「升级」第 1 步给令牌加上权限，令牌的值不变，不用重新存。

## 第 10 步：请用户改两处系统设置

> - 系统设置 → 能耗：打开「显示器关闭时防止自动进入睡眠」和「断电后自动启动」。
> - 保持这个账户登录，不要注销。锁屏没关系。

## 最后：这样汇报

```
安装结果：成功 / 停在第 N 步
本地模型：qwen4:35b-a3b，Ollama 版本 …，打分正常 / 不正常
写稿模型：…
检查环境：全部 ✓ / 有 ✗：…
试写：写好 N 件（标题：…）
正式运行：PR 地址 / 用户选择等明天
还要用户做的：…
```

## 出错时看这里

| 现象 | 怎么办 |
| --- | --- |
| 提示 `unbound variable` | 用的是旧脚本。回到第 2 步 |
| 拉取 Qwen4 失败，提示要更新 Ollama | `brew upgrade ollama`，`brew services restart ollama`，再 `ollama pull qwen4:35b-a3b` |
| 升级后 `curl -s http://localhost:11434/api/version` 还是旧版本 | Ollama 桌面版占着端口。请用户更新它或退出它，再 `brew services restart ollama` |
| 一条分都没打出来，或打分非常慢 | `ollama ps` 看模型是不是 100% GPU。内存不够就问用户要不要换回 `qwen3.6:35b-a3b`：改 `config.env` 里的 `LOCAL_LLM_MODEL`，再重新运行安装命令 |
| doctor 里「GitHub 令牌」或「可推送」是 ✗ | 令牌没存、过期或权限不够。请用户重新建，再运行 `bash ~/LyraJadeStudio/repo/studio/secrets.sh GH_TOKEN` |
| doctor 里「写稿模型密钥」是 ✗ | `WG_PROVIDER` 和存的密钥不是同一家，或者没存。回到第 5、6 步 |
| 日志写着「上一次还没跑完，跳过」 | 先看是不是真的还在跑：`pgrep -fl ideas-daily`。没有在跑，就 `rmdir ~/LyraJadeStudio/.run.lock` |
| 钥匙串弹窗要求允许访问 | 请用户点「始终允许」 |

停用：`launchctl bootout "gui/$(id -u)/ai.lyrajade.ideas"`，新闻抓取那项是 `ai.lyrajade.tick`。恢复：重新运行安装命令。
