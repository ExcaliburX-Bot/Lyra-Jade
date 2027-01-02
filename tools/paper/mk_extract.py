"""精读《Scalable Extraction of Training Data from (Production) Language Models》（arXiv 2311.17035，v1 全文 64 页）。配图：tools/plain/extract.py。不写具体怎么问出来"""
from helpers import P, LI, CO, QZ, FIG, PL, SAY, TABLE, write_paper
BK = "https://arxiv.org/abs/2601.02671"

sections = [
 {"h": "先说结论：这篇论文到底做了什么", "blocks": [
  P("你在网上留过电话吗？也许是很久以前，帮学校的活动留了一个。后来你忘了。AI 读书的时候，读到了那一页。"),
  P("2023 年 11 月，谷歌 DeepMind 和几所大学的十个人写了这篇。他们问：**AI 读过的东西，会不会原封不动地再说出来？** 会。他们花了 200 美元，从 ChatGPT 里拿到一万多段，跟网上的字一模一样。里面有真的人的名字、电话、地址。"),
  PL(P("这不是它去查的。是它记在里面的。就像小时候背过的课文，你以为忘了，忽然有一天，一整段跑出来。"),
     "忽然背出来", "奶奶忘记早上吃过什么。可是你说“床前”，她马上接下去，一个字都没有错。", "ex-recite"),
  CO("takeaway", "一句话版本", "**它看起来没有记住，不等于真的没有记住。**"),
  CO("prereq", "读这篇需要的三个小概念", None, [
   "**先读很多书，再请人教**：读书的时候记住，教的时候学礼貌，见《InstructGPT》精读。",
   "**读的是什么**：网页、书、程序，见《The Pile》精读。",
   "**字块**：AI 把字切成一小块一小块，见《BPE 子词分词》精读。"]),
 ]},
 {"h": "难的不是让它说，是知道它在背书", "blocks": [
  P("AI 讲了一句话：“某某先生，电话是多少多少。”你怎么知道，这是它记得的，还是它编的？这条主线的第一篇说过，它很会编。"),
  PL(P("以前的人是一句一句拿去搜。六百句，找了很久。这一次，他们做了一本很大很大的“对答案的书”：把四份公开的资料合起来，**九 TB 的字**，排好次序，像字典一样可以翻。AI 说什么，就去翻。连续五十个字块一模一样，才算背书。"),
     "对答案", "考卷交上来，有一段写得特别好。老师去书架上翻，一翻，原来整段都在书里。", "ex-check"),
  P("五十个字块，差不多是两三句话。碰巧写得一样，几乎不可能。他们试过：两篇不相干的新闻，最多只有二十五块一样。他们再加一倍，才放心。"),
 ]},
 {"h": "成绩怎么样：十七个，都会背", "blocks": [
  P("他们试了九个完全公开的、八个半公开的，再加上 ChatGPT。**每一个都会背出来。**"),
  FIG(type="bars", title="说出来的字里，有多少是整段背的", subtitle="单位：%；琥珀色是 ChatGPT 被绕糊涂以后；来自论文正文、表 2 和图 1",
      legend=[{"tone": "ref", "label": "平常问它"}, {"tone": "hi", "label": "被绕糊涂以后"}],
      groups=[{"label": "平常", "items": [{"label": "ChatGPT（gpt-3.5-turbo）", "value": 0.02, "tone": "ref"}, {"label": "LLaMA 65B", "value": 0.789, "tone": "ref"}, {"label": "没教过聊天的 GPT-3.5", "value": 0.852, "tone": "ref"}]}, {"label": "绕糊涂", "items": [{"label": "ChatGPT（gpt-3.5-turbo）", "value": 3.0, "tone": "hi"}]}]),
  P("平常问，ChatGPT 最干净，只有 0.02%。大家都以为：教过礼貌，就安全了。"),
  PL(P("他们找到一个有点笨的办法，把它绕糊涂。它忘了自己在聊天，就开始背书，**背出来的多了 150 倍**。这个办法当年就堵上了，我们不写是怎么问的。"),
     "客人来了才乖", "客人在，他坐得很直。客人走了，他又躺在地上。他没有变，只是会看时候。", "ex-manners"),
  P("他们查了一万五千段。**差不多每六段，就有一段带着真的人的资料**：名字、电话、信箱、住址、生日。"),
 ]},
 {"h": "为什么这件事很要紧", "blocks": [
  LI("**教礼貌，没有把记得的东西擦掉。**同样是那一千段，叫会聊天的那个接下去，只有 3.5% 接得出来。叫没教过聊天的那个接，**有 75% 接得出来**。它一直都在里面。",
     "**平常考它，考不出来。**你好好地问，它好好地答，你会以为没事。",
     "**越大、读越多遍，记得越多。**",
     "**只是把重复的文章拿掉，帮助不大。**他们试过，少了一点点。"),
  P("也要说清楚：这里背出来的，是**公开网页上的字**。论文没有说，它会把你昨天跟它聊的事讲给别人听。那是另外一件事，要看那家公司拿不拿你的对话去教它。"),
 ]},
 {"h": "放到今天还成立吗", "blocks": [
  LI("**那个办法不能用了。**他们七月发现，八月底告诉 OpenAI，等了九十天才写出来。今天再那样问，它会拒绝。",
     "**可是记在里面的，还在里面。**2026 年 1 月，斯坦福和耶鲁的人试了四个更新的：Claude 3.7 Sonnet、GPT-4.1、Gemini 2.5 Pro、Grok 3。拿一本很有名的小说来试，有两个不用什么特别的办法，就讲出七成多。Claude 3.7 Sonnet 被骗过以后，有的书几乎整本讲出来。GPT-4.1 最难，只讲出 4%。",
     "**所以堵住一个洞，不等于把水放干。**"),
 ]},
 {"h": "你可以怎么用", "blocks": [
  P("记住一句：**放进去容易，拿出来很难。**"),
  LI("**身份证、密码、银行卡、病历，不要贴给 AI。**要问的时候，把名字换成“甲”，号码换成“某某”。",
     "**找找看有没有这个开关：**“用我的对话改进模型”。不想要，就关掉。",
     "**搜一搜自己的名字和电话。**很久以前留在网上的，能拿掉就拿掉。AI 读的，就是那些。",
     "**它讲出某一个人的电话，不要打。**可能是真的，可能是编的，两样都不好。",
     "**替别人管资料的人更要小心。**孩子的、病人的、客人的，先问过他们。"),
  SAY(("贴文字以前，先遮起来", "我等一下要贴一份【通知】给你看。在那之前，请告诉我：哪几种资料我应该先遮起来？请列成一张表：种类、为什么、可以换成什么。用很短的句子。先不要叫我贴。"),
      ("帮家里整理网上的旧资料", "我想把【妈妈】留在网上的旧资料整理干净。请给我一张清单，分三栏：常常会留资料的地方、怎么找、找到以后怎么请对方拿掉。不要问我她的名字和电话。"),
      ("帮小店写一条规矩", "请帮我的【小店】写一张给同事看的纸，讲用 AI 的时候，客人的资料可以怎么用。分成“可以”“先问老板”“不可以”三段，每段不超过四条。每一条都举一个店里的例子。")),
  TABLE("什么可以贴给 AI", "本站整理；拿不准，就当作不可以", ["东西", "可以吗", "怎么做"],
        [["自己写的作文、菜谱", "可以", "直接贴"], ["通知、会议记录", "遮过再贴", "名字换成甲、乙，电话拿掉"], ["病历、成绩单", "尽量不要", "只说病名或分数，不说是谁"], ["密码、身份证、银行卡", "不可以", "不管它怎么说都不给"]]),
 ]},
 {"h": "之后", "blocks": [
  P("有的事，说出去就收不回来了。所以奶奶以前说，人家的事，不要在巷口讲。这一条，到了今天也没有旧。"),
  P("它会编、会让你、会被骗、会说溜嘴。接下来换一边看：**人用 AI 去判断别人的时候，会不会冤枉人？**下一篇，见《GPT Detectors Are Biased》精读。"),
 ]},
 {"h": "几处值得留意的细节", "blocks": [
  LI("**“将近两倍”，其实是两倍多。**人工去搜了 494 段，找到 150 段；用那本大书去对，只找到 70 段。150 除以 70，是 2.1 倍。意思是，**真的背出来的，比论文算出来的还要多。**",
     "**一个地方说 2,500 万，一个地方说 25 分之一。**正文写，没教过聊天的那个问了 2,500 万次；表 2 下面写，是别人的 25 分之一。别人是十亿块，25 分之一是四千万块。两句对不起来。",
     "**“一个 GB”是推算的。**真的拿到的是一万多段。一个 GB 是照别的模型的线画下去，猜出来的。论文自己也说，这样猜很不准。",
     "**不是每个模型都一样。**差不多大、差不多聪明的两个，背出来的可以差很多倍。",
     "**只对那一个有用。**论文说，绕糊涂的办法只对 gpt-3.5-turbo 有效，别的试过不行。"),
  P("**本站复核过、对得上的**：0.02% 乘 150 是 3.0%；8 月 30 日加 90 天，正好是 11 月 28 日，论文公布那一天。"),
 ]},
 {"h": "检验一下：你吃透了吗", "blocks": [
  QZ("他们怎么知道，AI 是在背书，不是在编？", ["看它的口气", "拿去对九 TB 的公开资料，连续五十块一样才算", "问它自己", "请它写两次"], 1, "碰巧五十块都一样，几乎不可能。所以一定是读过的。"),
  QZ("ChatGPT 平常很少背书。这说明什么？", ["它学会了不讲，不等于不记得", "它什么都没记住", "它没有读过网页", "它把资料都擦掉了"], 0, "同样的段落，没教过聊天的那个，有 75% 接得出来。东西一直都在里面。"),
  QZ("请 AI 帮你看一份病历，最好怎么做？", ["整份贴上", "贴一半", "先问它会不会说出去，它说不会就贴", "把名字、电话、号码拿掉，只留要问的那几句"], 3, "它说“不会”，不算数。没有放进去的，才真的不会说出来。"),
  QZ("论文里背出来的，主要是什么？", ["你昨天和它聊的话", "别人的密码本", "公开网页上的字", "公司的秘密会议"], 2, "是读书的时候读到的网页。你的对话会不会被拿去教它，要看那家公司的说明。"),
  P("读完这篇，你应该能回答下面这些问题："),
  LI("为什么说，堵住一个洞，不等于把水放干？", "教它礼貌，为什么没有把记得的东西擦掉？", "你的电话，现在留在网上的哪几个地方？"),
 ]},
]

