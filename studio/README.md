# 在 Mac Studio 上搭灵感引擎的每日流水线

不需要装 Claude。照着下面做一遍，大约一小时，其中一大半是在等模型下载。
搭好后，Mac Studio 每天定时自动做完一整轮，最后在 GitHub 上开一个 PR，你看一眼合并就上线。

## 它每天做什么

```
线索（GitHub 趋势榜 · Show HN · Hugging Face 每日论文）
  → 去重（已收录的、以前看过的都跳过）
  → 本地模型初筛打分（Ollama + Qwen3.6 35B-A3B，不花钱）
  → 取高分的几条，回到原始出处读原文（仓库 README / 作者的 X 帖子 / 项目页），原文存进 data 分支
  → 写稿模型按固定格式写条目（用 Grok、Claude 或 DeepSeek 的接口）
  → 校验：数字回查原文、字段齐全、出处不能是解读站；不过就带着问题重写一次，还不过就放弃
  → 画面：下载原帖视频或仓库演示图 → ffmpeg 转码 → 上传 Cloudflare R2
  → 推一个 ideas/<日期> 分支，开 PR 给你
```

小互灵感库不再自动读取：它的列表和条目数据都走 `/m/` 接口，`xiaohu.ai/robots.txt` 禁止程序抓取，静态条目页里也没有原帖链接。旧配置里的 `xiaohu` 会被跳过并提示。

## 它还按时触发抓取和写稿

GitHub 自带的定时任务经常被推迟或干脆不跑：「抓取」本该每 30 分钟一次，实际一天只跑两三次；「写稿」本该一天四次，实际一天一次。重要发布因此可能晚大半天才写。
所以 Mac Studio 每 30 分钟运行一次 `studio/tick.sh`，用 GitHub 接口按时触发：

- 有官方或一手候选达到 `TICK_URGENT_SCORE`（默认 6.5 分）、48 小时内发布、还没写过：立刻单独写这一篇。
- 到了写稿时间点（默认北京时间 8:17、12:17、18:17、20:17）：触发一次写稿。
- 其余时候：距上次抓取满 30 分钟就触发一次抓取。
- 抓取或写稿还在排队、运行时，这一轮什么都不做（它们共用一个并发组，新排队的会把旧的顶掉）。

GitHub 上原来的定时任务保留，作为这台机器关机时的兜底；重复触发不会重复写同一篇。日志在 `~/LyraJadeStudio/logs/tick-日期.log`。

**已经装好的，升级一次：**

1. 给令牌加权限：GitHub → Settings → Developer settings → Fine-grained tokens → 点开原来那个令牌 → Edit → Repository permissions 里把 **Actions** 改成 **Read and write** → Update。令牌值不变，钥匙串不用动。
2. 在终端运行：
   ```bash
   cd ~/LyraJadeStudio/repo && git fetch -q origin main && git reset -q --hard origin/main && bash studio/install.sh
   bash studio/tick.sh --dry-run; tail -3 ~/LyraJadeStudio/logs/tick-$(date +%F).log
   ```
   最后一行是「fetch：定时抓取」「draft：…」或「none：…」就对了；是 HTTP 403 说明第 1 步的权限还没加上。

## 一、准备（在浏览器里做，大约 15 分钟）

### 1. GitHub 令牌

1. 打开 GitHub → 右上角头像 → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → Generate new token。
2. Resource owner 选 **ExcaliburX-Bot**；Repository access 选 **Only select repositories** → `Lyra-Jade`。
3. Repository permissions 里打开：**Contents：Read and write**、**Pull requests：Read and write**、**Actions：Read and write**（Metadata 会自动变成只读）。
4. 有效期选一年，生成后先别关页面，第三步要存进钥匙串。

### 2. 写稿模型的密钥

用现在写稿流水线同一家就行（GitHub Secrets 里那份看不到明文，需要到对应平台重新生成一个）：
xAI（Grok）、Anthropic（Claude）或 DeepSeek，三选一。

### 3. Cloudflare R2（存视频和图片；可以先跳过，跳过时视频不转存，图片引用原地址）

1. 登录 Cloudflare → **R2 对象存储** → 创建存储桶，名字填 `lyra-jade-media`。
2. 存储桶 → 设置 → **公开访问**：推荐「连接自定义域」（例如 `media.你的域名`）；没有域名就先开「r2.dev 子域」（有速率限制，只适合试用）。记下公开地址。
3. R2 首页右侧 → **管理 R2 API 令牌** → 创建令牌：权限选「对象读和写」，范围只选 `lyra-jade-media`。记下 **Access Key ID** 和 **Secret Access Key**。
4. R2 首页能看到 **账户 ID**，也记下。

