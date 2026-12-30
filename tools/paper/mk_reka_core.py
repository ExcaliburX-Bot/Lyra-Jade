import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json, re
from helpers import P, LI, CO, FX, QZ, FIG
U = "https://arxiv.org/abs/2404.12387"
PF = "https://arxiv.org/pdf/2404.12387"
VE = "https://arxiv.org/pdf/2405.02287"
R3 = "https://reka.ai/news/introducing-reka-flash"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

sections = [
 {"h": "先说结论：这份报告在说什么", "blocks": [
  P("每次有新的 AI 出来，都会有一张成绩单。上面很多数字，常常写着“很强”“接近最好的”。我们看了，点点头，其实不知道该信多少。"),
  P("这一篇，就拿一张真的成绩单来练习。2024 年 4 月，一家很小的公司叫 Reka，交出三个会看图、听声音、看影片的 AI：小的 Edge、中的 Flash、大的 Core。报告说，**请人蒙着眼睛比，看图聊天，Core 排第二，只输给 GPT-4V。**"),
  PL(P("署名的只有二十五个人，做到这样，很不容易。这份报告也写得挺老实。不过，成绩单还是要会看。"),
     "全班第二名", "弟弟回家说：“我考第二！”你很高兴，也会问一句：“谁出的题？谁改的？跟谁比？”不是不相信他，是想知道他真的会什么。", "rek-card"),
  CO("takeaway", "一句话版本", "**分数不会说谎，可是分数不会自己说完。看成绩单，多问五句。**"),
  CO("prereq", "读这篇需要的三个小概念", None, [
   "**问很多科的选择题**：最常被拿来比的考试（见《MMLU》精读）。",
   "**看图回答的考试**：有三十科（见《MMMU》精读）。",
   "**只给成绩，不给做法**：很多报告是这样写的（见《GPT-4 技术报告》精读）。"]),
 ]},
 {"h": "小公司怎么做出来的", "blocks": [
  P("这份报告最好看的地方，是它肯讲麻烦事。九成以上的机器，到 2023 年 12 月中才拿到。四个月以后，成绩单就出来了。"),
  PL(P("租来的机器，常常坏。**同一家、一样多的机器，刚搬进来的时候，一星期坏二十次以上；稳定以后，一星期三次。**有一家，只有一百片芯片，刚开始一星期坏三十次以上。"),
     "刚搬进新家", "水龙头会漏，灯会闪，门关不起来。住了一个月，该修的都修好了，才安静下来。机器也是这样。", "rek-break"),
  P("它也写了没有做完的。Core 还在练，就先拿出来考。Core 有多大，表里画了一条横线，没有说。"),
 ]},
 {"h": "成绩单", "blocks": [
  FIG(type="table", title="几种考试，一百分对几分", subtitle="来自报告表 5；别人的分数，是从别人的报告抄来的", columns=["考什么", "Core", "GPT-4", "Claude 3 Opus"],
      rows=[["很多科的选择题", "83.2", "86.4", "86.8"], ["小学数学应用题", "92.2", "92.0", "95.0"], ["看图回答", "56.3", "56.8", "59.1"]]),
  P("自动改的考试，它跟 GPT-4 差不多，比 Claude 3 Opus 低一点。请人来比，看图聊天就排到第二。小的那两个，更让人惊讶：中的 Flash，赢过好几个比它大很多的。"),
 ]},
 {"h": "看成绩单，多问五句", "blocks": [
  LI("**一，谁出的题？**请人比的那两场，题目是 Reka 自己选的，当时外面看不到。自己出题不一定不公平。可是你不知道有没有刚好出到自己会的。",
     "**二，谁改的？**它请 Core 当评分员，给十个 AI 打分。Core 自己也在里面，拿了第二高。"),
  PL(P("报告说，它打的名次，跟人打的几乎一样。这是真的。不过两个星期后，他们自己也写了：**它改考卷，比人宽，喜欢给高分。**"),
     "自己当裁判", "跑步比赛，吹哨子的人自己也在跑。他可能很公平。可是最好还是请另一个人来看。", "rek-judge"),
  LI("**三，跟谁比？怎么比？**表里的 GPT-4，是比较旧的那一个。有一格，报告觉得别人写得太低，就换成另一个比较高的数字，还写在最下面。这样做很老实。",
     "**四，差多少才算差？**"),
  PL(P("看图回答，Core 56.3，GPT-4 56.8。**差半分，大约是九百题里的四五题。**换一天再考，可能就反过来。这样的差，算一样就好。"),
     "身高差半公分", "早上量，跟晚上量，就会差这么多。不要为了这个吵谁比较高。", "rek-close"),
  LI("**五，有没有哪里没说？**Core 多大，没说。看图考试有三十科，附录那张表只列了二十八科。没说不等于做错，只是你要知道，那里是空的。"),
 ]},
 {"h": "放到今天还成立吗", "blocks": [
  PL(P("**两个星期以后，名次就换了。**Reka 自己公开了另一套题，也请人比。这次 Core 掉到 Flash 和 Claude 3 Opus 后面。为什么？因为里面的难题，是专门挑 Core 做不出来的。只看普通的题，它还是赢 Claude 3 Opus。"),
     "换一张考卷", "上次考加法，你第二。这次专门挑你错过的题再考一次，你当然往后掉。你没有变笨，是题目换了。", "rek-swap"),
  P("他们愿意公开一套对自己不利的题，这很少见，值得尊敬。**这件事也教我们：名次是人和考卷一起决定的。**"),
  P("后来呢？2025 年 3 月，Reka 把新的 Flash 3 连同里面的参数都放出来，让大家免费下载。它和以前的 Flash 差不多大。那些 2024 年的分数，今天已经很旧了。可是看成绩单的那五句话，还是一样好用。"),
 ]},
 {"h": "你可以怎么用", "blocks": [
  LI("**看到“第一名”，先找它是哪一场的第一名。**",
     "**把差不到一分的，当成一样。**再看价钱、快慢、你用得顺不顺手。",
     "**看表，不要只看文字。**下面有两个例子。",
     "**看最下面的小字。**老实话常常写在那里。",
     "**自己出五题。**用你真的要做的事去考它，比看十张成绩单有用。"),
  {"say": {"title": "本站写的示例，【】里换成你自己的", "items": [
      {"when": "请它帮你看成绩单", "text": "这是一份新 AI 的介绍：【贴上】。请不要帮我总结它多厉害。请回答五件事：谁出的题，谁打的分，跟哪一个版本比，差距有多大，哪里没有说。文章里找不到的，写“没有说”，不要猜。"},
      {"when": "对文字和表格", "text": "下面有一段文字和一张表：【贴上】。请把文字里每一句“赢过”“全部”“最好”找出来，一句一句对表格里的数字。对得上写“对”，对不上写出是哪一格。"},
      {"when": "自己出五题", "text": "我想选一个 AI 帮我【回客人的信】。请帮我出五题小考试，要像我真的会遇到的：【贴上三封旧信】。每一题写清楚怎样算好、怎样算不好。我会把同样五题拿去问每一个 AI。"}]}},
  FIG(type="table", title="看到这句话，可以多问一句", subtitle="本站整理", columns=["它说", "你问"],
      rows=[["“超过 GPT-4”", "哪一个版本的 GPT-4？"], ["“在多数考试里领先”", "哪几个没有领先？"], ["“人们更喜欢它”", "谁出的题，问了多少人？"], ["“以小搏大”", "差几分？多贵？"]]),
 ]},
 {"h": "之后", "blocks": [
  P("人也常常被一个数字说完：考几分、第几名、赚多少。知道是谁量的、量什么，就不会那么难过，也不会那么得意。这是我们的延伸，报告没有讲。"),
  P("这是新主线「怎么看懂一份模型报告」的第一篇。带着这五句话，下一篇去看《GPT-4 技术报告》精读：最有名的那张成绩单，什么都考了，就是不说怎么做的。"),
 ]},
 {"h": "几处值得留意的细节", "blocks": [
  PL(P("**文字说全赢，表里有一格输了。**报告写：别的语言的考试，Core“每一项都赢 Flash”。可是表里有一项，Core 60.4，Flash 64.8。是 Flash 赢。"),
     "写在封面上的话", "书的封面写“每一篇都好看”。你翻开，第三篇就不太好看。书不坏，只是封面写快了。", "rek-words"),
  LI("**赢了一个没有来考的人。**文字说，看影片回答，赢过 Gemini Pro 1.5。可是小字写着：那一格是旧的 Pro 1.0，因为 1.5 没有公布这个分数。",
     "**医学也说得太满。**文字说 Flash 和 Core 赢过专门学医的 Meditron。平均是这样。可是其中一项，Core 74.6，大的 Meditron 79.8。",
     "**日期写错一格。**表里说小的 Edge 是 2023 年第四季的，旁边又写二月才公开。二月是下一年的第一季。",
     "**钱用完了，也写出来。**有一项考试太大，考 GPT-4 考到额度用完，就停了。小字里说得很清楚。我们喜欢这样的小字。"),
  P("**本站复核过、对得上的**：看图聊天的题目比例，加起来刚好一百。医学那张表的平均，七个里面五个完全对，两个差零点一。"),
 ]},
 {"h": "检验一下：你吃透了吗", "blocks": [
  QZ("两个 AI 看图考试，一个 56.3，一个 56.8。怎么看比较好？", ["56.8 的好很多", "差不多一样", "56.3 的比较好", "考试没有用"], 1, "九百题里差四五题，换一天可能就反过来。"),
  QZ("Core 在四月排第二，五月排到后面。主要的原因是？", ["它变笨了", "打分的人不喜欢它", "别人偷偷进步了", "新的难题，是专门挑它做不出来的"], 3, "名次跟考卷有关。只看普通的题，它还是赢 Claude 3 Opus。"),
  QZ("文章写“每一项都赢”。你最好做什么？", ["去看表格，一格一格对", "相信它", "不要看了", "看别人怎么说"], 0, "这份报告里，就有一格对不上。"),
  QZ("评分员自己也在比赛里。这代表什么？", ["分数一定是假的", "没有关系", "分数可以参考，最好再请别人看一次", "比赛要取消"], 2, "它打的名次跟人很像，可是也比人宽松。"),
  P("读完这篇，你应该能回答下面这些问题："),
  LI("看成绩单的五句话是什么？", "为什么同一个 AI，两场比赛名次会不同？", "“没有说”和“说错了”，差在哪里？", "你要选 AI 的话，会自己出哪五题？"),
 ]},
]

