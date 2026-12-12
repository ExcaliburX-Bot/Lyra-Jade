"""精选好文：Andrew Wilkinson《Software Ate the World. Now It's Starving to Death.》
原文版权归作者。本文只转述要点、引一句短原话，不转载原文；原文链接在开头的原文卡片里。
用法：python3 tools/picks/mk_wilkinson.py"""
import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.join(ROOT, "tools", "paper"))
import json
from helpers import P, LI, CO, QZ, FIG

U = "https://x.com/awilkinson/status/2127434438682542350"
TNS = "https://thenewstack.io/claude-fable-game-demos/"
BATCH = "https://www.deeplearning.ai/the-batch/claude-cowork-plugins-trigger-a-saas-stock-selloff-but-partnerships-lead-to-slight-rebound"
TC = "https://techcrunch.com/2026/10/13/just-5-years-in-interactive-chatbot-platform-character-ai-files-for-bankruptcy/"
PPC = "https://ppc.land/stack-overflow-drops-to-1-442-questions-in-july-down-99-from-2014-peak/"
PP = "https://petapixel.com/2026/10/07/someone-rebuilt-free-open-source-versions-of-photoshop-premiere-and-lightroom-using-ai/"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

ORIG = lambda text: {"callout": {"kind": "orig", "text": text}}

