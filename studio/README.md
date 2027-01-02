# 在 Mac Studio 上搭灵感引擎的每日流水线

想让电脑上的 AI 助手（agent）代劳：把 `studio/AGENT_INSTALL.md` 发给它。下面是自己动手的步骤。

不需要装 Claude。照着下面做一遍，大约一小时，其中一大半是在等模型下载。
搭好后，Mac Studio 每天定时自动做完一整轮，最后在 GitHub 上开一个 PR，你看一眼合并就上线。

## 它每天做什么

```
线索（GitHub 趋势榜 · Show HN · Hugging Face 每日论文）
  → 去重（已收录的、以前看过的都跳过）
  → 本地模型初筛打分（Ollama + Qwen4 35B-A3B，不花钱）
  → 取高分的几条，回到原始出处读原文（仓库 README / 作者的 X 帖子 / 项目页），原文存进 data 分支
  → 写稿模型按固定格式写条目（用 Grok、Claude 或 DeepSeek 的接口）
  → 校验：数字回查原文、字段齐全、出处不能是解读站；不过就带着问题重写一次，还不过就放弃
  → 画面：下载原帖视频或仓库演示图 → ffmpeg 转码 → 上传 Cloudflare R2
  → 推一个 ideas/<日期> 分支，开 PR 给你
```

它还每 30 分钟叫一次网站的「抓取」（AI 新闻）。GitHub 自带的定时任务常被推迟，排的是每 30 分钟一次，实际一天只跑 4 次左右，新消息要等很久才进候选。
由这台电脑来叫就准时了（`studio/tick.sh`）。它只叫「抓取」，不花模型的钱；写稿还是原来的节奏，隔 5 小时以上才写一批。电脑关着的时候，GitHub 原来的定时任务照样兜底。

小互灵感库不再自动读取：它的列表和条目数据都走 `/m/` 接口，`xiaohu.ai/robots.txt` 禁止程序抓取，静态条目页里也没有原帖链接。旧配置里的 `xiaohu` 会被跳过并提示。

## 一、准备（在浏览器里做，大约 15 分钟）

### 1. GitHub 令牌

省事的办法：打开[这个填好的链接](https://github.com/settings/personal-access-tokens/new?name=lyra-jade-studio&description=Mac+Studio+daily+pipeline&target_name=ExcaliburX-Bot&expires_in=365&contents=write&pull_requests=write&actions=write)，把 Repository access 改成 **Only select repositories** → `Lyra-Jade`，核对一下权限，点 Generate token。自己一项项填的话：

1. 打开 GitHub → 右上角头像 → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → Generate new token。
2. Resource owner 选 **ExcaliburX-Bot**；Repository access 选 **Only select repositories** → `Lyra-Jade`。
3. Repository permissions 里打开：**Contents**、**Pull requests**、**Actions**，都选 **Read and write**（Metadata 会自动变成只读）。
4. 有效期选一年，生成后先别关页面，第三步要存进钥匙串。

### 2. 写稿模型的密钥

用现在写稿流水线同一家就行（目前是 DeepSeek；GitHub Secrets 里那份看不到明文，需要到对应平台重新生成一个）：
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

它会：装 Homebrew 里的 node、git、ffmpeg、yt-dlp、rclone、ollama；把仓库下载到 `~/LyraJadeStudio/repo`；下载本地模型 Qwen4（约 37 GB；内存要 32 GB 以上，48 GB 更宽裕）；登记每天 7:20 自动运行。
如果提示没装 Homebrew，按提示先装 Homebrew，再粘贴一次上面那行。

## 三、存密钥、改配置

```bash
bash ~/LyraJadeStudio/repo/studio/secrets.sh
```

只存两项的话，把名字写在后面：`bash ~/LyraJadeStudio/repo/studio/secrets.sh GH_TOKEN DEEPSEEK_API_KEY`。

不写名字就逐项问你要不要设：`GH_TOKEN` 和你用的那家写稿密钥必填，R2 的两项有就填。输入时屏幕不显示，存在 macOS 钥匙串里，不写进任何文件。

然后改配置：

```bash
open -e ~/LyraJadeStudio/config.env
```

- `WG_PROVIDER`：写稿用哪家，`xai`、`anthropic` 或 `deepseek`。默认是 `xai`，要和第三步存的密钥是同一家。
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
- `~/LyraJadeStudio/repo` 是流水线专用的，每次运行都会强制同步成 GitHub 上的最新版本，不要在里面手工改文件。

- 抓取触发的日志在 `~/LyraJadeStudio/logs/tick-年-月.log`。只停这一项：在 `config.env` 里写 `TICK_ON=off`；以后想恢复，改回 `on`，再运行一次 install.sh。

## 升级：2027-01-02 以前装好的，加上「按时触发抓取」

1. 给令牌加一项权限：打开 https://github.com/settings/personal-access-tokens ，点开 `lyra-jade-studio` → Edit → Repository permissions 里把 **Actions** 改成 **Read and write** → 保存。令牌的值不变，不用重新存。
2. 在终端重新运行安装命令（已经装好的部分会跳过；避开每天 7:20 以后的一小时，那时灵感引擎在跑）：
   ```bash
   curl -fsSL https://raw.githubusercontent.com/ExcaliburX-Bot/Lyra-Jade/main/studio/install.sh | /bin/bash
   ```
3. 等半分钟，看结果：
   ```bash
   tail -3 ~/LyraJadeStudio/logs/tick-$(date +%Y-%m).log
   ```
   出现「已触发抓取」或「不触发：… 分钟前刚抓过」就成了。写着「令牌没有 Actions 读写权限」，说明第 1 步还没生效。

## 常见问题

| 现象 | 处理 |
| --- | --- |
| 安装到一半停下，提示 `unbound variable` | 用的是 2027-01 以前的安装脚本，重新粘贴一次安装命令就行，装好的部分会跳过 |
| doctor 里「本地模型」是 ✗ | `brew upgrade ollama`，`brew services restart ollama`，再 `ollama pull qwen4:35b-a3b`。如果装过 Ollama 桌面版，先更新它或退出它：端口被旧版本占着，新模型装不上 |
| X 视频都下载失败 | X 对没登录的下载限制越来越多：在 Mac Studio 的 Chrome 里登录 X，把 `YTDLP_COOKIES_BROWSER=chrome` 写进 config.env；`brew upgrade yt-dlp` 也常能解决 |
| 开 PR 失败、推送 403 | 令牌过期或权限不够，按「一、1」重新生成，`bash secrets.sh GH_TOKEN` 覆盖 |
| 每天都是「没有写出合格的条目」 | 看日志里初筛分数，可以把 `IDEAS_MIN_SCORE` 调到 6；或者写稿模型密钥失效 |
