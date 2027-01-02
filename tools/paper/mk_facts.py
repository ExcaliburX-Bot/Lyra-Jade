import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json, re
from helpers import P, LI, CO, FX, QZ, FIG
U = "https://arxiv.org/abs/2407.07858"
NV = "https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-"
Q1, Q2, Q3, Q4 = NV + "first-quarter-fiscal-2024", NV + "second-quarter-fiscal-2024", NV + "third-quarter-fiscal-2024", NV + "fourth-quarter-and-fiscal-2024"
MS = "https://techcommunity.microsoft.com/t5/azure-ai-foundry-blog/azure-ai-search-outperforming-vector-search-with-hybrid/ba-p/3929167"
CR = "https://www.anthropic.com/engineering/contextual-retrieval"
OA = "https://openai.com/index/introducing-company-knowledge/"
FS = "https://www.feishu.cn/content/article/7667878420675611623"
FQ = "https://www.feishu.cn/content/article/7667878414023396328"
FW = "https://arxiv.org/abs/2510.27051"
EL = "https://arxiv.org/abs/2509.10540"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

sections = [
 {"h": "先说结论：这篇论文到底做了什么", "blocks": [
  P("总部的停车场，能停一整夜吗？答案就在公司某份文件里，可没人记得是哪一份。英伟达搭了三个机器人，专门回答这样的问题，2024 年把经验写成了论文。"),
  P("搭一个能演示的，不难。搭一个大家敢天天用的，很难。他们把踩过的坑归成**五关**，又把从提问到回答的一路拆成**十五站**，写清每一站容易出什么错。"),
  PL(P("做法是**先查资料，再回答**。模型不知道公司的规定，就先去文件堆里，找出说到这件事的几段，照着写，再附上出处。"),
     "不用背，会翻就行", "新来的前台，背不下公司所有的规定。好前台知道去哪个柜子翻，翻到了念给你听，再告诉你是第几页。不归你看的柜子，她不开。", "facts-desk"),
  P("三个机器人，一个管 IT 和人事福利，资料大约 2,000 份；一个管财报，大约 4,000 份；一个什么都管，大约 5 亿份。**资料少的两个已经上线，最大的那个还在试用。**"),
  FIG(type="table", title="五关，首字母拼起来就是 FACTS", subtitle="来自论文，“新、活、省、考、守”是本站的说法", columns=["五关", "要做到什么"],
      rows=[["F\u00a0新", "资料要新：旧规定撤下来，新规定及时放进去"], ["A\u00a0活", "架子要活：模型随时能换；机器人多了，前面放个“总机”来转接"], ["C\u00a0省", "花钱要省：小模型够用，就不用大的；谁用了多少，统一记账"], ["T\u00a0考", "考试要勤：改一句提示词，也把整套题重考一遍"], ["S\u00a0守", "门要守好：你没权限看的，问也问不出来"]]),
  CO("takeaway", "一句话版本", "**答得好不好，先看找得对不对。**先把资料理好，再谈换哪个模型；每改一处，拿同一套题重考一遍。"),
  CO("prereq", "读这篇需要的三个小概念", None, [
   "**RAG**：先查资料、再回答的做法（见《RAG 检索增强生成》精读）。",
   "**按意思找**：把文字变成一串数字，意思相近的，数字也相近（见《Sentence-BERT》精读）。",
   "**智能体**：会自己分步骤、用工具的模型（见《ReAct》精读）。"]),
 ]},
 {"h": "一个问题，要走过十五站", "blocks": [
  P("论文把十五站画成一张图。我们按先后，归成五段："),
  FIG(type="steps", title="从文件堆，到一句有出处的回答", subtitle="示意；按论文图 4 归类", steps=[
      {"name": "备料（第 1–7 站）", "desc": "收进文件，拆开，贴标签，切成小块，存好"},
      {"name": "听懂（第 8 站）", "desc": "把随口问的话，改写成好查的话"},
      {"name": "找（第 9–11 站）", "desc": "先多捞一些，重新排队，去掉不该看的"},
      {"name": "答（第 12–14 站）", "desc": "守着规矩写，写完再检查，附上出处"},
      {"name": "盯着（第 15 站）", "desc": "哪里出了错，能一站一站往回查"}]),
  P("哪几站最要紧？他们说是四站：**贴标签、切块、改写问题、重新排队。**四站都在动笔以前。找来的资料不对，再聪明的模型，也写不出对的答案。"),
  P("什么叫改写问题？有人随口问“那个买股票的怎么弄”，先改成“员工购股计划怎么报名”，再拿去查。"),
  PL(P("切块最容易被小看。文件太长，要先切成小块，才好找。可是一刀下去，后半段就没了来历。所以要按小标题切，再给每一块写上：出自哪份文件，哪一天的，讲什么。"),
     "菜谱剪成卡片，要写上菜名", "把一本菜谱剪成小卡片，有一张只写着“再加两勺盐”。是哪道菜？谁也不知道。剪的时候顺手写上菜名，就找得到了。", "facts-card"),
 ]},
 {"h": "只按意思找，会认错人", "blocks": [
  PL(P("按意思找，有它的好处：你问“生孩子能休几天”，它能找到写着“产假”的那份。可它**不擅长认名字**。人名、地名、公司名，长得像的会一起来。所以他们两样都用：一边按意思找，一边按字面找。"),
     "像的都来了，对的是哪个", "你说“找小李，戴眼镜的那个”。只看长相，小王、小林也戴眼镜，一起来了。再核对一下名字，才不会认错人。", "facts-name"),
  P("这一条，论文没有给数字。微软 2023 年用四份客户资料量过，满分 100："),
  FIG(type="table", title="两种找法，各有各的短处", subtitle="看对题的几条有没有排在前面，越高越好；高亮的一行，两边都不差；来自微软的博客", columns=["怎么找", "搜关键词", "问概念"],
      rows=[["只按字面", "79.2", "39.0"], ["只按意思", "11.7", "45.8"], ["两样都用", "61.0", "46.3"], ["再重新排队", "66.9", "59.6"]], highlight={"row": 3}),
  P("只敲几个关键词，光按意思找，只有 11.7 分。**“重新排队”，就是先多捞一些，再把最对题的几条，挑到最前面。**"),
 ]},
 {"h": "大问题，先拆成小问题", "blocks": [
  P("“四个季度的收入各是多少？有没有哪个季度创了纪录？”听着是一句话，其实是好几个问题。管财报的机器人先把它拆开，一个一个去查，各写一个小答案，最后合成一个。"),
  PL(P("论文把这个问题的回答截了图，当例子展示。四个季度的收入都对，四份公告也都附在下面。**可是它漏了。**它只说第四季度创了纪录。打开那四份公告，第二、第三季度的第一行，写的也是“创纪录”："),
     "三件事，写三张纸条", "托人办三件事：买菜、寄快递、取药。他回来说“办好了”，菜也买对了。一张一张对过纸条，才发现药没取。", "facts-notes"),
  FIG(type="table", title="创没创纪录，公告和机器人各怎么说", subtitle="2024 财年的总收入，美元；公告来自英伟达官网", columns=["季度和收入", "公告", "机器人"],
      rows=[["第一季度 71.9 亿", "没说", "没说"], ["第二季度 135.1 亿", "创纪录", "没说\u00a0✗"], ["第三季度 181.2 亿", "创纪录", "没说\u00a0✗"], ["第四季度 221 亿", "创纪录", "创纪录"]]),
  P("**出处都对，不等于答全了。**这是我们核对的时候发现的，论文没有提。"),
 ]},
 {"h": "选模型，拿自己的题来考", "blocks": [
  P("他们从管 IT 和福利的那个机器人里，拿了大约 245 个问题，让六种搭配来答。“得分”看答得对不对，越高越好；“秒数”是说，100 次里有 95 次，能在这个时间里答完。"),
  FIG(type="table", title="六种搭配，考同一套题", subtitle="都是 2024 年能用到的模型；来自论文图 3", columns=["谁来答", "得分", "秒数"],
      rows=[["Llama 3 70B", "4.57", "13"], ["Mixtral 8x22B", "4.5", "15"], ["Mixtral 8x7B", "4.36", "11.4"], ["GPT-4", "4.22", "41.6"], ["GPT-3.5 找，Mixtral 8x7B 写", "3.69", "11.3"], ["Llama 2 70B", "2.04", "27"]]),
  PL(P("GPT-4 没有考第一，等得还最久。可以自己下载、自己运行的 Llama 3，分更高，等的时间不到三分之一。"),
     "让他做一遍你家的菜", "招厨师，别只数奖杯。请每个人把你店里的几道菜都做一遍。奖杯多的，不一定做得好你家的菜。", "facts-cook"),
  P("再看第三行和第五行。写答案的是同一个模型，只换了“决定去查什么”的那一个，分数就从 3.69 变成 4.36。**派谁去找，和派谁来写，一样要挑。**"),
 ]},
 {"h": "规矩不能只写在提示词里", "blocks": [
  PL(P("有些话不该说，怎么管住？一开始，他们把规矩写进提示词。后来发现，不是每个模型都次次照办。于是改成两道检查：问题进来，先查一遍；答案出去，再查一遍。"),
     "贴张纸，和装把锁", "门上贴一张“请勿入内”，多数人不进，总有人推门。装一把锁，才次次都拦得住。要紧的规矩，别只靠写字。", "facts-lock"),
  P("他们还提醒了三件事："),
  LI("**先收拾，再上线。**放错地方的机密文件，以前没人翻得到；有了机器人，一问就可能出来。",
     "**出处由程序来贴，不让模型写。**用了哪几段，就贴哪几段的链接。",
     "**可以请模型帮忙改卷，不能代替人。**模型改卷，也会偏心。"),
 ]},
 {"h": "放到今天还成立吗", "blocks": [
  LI("**“找”这几站，有人量出来了。**Anthropic 2024 年做过实验：给每一块补上来历，该找到却没找到的，从 5.7% 降到 3.7%；再加上按字面找和重新排队，降到 1.9%。",
     "**很多公司不用自己搭了。**2025 年 10 月，ChatGPT 推出“公司知识”：接上 Slack、Google Drive 就能问，能一连查好几遍，附出处，只给你看你有权看的。飞书的企业问答，也按原来的权限来。",
     "**资料不多，连找都省了。**大约 500 页以内，可以整份交给模型。（见《RAG 还是长上下文》精读）",
     "**多了一种新坑：资料里藏着命令。**2025 年有人发现，给你发一封动过手脚的邮件，你什么都不用点，微软的 Copilot 就可能把内部资料送出去。微软已经修好。这一类，论文没有讲到。",
     "**小模型专门练过，也够用。**在他们 2025 年的后续论文里，“总机”从 70B 的大模型换成练过的 8B，准头一样是 96%，时间从 0.26 秒降到 0.08 秒。",
     "**错在哪里，他们自己也还没全弄清。**最大的那个机器人后来上线了。公司三万多名员工，每周大约有 800 人来问；头三个月，留下 495 条差评。“总机”转错的，占 5.25%；问题改写错的，占 3.2%。比如有人问“加拿大员工有几天假”，转给了管节假日的，其实该找管制度的。**剩下的 91.5%，表里只写着“其他”。**"),
 ]},
 {"h": "你可以怎么用", "blocks": [
  LI("**从一小摊资料开始。**只管请假，或者只管报销。先上线的，也是资料少的那两个。",
     "**过期的先收走。**两份互相打架的规定放在一起，谁也分不清该信哪一份。",
     "**出 10 到 20 道真题。**每道写好标准答案，和答案在哪份文件里。每改一处，整套重考。",
     "**题里混几道没有答案的。**正确的回答是“没找到”。敢说没找到，别的话才敢信。",
     "**上线前，用权限最低的账号去问。**问问老板的工资，问问还没公布的消息。问得出来，就先别上线。",
     "**自己提问，一次只问一件事。**非要一起问，就让它先把小问题列出来。",
     "**出处要点开看，还要数一数：**我问了几件事，它答了几件？"),
  {"say": {"title": "本站写的示例，【】里换成你自己的", "items": [
      {"when": "要问一个大问题", "text": "先别回答。请把我的问题拆成几个小问题，列出来：【你的问题】。然后逐个去查，每个单独回答，写明出自哪份资料、哪一段。查不到的，写“没找到”，不要猜。最后对一遍：有没有哪个小问题漏了？"},
      {"when": "把一份文件整理好，再放进资料库", "text": "我要把这份文件放进资料库：【粘贴内容】。请在最前面加几行说明：讲什么、管哪些人、从哪天开始生效、归谁负责。再按小标题分段，每段开头补一句：这段出自哪份文件、讲哪件事。不要改原文。看不出来的，标出来问我。"},
      {"when": "给机器人出一套考题", "text": "根据下面的资料，出【15】道员工真会问的题，语气要像随口问的。其中【4】道要查两份资料才能答，【3】道资料里没有答案，正确的回答是“没找到”。每题附上标准答案和出处。资料：【粘贴内容】"}]}},
  FIG(type="table", title="出了毛病，先查哪里", subtitle="本站根据论文整理", columns=["毛病", "先查哪里"],
      rows=[["答的是旧规定", "旧文件撤了没有"], ["人名、编号找不到", "有没有同时按字面找"], ["文件找对了，段落不对", "重新切块，每块写上来历"], ["只答了一半", "先把大问题拆开"], ["明明有，它说没有", "你有没有权限看那份文件"], ["出处点开不对", "出处是不是模型自己写的"]]),
 ]},
 {"h": "之后", "blocks": [
  P("不搭机器人，这五关也用得上。把家里的保险单、说明书、体检报告交给 AI 以前，先收走过期的，写清文件名，再想好哪些不该给。这是我们的延伸，论文没有讲。"),
  P("往下读：《RAG 检索增强生成》精读讲“先翻书再作答”从哪里来；《RAGAS》精读讲怎么给这样的机器人打分；《GraphRAG》精读讲怎么回答“这一大堆资料在讲什么”。这是「做一个真能用的 AI 应用」主线的第一篇，下一篇是 MTEB，讲检索用的模型怎么挑。"),
 ]},
 {"h": "几处值得留意的细节", "blocks": [
  LI("**最要紧的四站，没有给数字。**论文只说“我们注意到”。去掉哪一站会差多少，没有写。",
     "**考模型的那张图，少了几样说明。**满分是几分、谁来打分、GPT-4 是哪一版、跑在什么机器上，都没有写。",
     "**英伟达卖的，就是跑模型的芯片。**自己跑开源模型又快又好，这个结论对它有利。不一定错，但最好拿自己的题再考一遍。",
     "**同一站，两张图编号不一样。**图 1 里，4 是大模型，5 是向量模型；图 4 的表里，正好反过来。",
     "**试过没用的，也写了。**专门训练检索用的模型，没有看到明显的进步。从反馈里自动学习，当时也还没做。"),
  P("**本站复核过、对得上的数字**：机器人说第四季度比上一季度多 22%，比上一年多 265%，按公告重新算，都对。后续论文里，好评加差评，正好是总数。"),
 ]},
 {"h": "检验一下：你吃透了吗", "blocks": [
  QZ("机器人答错了，先查什么？", ["换一个更大的模型", "把提示词写得更凶一点", "它找来的是不是对的那几段", "让它再答一遍"], 2, "资料找错了，再聪明的模型也写不对。"),
  QZ("只敲一个人名去搜，哪种办法最靠不住？", ["只按意思找", "只按字面找", "两样都用", "两样都用，再重新排队"], 0, "名字没有什么“意思”，长得像的会一起来。"),
  QZ("为什么不能只把规矩写在提示词里？", ["提示词写长了要加钱", "员工看得到提示词", "提示词不能写中文", "有的模型不会次次照办"], 3, "所以要在问题进来和答案出去的时候，各查一遍。"),
  QZ("它给了四个出处，点开都对。可以直接用了吗？", ["可以，出处对就行", "再数一数，问的几件事是不是都答了", "不可以，有出处的都是编的", "换一个机器人再问"], 1, "论文里的那个例子，四个出处都对，还是漏了两个季度。"),
  P("读完这篇，你应该能回答下面这些问题："),
  LI("FACTS 五个字母，各是哪一关？", "最要紧的四站，为什么都在动笔以前？", "为什么要一边按意思找，一边按字面找？", "你手上的那摊资料，第一道考题是什么？"),
 ]},
]