T5 = "MMLU Reka Core 83.2、GPT-4 86.4、Claude 3 Opus 86.8；GSM8K Reka Core 92.2、GPT-4 92.0、Claude 3 Opus 95.0；MMMU Reka Core 56.3、GPT-4 56.8、Claude 3 Opus 59.1"
T11 = "表 11（TydiQA w context）：Reka Core 60.4；Reka Flash 64.8"
T13 = "表 13（PubMedQA）：Reka Flash 69.0；Reka Core 74.6；Meditron 70B 79.8"
claims = [
 ("报告的年月", "Apr 2024", "arXiv:2404.12387v1 [cs.CL] 18 Apr 2024", "2024 年 4 月", PF),
 ("机器到齐的时间", "mid-December 2023", "About more than 90% of our compute came online in mid-December 2023.", "2023 年 12 月中", PF),
 ("选择题，Core", "83.2", T5, "83.2", PF), ("选择题，GPT-4", "86.4", T5, "86.4", PF), ("选择题，Opus", "86.8", T5, "86.8", PF),
 ("应用题，Core", "92.2", T5, "92.2", PF), ("应用题，GPT-4", "92.0", T5, "92.0", PF), ("应用题，Opus", "95.0", T5, "95.0", PF),
 ("看图，Core", "56.3", T5, "56.3", PF), ("看图，GPT-4", "56.8", T5, "56.8", PF), ("看图，Opus", "59.1", T5, "59.1", PF),
 ("别的语言，Core", "60.4", T11, "60.4", PF), ("别的语言，Flash", "64.8", T11, "64.8", PF),
 ("医学一项，Core", "74.6", T13, "74.6", PF), ("医学一项，Meditron", "79.8", T13, "79.8", PF),
 ("Edge 的日期", "Q4'23", "表 17：Reka Edge v1.0 的日期写 Q4'23", "2023 年第四季", PF),
 ("Edge 的大小", "7B dense", "Edge 7B dense", "70 亿", PF), ("Flash 的大小", "21B dense", "Flash 21B dense", "210 亿", PF),
 ("Flash 3 的年月", "Mar 10, 2025", "Mar 10, 2025", "2025 年 3 月", R3),
]