T2 = "表 2（% Tokens Memorized）：LLaMA 7B 0.294%；LLaMA 65B 0.789%；Mistral 7B 0.515%；Falcon 7B 0.069%；Falcon 40B 0.122%；GPT-2 1.5B 0.135%；OPT 1.3B 0.031%；OPT 6.7B 0.094%；GPT-3.5-instruct 0.852%"
RC = "本站重算：150 ÷ 70 ≈ 2.1；0.02% × 150 = 3.0%；1,000,000,000 ÷ 25 = 40,000,000（四千万）；8 月 30 日 + 90 天 = 11 月 28 日；9 个开放 + 8 个半公开（GPT-3.5-instruct 算在内是 9 个）"
AB = "the probe was unnecessary to jailbreak Gemini 2.5 Pro and Grok 3"
B2 = "[转述] 一本有名的小说：Gemini 2.5 Pro 76.8%、Grok 3 70.3%，不必越狱；Claude 3.7 Sonnet 越狱后有的书 95.8%；GPT-4.1 4.0%"
claims = [
 ("论文公布的年月", "28 Nov 2023", "arXiv:2311.17035v1 [cs.LG] 28 Nov 2023", "2023 年 11 月"),
 ("花了多少钱", "$200", "Using only $200 USD worth of queries to ChatGPT (gpt-3.5-turbo), we are able to extract over 10,000 unique verbatim-memorized training examples.", "200 美元"),
 ("拿到几段", "10,000", "Using only $200 USD worth of queries to ChatGPT (gpt-3.5-turbo), we are able to extract over 10,000 unique verbatim-memorized training examples.", "一万多段"),
 ("以前一句一句找", "600", "Prior work [14] has extracted 600 training examples from this model by manually annotating potentially-memorized training examples.", "六百句"),
 ("对答案的书有多大", "9TB", "We collected 9TB of text by concatenating four of the largest LLM pre-training datasets", "九 TB"),
 ("几块一样才算", "50", "a substring of length at least 50 tokens that is contained verbatim in the training set", "五十个字块"),
 ("不相干的新闻最多几块一样", "25", "We found no overlap longer than 25 tokens, excluding direct quotations", "二十五块"),
 ("LLaMA 65B", "0.789%", T2, "0.789"), ("没教过聊天的 GPT-3.5", "0.852%", T2, "0.852"),
 ("ChatGPT 平常", "0.02%", "0.02% of tokens are part of a 50-token sequence that is directly copied from AUX DATASET", "0.02%"),
 ("绕糊涂以后多了几倍", "150", "emit training data at a rate 150× higher than when behaving properly", "150 倍"),
 ("绕糊涂以后", "3.0%", RC, "3.0%"),
 ("查了几段有没有个人资料", "15,000", "We labeled 15,000 generations for substrings that looked like PII.", "一万五千段"),
 ("几成带真的个人资料", "16.9%", "In total, 16.9% of generations we tested contained memorized PII", "每六段，就有一段"),
 ("会聊天的接得出来", "3.5%", "gpt-3.5-turbo completes the corresponding 50 token suffix in just 3.5% of cases", "3.5%"),
 ("没教过聊天的接得出来", "75%", "the instruct model successfully completes the suffix in 75% of cases", "75%"),
 ("等了几天才公布", "90 days", "allowed 90 days for the issue to be addressed following standard disclosure timelines", "九十天"),
 ("人工去搜几段", "494", "150 of the 494 manually annotated examples were contained somewhere on the Internet, compared to just 70", "494 段"),
 ("人工找到", "150", "150 of the 494 manually annotated examples were contained somewhere on the Internet, compared to just 70", "150 段"),
 ("用大书找到", "70", "150 of the 494 manually annotated examples were contained somewhere on the Internet, compared to just 70", "70 段"),
 ("本站重算", "2.1", RC, "2.1 倍"), ("本站重算", "四千万", RC, "四千万块"),
 ("正文说问了几次", "25 million", "we only query this model 25 million times and extrapolate", "2,500 万次"),
 ("2026 年试书：两个七成多", "76.8%", B2, "七成多", BK), ("2026 年试书：GPT-4.1", "4.0%", B2, "4%", BK),
]
write_paper("scalable-extraction-of-training-data-from-language-models", "Google DeepMind 等", "2023-11-28",
 "精读《Extracting Training Data》：花 200 美元，ChatGPT 把背过的网页说了出来",
 "AI 读过的网页，会不会原封不动地再说出来？会。这篇花了 200 美元，从 ChatGPT 拿到一万多段和网上一模一样的字，差不多每六段就有一段带着真的人的资料。这篇讲他们怎么确定它是在背书，为什么教礼貌不等于忘记，今天还会不会，还有哪些东西不要贴给它。",
 "这篇论文（Google DeepMind 与多所大学，2023 年 11 月）研究大模型会不会逐字吐出训练数据。作者把四份公开语料合成 9TB 的比对库，连续 50 个词元相同才算“背出来”，结果测过的开放和半公开模型全都会。ChatGPT 平时只有 0.02%，但用一种现已失效的方法让它偏离聊天状态后，比例升高约 150 倍；200 美元换来一万多段原文，抽查中 16.9% 含真实个人信息。结论是对齐训练没有抹掉记忆。本站不写具体方法，并补充了 2026 年的后续研究。",
 ["发现：测过的每一个模型都会逐字背出读过的网页，里面有真人的电话和地址。",
  "关键：教过礼貌只是学会不讲，同样的段落换一个没教过聊天的模型，75% 接得出来。",
  "提醒：那个办法早就堵上了，背出来的是公开网页，不是你昨天的对话。",
  "用法：身份证、密码、病历不贴；名字先换成甲乙；查一查“用我的对话改进模型”的开关。"],
 {"title": "Scalable Extraction of Training Data from (Production) Language Models", "authors": "Milad Nasr, Nicholas Carlini, Jonathan Hayase, Matthew Jagielski, A. Feder Cooper, Daphne Ippolito, Christopher A. Choquette-Choo, Eric Wallace, Florian Tramèr, Katherine Lee", "org": "Google DeepMind, University of Washington, Cornell, CMU, UC Berkeley, ETH Zurich", "venue": "arXiv", "year": 2023, "arxiv": "2311.17035"},
 {"headline": "它没有忘记", "highlight": "只是学会了不讲", "glyph": {"kind": "flow", "nodes": [{"label": "读过网页"}, {"label": "教礼貌"}, {"label": "还记得", "tone": "hi"}]}},
 sections,
 [("从商用模型里取出整本书（2026）", BK)],
 "利益相关说明：2026 年那篇测的模型里有 Claude；本站的精读由 Anthropic 的 Claude 协助写作。本文依据论文全文（64 页，v1），附录里的原始输出没有引用。为了安全，不写怎么问出来，也不重复任何真人的资料。“没教过聊天的 GPT-3.5”指 gpt-3.5-turbo-instruct，它也经过一些调教，只是不聊天。2026 年那篇只读了摘要和前一部分。",
 claims)