sections = [
 {"h": "为什么选这篇：值得精读，但要带着核对读", "blocks": [
  P("Andrew Wilkinson 是加拿大公司 Tiny 的联合创始人。他二十年来一直在做、买、长期持有互联网和软件公司，用他自己的话说，专买互联网上的“干洗店和洗车房”：不起眼、能赚钱、客户走不了。2026 年 11 月 30 日，他在 X 上发了一篇长文，论点只有一个：软件作为一门生意，基本结束了。到 12 月 11 日，这篇长文已有约 419 万次浏览。"),
  CO("takeaway", "我们的判断", None, [
   "**值得读**：论点清楚，层层推进；给了几个拿去就能用的思考框架（“产品还是功能”“专注不再是护城河”“按席位收费的算术”“铝箔”）；而且作者说的是对自己手里的资产不利的话，比卖方的吹捧更值得听。",
   "**要打折扣**：开头那份“阵亡名单”是挑出来的，几家公司倒下的原因比“被大模型吃掉”复杂；最吸睛的“2031 年 8 秒做出 Excel”只是拿一个数据点画了条直线；名单里还有几件事本站没能核对。"]),
  PL(P("下面按原文的顺序逐节读。每节先用“原文怎么说”转述作者这一节的要点，再给出我们的精读和核对。原文版权属于作者，我们只转述、不转载；想看作者的原话，请点开头的原文链接。"),
     "作者的论证链", "前三步讲 AI 对产品做了什么：变成功能、几天就能仿制、在对话框里当场生成。后三步讲它对生意做了什么：大厂不再需要取舍、席位消失、利润变得像铝箔一样薄。", "wk-chain"),
 ]},
 {"h": "开头：画像师遇到了相机", "stamp": "tool", "blocks": [
  ORIG("作者先交代立场：他喜欢软件，整个职业生涯都靠买下这类公司、放着让它复利。过去二十年，按月订阅的软件是最好的生意：毛利高、客户锁得住、现金流可预测，Vista、Thoma Bravo、Constellation Software 这些私募帝国都建立在“订阅像收费站”上。可现在他认为，软件作为一个行业基本结束了。他借投资人 Brad Gerstner 的一句话当标准：要持有那些“模型越聪明，自己越好”的公司。他环顾一圈，觉得 95% 的软件公司都不符合。最后他把话说清楚：软件不会消失，反而会更多；消失的是利润、护城河，以及做软件的人的财富。"),
  P("作者自己的一句话版本是：“We’re a bunch of portrait painters, and the camera just came out.”（我们是一群画像师，而相机刚刚问世。）"),
  P("**精读**：这一节最要紧的是最后那个区分。“软件会消失”和“做软件的利润会消失”是两回事，作者论证的是后者。很多常见反驳，比如“老客户懒得退订”“流媒体之后唱片店也还在”，其实没碰到他的论点：他承认这些生意会继续存在，只是不再值钱。"),
  P("**拿去就能用**：Gerstner 的检验标准很好用。拿任何一家软件公司问一句：“模型变强以后，它是变得更好，还是更危险？”这比问“它用没用 AI”更能看出差别。"),
 ]},
 {"h": "从产品变成功能：一份阵亡名单", "stamp": "discount", "blocks": [
  ORIG("作者列出过去两年里，被 OpenAI 和 Anthropic 顺手发布的小更新变成“一个勾选项”的公司和品类：Stack Overflow 的月提问量从 20 万以上跌到约 1,400；AI 编程创业公司先吃掉了传统开发工具，又被 Claude Code 和 Codex 吃掉；Chegg、Character.ai、Tome、Jasper、Notion Mail，以及大批做文档问答和调研的创业公司，相继倒下或收缩；今年初 Anthropic 给 Claude Cowork 发布插件后，软件股在 48 小时里蒸发了 2,850 亿美元市值。连他自己投资的公司，建站也从 Webflow 换成了 ChatGPT 和 Vercel。"),
  FIG(type="table", title="名单里几条能查到的，我们核对了", subtitle="核对来源见文末",
      columns=["原文的说法", "我们查到的", "结论"],
      rows=[["Stack Overflow 月提问从 20 万以上跌到约 1,400", "2026 年 7 月是 1,442 条，峰值是 2014 年 3 月的 207,204 条；但全年提问量 2016 年就见顶，ChatGPT 加速了一场早已开始的下滑", "数字对，“都怪 AI”只对一半"],
            ["Character.ai 因功能被 ChatGPT 内置而破产", "2026 年 10 月申请破产保护；报道把原因归于一连串诉讼和难以扩大规模", "破产属实，原因被简化"],
            ["Cowork 插件让软件股 48 小时蒸发 2,850 亿美元", "标普软件与服务指数跌 4%，市值蒸发超过 2,850 亿美元；同一篇报道的标题也写了随后的小幅反弹", "数字对，后续被略去"],
            ["Chegg、Tome、Jasper、Notion Mail、Rocket、Huxe 等", "本站这次没有逐一核对", "未核对"]],
      note="名单只收倒下的公司。同一时期收入还在增长的软件公司，原文没有提。"),
  P("**精读**：名单很有冲击力，但有两个问题。一是挑选偏差：只列倒下的，不列活得好的。二是因果被压扁：Stack Overflow 的下滑早于 ChatGPT，社区氛围和搜索方式的变化都在起作用；Character.ai 的破产和诉讼、成本直接相关。这些例子能说明“大模型正在吞掉一些品类”，说明不了“95% 的软件公司都会这样”。"),
  P("**拿去就能用**：“产品还是功能”是个好用的自检。如果你的产品能被一句话说成大模型里的一个按钮，比如总结文档、写营销文案、做幻灯片，那它的风险就很高。"),
 ]},
 {"h": "一个人十天仿出 Adobe，以及“根本不用换软件”", "stamp": "mixed", "blocks": [
  ORIG("技术圈常见的安慰是：小工具会被冲击，但 Photoshop、Office 这种几千名工程师干了几十年的软件动不了。作者用 ArtCraft 反驳：一名工程师用 Claude，在大约十天里做出了七款 Adobe 软件的开源 Rust 版，之后又做了 Word、Excel、PowerPoint 的开源版。有人嫌它只有 Photoshop 六成的功能，作者说这恰恰是重点。接着他说，开源仿制品只是大约三年的过渡；真正的终局是你根本不用“换”软件：就像谷歌把机票预订直接放进了搜索框，ChatGPT 和 Claude 会在对话框里当场生成你要的工具。他引用 Fable 5.2 用约 50 小时重建 Excel 的演示，按同样的进步速度往后推，到 2031 年只要 8 秒。"),
  P("**核对 ArtCraft**：确有其事。作者 Brandon Thomas 是有 15 年经验的工程师，说自己用 Anthropic 的 Opus 5.5 写了这七款软件，并且明确说目前还是 alpha 版。“十天仿出来”和“能替代”之间还有很长的路，这一点原文其实也承认了，所以才有“三年过渡”的说法。"),
  PL(P("**最站不住的一段**：“2031 年 8 秒”这条外推，只有一个真实数据点：Excel 克隆用了将近 50 小时，报道估算的花费约 11,700 美元。后面五个数都是作者画的直线，按他给的数字算，相当于每年快七倍左右（本站计算）。它可以当作方向示意，不能当预测：速度、成本、能做多复杂的软件，都没有理由按固定倍率变化；而“做出一个能用的 Excel 克隆”和“替代 Excel 的整个生态（插件、宏、协作、合规）”之间，还隔着很多东西。"),
     "一个数据点，一条直线", "绿点是实际测到的：约 50 小时、估算花了 11,700 美元。金色的点是作者按每年快约七倍画出来的。", "wk-excel"),
  P("**但这一节有个判断值得认真对待**：用户的需求会在上游就被截走。当人们不再去搜“CRM 软件”，而是直接让聊天助手整理客户名单时，软件公司连被比较的机会都没有。这比“被开源仿制”更致命。"),
 ]},
 {"h": "专注不再是护城河", "stamp": "solid", "blocks": [
  ORIG("小公司对付大厂的老办法是专注：大厂的顶尖产品经理和工程师有限，不会为了一个五千万美元的细分市场分心。作者用谷歌和 TripAdvisor 举例：2010 年搜“纽约酒店”，谷歌把你送去 TripAdvisor；到 2020 年，谷歌在搜索结果顶部放上了自己的酒店预订。过去 B2B 软件能活下来，靠的是人才和注意力稀缺，谷歌不会抽调年薪五十万美元的工程师去做干洗店软件。但当产品、设计、工程都变成后台算力，机会成本就消失了，大模型公司可以“一夜之间开出一万个自主产品团队”，什么都吞。"),
  P("**精读**：这是全文最有分量的论证。它说的不是“AI 会写代码”，而是“大厂放弃小市场的理由正在消失”。不过有三处值得追问："),
  LI("大厂的稀缺资源不只是工程师，还有法务、合规、客服、行业关系和品牌风险，这些不会因为算力便宜就同比例消失。",
     "就算做得出来，大厂也要考虑反垄断和平台信任：给每个行业都做一个自家产品，会把生态伙伴推走。",
     "谷歌当年也只吞掉了流量最大的少数几个垂直领域，并没有把所有领域都吞掉。"),
 ]},
 {"h": "按席位收费的崩塌，和“给智能体做 API”的幻想", "stamp": "solid", "blocks": [
  ORIG("就算客户不马上换掉你的软件，按人头收费也会出问题。B2B 软件二十年来按每人每月 100 美元收费；如果一个经理带五个智能体就能干完三十人的客服或销售团队的活，公司就算继续续约，也会砍掉二十九个席位。很多企业软件只是数据库外面的一层菜单和按钮，智能体不需要漂亮的看板，90% 的界面会失去存在的意义。至于硅谷新流行的“做对智能体友好的 API”，作者认为理性的智能体最终只会选最便宜的供应商，甚至干脆自己写代码。"),
  PL(P("**最容易验证、也最实用的一段**：按作者的数字，一个团队每月少付约两千九百美元（本站计算），这会直接反映在续约上。但软件公司的应对已经出现了：改成按用量、按结果收费。原文没讨论这条路，而它决定了席位消失是“收入消失”，还是只是“收费方式变了”。"),
     "席位的算术", "三十个席位变成一个席位加五个智能体。少掉的二十九个席位，每月就是两千九百美元左右。", "wk-seat"),
  P("“智能体只选最便宜的”也要打折扣：企业采购看的不只是价格，还有可靠性、责任归属和数据合规。由智能体替人下单时，这些只会更重要。"),
 ]},
 {"h": "软件就是铝箔", "stamp": "mixed", "blocks": [
  ORIG("作者认为最贴切的类比是铝。两百年前，铝比黄金还珍贵，据说帝王用铝盘宴客，次一等的客人才用金盘；后来提炼变便宜了，今天我们撕一张铝箔包剩三明治，然后扔进垃圾桶。铝行业比那时大得多，但当年做铝器的工匠全都消失了，赚钱的只剩拥有便宜电力和超大规模的人。他认为 AI 正在对代码做同样的事，连产品设计师最后的阵地“品味”也会被模型吸收。"),
  P("**精读**：铝的类比抓住了要点：一样东西变便宜，行业总量会变大，单位利润会变薄，赢家换成有成本优势和规模的人。但有两点要注意。一是“帝王用铝盘、客人用金盘”这个故事流传很广（通常说的是拿破仑三世），本站没找到可靠的一手出处，读的时候当轶事看就好。二是“品味会被模型吸收”是全文论证最少的一句，作者只用了咨询行业的一句玩笑来支撑。"),
 ]},
 {"h": "结尾：他们要喝光你的奶昔", "stamp": "tool", "blocks": [
  ORIG("作者的结论是，软件生意会变得像电商：利润极薄，竞争无限。大家已经接受“氛围编程带来无限竞争”，但还没算进去的是，OpenAI、Anthropic、谷歌会把自家生成的软件直接跑在自家的基础设施上，可以想象成长大了的 Claude Artifacts。软件业的护城河从来不是代码，而是换软件的成本、数据迁移的麻烦和锁定；当 AI 能当场重建你的产品、自动迁移客户数据，这条护城河就没了，何况大模型公司握着对话框，会在客户开始找你之前就把他截走。他预计十年后的软件会比今天多十亿倍，但会变成薄利的肉搏；能幸免的，只有拥有廉价算力和规模的巨头，以及少数拥有真实世界资产、专有网络、不靠 AI 守门人分发的公司。"),
  P("**拿去就能用**：最后这份“幸存者清单”是全文最有操作性的部分。如果你在做或投资软件，可以逐条对照：有没有真实世界的资产（线下网络、硬件、牌照）？有没有别人复制不了的数据或网络效应？有没有不经过聊天助手的获客渠道？"),
 ]},
 {"h": "读完带走什么", "blocks": [
  CO("note", "站得住、要打折扣、本站没核对的", None, [
   "**站得住**：利润和护城河在变薄（席位算术、意图被上游截走、专注不再是护城河），这几条有现成的证据，逻辑也通。",
   "**要打折扣**：阵亡名单是挑出来的，因果被简化；“2031 年 8 秒”是一条外推的直线；“智能体只选最便宜的”忽略了企业采购的其他标准；“品味会被吸收”几乎没有论证。",
   "**本站没核对**：Chegg、Tome、Jasper、Notion Mail、Rocket、Huxe 等几件事，以及“铝盘宴客”的出处。"]),
  LI("**如果你在做软件**：用 Gerstner 那句话和最后的幸存者清单给自己的产品做一次体检。",
     "**如果你在投资软件**：盯住两个信号：按席位收入是否在下滑，以及客户是否开始直接在聊天助手里完成原本要用你产品做的事。",
     "**如果你只是用软件**：未来几年会有更多免费、能当场生成的替代品；但涉及数据安全和长期维护的工具，换之前要多想一步。"),
  CO("note", "利益相关说明", "原文的很多例子都涉及 Anthropic 的产品（Claude Code、Cowork、Artifacts、Fable），而本站用 Anthropic 的 Claude 写作。以上核对都基于公开报道，我们没有因此调整对原文的评价。"),
 ]},
 {"h": "检验一下：你读懂了吗", "blocks": [
  QZ("作者说“软件作为一门生意基本结束了”，他具体指的是什么？",
     ["软件会越来越少", "软件会更多，但做软件的利润和护城河会消失", "开源软件会取代所有商业软件", "大模型公司会停止做软件"],
     1, "他明确说软件不会消失，甚至会多得多；消失的是利润、护城河和做软件的人的财富。"),
  QZ("“2031 年 8 秒生成 Excel”这个说法，最大的问题是什么？",
     ["Fable 5.2 从没做过 Excel 克隆", "只有一个真实数据点，后面都是按固定倍率画的直线", "Excel 克隆其实只用了 8 秒", "作者把年份写错了"],
     1, "真实的只有约 50 小时那一次，后面五个数是作者按每年快约七倍外推的。"),
 ]},
]