## 二、在 Mac Studio 上安装（大约 40 分钟，主要是下载模型）

打开「终端」，粘贴：

```bash
curl -fsSL https://raw.githubusercontent.com/ExcaliburX-Bot/Lyra-Jade/main/studio/install.sh | bash
```

它会：装 Homebrew 里的 node、git、ffmpeg、yt-dlp、rclone、ollama；把仓库下载到 `~/LyraJadeStudio/repo`；下载本地模型（约 24 GB）；登记每天 7:20 自动运行。
如果提示没装 Homebrew，按提示先装 Homebrew，再粘贴一次上面那行。

## 三、存密钥、改配置

```bash
bash ~/LyraJadeStudio/repo/studio/secrets.sh
```

逐项问你要不要设：`GH_TOKEN` 和你用的那家写稿密钥必填，R2 的两项有就填。输入时屏幕不显示，存在 macOS 钥匙串里，不写进任何文件。

然后改配置：

```bash
open -e ~/LyraJadeStudio/config.env
```

- `WG_PROVIDER`：写稿用哪家，`xai`、`anthropic` 或 `deepseek`。
- `R2_ACCOUNT_ID`、`R2_PUBLIC_BASE`：R2 的账户 ID 和公开地址（不带结尾斜杠）。
- 其他保持默认即可：不限件数（初筛 7 分及格的都写；想设上限就填 `IDEAS_MAX`）。

## 四、检查和试跑

```bash
bash ~/LyraJadeStudio/repo/studio/run.sh --doctor
tail -30 ~/LyraJadeStudio/logs/ideas-$(date +%F).log
```

每一行都是 ✓ 就对了。然后试跑两件（写文件、不推送、不开 PR）：

```bash
bash ~/LyraJadeStudio/repo/studio/run.sh --dry-run --max 2
tail -60 ~/LyraJadeStudio/logs/ideas-$(date +%F).log
ls ~/LyraJadeStudio/repo/content/ideas/
```

看着没问题，正式跑一次（会开 PR）：

```bash
launchctl kickstart "gui/$(id -u)/ai.lyrajade.ideas"
```

## 五、让它一直在线

- 系统设置 → 能耗：打开「显示器关闭时防止自动进入睡眠」和「断电后自动启动」。
- 系统设置 → 用户与群组：打开「自动登录」这个账户（开着 FileVault 时没有这个选项，那就只要保持登录状态、别注销）。定时任务在登录后的用户环境里运行，要能读钥匙串。
- 睡眠或关机错过了时间，下次醒来会补跑一次。

## 日常

- 每天会在 GitHub 收到一个「灵感引擎：日期 收录 N 件」的 PR。不想要哪件，在那个分支里删掉对应的 JSON 再合并。
- 日志在 `~/LyraJadeStudio/logs/`，一天一个文件。
- 改运行时间：改 `config.env` 里的 `RUN_HOUR`、`RUN_MINUTE`，再运行一次 `bash ~/LyraJadeStudio/repo/studio/install.sh`。
- 暂停：`launchctl bootout "gui/$(id -u)/ai.lyrajade.ideas"`；恢复：再运行一次 install.sh。
- 只暂停定时触发：`launchctl bootout "gui/$(id -u)/ai.lyrajade.tick"`，或在 config.env 里写 `TICK_ON=off`。
- `~/LyraJadeStudio/repo` 是流水线专用的，每次运行都会强制同步成 GitHub 上的最新版本，不要在里面手工改文件。

## 常见问题

| 现象 | 处理 |
| --- | --- |
| doctor 里「本地模型」是 ✗ | `brew services restart ollama`，再 `ollama pull qwen3.6:35b-a3b` |
| X 视频都下载失败 | X 对没登录的下载限制越来越多：在 Mac Studio 的 Chrome 里登录 X，把 `YTDLP_COOKIES_BROWSER=chrome` 写进 config.env；`brew upgrade yt-dlp` 也常能解决 |
| 开 PR 失败、推送 403 | 令牌过期或权限不够，按「一、1」重新生成，`bash secrets.sh GH_TOKEN` 覆盖 |
| 每天都是「没有写出合格的条目」 | 看日志里初筛分数，可以把 `IDEAS_MIN_SCORE` 调到 6；或者写稿模型密钥失效 |
