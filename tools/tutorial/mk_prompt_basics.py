"""教程系列「写好提示词」第 1 课：说清要求（要什么、给什么材料、怎样算做完）。
依据微软 Copilot、Google、Anthropic、OpenAI 四家的官方提示词文档，和一篇讲“要求没写清楚会怎样”的论文重写。
运行：python3 tools/tutorial/mk_prompt_basics.py → content/articles/tut-prompt-clear.json
配图：tools/plain/prompt_clear.py。示例提示词都是本站写的示意。"""
import os, sys, json
ROOT = os.environ.get("LYRA_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "paper"))
from helpers import P, LI, CO, QZ, FIG

MS = "https://support.microsoft.com/topic/f6c3b467-f07c-4db1-ae54-ffac96184dd5"
GG = "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies"
CL = "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/be-clear-and-direct"
OA = "https://help.openai.com/en/articles/6654000-how-to-write-good-prompts"
UP = "https://arxiv.org/abs/2505.13360"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

sections = [
 {"h": "为什么它给的总是差一点", "blocks": [
  P("你说：“帮我写个春游通知。”它马上写好了，写得还很漂亮。可是日期是空的，语气像公司开会，长得没有人想看完。它不是笨，是**你没有说，它只好猜**。"),
  PL(P("猜，有时候也猜得中。有研究专门量过：你没写出来的要求，大约有四成，AI 自己就能稳稳做到。剩下的就看运气，换一个模型、改一句话，还可能又变了。"),
     "帮我买点水果", "你请朋友买点水果回来。他买了苹果，刚刚好；买了榴莲，你不敢吃；买了十个西瓜，你搬不动。他没有做错，是你只说了“水果”。", "pcl-fruit"),
 ]},
 {"h": "照着做：三句话说清楚", "blocks": [
  P("微软、Google、Anthropic 和 OpenAI 的说明书，讲法不一样，意思差不多。合起来就是三句话。"),
  FIG(type="steps", title="发出去以前，先答这三个问题", subtitle="示意：本站整理，依据四家的官方文档",
      steps=[{"name": "要什么", "tool": "一句话说完", "desc": "要它做的那一件事，给谁用。例：写一份春游通知，发给三年级的家长"},
             {"name": "给什么材料", "tool": "它不可能知道的事", "desc": "日期、地点、名单、原文、以前写过的那一份。没有材料，它就会自己编"},
             {"name": "怎样算做完", "tool": "你会怎么检查", "desc": "多长、什么样子、一定要有什么、不要有什么。例：两百字以内，时间地点放最前面"}]),
  FIG(type="code", title="同一件事：只说一半，和说清楚", subtitle="示意：本站写的示例提示词", lang="text",
      code="❌ 帮我写个春游通知，写得好一点。\n\n✅【要什么】\n写一份春游通知，\n发到三年级的家长群。\n\n【材料】\n4 月 17 日（周六）早上 8 点，\n学校门口集合，去植物园，\n下午 3 点回来。\n要带：水、帽子、午餐。\n下雨就改到下一周的周六。\n\n【怎样算做完】\n两百字以内；\n时间和地点放在最前面；\n语气亲切，不用感叹号；\n最后一行请家长回复“收到”。\n材料里没有的不要自己加，\n缺什么就问我。"),
  P("最后那一句很有用：**“材料里没有的不要自己加，缺什么就问我。”**它会少编一点，也会来问你。"),
  P("不用每次都写这么多。微软说，四个部分里，一定要有的只有“要什么”。问一句“彩虹有几种颜色”，直接问就好。**做错了会很麻烦的事，才值得多写两句。**"),
 ]},
 {"h": "最容易漏掉的一句：怎样算做完", "blocks": [
  PL(P("“短一点”“好看一点”“专业一点”，你心里有样子，它没有。Google 的体检清单专门点名这种词：没有尺寸。改成**数得出来、看得出来**的话，就好多了。"),
     "把房间收干净", "妈妈说：“把房间收干净。”你收了，她说不干净。换一个说法：“地上没有衣服，书回到书架，被子铺好。”三样都做到，就是做完了，谁都不用吵。", "pcl-room"),
  FIG(type="table", title="把没有尺寸的话，换成看得出来的话", subtitle="本站整理的例子", columns=["你想说", "换成这样说"],
      rows=[["短一点", "三句话说完"], ["简单一点", "让十岁的孩子也看得懂，不用英文缩写"], ["专业一点", "每个结论后面写出处，不用形容词"], ["多给几个", "给五个，彼此要很不一样，每个一句话"], ["不要太死板", "像跟邻居说话，用“你”，不用“您”"]]),
  P("少说“不要”，多说“要”。只说“不要写得像广告”，它知道什么不行，还是不知道什么行。说“像朋友推荐一家小店那样写”，它就有方向了。"),
 ]},
 {"h": "多说一句“因为”", "blocks": [
  P("告诉它为什么，它会自己多想一步。Anthropic 举了一个例子：只写“不要用省略号”，它就只记得省略号。写成“这段话会由机器念出来，它不会念省略号”，它就比较容易想到：别的念不出来的符号，也不要用。"),
  P("你也可以这样说：“这是要念给奶奶听的，**因为**她眼睛不好。”它就会把句子写短，也不会放表格。"),
 ]},
 {"h": "发出去以前，考自己一次", "blocks": [
  PL(P("Anthropic 的办法最简单：**把你写的话拿给一个不知道这件事的人看，请他照着做。他看不懂，AI 多半也看不懂。**身边没有人，就假装自己是第一天来的，从头读一遍。"),
     "写给新同学的纸条", "你写了一张纸条：“老地方见，带那个。”好朋友一看就懂。新来的同学拿着纸条，站在走廊上，不知道去哪里。AI 每次都是新同学。", "pcl-note"),
  P("还有，它写完了，你要看一遍。时间、数字、人名，跟你给的材料对一对。说得再清楚，它也会错。"),
 ]},
 {"h": "常见的坑：不是写得越多越好", "blocks": [
  P("学会了说清楚，很容易走到另一头：写满一整页。前面那个研究也试过，把要求一条一条往上加，加到十九条，成绩反而掉了，掉得多的有 19%。**要求太多，它会顾不过来，有的还会互相打架。**"),
  LI("**一次只请它做一件事。**写通知、做表格、想口号，分三次说。",
     "**最要紧的放最前面。**先说要什么，再放材料。",
     "**材料和要求分开。**长长的原文，前后各放一行“###”，它才不会把原文当成你的吩咐。",
     "**看看有没有打架。**“写详细一点”和“一百字以内”，只能留一个。",
     "**不要贴进去的**：密码、身份证号、别人的私事。用“某某”代替就好。"),
 ]},
 {"h": "卡住时：直接发给 AI 的几句话", "blocks": [
  {"say": {"title": "本站按这一课写的示例，【】里换成你自己的", "items": [
    {"when": "想不清楚自己要什么", "text": "我想做【一份家里的大扫除计划】，可是还没想清楚。请先不要写。一次问我一个问题，最多问五个，最好给我选项。问完以后，用三句话说一遍：我要什么、有什么材料、怎样算做完。我说对了，你再开始。"},
    {"when": "说不出哪里不满意", "text": "这是你刚才写的，我觉得不太对，可是说不清楚哪里不对。请给我三个很不一样的改法，每个只改前两句，再用一句话说明差在哪里。我挑一个，你照那个方向改完。"},
    {"when": "写完了，请它自己先检查", "text": "请照我开头写的“怎样算做完”，一条一条检查你刚才写的东西，每条写“做到”或“没做到”，没做到的直接改好。再列出哪些时间、数字、人名是我给的，哪些是你自己加的。"}]}},
 ]},
 {"h": "练手和自测", "blocks": [
  CO("takeaway", "练手：挑一件你今天真的要做的事", "一封回信、一份购物单、一段自我介绍，都可以。第一次只写一句话发出去。第二次补上三样：要什么、给什么材料、怎样算做完。把两次的结果放在一起看：哪一次你改得比较少？再把“怎样算做完”里的一条拿掉，看看差多少。"),
  QZ("哪一句最能让 AI 知道“怎样算做完”？",
     ["写得好一点，专业一点", "一百字以内，先写结论，最后列出三个下一步", "请认真写，不要出错"], 1,
     "多长、先写什么、最后放什么，都看得出来有没有做到。“好”和“专业”没有尺寸，每个人想的不一样。"),
  QZ("你请它写活动通知，它自己编了一个集合时间。最该补哪一样？",
     ["把“请”字多写几次", "请它写长一点", "把真的时间给它，再加一句“材料里没有的不要加，缺什么就问我”"], 2,
     "它没有材料，只好猜。给了材料，再告诉它缺了可以问，就不用编。"),
  QZ("你的提示词已经有十几条要求，它老是漏掉几条。先试哪一个办法？",
     ["拆成两三次说，每次只留最要紧的几条", "再加五条，写得更细", "把每一条都写成“非常重要”"], 0,
     "要求越加越多，它反而顾不过来。Google 的清单也建议，把好几件事拆开来说。"),
 ]},
]

def claim(text, value, url, quote, as_written):
    return {"text": text, "value": value, "source_url": url, "quote": quote, "as_written": as_written}

a = {
 "slug": "tut-prompt-clear", "category": "tutorial", "publisher": "Microsoft · Google · Anthropic · OpenAI", "date": "2026-12-31",
 "title": "提示词第 1 课：说清楚要什么、给什么材料、怎样算做完",
 "summary": "“帮我写个通知，写得好一点”，它只好猜。微软、Google、Anthropic 和 OpenAI 的说明书，合起来就是三句话：要什么、给什么材料、怎样算做完。这一课教你怎么写，也教你什么时候不用写那么多。",
 "ai_summary": "这一课教一件事：把要求说清楚。依据微软 Copilot、Google、Anthropic 和 OpenAI 的官方提示词文档，把一个请求分成三部分：要什么、给什么材料、怎样算做完。重点是用看得出来的标准代替“短一点”“专业一点”这类没有尺寸的词，说明原因，并在发出前请不了解情况的人读一遍。一项研究发现，没写出来的要求约有四成能被模型稳稳猜中，但要求加得太多，表现反而会下降，所以应拆开任务、保留要紧的几条。课末有练手任务和三道自测题。",
 "brief": ["三句话：要什么、给什么材料、怎样算做完。简单的事，只说第一句也行。",
           "“短一点”没有尺寸，换成“三句话说完”，它才知道做到了没有。",
           "加一句“材料里没有的不要加，缺什么就问我”，它会少编一点。",
           "不是越长越好：一次一件事，留最要紧的几条，写完自己再核对。"],
 "tutorial": {"series": "prompt-basics", "level": "入门"},
 "sections": sections,
 "sources": {"main": {"title": "Prompt design strategies（提示词体检清单）", "publisher": "Google Cloud", "date": "2026-12-23", "url": GG},
             "more": [{"label": "微软：Get started writing prompts in Microsoft Copilot", "url": MS}, {"label": "Anthropic：Prompting best practices（说清楚）", "url": CL},
                      {"label": "OpenAI：Best practices for prompt engineering", "url": OA}, {"label": "论文：没写出来的要求，AI 猜得到吗？（2025）", "url": UP}],
             "note": "本课依据微软、Google、Anthropic 和 OpenAI 的官方文档重写，三句话的分法是本站合并的，微软原来分成四部分（目标、背景、来源、期望）。研究测的是 GPT-4o 和 Llama 3.3，新的模型不一定一样，我们只读了节录。示例提示词都是本站写的示意。利益相关说明：本课引用了 Anthropic 的官方文档；本站由 Anthropic 的 Claude 参与整理。"},
 "claims": [claim("要求加多以后，成绩可能掉多少", "19%", UP, "their performance can drop by 19% as we specify more requirements", "19%"),
            claim("没写出来的要求，自己能做到的比例", "41.1%", UP, "LLMs can often (41.1%) guess unspecified requirements by default", "约有四成"),
            claim("微软把提示词分成四部分", "four parts", MS, "Prompts can include four parts:", "四部分")],
 "readMinutes": 8, "status": "published", "verified": False, "pipeline": {"tier": "official", "writer": "教程"}}
json.dump(a, open(os.path.join(ROOT, "content/articles", a["slug"] + ".json"), "w"), ensure_ascii=False, indent=2)
print("ok", a["slug"], len(a["title"]), len(a["summary"]), len(a["ai_summary"].replace(" ", "")))