def c(text, value, as_written, src=U, quote=None):
    d = {"text": text, "value": value, "source_url": src, "as_written": as_written}
    if quote: d["quote"] = quote
    return d

claims = [
 c("约 419 万次浏览（12 月 11 日查看）。", "419.1万", "419 万"),
 c("95% 的软件公司不符合。", "95%", "95%"),
 c("Stack Overflow 月提问从 20 万以上。", "over 200,000 a month", "20 万"),
 c("跌到约 1,400。", "around 1,400", "1,400"),
 c("48 小时。", "48 hours", "48 小时"),
 c("2,850 亿美元。", "$285 billion", "2,850 亿美元"),
 c("约 50 小时重建 Excel。", "roughly 50 hours", "50 小时"),
 c("2031 年 8 秒。", "2031: 8 seconds", "8 秒"),
 c("每人每月 100 美元。", "$100 a month", "100 美元"),
 c("90% 的界面。", "90%", "90%"),
 c("五千万美元的细分市场。", "$50-million niche", "五千万美元"),
 c("年薪五十万美元的工程师。", "$500k-a-year", "五十万美元"),
 c("三十人的团队。", "thirty-person", "三十人"),
 c("二十九个席位。", "twenty-nine seats", "二十九个"),
 c("2026 年 7 月 1,442 条。", "1,442 new questions in July 2026", "1,442", PPC),
 c("峰值 207,204 条。", "207,204", "207,204", PPC),
 c("ChatGPT 加速了早已开始的下滑。", "accelerates a decline already under way", "早已开始的下滑", PPC),
 c("Character.ai 申请破产保护。", "Chapter 11 bankruptcy", "破产保护", TC),
 c("一连串诉讼。", "a slew of lawsuits", "一连串诉讼", TC),
 c("指数跌 4%。", "dropped 4 percent", "4%", BATCH),
 c("蒸发超过 2,850 亿美元。", "more than $285 billion", "2,850 亿美元", BATCH),
 c("15 年经验。", "15-year industry veteran", "15 年", PP),
 c("用 Opus 5.5。", "Opus 5.5", "Opus 5.5", PP),
 c("仍是 alpha 版。", "currently in alpha", "alpha", PP),
 c("Excel 克隆将近 50 小时。", "required nearly 50 hours", "50 小时", TNS),
 c("估算 11,700 美元。", "$11,700", "11,700 美元", TNS),
]

