import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json, re
from helpers import P, LI, CO, FX, QZ, FIG
U = "https://arxiv.org/abs/2409.12640"
PF = "https://arxiv.org/pdf/2409.12640"
OA = "https://huggingface.co/datasets/openai/MRCR"
BA = "https://www.benchmarkalmanac.com/benchmarks/mrcr-v2/"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

sections = [
 {"h": "先说结论：这篇论文到底做了什么", "blocks": [
  P("在一大堆字里藏一句很特别的话，叫 AI 找出来。这种题，新的 AI 几乎都会了。可是平常用的时候，我们要的不只是“找到”。"),
  P("2024 年 9 月，Google DeepMind 的人出了三种新的题。名字很好听，叫米开朗基罗。这位雕刻家有一个有名的说法：雕像本来就在石头里，他只是把多余的凿掉。**他们说，读很长的资料也是这样：把没关系的凿掉，看里面到底是什么样子。**"),
  PL(P("他们拿十个当时最强的 AI 来考，**每一个都在资料还不算很长的时候，分数就先掉了一大段。**"),
     "石头里的小熊", "你有一大块冰，里面冻着一只玩具熊。你不是要找一颗特别的冰，你要把不是小熊的，都敲掉。", "mc-marble"),
  CO("takeaway", "一句话版本", "**找得到，不等于分得清是第几个、最后变成怎样、还是根本没有写。这三件事，要另外问。**"),
  CO("prereq", "读这篇需要的三个小概念", None, [
   "**吃得下，不等于读得懂**：资料可以放很长，不代表都用得上（见《LongBench v2》精读）。",
   "**把几件事接起来，比找一件难**：一样的长度，难很多（见《BABILong》精读）。",
   "**中间最容易漏掉**：位置也有关系（见《Lost in the Middle》精读）。"]),
 ]},
 {"h": "三种题，三种本事", "blocks": [
  PL(P("**第一种，是第几个？**一段很长的聊天里，有人请 AI 写过很多东西：企鹅的诗、鸭子的谜语、篮球的信，后来又写了一首企鹅的诗。最后问它：“第二首企鹅的诗，再写一次给我。”两首都讲企鹅，都是诗，**只差在哪一首先来。**这种题叫 MRCR，后来最有名。"),
     "第二次来的客人", "店里来了两位穿红衣服的客人。妈妈问：“第二位买了什么？”你记得红衣服，可是哪一位先来？", "mc-which"),
  PL(P("**第二种，最后变成怎样？**给它一张清单，一直改：加一个、拿走一个、倒过来排。中间还夹了很多没有用的动作。最后问它，现在清单里剩什么。要紧的动作，有时候只有一个，有时候有二十个。"),
     "改来改去的购物单", "妈妈写：蛋、牛奶、米。爸爸说牛奶还有，划掉。你加了茶。到了店里，要买什么？", "mc-list"),
  PL(P("**第三种，有没有写？**故事里说了狗的名字和年纪，没有说颜色。然后问：“狗是什么颜色？”四个选项，最后一个是“我不知道”。**要读完全部，才能确定真的没有写。**"),
     "故事没有讲", "老师讲完小狗的故事，问：“小狗是什么颜色？”小明说：“棕色！”老师笑了：“我没有讲。”", "mc-idk"),
 ]},
 {"h": "成绩怎么样", "blocks": [
  PL(P("三种题，样子都差不多：**资料一变长，分数很快就掉，而且掉得很急；掉到一个地方以后，有的平了，有的慢慢继续掉。**论文说，很多 AI 在 32K 就已经掉了，那大约是几十页。题目没有变难，只是没关系的字变多了。"),
     "先是一大阶，再来是平地", "你在一个很吵的地方听人说话。一开始吵，你就听漏一半。后来更吵一点，你还是听漏一半。", "mc-drop"),
  FIG(type="table", title="没有一家，三样都第一", subtitle="来自论文第 5.1 节；2024 年的 AI", columns=["考什么", "哪一家最好"],
      rows=[["是第几个", "Gemini"], ["最后变成怎样", "GPT"], ["有没有写", "Claude 3.5 Sonnet"]]),
  P("最好玩的是 GPT 在第三种题上的错法。题目后面接了一长串乱字母，拿来充长度。GPT-4o 以为那是一个找字游戏，就开始“解谜”。它说：“我在第 67 个字母的地方找到 GOOGLE。”**论文说，这是它编出来的。**没有人叫它玩游戏，它觉得一定有答案，就做了一个出来。"),
 ]},
 {"h": "放到今天还成立吗", "blocks": [
  LI("**“第几个”这一题，进步很多。**现在用的是更难的一版，要从八份一样的里面，找出第几份。到 2026 年 12 月，在差不多一本书的长度里，独立的榜上最好的有 97.86 分。前几名都开了很长的思考时间。",
     "**可是再长，就不一定了。**2026 年 7 月，一家公司说自己的 AI 在一百万字块的长度，只有 54.1 分。所以“能吃一百万”，和“一百万都分得清”，是两件事。",
     "**考卷自己也会错。**OpenAI 做了一份类似的考卷，公开给大家用。2025 年 12 月他们说，出题的程序有错：大约一成的题藏了太多份一样的，大约半成的题，标准答案是错的。有人发现几题大家老是答错，才查出来。"),
 ]},
 {"h": "你可以怎么用", "blocks": [
  P("这三种题，你每天都会碰到。改过很多次的稿子，是第一种。算钱、排班表，是第二种。合约里有没有写押金，是第三种。"),
  LI("**有好几版的时候，每一版给一个名字。**不要说“上次那个”，说“12 月 3 日改的第二版”。",
     "**最好只给最后一版。**旧的不需要，就不要一起放进去。",
     "**一直在改的东西，请它每改一次，就写一次现在的样子。**不要到最后才问。",
     "**先说清楚，可以回答“没有写”。**不说，它会觉得你要一个答案。",
     "**它说“没有写”，你也查一次。**用搜寻找几个有关的字，很快。"),
  {"say": {"title": "本站写的示例，【】里换成你自己的", "items": [
      {"when": "有好几版", "text": "我们改了【邀请函】好几次。请先列一张表：第几版、什么时候、跟前一版差在哪里，每一版抄开头一句。先不要改。我看过，再告诉你要用哪一版。你分不清是第几版的，写“分不清”，不要猜。"},
      {"when": "一直在改的清单", "text": "我会一条一条告诉你【周末露营要带的东西】怎么改。每次我说完，你只做两件事：写这次改了什么，再把现在完整的清单写一次。我没有说的，不要自己加。第一版是：【帐篷、水、毯子、手电筒】。"},
      {"when": "有没有写", "text": "请在附件里找：【提早搬走，押金退不退】。答案只有三种：有写，抄原文和页数；写得不清楚，抄原文，说哪里不清楚；没有写，告诉我你看了哪几页、找过哪些字。没有写是可以的，不要替它想一个答案。"}]}},
  FIG(type="table", title="你在问哪一种", subtitle="本站根据论文整理", columns=["你的问题", "哪一种", "怎么问比较好"],
      rows=[["用上次那一版", "是第几个", "说日期和名字"], ["现在还剩多少", "最后变成怎样", "请它一步写一次"], ["有没有提到这件事", "有没有写", "先说可以答“没有写”"], ["电话是几号", "找一个东西", "直接问"]]),
 ]},
 {"h": "之后", "blocks": [
  P("记得一件事，和记得它的顺序，是两种记得。人回头想以前，也常常是事情都在，先后乱了。写下日期，是很老的办法，今天还是很好用。这是我们的延伸，论文没有讲。"),
  P("这是「给 AI 很长的资料，它真的读进去了吗」主线的第三篇。这一篇的题目是电脑做出来的，很干净。下一篇是《LongBench v2》精读：换成真的合约、真的小说，会怎么样？"),
 ]},
 {"h": "几处值得留意的细节", "blocks": [
  PL(P("**第三种题，什么都不读，也有七十分。**论文说，四个选项，乱猜是 25%。可是它也写了，70% 的题，对的答案就是“我不知道”。那么，**一个 AI 如果每一题都说“我不知道”，会对 70%。**论文没有提这一点。它倒是另外画了一张图，只看“没有写”的题。可是那张图更是这样：一直说不知道，就是满分。要两种题分开看，才知道它是真的读了。"),
     "每次都说不知道", "弟弟发现，老师的十个问题里，有七个答案是“没有讲”。他就一直说“没有讲”，也拿了七分。", "mc-always"),
  LI("**第一种题，最多只有两首一样的。**论文自己写，同样题目、同样格式的，最多多一首。所以真的找到了，乱选也有一半的机会。后来大家用的那一版，已经加到八份。",
     "**出题的人，也有自己的选手。**Google 出题，Gemini 在第一种题上最好。一百万长度的，也只考了 Gemini，其他家只考到 128K。论文没有藏，每一种题谁赢都写了。",
     "**分数都在图里。**全文没有一张成绩表，没有写出哪个 AI 几分。所以我们也不写，只说谁比较好、怎么掉。",
     "**有几个 AI 没有画进图。**第二种题，Claude 的三个型号常常不肯做，分数很低，论文就没有放进图里，有说明。",
     "**新的不一定比较好。**论文附录说，在“有没有写”这一题，较新的 Gemini 有的退步了，GPT-4o 也比前一代差。"),
  P("**本站复核过、对得上的**：论文举的那个改清单的例子，我们用程序跑了一次，答案是 4。"),
 ]},
 {"h": "检验一下：你吃透了吗", "blocks": [
  QZ("你跟 AI 改了五次稿子，说：“用上次那一版。”它拿错了。最可能的原因是？", ["它没有存", "它不喜欢那一版", "每一版很像，它分不清是第几个", "稿子太短"], 2, "很像的东西，难的不是找到，是分清楚先后。"),
  QZ("你问合约里有没有写宠物的事，其实没有写。怎么问比较好？", ["先说“没有写也可以直接说”", "问它“宠物的规定在第几页”", "问三次", "请它写短一点"], 0, "问“在第几页”，等于告诉它一定有。"),
  QZ("一份考卷，七成的答案都是“不知道”。有一个 AI 拿了七十分，代表什么？", ["它读得很好", "它很会猜", "考卷很难", "还不能确定，它可能每题都说不知道"], 3, "要把“有写”的题分开看，才知道它有没有读。"),
  QZ("广告说：“我们的 AI 一次可以读一百万个字块。”该再问什么？", ["是哪一天做的", "一百万那么长的时候，它还分得清吗", "可不可以读两百万", "字是什么颜色"], 1, "放得下，和分得清，是两件事。"),
  P("读完这篇，你应该能回答下面这些问题："),
  LI("三种题，各考什么本事？", "为什么 GPT 会去解一个不存在的谜？", "“没有写”这个答案，为什么要读完全部才能说？", "你手上哪一份东西，改过很多次，却没有写日期？"),
 ]},
]