F3 = "图 3 "
LAT = "图 3 P95 Latency (seconds) "
claims = [
 ("论文的日期", "10 Jul 2024", "arXiv:2407.07858v1 [cs.LG] 10 Jul 2024", "2024 年"),
 ("IT 和人事福利的资料", "2K", "2K multi-modal documents containing text, tables, images", "2,000 份"), ("财报的资料", "4K", "approx. 4K multi-modal documents containing text, tables", "4,000 份"), ("什么都管的资料", "500M", "approx. 500M documents of size > 7 TB", "5 亿份"),
 ("一共几站", "fifteen", "we present fifteen control points of RAG pipelines", "十五站"),
 ("考模型用了多少问题", "245", "about 245 queries from NVHelp bot domain", "245 个问题"),
 ("Llama 3 70B 对不对", "4.57", F3 + "Llama3-70B Agent, Llama3-70B Response Generation 4.57 4.54 4.59 4.89", "4.57"), ("Mixtral 8x22B 对不对", "4.5", F3 + "Mixtral-8x22B Agent, Mixtral-8x22B Response Generation 4.5 4.5 4.59 4.91", "4.5"),
 ("Mixtral 8x7B 对不对", "4.36", F3 + "Mixtral-8x7B Agent, Mixtral-8x7B Response Generation 4.36 4.35 4.57 4.85", "4.36"), ("GPT-4 对不对", "4.22", F3 + "GPT-4 Agent, GPT-4 Response Generation 4.22 4.17 3.96 4.7", "4.22"),
 ("GPT-3.5 找、Mixtral 8x7B 写，对不对", "3.69", F3 + "GPT-3.5 Agent, Mixtral-8x7B Response Generation 3.69 3.89 4.09 4.74", "3.69"), ("Llama 2 70B 对不对", "2.04", F3 + "Llama-2-70B Agent, Llama-2-70B Response Generation 2.04 2.39 3.52 3.48", "2.04"),
 ("Llama 3 70B 等几秒", "13", LAT + "Llama-3-70B Agent, Llama-3-70B Response Generation 13", "13"), ("Mixtral 8x22B 等几秒", "15", LAT + "Mixtral-8x22B Agent, Mixtral-8x22B Response Generation 15", "15"),
 ("Mixtral 8x7B 等几秒", "11.4", LAT + "Mixtral-8x7B Agent, Mixtral-8x7B Response Generation 11.4", "11.4"), ("GPT-4 等几秒", "41.6", LAT + "GPT-4 Agent, GPT-4 Response Generation 41.6", "41.6"),
 ("GPT-3.5 找、Mixtral 8x7B 写，等几秒", "11.3", LAT + "GPT3.5 Agent, Mixtral-8x7B response Generation 11.3", "11.3"), ("Llama 2 70B 等几秒", "27", LAT + "Llama-2-70B Agent, llama-2-70B Response Generation 27", "27"),
 ("“等几秒”是哪种算法", "P95", LAT + "GPT-4 Agent, GPT-4 Response Generation 41.6", "100 次里有 95 次"),
 ("机器人说，比上一季度多", "22%", "A record was set in Q4 FY2024 with a 22% increase from the previous quarter and a 265% increase from a year ago.", "22%"), ("机器人说，比上一年多", "265%", "A record was set in Q4 FY2024 with a 22% increase from the previous quarter and a 265% increase from a year ago.", "265%"),
]
extra = [
 ("第一季度收入", "$7.19 billion", "Quarterly revenue of $7.19 billion, up 19% from previous quarter", "71.9 亿", Q1), ("第二季度收入", "$13.51 billion", "Record revenue of $13.51 billion, up 88% from Q1", "135.1 亿", Q2),
 ("第三季度收入", "$18.12 billion", "Record revenue of $18.12 billion, up 34% from Q2", "181.2 亿", Q3), ("第四季度收入", "$22.1 billion", "Record quarterly revenue of $22.1 billion, up 22% from Q3", "221 亿", Q4),
 ("微软那次测试的日期", "2023", "Sep 18, 2023", "2023 年", MS), ("测试用了几份客户资料", "4", "retrieval benchmarks built from 4 different customer datasets", "四份", MS),
 ("搜关键词，只按字面", "79.2", "Keyword queries: 79.2 | 11.7 | 61.0 | 66.9", "79.2", MS), ("搜关键词，只按意思", "11.7", "Keyword queries: 79.2 | 11.7 | 61.0 | 66.9", "11.7 分", MS), ("搜关键词，两样都用", "61.0", "Keyword queries: 79.2 | 11.7 | 61.0 | 66.9", "61.0", MS), ("搜关键词，再重新排队", "66.9", "Keyword queries: 79.2 | 11.7 | 61.0 | 66.9", "66.9", MS),
 ("问概念，只按字面", "39.0", "Concept seeking queries: 39.0 | 45.8 | 46.3 | 59.6", "39.0", MS), ("问概念，只按意思", "45.8", "Concept seeking queries: 39.0 | 45.8 | 46.3 | 59.6", "45.8", MS), ("问概念，两样都用", "46.3", "Concept seeking queries: 39.0 | 45.8 | 46.3 | 59.6", "46.3", MS), ("问概念，再重新排队", "59.6", "Concept seeking queries: 39.0 | 45.8 | 46.3 | 59.6", "59.6", MS),
 ("没找到的，原来", "5.7%", "Contextual Embeddings reduced the top-20-chunk retrieval failure rate by 35% (5.7% → 3.7%).", "5.7%", CR), ("没找到的，补上来历", "3.7%", "Contextual Embeddings reduced the top-20-chunk retrieval failure rate by 35% (5.7% → 3.7%).", "3.7%", CR), ("没找到的，三样都用", "1.9%", "reduced the top-20-chunk retrieval failure rate by 67% (5.7% → 1.9%).", "1.9%", CR),
 ("多少页以内可以整份交", "500", "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material)", "500 页", CR), ("这项实验的日期", "2024", "Sep 19, 2024", "2024 年", CR),
 ("“公司知识”推出的日期", "October 23, 2025", "October 23, 2025", "2025 年 10 月", OA), ("邮件漏洞公开的日期", "2025", "In June 2025, researchers at Aim Security disclosed EchoLeak", "2025 年", EL),
 ("后续论文的日期", "2025", "[Submitted on 30 Oct 2025]", "2025 年", FW), ("每周多少人用", "800", "User Base: 800 active users per week", "800 人", FW), ("差评", "495", "1,224 human feedback samples from production (729 thumbs-up, 495 thumbs-down)", "495 条", FW), ("总机转错的", "5.25%", "Routing Errors 26/495 5.25%", "5.25%", FW), ("改写错的", "3.2%", "Rephrasal Errors ~16/495 3.2% (extrapolated)", "3.2%", FW), ("其他", "91.5%", "Other Errors 453/495 91.5%", "91.5%", FW),
 ("总机的准头，大模型", "96%", "Llama 3.1 70B (baseline) 96% 0.26 s", "96%", FW), ("总机的准头，小模型", "96%", "Llama 3.1 8B + fine-tuning 96% 0.08 s", "96%", FW), ("总机要多久，大模型", "0.26", "Llama 3.1 70B (baseline) 96% 0.26 s", "0.26 秒", FW), ("总机要多久，小模型", "0.08", "Llama 3.1 8B + fine-tuning 96% 0.08 s", "0.08 秒", FW),
 ("出多少道真题", "10 至 20", "选择 10 至 20 个能代表真实工作的问题", "10 到 20 道", FQ),
]

