# 技能：每日选题

**什么时候跑**：每天 2 次，北京时间 9:40 和 15:40（在「抓取」之后、下一次定时写稿之前）。
**目标**：让流水线写对的稿子，而不是只写分数高的稿子；补上脚本抓不到的网站。
**边界**：只动 data 分支（收件箱、跳过清单）和触发「写稿」工作流；不改文章和代码。每次最多指定写 3 篇。

## 步骤

1. 同步：`git switch main && git pull -q && git -C data pull -q --rebase`。
2. 看状态：`node scripts/bot.mjs status`。
3. **补抓浏览器才能看的站**。Qwen（官方 RSS）、MiniMax 中文博客、DeepSeek 新闻（API 文档站）、Kimi 研究博客已由脚本自动抓取，不必再例行打开；只在源健康报警或怀疑漏抓时去核对。用浏览器打开下面几个列表页，找最近 48 小时的新发布：
   - 字节 Seed 研究 https://seed.bytedance.com/en/research（原来的 research.doubao.com/blog 已 404）
   - 腾讯混元 HY https://hy.tencent.ai/research
   - Kimi 开放平台变更日志 https://platform.kimi.com/docs/changelog（单页按月记录 API、价格、托管智能体的更新；有新的一条时，链接用页面地址加月份锚点）

   对每条新发布，打开文章页确认是官方原文，再运行：
   `node scripts/bot.mjs inbox-add --title "<原标题>" --url "<文章链接>" --tier official --publisher "<厂商>" --published "<文章上的发布时间>" --source bot:browser --category product`
   不确定发布时间就不填 `--published`。
4. **逐个看待写候选**（status 里的前 12 个），按 AGENTS.md 第 5 节判断：
   - 先查重：`ls content/articles/`，以及打开的 `draft/*` PR 里有没有同一件事。
   - 打开候选链接，确认内容属实。主材料通常必须是官方或一手，且确有新东西。高质量个人长文可以用作者原文作主材料，层级必须是 `discovery`，须符合第 5 节质量标准；标题和导语要写明这是作者的看法。其它 discovery 线索（HN、播客、短帖、聚合站、小互转写）不得当主材料，须回到官方、一手或作者原文，找不到就跳过。拿不准质量时按第 6 节开 Issue，不要猜测。
   - 不该写的：`node scripts/bot.mjs skip <ID> --reason "<一句话原因>"`。
   - 该写但分数靠后、可能轮不到的：`gh workflow run draft.yml -f id=<ID>`（每次最多 3 个）。合格的个人长文要先用 `--essay` 放进素材库（见 `x-watch.md` 第 4 步），候选清单里层级是 discovery、带 essay 标记的才会被写；没有 essay 标记的 discovery 候选，写稿脚本会跳过。
5. 推送 data：`bash scripts/ci/commit-data.sh "bot: 每日选题"`。

## 输出

在对话里给出一张表：候选 · 决定（写 / 跳过 / 交给定时任务）· 一句话理由；再列出这次放进收件箱的条目。

## 何时停下

候选里有你判断不了是否属实的重大消息（例如只有一条传闻帖），或某个列表页打不开且没有替代地址：按 AGENTS.md 第 6 节开 Issue。