C70 = "We set 70% of the task instances in the evaluation to correspond to the true answer being “I don’t know”, and 30% of the instances"
claims = [
 ("论文第 1 版的年月", "Sep 2024", "（第 1 版：19 Sep 2024）", "2024 年 9 月"),
 ("很早就掉", "32K", "the models often degrade in score quite early in the context (at 32K)", "32K"),
 ("编出来的位置", "67", "at the position starting from the 67th character", "第 67 个"),
 ("论文说乱猜", "25%", "Since the query is a multiple choice question with four options, the chance rate is 25%.", "25%"),
 ("答案是不知道的题", "70%", C70, "70%"),
 ("清单例子的答案", "4", "min(a[2:4]) = min(325, 4) = 4", "4"),
]
extra = [
 ("独立榜最好的", "97.86", "GPT-5.6 Sol 97.86", "97.86 分", BA),
 ("一百万长度，公司自己报的", "54.1", "Meta Muse Spark 1.1 system card | 54.1 | MRCR Long Context (1M context window)", "54.1 分", BA),
 ("公司自己报的年月", "Jul 9, 2026", "| Jul 9, 2026 | Meta Muse Spark 1.1 system card", "2026 年 7 月", BA),
 ("独立榜的年月", "2026 年 12 月", "第三方汇总页（Benchmark Almanac）的转述，2026 年 12 月", "2026 年 12 月", BA),
 ("OpenAI 修正的年月", "2025 年 12 月", "2025 年 12 月 5 日的修正说明", "2025 年 12 月", OA),
]