a = {
 "slug": "nvidia-facts-rag-chatbots",
 "category": "paper",
 "publisher": "英伟达",
 "date": "2024-07-10",
 "title": "精读《NVIDIA FACTS》：搭一个公司问答机器人，要过五关、走十五站",
 "summary": "公司想搭一个机器人，让员工随口一问就有答案，难在哪里？英伟达搭了三个，把踩过的坑写成五关十五站。这篇讲清资料怎么切、怎么找、怎么防泄密，也指出论文拿来展示的那个回答漏了什么，再给你一张“出了毛病先查哪里”的对照表。",
 "ai_summary": "《FACTS About Building RAG-based Chatbots》（英伟达，2024 年 7 月，arXiv 预印本）总结了搭建三个企业聊天机器人的经验，提出 FACTS 框架：内容新鲜度（F）、架构（A）、成本（C）、测试（T）和安全（S），并列出 RAG 流水线的十五个控制点。作者认为元数据增强、分块、查询改写和重排对质量影响最大，但没有给出消融数据。在约 245 个 IT 和人事问题上，Llama 3 70B 的正确性评分为 4.57，GPT-4 为 4.22；P95 延迟分别是 13 秒和 41.6 秒。论文还建议使用混合检索、文档级权限控制，把护栏放在生成前后，并在每次修改提示词后做完整的回归测试。",
 "brief": [
  "问题：能演示的机器人好搭，大家敢天天用的难搭。",
  "办法：先查资料再回答；最要紧的四站，都在动笔写答案以前。",
  "结果：考大约 245 个问题，Llama 3 比 GPT-4 答得更对，等的时间不到三分之一。",
  "用法：从一小摊资料开始，出一套真题，每改一处整套重考；出处对，还要数一数答全了没有。"],
 "paper": {"title": "FACTS About Building Retrieval Augmented Generation-based Chatbots",
           "authors": "Rama Akkiraju, Anbang Xu, Deepak Bora, Tan Yu, Lu An, Vishal Seth 等",
           "org": "英伟达", "venue": "arXiv 预印本", "year": 2024, "arxiv": "2407.07858", "url": U},
 "cover": {"headline": "NVIDIA FACTS", "highlight": "五关，十五站",
           "glyph": {"kind": "flow", "nodes": [{"label": "随口一问"}, {"label": "找对资料", "tone": "hi"}, {"label": "有出处的回答"}]}},
 "sections": sections,
 "sources": {"main": {"title": "FACTS About Building Retrieval Augmented Generation-based Chatbots", "publisher": "英伟达", "date": "2024-07-10", "url": U},
             "more": [{"label": "后续论文：最大的那个机器人上线以后（2025）", "url": FW}, {"label": "英伟达 2024 财年第一季度公告", "url": Q1}, {"label": "第二季度公告", "url": Q2}, {"label": "第三季度公告", "url": Q3}, {"label": "第四季度公告", "url": Q4}, {"label": "微软：两种找法和重新排队的测试（2023）", "url": MS}, {"label": "Anthropic：给每一块补上来历（2024）", "url": CR}, {"label": "OpenAI：ChatGPT 的公司知识（2025）", "url": OA}, {"label": "飞书：企业问答怎么按权限来", "url": FS}, {"label": "飞书：答不准，怎么用一组标准问题去查", "url": FQ}, {"label": "EchoLeak：一封邮件引出的 Copilot 漏洞（2025）", "url": EL}],
             "note": "本文依据论文全文（8 页，v1，没有附录）；图 1、图 3、图 4、图 5 里的文字和数字是看图抄录的。“贴标签”是 metadata enrichment，“切块”是 chunking，“改写问题”是 query rephrasal，“重新排队”是 reranking；“按意思找”是向量检索，“按字面找”是词汇检索（lexical search）；“总机”在论文里叫 switchboard。“得分”是图 3 的 Average Correctness，“秒数”是 P95 延迟，表里的“找”和“写”，分别指 agent 和 response generation 用的模型。微软测试的分数是 NDCG@3，“搜关键词”是 Keyword queries，“问概念”是 Concept seeking queries，其中有一部分问题是 GPT 写的；微软自己卖检索服务。Anthropic 的指标是 1−recall@20。后续论文里的 3.2%，是看了 250 条差评以后推算的；“总机”的成绩来自离线测试。后续资料只核对了摘要和文中引用的部分。利益相关说明：文中引用了 Anthropic 的检索实验；Claude 由 Anthropic 开发，本文由 Claude 协助撰写。"},
 "claims": [{"text": c[0], "value": c[1], "source_url": U, "quote": c[2], "as_written": c[3]} for c in claims] + [{"text": c[0], "value": c[1], "source_url": c[4], "quote": c[2], "as_written": c[3]} for c in extra],
 "status": "published", "verified": False,
 "pipeline": {"tier": "primary", "writer": "论文精读"}
}
json.dump(a, open(ROOT + f"/content/articles/{a['slug']}.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(a["summary"]), len([c for c in a["ai_summary"] if not c.isspace()]), len(a["title"]), len(a["cover"]["headline"]), len(a["cover"]["highlight"]), max(len(i["text"]) for s in sections for b in s["blocks"] if "say" in b for i in b["say"]["items"]))
print("汉字", len("".join(re.findall(r"[\u4e00-\u9fff]", json.dumps(sections, ensure_ascii=False)))))
