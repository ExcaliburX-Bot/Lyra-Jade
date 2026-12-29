import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json, re
from helpers import P, LI, CO, FX, QZ, FIG
U = "https://arxiv.org/abs/2411.04872"
PF = "https://arxiv.org/pdf/2411.04872"
OP = "https://epoch.ai/blog/openai-and-frontiermath"
V2 = "https://epoch.ai/benchmarks/frontiermath-tiers-1-3-v2"
OW = "https://ourworldindata.org/grapher/ai-frontiermath-over-time"
BX = "https://boenexus.com/insights/ai-mathematics-malaysia"
LZ = "https://arxiv.org/pdf/2606.05818"
LW = "https://www.lesswrong.com/posts/cu2E8wgmbdZbqeWqb/meemi-s-shortform"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

sections = [
 {"h": "先说结论：这篇论文到底做了什么", "blocks": [
  P("一份考卷，人人都考九十几分，就没有用了。2024 年，AI 的数学考卷差不多都到了这一步。于是 Epoch AI 请了六十多位数学家，出了几百道全新的难题。**一道题，专家常常要做几个小时，最难的要几天。**"),
  P("这份考卷叫 FrontierMath。刚出来的时候，最好的 AI，一百题做不到两题。陶哲轩看了题目，估计至少能挡住 AI 好几年。"),
  PL(P("**只过了两年，最高分就到了九成五左右。**可是故事还有另外一半：中间有人回头检查，发现**考卷里有 42% 的题目要改。**"),
     "两年，从两分到九十五分", "个子长高了很多，是真的。可是后来发现，墙上那把尺，有几格画错了，也重新画过。所以到底长了多少，要小心说。", "fm-climb"),
  CO("takeaway", "一句话版本", "**看分数以前，先看考卷：谁出的、谁有答案、答案查过没有。**"),
  CO("prereq", "读这篇需要的三个小概念", None, [
   "**好考卷有三样**：难，好改，猜不中（见《MATH》精读）。这篇把三样都推到最远。",
   "**改分的尺子，也会不准**：程序改分，有时候会改错（见《Multi-IF》精读）。",
   "**考卷会用旧**：大家都满分，就要换新的（见《MMLU-Pro》精读）。"]),
 ]},
 {"h": "怎么出一道猜不中的题", "blocks": [
  PL(P("他们不要证明题，因为要人来改，太慢。他们只收**答案可以让电脑一秒钟对完的题**，例如一个很大的整数。还有一条规矩：不认真做，猜中的机会不可以超过 1%。"),
     "367707，你猜得到吗", "选择题不会做，闭着眼睛也能猜中一两题。可是问你“罐子里有几颗豆子，一颗都不能差”，就没有办法猜了。", "fm-guess"),
  PL(P("**题目还要锁起来。**网上有的题，AI 可能早就看过答案。所以每一题都是新写的，用加密的方法传。连检查有没有抄别人，也只查题目，不把答案放上去。"),
     "没有放上网的题", "考试前一天，题目贴在公园里。第二天全班一百分。老师还知道谁真的会吗？", "fm-lock"),
 ]},
 {"h": "两分，是怎么考出来的", "blocks": [
  P("AI 可以写小程序，自己试，再改，再试。最后交一个答案，对就是对，错就是错。"),
  PL(P("可是有一个限制，很容易看漏：**每一题，最多只让它写一万个词块。**专家要做几个小时的题，这一点草稿纸，实在不多。有三个模型，将近一半的题都把纸写满了。现在官方的考法，放宽到一百万个，多了一百倍。"),
     "只给一张草稿纸", "一道很长的题，只给你一张纸，写满就要交。第二次考，给你一百张。考得比较好，是你变聪明了，还是纸变多了？两样都有。", "fm-paper"),
  P("还有，同一题多问几次，结果差很多。所有模型里，只有一次，是同一题问五遍、五遍都对。**问一次就下结论，不太可靠。**"),
 ]},
 {"h": "答案本，自己也有错", "blocks": [
  P("论文没有藏着这件事。他们请第二位数学家，再看了 35 题，有两题的答案是错的，还有六题的条件没有写全。所以他们估计，全部的题里，大概有一成有严重的错。"),
  PL(P("一年半以后，他们请 AI 帮忙，把 350 题从头查一遍，再由人来确认。**改了 135 题，拿掉 12 题，加起来就是那 42%。**比当初估计的，多了好几倍。"),
     "老师的答案本也会错", "小华的答案跟答案本不一样，老师打了叉。后来全班一起算，发现是答案本印错了。小华本来是对的。", "fm-key"),
  P("改完以后，同样的模型，分数平均高了大约 12 分。**以前有些“答错”，其实是考卷错。**"),
 ]},
 {"h": "出钱的人，也来考", "blocks": [
  PL(P("这份考卷，是 OpenAI 出钱请他们做的。300 道题归 OpenAI，题目和答案，它大多看得到。**可是一开始没有说清楚，很多出题的数学家也不知道。**2025 年 1 月，Epoch AI 写了一篇说明，承认说得不够清楚。"),
     "谁付的钱", "跑步比赛，一家鞋店出钱办的，鞋店老板也下场跑，路线图他先看过。他可能真的跑得快。可是这件事，应该先告诉大家。", "fm-pay"),
  P("说句公道话：他们说，双方口头讲好，不拿这些题去训练。他们也另外留了一份，答案不给 OpenAI。我们没有看到有人偷看的证据。**问题在于，看分数的人，本来有权利先知道。**"),
 ]},
 {"h": "放到今天还成立吗", "blocks": [
  LI("**考卷快要用旧了。**从网上整理的成绩看，到 2026 年 11 月，最高分是 95.1%。这个数是别人整理的，我们没有办法直接核对。",
     "**新的分数，不能和旧的直接比。**题目改过，草稿纸也多了一百倍。“从两分到九十五分”，是真的进步，可是不全是进步。",
     "**考得好，不等于会做研究。**论文自己说，做研究要几个星期、几个月，甚至几年，还要写证明，这份考卷都没有考。"),
 ]},
 {"h": "你可以怎么用", "blocks": [
  LI("**自己出一份小考卷。**从你真的做过的事里，挑十件，你知道对的答案是什么。换新的 AI，就拿来考一次。",
     "**这份考卷别放上网。**放上去，下一个 AI 可能就看过了。",
     "**答案先查两遍。**它答错的时候，先看看是不是你的答案错。",
     "**每题多问几次。**问三次，三次都对，才算会。",
     "**给够时间。**要它想很久的事，别要求一句话答完。",
     "**听到“AI 考了几分”，问四句：谁出钱？谁先看过题？答案查过吗？两次考的规矩一样吗？**"),
  {"say": {"title": "本站写的示例，【】里换成你自己的", "items": [
      {"when": "帮自己出一份小考卷", "text": "我想做一份小考卷，用来比较不同的 AI，看谁最会【帮我回客人的信】。请先问我五个问题，弄清楚我平常怎么做、什么算做得好。然后帮我定十道题，每一道写：给它什么、什么算对、什么算错。要能一眼看出对错，不要靠感觉。最简单的和最难的，各放两道。"},
      {"when": "请它来挑答案的错", "text": "这是一份【小学四年级的数学练习】，附了答案：【粘贴】。请你先不看答案，自己做一遍。做完再比。不一样的地方，列出来：你的答案、它的答案、差在哪一步。题目本身写得不清楚、有两种意思的，也标出来。不要说谁一定对，我自己会再算一次。"},
      {"when": "看到一条“AI 考了高分”的新闻", "text": "这是一条新闻：【粘贴】。请帮我查四件事，每一件附上出处：这份考卷是谁出的、谁付的钱；这家公司有没有先看过题目或答案；考卷后来有没有改过错；这次的分数，和它拿来比的分数，考法一不一样。查不到的，直接写“查不到”。"}]}},
  FIG(type="table", title="看一个分数以前，先问什么", subtitle="本站根据论文和后来的事整理", columns=["先问", "这份考卷的情形"],
      rows=[["猜得中吗", "很难，超过 1% 就要改"], ["题目漏出去了吗", "没有放上网，可是出钱的公司看得到大多数"], ["答案对吗", "后来改了四成多"], ["两次考法一样吗", "不一样，草稿纸多了一百倍"]]),
 ]},
 {"h": "之后", "blocks": [
  P("一份考卷，会被做完，会有错，也会有人出钱。这不是说考卷没有用。有人肯回头把自己的错改掉，再告诉大家，这份考卷反而更可信。这是我们的延伸，论文没有讲。"),
  P("「怎么给 AI 出一张好考卷」主线，到这里走完了。六篇连起来看：题要难、好改、猜不中；要一层一层挑；答案要先定好；材料会变长；尺子要合用；最后，连答案本也要查。"),
 ]},
 {"h": "几处值得留意的细节", "blocks": [
  LI("**到底考了几次？**正文说，成绩是整份考了一次得来的，叫大家小心看。可是图 6 写的是，八次的平均。两个说法，对不上。",
     "**“不到两题”，也可以说成“六题”。**问八次，只要有一次对就算，最好的模型大约是 6%。同一份成绩，算法不同，数就不同。",
     "**答对，不等于真的懂。**论文说，有一题，写个小程序试几次，就能猜到答案，不用真的明白。",
     "**请来评难度的四位数学家，不全是外人。**注脚写了：一位是论文的作者，陶哲轩也出过几道题。",
     "**一成和四成，不完全是同一种算法。**论文估计的，是严重的错。后来改的 42%，包括各种要改的地方。可是差得这么多，还是说明，一次抽查三十几题，看不出全部。"),
  P("**本站复核过、对得上的**：135 加 12，除以 350，正好是 42%。论文说只有一次是五遍全对，照表看，也对。"),
 ]},
 {"h": "检验一下：你吃透了吗", "blocks": [
  QZ("你自己出了十道题，用来考 AI。哪件事最不该做？", ["每题问三次", "把题目和答案贴上网", "先查一遍答案", "挑自己真的做过的事"], 1, "放上网，下一个 AI 可能就看过答案了。"),
  QZ("AI 的答案，跟你的答案本不一样，第一步做什么？", ["打叉", "换一个 AI", "叫它道歉", "先看答案本有没有错"], 3, "数学家出的题，后来也改了四成多。"),
  QZ("去年考 30 分，今年考 80 分。今年题目改过，时间也多了很多。可以说什么？", ["有进步，可是不知道有多少来自它自己", "进步了 50 分", "完全没有进步", "去年作弊了"], 0, "考卷和规矩都变了，两个分数不能直接相减。"),
  QZ("一家公司出钱办考试，自己考了最高分。最合理的反应是？", ["一定是作弊", "一定没有问题", "先看它有没有先看过题，再看别人考的结果", "以后都不看分数"], 2, "不急着相信，也不急着骂，先查清楚。"),
  P("读完这篇，你应该能回答下面这些问题："),
  LI("怎么出一道猜不中的题？", "为什么题目要锁起来？", "42% 是怎么算出来的？", "你最近看到的一个“AI 高分”，谁出的考卷？"),
 ]},
]