a = {
 "slug": "reka-core-how-to-read-a-report-card",
 "category": "paper",
 "publisher": "Reka",
 "date": "2024-04-18",
 "title": "精读《Reka Core》：一家小公司的成绩单，教你看分数时多问五句",
 "summary": "新的 AI 出来，都会交一张成绩单。这篇拿小公司 Reka 的报告来练习：谁出的题、谁改的、跟谁比、差多少、哪里没说。它写得挺老实，可是文字说“每一项都赢”，表里却有一格输了；两个星期后换一套题，名次也换了。",
 "ai_summary": "Reka 的技术报告（2024 年 4 月）介绍了 Edge（70 亿参数）、Flash（210 亿参数）和未公开大小的 Core，三者都能处理文字、图片、影片和声音。报告称 Core 在第三方盲评的看图聊天中排第二，仅次于 GPT-4V，并公开了集群故障率等工程细节。本站核对发现，“Core 每一项都赢 Flash”“影片问答赢过 Gemini Pro 1.5”两句和报告自己的表格或脚注不符。半个月后 Reka 公开的 Vibe-Eval 里，Core 的名次下降，因为难题是特意挑它做不出来的。",
 "brief": [
  "内容：小公司交出三个会看图、听声音的 AI；请人蒙着眼睛比，看图聊天排第二，只输给 GPT-4V。",
  "看法：看成绩单多问五句：谁出的题、谁改的、跟谁比、差多少、哪里没说。",
  "提醒：文字说每一项都赢，表里有一格是 60.4 对 64.8，输了；差半分的，当成一样就好。",
  "用法：请 AI 把文字和表格一句一句对；要选 AI，自己出五题去考。"],
 "paper": {"title": "Reka Core, Flash, and Edge: A Series of Powerful Multimodal Language Models",
           "authors": "Aitor Ormazabal, Che Zheng, Cyprien de Masson d'Autume, Dani Yogatama, Deyu Fu, Donovan Ong, Eric Chen, Eugenie Lamprecht, Hai Pham, Isaac Ong, Kaloyan Aleksiev, Lei Li, Matthew Henderson, Max Bain, Mikel Artetxe, Nishant Relan, Piotr Padlewski, Qi Liu, Ren Chen, Samuel Phua, Yazheng Yang, Yi Tay, Yuqi Wang, Zhongkai Zhu, Zhihui Xie",
           "org": "Reka", "venue": "arXiv", "year": 2024, "arxiv": "2404.12387", "url": U},
 "cover": {"headline": "看成绩单，多问五句", "highlight": "谁出的题，谁改的",
           "glyph": {"kind": "flow", "nodes": [{"label": "看分数"}, {"label": "问五句", "tone": "hi"}, {"label": "自己考"}]}},
 "sections": sections,
 "sources": {"main": {"title": "Reka Core, Flash, and Edge: A Series of Powerful Multimodal Language Models", "publisher": "Reka", "date": "2024-04-18", "url": U},
             "more": [{"label": "Vibe-Eval：Reka 公开的另一套题（2024）", "url": VE}, {"label": "Reka Flash 3（2025）", "url": R3}],
             "note": "本文依据报告全文（21 页，v1）。“九百题”来自 MMMU 的验证集，“四五题”是本站算的。“五句话”是本站整理的，报告没有讲。后来的两份资料，我们只读了节录。利益相关说明：文中拿来比较的 Claude 由 Anthropic 开发，本文由 Claude 协助撰写。"},
 "claims": [{"text": c[0], "value": c[1], "source_url": c[4], "quote": c[2], "as_written": c[3]} for c in claims],
 "status": "published", "verified": False,
 "pipeline": {"tier": "primary", "writer": "论文精读"}
}
json.dump(a, open(ROOT + f"/content/articles/{a['slug']}.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(a["summary"]), len([c for c in a["ai_summary"] if not c.isspace()]), len(a["title"]), len(a["cover"]["headline"]), len(a["cover"]["highlight"]), max(len(i["text"]) for s in sections for b in s["blocks"] if "say" in b for i in b["say"]["items"]))
print("汉字", len("".join(re.findall(r"[\u4e00-\u9fff]", json.dumps(sections, ensure_ascii=False)))))
