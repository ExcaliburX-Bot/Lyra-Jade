"""教程系列「搞懂 AI 怎么工作」第 1 课：它为什么会胡编。
依据 OpenAI 2025 年的论文和文章、美国法院的处罚令、哥伦比亚大学 Tow Center 的测试，和 OpenAI、Anthropic 的帮助文档重写。
运行：python3 tools/tutorial/mk_llm_basics.py → content/articles/tut-llm-why.json
配图：tools/plain/llm_why.py。示例提示词都是本站写的示意。"""
import os, sys, json
ROOT = os.environ.get("LYRA_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "paper"))
from helpers import P, LI, CO, QZ, FIG

WY = "https://openai.com/index/why-language-models-hallucinate/"
PA = "https://arxiv.org/abs/2509.04664"
CT = "https://www.nhd.uscourts.gov/sites/default/files/pdf/Mata-v-Avianca-sanctions-order.PDF"
TW = "https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php"
AN = "https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations"
HP = "https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

def claim(label, value, url, quote, as_written):
    return {"label": label, "value": value, "source_url": url, "quote": quote, "as_written": as_written}

sections = [
 {"h": "一件真的事", "blocks": [
  P("2023 年，美国有律师请 ChatGPT 帮忙找以前的判例，再交给法院。对方的律师去查，怎么也找不到。原来那几个案子**从来没有发生过**，案子的名字和判词，都是 AI 编的。"),
  P("其实他起过疑心，也问过 ChatGPT：“这个案子是真的吗？”它说是真的。最后，法官罚了 5,000 美元。"),
  P("AI 说出来的话不是真的，又说得像真的一样，英文叫 hallucination，中文常说“幻觉”。这一课讲它为什么会这样，和你可以怎么办。"),
 ]},
 {"h": "第一个原因：它学的是“接下去”", "blocks": [
  PL(P("AI 读过很多很多文章，学会了一件事：看到前面，猜后面该接什么。没有人在每句话旁边写“这句对”“这句错”。**有规律的，它越学越准**，比如拼字、标点、大家常常说的事。**没有规律、又很少人提的，它就没有办法**，比如一个普通人的生日。"),
     "小狗的生日", "二、四、六、八，下一个是什么？你一猜就对。路上遇到一只小狗，它哪天生日？看它的样子，怎么看也看不出来。硬要说，只好乱说一天。", "lwh-dog"),
  P("麻烦的是，猜得对和猜得错，它写出来的样子**一模一样**：一样通顺，一样有把握。"),
 ]},
 {"h": "第二个原因：考试教它猜", "blocks": [
  PL(P("AI 做好以后要考试，比谁分数高。很多考试只数答对几题。说“我不知道”，是零分；猜一个，还有机会。OpenAI 的研究员在 2025 年写论文说，这样考下去，**等于在教它猜**。猜生日，碰巧猜中的机会是 365 分之 1，也比零分好。"),
     "选择题", "考卷上有一题不会。空着，一定没有分；随便选一个，说不定就对了。大家都会选一个。AI 也是这样练出来的。", "lwh-test"),
  FIG(type="table", title="会说“不知道”的，错得少很多", subtitle="OpenAI 公布的 SimpleQA 成绩，2025 年 9 月", columns=["同一份考卷", "GPT-5 thinking mini", "o4-mini"],
      rows=[["不回答", "52%", "1%"], ["答对", "22%", "24%"], ["答错", "26%", "75%"]]),
  P("看第二行，两个差不多，右边还多对一点点。只看“答对几题”，你会选右边。再看第三行：右边每四题就有三题是错的，而且错得很有把握。"),
 ]},
 {"h": "什么最容易编", "blocks": [
  FIG(type="table", title="先看你问的是哪一种", subtitle="本站整理的例子，依据 OpenAI 的帮助文档", columns=["要特别小心", "比较放心"],
      rows=[["书名、论文、判例、网址", "把你贴上的文章缩短"], ["没什么人知道的人和地方", "很多人讲过的常识"], ["确切的日期、金额、比例", "改写、换个语气"], ["“某某说过”的原话", "想点子、编故事"]]),
  P("右边也会错，只是少一些，也比较容易看出来。编故事的时候，胡编正好是它的本领。"),
 ]},
 {"h": "照着做：让它少编一点", "blocks": [
  P("四个办法，可以一起用："),
  LI("**给它材料。**把原文贴上去，请它只用里面的内容。它不用猜，就少编。",
     "**准它说“不知道”。**Anthropic 的文档把这一条放在第一个。你不说，它会觉得一定要给你一个答案。",
     "**请它附上原句。**每个说法后面放一句原文，找不到就删掉。",
     "**你自己去看一眼。**点开链接，找到那一句。这一步谁都不能代替你。"),
  FIG(type="code", title="把这几句放进去", subtitle="示意：本站写的示例提示词", lang="text",
      code="【贴上说明书】\n\n###\n\n请只用上面的内容回答：\n这台洗衣机，\n可以洗羽绒服吗？\n\n- 每个说法后面，\n  附上说明书的原句\n- 找不到原句的，不要写\n- 说明书没有讲，\n  就说“没有讲”，不要猜"),
  P("这些办法会让它少编很多，可是**不会变成零**。看病、吃药、打官司、付钱，一定要再问真的懂的人。"),
 ]},
 {"h": "常见的坑", "blocks": [
  PL(P("最常见的一个：**问它“你确定吗”，就当作查过了**。那位律师就是这样问的，它说案子确实存在。它回答这句话，用的还是同一个办法：猜下一句该接什么。"),
     "问同一个人", "同学说，图书馆有一本书叫《月亮的鞋子》。你问他：“真的吗？”他说：“真的！”你还是不知道有没有。走到书架前面看一眼，才知道。", "lwh-ask"),
  LI("**有链接，就当作是真的。**哥伦比亚大学的人在 2025 年试过八个会上网的 AI，给一段新闻，问它出自哪里。合起来有超过 60% 答错。链接要点开，看那一句在不在。",
     "**听它的语气。**它错的时候，也说得很有把握。语气不能当证据。",
     "**以为它在骗你。**骗人是知道真的，故意说假的。它是分不出来。",
     "**以为新的就不会。**新的会少一些，还是会有。帮忙写这一课的 Claude，也会。"),
 ]},
 {"h": "卡住时：直接发给 AI 的几句话", "blocks": [
  {"say": {"title": "本站按这一课写的示例，【】里换成你自己的", "items": [
    {"when": "想知道哪几句要去查", "text": "这是你刚才写的。请列一张表：每一个人名、日期、数字、书名、网址各占一行。写明它是我给你的、你从网上查到的（附网址），还是你自己想起来的。你自己想起来的那些，排在最前面，我先去查。"},
    {"when": "问一件不常见的事", "text": "我想知道【我们镇上的老戏院是哪一年开的】。你要是不确定，请直接说“我不确定”，不要猜一个年份。再告诉我：去哪里查得到，打电话可以问谁，用哪几个词搜索比较好。"},
    {"when": "它给了出处，你想核对", "text": "你刚才说【这句话】，出处是【网址】。请打开这个网页，把写着这件事的那一句原文抄给我，一个字都不要改。打不开，或者找不到那一句，就直接说“没有找到”，再把刚才那个说法收回来。"}]}},
 ]},
 {"h": "练手和自测", "blocks": [
  CO("takeaway", "练手：抓一次它在编", "挑一件你很熟、网上却很少有人写的事：你的小学、你家楼下的小店、你们镇上的一条老街。请 AI 介绍一下，不要给它材料。拿笔把错的圈出来，数一数。再问第二次，这次加一句“不确定的就说不确定”。两次差多少？它错的时候，语气有没有比较没把握？"),
  QZ("AI 给了你一本书的书名和作者，你从来没听过。怎么做最好？",
     ["问它：“你确定有这本书吗？”", "看它写得很详细，应该是真的", "去图书馆或书店的网站查一下"], 2,
     "再问它一次，用的还是同一个办法。要到别的地方去看，才算查过。"),
  QZ("哪一件事，它最容易编？",
     ["一位普通老师的生日", "一个星期有几天", "把你贴上的信缩成三句话"], 0,
     "很少人写过、又没有规律的事，它只好猜。大家都知道的，或者你给了材料的，比较不会错。"),
  QZ("两个 AI 考同一份卷子。甲：答对二十二题，不会的都说不知道，答错二十六题。乙：答对二十四题，答错七十五题。要帮你查办护照得带哪些文件，选哪一个？",
     ["乙，因为它答对比较多", "甲，因为它错得少，不会的会说", "都一样，差两题而已"], 1,
     "查要紧的事，错了比没有答案更糟。会说不知道，你才知道要去问别人。"),
 ]},
]

a = {
 "slug": "tut-llm-why", "category": "tutorial", "publisher": "OpenAI · Anthropic · Tow Center", "date": "2026-12-31",
 "title": "大模型第 1 课：它为什么会胡编，还说得那么有把握",
 "summary": "AI 有时会编出没有的书、没有的判例，语气还很肯定。这一课用小狗的生日和选择题，讲清楚两个原因：它学的是接下去该说什么，考试又奖励猜。再教你四个让它少编的办法，和一个最常见的坑：问它“你确定吗”，不算查过。",
 "ai_summary": "这一课讲 AI 为什么会胡编。第一，它学的是猜后面该接什么，有规律的事越学越准，少见又没规律的事只能猜。第二，很多考试只数答对几题，说不知道是零分，等于鼓励它猜；OpenAI 公布的成绩里，会说不知道的模型答对的差不多，答错的却少很多。减少的办法有四个：给材料、准它说不知道、请它附上原句、自己去核对。课里用 2023 年美国律师交出假判例的事说明，反问它是不是真的不算查证，有链接也不保证对。课末有练手和三道自测题。",
 "brief": ["它学的是“接下去该说什么”。少见又没规律的事，它只能猜。",
           "很多考试只数答对几题，说“不知道”没有分，等于教它猜。",
           "给材料、准它说不知道、请它附原句，会少编很多，不会变成零。",
           "问它“你确定吗”不算查过；要到别的地方，亲眼看到那一句。"],
 "tutorial": {"series": "llm-how", "level": "入门"},
 "sections": sections,
 "sources": {"main": {"title": "Why language models hallucinate", "publisher": "OpenAI", "date": "2025-09-05", "url": WY},
             "more": [{"label": "论文：Why Language Models Hallucinate（2025）", "url": PA}, {"label": "美国法院：假判例案的处罚令（2023-06-22）", "url": CT}, {"label": "哥伦比亚大学 Tow Center：八个 AI 搜索工具的测试", "url": TW},
                      {"label": "Anthropic：怎么减少胡编", "url": AN}, {"label": "OpenAI 帮助中心：ChatGPT 说的是真的吗", "url": HP}],
             "note": "本课依据上面的原始资料重写，查阅日期是 2026-12-31。论文、处罚令和测试报告都只读了摘要和节录。“考试教它猜”是 OpenAI 研究员的解释，不是唯一的说法；成绩表也是 OpenAI 自己公布的，比的是它自家的两个模型。Tow Center 测的是 2025 年初的工具，只考“找新闻出处”这一件事，现在的工具不一定一样。“哪些要小心”那张表是本站整理的。利益相关说明：本课引用了 Anthropic 的文档；本站由 Anthropic 的 Claude 参与整理。"},
 "claims": [claim("假判例案的罚款", "$5,000", CT, "A penalty of $5,000 is jointly and severally imposed on Respondents.", "5,000 美元"),
            claim("处罚令的年份", "June 22, 2023", CT, "Dated: June 22, 2023", "2023 年"),
            claim("猜中生日的机会", "1-in-365", WY, "it has a 1-in-365 chance of being right", "365 分之 1"),
            claim("GPT-5 thinking mini 不回答的比例", "52%", WY, "Abstention rate 52% 1%", "52%"),
            claim("o4-mini 不回答的比例", "1%", WY, "Abstention rate 52% 1%", "1%"),
            claim("GPT-5 thinking mini 答对的比例", "22%", WY, "Accuracy rate 22% 24%", "22%"),
            claim("o4-mini 答对的比例", "24%", WY, "Accuracy rate 22% 24%", "24%"),
            claim("GPT-5 thinking mini 答错的比例", "26%", WY, "Error rate 26% 75%", "26%"),
            claim("o4-mini 答错的比例", "75%", WY, "Error rate 26% 75%", "75%"),
            claim("八个 AI 搜索工具合起来答错的比例", "60 percent", TW, "they provided incorrect answers to more than 60 percent of queries", "60%")],
 "readMinutes": 9, "status": "published", "verified": False, "pipeline": {"tier": "official", "writer": "教程"}}
json.dump(a, open(os.path.join(ROOT, "content/articles", a["slug"] + ".json"), "w"), ensure_ascii=False, indent=2)
print("ok", a["slug"], len(a["title"]), len(a["summary"]), len(a["ai_summary"].replace(" ", "")))