claims = [
 ("考卷的年份", "2024", "MATH dataset", "2024 年"),
 ("猜中的机会", "1%", "there should not be a greater than 1% chance of guessing the correct answer", "1%"),
 ("第二次看了几题", "35", "Two out of 35 questions had an incorrect answer provided by the author, undetected in the first review.", "35 题"),
 ("八次里对一次就算", "6%", "The best model (o1-preview) achieves around 6% accuracy", "6%"),
]
claims[0] = ("考卷的年份", "2024", "AIME 2024 (OpenAI 2024c)", "2024 年")
extra = [
 ("要改的题", "42%", "addressing errors in 42% of problems", "42%", V2),
 ("改了几题", "135", "135 of the 350 problems had been revised and a further 12 removed", "135 题", LZ), ("拿掉几题", "12", "135 of the 350 problems had been revised and a further 12 removed", "12 题", LZ), ("原来几题", "350", "135 of the 350 problems had been revised and a further 12 removed", "350 题", LZ),
 ("改完高了多少", "12", "scored around 12 percentage points higher on the corrected set", "12 分", OW),
 ("归 OpenAI 的题", "300", "OpenAI commissioned Epoch AI to produce 300 math questions", "300 道", OP), ("说明的年月", "Jan. 23, 2025", "Jan. 23, 2025.", "2025 年 1 月", OP),
 ("现在的最高分", "95.1%", "最高分 95.1%", "95.1%", BX), ("最高分的年月", "2026 年 11 月", "2026 年 11 月，模型是", "2026 年 11 月", BX),
]