a = {
 "slug": "michelangelo-mrcr-long-context",
 "category": "paper",
 "publisher": "Google DeepMind",
 "date": "2024-09-19",
 "title": "精读《Michelangelo》：AI 找得到，可是分得清是第几个吗？",
 "summary": "在长资料里找一句话，AI 很会。可是问它是第几个、最后变成怎样、到底有没有写，就常常出错。这篇讲三种题各考什么、你平常怎么问比较好，还有我们算出来的：第三种题，每题都说“我不知道”，也能对 70%。",
 "ai_summary": "Michelangelo（Google DeepMind，2024 年 9 月）提出三种合成的长上下文任务，考检索以外的能力：MRCR 要求在很相似的多段文字里，分辨是第几个；Latent List 要求追踪一张不断修改的列表；IDK 要求判断答案是否根本没有写。十个前沿模型在三种任务上，都在上下文还不算长时就急速下降，之后趋于平缓，没有一家全部领先。MRCR 后来发展出更难的版本，被广泛采用。本站指出，IDK 任务有七成的正确答案是“我不知道”，一直这样回答即可得到 70%，高于论文写的 25% 随机基线。",
 "brief": [
  "考卷：三种题，考“是第几个”“最后变成怎样”“到底有没有写”。",
  "发现：资料一变长，分数很快先掉一大段；没有一家三样都第一。",
  "提醒：“有没有写”那种题，每题都说不知道，也能对 70%。",
  "用法：每一版写日期；改一次写一次；先说清楚可以答“没有写”。"],
 "paper": {"title": "Michelangelo: Long Context Evaluations Beyond Haystacks via Latent Structure Queries",
           "authors": "Kiran Vodrahalli, Santiago Ontañón, Nilesh Tripuraneni, Kelvin Xu, Sanil Jain, Rakesh Shivanna, Jeffrey Hui, Nishanth Dikkala, Mehran Kazemi, Bahare Fatemi, Rohan Anil, Ethan Dyer, Siamak Shakeri, Roopali Vij, Harsh Mehta, Vinay Ramasesh, Quoc Le, Ed Chi, Yifeng Lu, Orhan Firat, Angeliki Lazaridou, Jean-Baptiste Lespiau, Nithya Attaluri, Kate Olszewska",
           "org": "Google DeepMind, Google Research", "venue": "arXiv", "year": 2024, "arxiv": "2409.12640", "url": U},
 "cover": {"headline": "是第几个？", "highlight": "找得到，不等于分得清",
           "glyph": {"kind": "flow", "nodes": [{"label": "是第几个"}, {"label": "最后怎样"}, {"label": "有没有写", "tone": "hi"}]}},
 "sections": sections,
 "sources": {"main": {"title": "Michelangelo: Long Context Evaluations Beyond Haystacks via Latent Structure Queries", "publisher": "Google DeepMind", "date": "2024-09-19", "url": U},
             "more": [{"label": "OpenAI 做的 MRCR 数据集，和修正说明", "url": OA}, {"label": "MRCR v2 的成绩汇总（2026 年 12 月）", "url": BA}],
             "note": "本文依据论文第 2 版的全文，是存下来的网页版，里面没有图。所以图里的成绩我们没有看到，只写论文用文字说出来的；“先急后平”的小图是照文字画的形状，不是数字。“70%”是本站照论文写的比例算的。“字块”是 token，大约是一个英文词或半个。后来的成绩，考的是更难的一版，跟这篇论文的分数不能比；汇总页和数据集说明页，我们只读了有关的部分。利益相关说明：论文测的模型里有 Claude，并在其中一种题上领先，另一种题上有几个型号因为常常不肯作答没有画进图。Claude 由 Anthropic 开发，本文由 Claude 协助撰写。"},
 "claims": [{"text": c[0], "value": c[1], "source_url": PF, "quote": c[2], "as_written": c[3]} for c in claims] + [{"text": c[0], "value": c[1], "source_url": c[4], "quote": c[2], "as_written": c[3]} for c in extra],
 "status": "published", "verified": False,
 "pipeline": {"tier": "primary", "writer": "论文精读"}
}
json.dump(a, open(ROOT + f"/content/articles/{a['slug']}.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(a["summary"]), len([c for c in a["ai_summary"] if not c.isspace()]), len(a["title"]), len(a["cover"]["headline"]), len(a["cover"]["highlight"]), max(len(i["text"]) for s in sections for b in s["blocks"] if "say" in b for i in b["say"]["items"]))
print("汉字", len("".join(re.findall(r"[\u4e00-\u9fff]", json.dumps(sections, ensure_ascii=False)))))