a = {
 "slug": "wilkinson-software-ate-the-world-starving",
 "category": "pick",
 "essay": True,
 "publisher": "Andrew Wilkinson",
 "date": "2026-11-30",
 "title": "精读《软件吃掉了世界，现在它在挨饿》：买了二十年软件公司的人说“软件生意结束了”，哪些站得住",
 "summary": "Tiny 联合创始人 Andrew Wilkinson 的长文认为，AI 不会让软件消失，但会让做软件的利润和护城河消失。我们逐节转述并核对：“专注不再是护城河”和“按席位收费的算术”很有分量；开头的阵亡名单挑选偏颇、因果被简化，“2031 年 8 秒生成 Excel”只是一条外推的直线。",
 "ai_summary": "Andrew Wilkinson（Tiny 联合创始人）2026 年 11 月 30 日在 X 发表长文，认为大模型公司正在把软件变成“功能”，用户的需求会在对话框里被截走，大厂不再需要在细分市场之间取舍，按席位收费会被智能体掏空，软件会像铝一样变得廉价、利润极薄。本文逐节转述并核对：Stack Overflow、Cowork 抛售、ArtCraft 等数字大体属实，但名单挑选偏颇、部分因果被简化，“2031 年 8 秒”的外推只有一个数据点。原文版权归作者，本文只转述不转载。",
 "brief": [
  "原文：一位买了二十年软件公司的投资人，认为软件生意的利润和护城河正在消失。",
  "最有分量：大厂放弃小市场的理由正在消失；智能体会让按席位收费的收入缩水。",
  "要打折扣：阵亡名单是挑出来的；“2031 年 8 秒做出 Excel”只有一个真实数据点。",
  "拿去就能用：问一句“模型变强，你的产品变好还是变危险”，再对照结尾的幸存者清单。"],
 "original": {"title": "Software Ate the World. Now It’s Starving to Death.", "author": "Andrew Wilkinson", "author_note": "Tiny 联合创始人",
              "venue": "X 长文", "date": "2026-11-30", "url": U, "stats": "约 419 万次浏览（12 月 11 日）",
              "embed_text": "Long Live Software. RIP Software Billionaires."},
 "cover": {"headline": "软件吃掉了世界，然后呢", "highlight": "利润和护城河在消失",
           "glyph": {"kind": "flow", "nodes": [{"label": "变成功能"}, {"label": "大厂不再取舍"}, {"label": "利润像铝箔", "tone": "hi"}]}},
 "sections": sections,
 "sources": {"main": {"title": "Software Ate the World. Now It’s Starving to Death.", "publisher": "Andrew Wilkinson（X）", "date": "2026-11-30", "url": U},
             "more": [{"title": "Stack Overflow drops to 1,442 questions in July, down 99% from 2014 peak", "publisher": "PPC Land", "url": PPC},
                      {"title": "Investors Panic Over Agentic AI", "publisher": "The Batch（DeepLearning.AI）", "url": BATCH},
                      {"title": "Just 5 years in, interactive chatbot platform Character.AI files for bankruptcy", "publisher": "TechCrunch", "url": TC},
                      {"title": "Someone Rebuilt Free, Open-Source Versions of Photoshop, Premiere, and Lightroom Using AI", "publisher": "PetaPixel", "url": PP},
                      {"title": "Claude Fable 5.2 game demos", "publisher": "The New Stack", "url": TNS}],
             "note": "这是一篇个人观点文章的精读，观点属于原作者。原文版权归作者，本文只转述要点、引用一句短原话，不转载原文。核对部分依据上面列出的公开报道；Chegg、Tome、Jasper、Notion Mail、Rocket、Huxe 等事件和“铝盘宴客”的出处，本站没有核对。外推比例和席位金额由本站按原文数字计算。利益相关说明：原文大量例子涉及 Anthropic 的产品，本文由 Anthropic 的 Claude 参与撰写。"},
 "claims": claims,
 "status": "published", "verified": False,
 "pipeline": {"tier": "discovery", "essay": True, "writer": "精选好文"}
}
json.dump(a, open(ROOT + f"/content/articles/{a['slug']}.json", "w"), ensure_ascii=False, indent=2)
print("ok")