a = {
 "slug": "frontiermath-research-level-math",
 "category": "paper",
 "publisher": "Epoch AI",
 "date": "2024-11-07",
 "title": "精读《FrontierMath》：数学家出的难题，后来查出四成要改",
 "summary": "六十多位数学家出的新题，刚出来时最好的 AI 一百题做不到两题，两年后到了九成五左右。可是中间发现 42% 的题目要改，出钱的公司还看得到大多数答案。这篇讲怎么出一道猜不中的题，和看一个分数以前该先问什么。",
 "ai_summary": "FrontierMath（Epoch AI，2024 年 11 月）由六十多位数学家编写数百道未公开的高难度数学题，答案可自动核对，要求不认真解题时猜中的概率不超过 1%。论文发布时，所有受测模型的正确率都不到百分之二，每题上限为一万个词元。论文估计约一成题目有严重错误；2026 年 6 月的复查修订 135 题、删除 12 题，占原有 350 题的 42%。该题库由 OpenAI 出资并可查看大部分题目与答案，最初披露不足，Epoch AI 其后承认沟通不够清楚。",
 "brief": [
  "做法：六十多位数学家出新题，电脑能对答案，猜不中，不放上网。",
  "成绩：刚出来时不到两分，两年后九成五左右；题目和考法都变过。",
  "提醒：42% 的题后来要改；出钱的 OpenAI 看得到大多数答案。",
  "用法：自己留十道真题考 AI，别放上网，答案先查两遍。"],
 "paper": {"title": "FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI",
           "authors": "Elliot Glazer, Ege Erdil, Tamay Besiroglu, Diego Chicharro, Evan Chen, Alex Gunning, Caroline Falkman Olsson, Jean-Stanislas Denain, Anson Ho, Emily de Oliveira Santos, et al.",
           "org": "Epoch AI", "venue": "arXiv", "year": 2024, "arxiv": "2411.04872", "url": U},
 "cover": {"headline": "FrontierMath", "highlight": "先查考卷，再看分数",
           "glyph": {"kind": "flow", "nodes": [{"label": "新题"}, {"label": "查答案", "tone": "hi"}, {"label": "分数"}]}},
 "sections": sections,
 "sources": {"main": {"title": "FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI", "publisher": "Epoch AI", "date": "2024-11-07", "url": U},
             "more": [{"label": "改过的考卷，官方说明（2026）", "url": V2}, {"label": "和 OpenAI 的关系，官方说明（2025）", "url": OP}, {"label": "口头约定，Epoch AI 的回复", "url": LW}, {"label": "改了几题（Benchmarks in Leipzig）", "url": LZ}, {"label": "新旧分数能不能比（Our World in Data）", "url": OW}, {"label": "最高分的整理（二手）", "url": BX}],
             "note": "本文依据论文全文（28 页，v7，2025 年 12 月更新）。“词块”就是词元。“九成五左右”和最高分，来自别人用 Epoch AI 公开数据做的整理，只算 Tiers 1–3，不含最难的 Tier 4；我们没有办法直接核对。重查的那 350 题，包括论文以后才加上的 50 道 Tier 4。延伸的几份资料，我们只读了相关的段落。利益相关说明：那个最高分的模型是 Claude，论文测的模型里也有 Claude。Claude 由 Anthropic 开发，本文由 Claude 协助撰写。"},
 "claims": [{"text": c[0], "value": c[1], "source_url": PF, "quote": c[2], "as_written": c[3]} for c in claims] + [{"text": c[0], "value": c[1], "source_url": c[4], "quote": c[2], "as_written": c[3]} for c in extra],
 "status": "published", "verified": False,
 "pipeline": {"tier": "primary", "writer": "论文精读"}
}
json.dump(a, open(ROOT + f"/content/articles/{a['slug']}.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(a["summary"]), len([c for c in a["ai_summary"] if not c.isspace()]), len(a["title"]), len(a["cover"]["headline"]), len(a["cover"]["highlight"]), max(len(i["text"]) for s in sections for b in s["blocks"] if "say" in b for i in b["say"]["items"]))
print("汉字", len("".join(re.findall(r"[\u4e00-\u9fff]", json.dumps(sections, ensure_ascii=False)))))
