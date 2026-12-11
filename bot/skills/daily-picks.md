# 技能：每日选题

**什么时候跑**：每天 2 次，北京时间 9:40 和 15:40（在「抓取」之后、下一次定时写稿之前）。
**目标**：让流水线写对的稿子，而不是只写分数高的稿子；补上脚本抓不到的网站和官方微信公众号。
**边界**：只动 data 分支（收件箱、跳过清单）和触发「写稿」工作流；不改文章和代码。每次最多指定写 3 篇。

## 步骤

1. 同步：`git switch main && git pull -q && git -C data pull -q --rebase`。
2. 看状态：`node scripts/bot.mjs status`。
3. **补抓浏览器才能看的站，以及已核实的官方微信公众号**。用浏览器打开下面的列表页和公众号，找最近 48 小时的新发布。微信文章不要写入 `sources.json`（没有公开 RSS，GitHub Actions 也抓不稳），确认是官方原文后再用收件箱补入。
   下列官网列表或 RSS 已可由脚本自动抓，**不必再作为浏览器例行项**（RSS 或源健康异常时再核）：Qwen（`qwen.ai/research/rss`）、MiniMax 中文博客、DeepSeek 新闻、Kimi 博客与开放平台博客、智谱新闻列表、商汤新闻中心、OpenBMB 动态、上海人工智能实验室科研动态、InclusionAI 博客、美团技术团队博客。

   仍需浏览器查看的官方列表页：
   - 字节 Seed 博客 https://seed.bytedance.com/zh/blog（`research.doubao.com/blog` 会跳到这里，列表页靠 JS，偶发 404）
   - 腾讯混元 https://hunyuan.tencent.com 与 Tencent Hy https://hy.tencent.ai
   - 阶跃星辰 https://www.stepfun.com
   - 智谱研究页 https://www.zhipuai.cn/zh/research（型号发布展示；新闻列表已自动抓，但最新模型页可能只出现在这里）
   - 美团 LongCat https://longcat.chat（LongCat 发布也会出现在已自动抓的美团技术博客，这里补产品站）
   - 快手可灵发布说明 https://kling.ai/release-note 与博客 https://kling.ai/blog（博客含大量拍摄教程，只收产品或模型发布）
   - 百川智能 https://www.baichuan-ai.com
   - 零一万物新闻 https://www.lingyiwanwu.com/newsroom.html（条目多为微信文章）
   - 智源 BAAI https://www.baai.ac.cn
   - InternLM https://internlm.intern-ai.org.cn
   - Qwen 博客页 https://qwen.ai/blog（已有 RSS，仅在要核对原文或怀疑 RSS 漏更时打开）

   已在厂商官网核实的官方公众号（只用来发现选题；账号名称必须来自官方页面，不要自行补写微信号）：
   - MiniMax 公众号：https://www.minimax.cn 页脚二维码，官方标注即为「MiniMax 公众号」（同一页脚还有「开放平台公众号」；页面未写「稀宇科技」）
   - DeepSeek 官网页脚的公众号二维码：https://www.deepseek.com 页脚写「扫码关注公众号」，**未印出账号名称**；打开二维码确认是官方号后再收录，不要把未核验的名字写进记录

   对每条新发布，打开文章页确认是官方原文，再运行：
   `node scripts/bot.mjs inbox-add --title "<原标题>" --url "<文章链接>" --tier official --publisher "<厂商>" --published "<文章上的发布时间>" --source bot:browser --category product`
   不确定发布时间就不填 `--published`。实验室（如上实）的一手发布用 `--tier primary`。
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
