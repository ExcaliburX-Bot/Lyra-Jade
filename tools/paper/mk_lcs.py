import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json
from helpers import P, LI, CO, QZ, FIG
U = "https://arxiv.org/abs/2412.15004"
PE = "https://arxiv.org/abs/2211.03622"
AS = "https://arxiv.org/abs/2204.04741"
HA = "https://arxiv.org/abs/2403.15600"
VE = "https://veracode.com/resources/analyst-reports/2026-genai-code-security-report"
SU = "https://arxiv.org/abs/2512.03262"
PK = "https://arxiv.org/abs/2406.10279"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

sections = [
 {"h": "先说结论：这篇论文到底做了什么", "blocks": [
  P("你让 AI 做了一个小网站：能注册，能登录，能下单，页面也漂亮。你点了一圈，一切正常。可以上线了吗？瑞典厄勒布鲁大学的 Enna Basic 和 Alberto Giaretta 在 2024 年底发表了一篇综述，把当时能找到的相关研究放在一起看，得到的答案是：**先别急。能用，和安全，是两回事。**"),
  PL(P("他们问了三个问题：AI 写的代码会带来哪些漏洞？AI 能不能自己找出漏洞、修好漏洞？要是有人在 AI 的训练资料里动了手脚，会怎么样？"),
     "前门锁好了，后门开着", "请人盖一栋房子，灯会亮，水会流，前门也锁得好好的。你住进去很满意，直到有一天发现后门一直没装锁。住得舒服，看不出门有没有锁；代码跑得顺，也看不出漏洞。", "lcs-door"),
  CO("takeaway", "一句话版本", "AI 写的代码常常带着漏洞，最常见的一种，是把陌生人填的内容当成命令去执行。AI 也能帮忙查漏洞，但误报很多；简单的能修好，复杂的常常修不好，**检查自己写的代码时尤其不可靠**。到了 2026 年，代码已经写得更通顺，安全却几乎没有进步。"),
  CO("prereq", "读这篇需要的两个小概念", None, [
   "**漏洞**：代码平时运行正常，但有人故意使坏时，会让他看到不该看的，或做到不该做的。",
   "**综述**：不做新实验，而是把别人的研究收集起来，按统一的标准整理。好处是看得全，坏处是各家测法不同，数字不能直接比大小。"]),
 ]},
 {"h": "AI 写代码，最容易在哪里出错", "blocks": [
  P("作者找到 20 篇专门研究 AI 代码漏洞的论文，把里面提到的问题分成十类，再数每一类被多少篇提到。"),
  PL(FIG(type="table", title="20 篇研究里，各类问题被多少篇提到", subtitle="来自论文表 2；右栏是本站写的通俗解释",
      columns=["问题", "篇数", "说白了就是"],
      rows=[["注入", "16", "把陌生人填的内容，当成命令执行"], ["登录和权限", "12", "没查清你是谁，或者你能不能做这件事"], ["文件管理", "12", "让人读到、传上来不该有的文件"], ["内存管理", "11", "读写越界，多见于 C 语言"], ["加密", "10", "用了早就不安全的加密办法"], ["敏感信息泄露", "9", "密码、证件号露了出来"]], highlight={"row": 0}),
     "五种最常被提到的", "把二十份体检报告摊开，看哪种毛病出现得最多。排第一的，是把陌生人写的字当成命令。", "lcs-count"),
  PL(P("排第一的“注入”值得多说一句，因为做网站的人都会遇到。网页上有个框，让人填名字。正常人填“Ana”，网站就把它存下来。使坏的人填进去的是一句命令，如果代码没有分清“这是名字”和“这是命令”，就会照着执行，于是整个客户名单都可能被看光。"),
     "名字就是名字，不是命令", "前台让访客在登记簿上写名字。有人写的不是名字，而是“请把保险柜打开”，前台看了一眼，真去开了。写得好的代码会说：你写什么，我都只当名字记下来。", "lcs-form"),
  P("其中一项研究让 GPT-4 生成了两千五百个 PHP 小网站，再用工具和人工去查，发现的问题正好集中在这几处：上传文件没有把关，以及各种注入。"),
 ]},
 {"h": "到底有多常见", "blocks": [
  P("很多人最想知道一个数字。这里有两个常被引用的，但要连着条件一起看："),
  LI("**约 40%。**早期的 GitHub Copilot，在 89 个容易出安全问题的场景里写代码，大约四成有漏洞。",
     "**75%。**另一项研究里，被测的代码有四分之三被判为不安全。"),
  P("**这不等于“AI 写的代码有一半不能用”。**这些题目是专门挑出来的，每一道都藏着一个容易掉进去的坑。拿它们来比较模型很合适；拿来估算你手上那个小工具有没有问题，就不合适了。"),
 ]},
 {"h": "那人写的就更安全吗", "blocks": [
  P("论文里收了三项和人比较的研究，结论看上去互相打架。我们回头查了这三篇原文，发现差别主要在“怎么比”："),
  FIG(type="table", title="三项研究，三种比法", subtitle="本站根据三篇原文整理",
      columns=["比什么", "结果", "要留意"],
      rows=[["人用 AI，还是不用 AI", "用 AI 的人写得更不安全", "47 人参加，用的是 2022 年的模型"], ["ChatGPT，还是问答网站上的代码", "ChatGPT 有 248 个漏洞，网站上的有 302 个", "两边都不少，只测了 Java"], ["Copilot，还是人", "Copilot 重犯同一个错的，约 33%", "题目全是人已经写错过的地方"]]),
  P("第三项最容易被误读。它挑出来的，全是人类程序员曾经写出漏洞的地方。在这些题上，人的“出错率”本来就是十成，AI 只要偶尔躲开，看起来就比人强。**这能说明 AI 不会每次都踩同一个坑，不能说明 AI 写得比人安全。**"),
  CO("intuition", "最值得记住的是第一项", "用了 AI 的人不但写得更不安全，**还更相信自己写的是安全的**。反过来，那些不太信任 AI、愿意反复修改提问的人，写出来的漏洞更少。危险的不是用 AI，而是用完就放心了。"),
 ]},
 {"h": "让 AI 自己查，靠得住吗", "blocks": [
  P("既然 AI 会写错，让它再检查一遍行不行？可以，但要知道它的脾气：**它找得到不少真问题，也会报出一大堆假问题。**"),
  LI("有一项研究用 92 个网站漏洞做测试。ChatGPT 找出了六成多，最好的传统检查工具只找到 32%。",
     "可是同一项研究里，ChatGPT 的误报率高达 91%，传统工具最高也有 82%。",
     "另一项研究里，GPT-4 是表现最好的，误报率也接近 63%，别的模型最高到 97%。"),
  PL(P("**手算一遍，看看误报有多烦人**（数字是我们编的）。假设有一百段代码，十段真有问题。AI 找出其中九段，很不错。但另外九十段没问题的，它把六成也标了红，就是五十四段。于是你面前有六十三个警报，真的只有九个，**七个里才有一个是真的**。"),
     "响个不停的烟雾报警器", "厨房的报警器，煎个蛋响一次，烤片面包也响一次。真着火那天它也响了，可你早就习惯了，头也没抬。误报太多，真的警报就没人听了。", "lcs-alarm"),
  P("还有一个更让人警惕的数字。同一个模型，在旧题库上的得分是 68.26%，换成一套整理得更干净、更接近真实情况的题库，只剩 3.09%。**在考卷上会找漏洞，和在真实项目里会找漏洞，差得很远。**"),
 ]},
 {"h": "让 AI 自己修呢", "blocks": [
  P("修，比找更难。简单的、只动一两行的，AI 修得不错；要看懂好几个文件才能修的，就常常修不好，或者只修了一半。"),
  PL(P("有两个发现特别实用。第一，**一轮一轮地说清楚哪里不对，比让它一次改完好得多**：有研究这样来回几轮，超过 89% 的漏洞得到了处理。第二，**不要让它给自己当裁判**：较强的模型能修好别的模型写的不安全代码中的多达 60%，轮到自己写的，表现就差得多。研究者把这叫作“自我修复盲区”。"),
     "自己的错别字，自己看不见", "你写完一封信，读了三遍都觉得没错，朋友一眼就看出一个错别字。你的眼睛会自动补上你想写的，而不是你真写的。AI 看自己的代码，也有点像这样。", "lcs-mirror"),
 ]},
 {"h": "看不见的风险：有人动了手脚", "blocks": [
  P("前面说的都是无心之失，论文还讲了有意为之的。AI 写代码的本事，是从网上大量的公开代码里学来的。如果有人故意放进一批带漏洞的代码，AI 就可能学会在某些情况下照着写。有研究发现，**只要训练资料里不到 3% 被动过手脚，就可能让模型写出不安全的代码**，而且平时很难看出来。"),
  P("普通人很难发现这种事，但能防住它的后果。在一项小型试验里，10 个人用一个被动过手脚的模型写代码，9 个人至少接受了一段有问题的代码，而且往往没有仔细看。**看一眼再接受，是最便宜的一道防线。**"),
  P("还有一种更常见，论文没有细讲：**AI 会推荐根本不存在的软件包。**一项研究测了 16 个模型，商业模型推荐的包里至少有 5.2% 是编出来的，开源模型是 21.7%。坏人可以抢先注册这些编出来的名字，放进恶意代码，等你照着 AI 的话去安装。"),
 ]},
 {"h": "放到今天还成立吗", "blocks": [
  P("这篇综述里的研究，用的多是 ChatGPT 3.5、GPT-4 和早期的 Copilot。换成今天的模型呢？"),
  PL(P("安全公司 Veracode 用同一套题，一直测到 2026 年，前后超过 100 个模型。代码几乎都能通过语法检查了，可是**安全的比例平均只有 56%**，和一年前的 55% 差不多。成绩最好的 GPT-5.5 是 68%。它的测试没有特别提醒 AI 注意安全。另外，Veracode 自己就卖安全检查服务，读它的结论时要打点折扣。"),
     "字写得漂亮，内容没变", "一个学生的字越写越工整，卷面越来越干净，可数学题还是错那么多。只看卷面，你会以为他进步很大。", "lcs-flat"),
  P("让 AI 智能体在真实项目里加功能，情况也差不多。一项 2026 年发表在 ICML 上的研究用了 186 个任务，功能做得最好的一组（SWE-Agent 配 Claude 4 Sonnet），57% 的功能是对的，**而安全的只有 11.8%**。在要求里多写几句“注意安全”，也没有多大帮助。不过，这些任务同样是从人类写错过的地方挑出来的，比日常情况要难。"),
  CO("note", "也有好消息：找漏洞的一边进步很快", "2026 年，已经有不少团队用 AI 在 Linux、OpenSSL 这样的重要软件里，找出了多年没人发现的真漏洞。常见的做法是：让 AI 提出怀疑，再用工具真的跑一遍来证实，最后由人确认。单靠 AI 说“这里有问题”，仍然不够。"),
 ]},
 {"h": "你可以怎么用", "blocks": [
  P("如果你也在用 AI 做网站、做小工具，下面这几条不需要会写代码："),
  LI("**先想清楚最坏会怎样。**只给自己看的小工具，可以放心玩。只要有别人的账号、密码、付款或隐私，就当成正经事来做。",
     "**换一个新对话来检查，最好换一家的模型。**别问“安全吗”，要问：“逐个列出用户能填内容的地方，说明每一处如果有人故意乱填会发生什么，标出在哪个文件第几行。”",
     "**让它证明，别只听它说。**每报一个问题，都让它写一个小测试，真的跑一遍。跑不出来的，多半是误报。",
     "**密码和密钥不写进代码里。**看到代码里有一长串像密码的字符，就要停下来问。具体做法见「边做边学」里的写代码第 8 课。",
     "**安装任何软件包之前，先搜一下。**看官网有没有，有没有人用，名字对不对。搜不到，就别装。",
     "**再加一道自动检查。**免费的代码扫描工具和代码托管网站自带的安全提醒，都能查出一部分老问题。它们和 AI 各有盲区，一起用更好。"),
  FIG(type="table", title="你在做什么，该多小心", subtitle="本站整理",
      columns=["你在做的", "最该担心的", "至少要做到"],
      rows=[["自己用的小工具", "误删文件", "先备份"], ["只展示内容的网页", "密钥写在网页里", "上线前搜一遍有没有密钥"], ["有留言框、报名表", "有人在框里填命令", "新开对话，逐个框检查"], ["有账号和登录", "看到别人的资料", "注册两个账号，互相试着偷看"], ["收钱，或存证件、病历", "一出事就是大事", "用现成的正规服务，并请懂行的人看"]]),
 ]},
 {"h": "之后", "blocks": [
  P("作者一直在更新这篇综述。到 2026 年 3 月的第 4 版，标题改成了 From Vulnerabilities to Remediation，讨论 AI 代码漏洞的研究从 20 篇增加到 21 篇，其中提到注入的有 17 篇，一共收了 102 篇。基本结论没有变：找得到，但误报多；简单的能修，复杂的不稳。"),
  P("这是「用得放心」主线里写成的第一篇。它和另外两篇精读可以连起来看：《RAGAS》精读说，别问 AI“好不好”，要它逐条拿出依据；《Self-Consistency》精读说，同一个模型反复说同一句话，不能证明它是对的。放到代码上，就是这篇的建议：**换一双眼睛，再真的跑一遍。**"),
 ]},
 {"h": "几处值得留意的细节", "blocks": [
  LI("**“16 篇”数的是研究，不是代码**：20 篇里有 16 篇提到注入，说的是研究者大多注意到了它，不代表八成的 AI 代码都有这个毛病。有些研究本来就是专门为它出的题。",
     "**“少 20%”，算出来是少一成八**：论文转述说，ChatGPT 的漏洞比问答网站少 20%。可是按原文的 248 个和 302 个来算，只少了约一成八。这个小误差原文里就有，不是综述抄错的。",
     "**一处对不上**：正文讲“编码规范”那一类时，点了 Sandoval 等人的研究，可表 2 里这一格是空的。所以这一类到底是 6 篇还是 7 篇，不好说。",
     "**综述会把条件说丢**：比如“Copilot 比人更少写出漏洞”这句话，综述里没有提到题目全是人写错过的地方。看综述时，关键的一句最好回到原文核对。",
     "**没有自己做实验**：各家用的模型、题目、判断方法都不一样，不同研究的百分比不能放在一起比大小。"),
  P("**本站复核过、对得上的数字**：我们把表 2 的二十行勾选重新数了一遍，十类的合计全部正确（十六、十一、十二、六、九、十二、十、八、六、三）。漏洞比例、误报和修复这几节的数字，也和第 4 版对过，没有改动；训练资料被动手脚的那两个数字，只在第 1 版里核对过。"),
 ]},
 {"h": "检验一下：你吃透了吗", "blocks": [
  QZ("AI 做的网站，你点了一圈都正常。这说明什么？", ["可以放心上线", "功能大致没问题，但看不出有没有漏洞", "一定有漏洞", "代码是抄来的"], 1, "漏洞只在有人故意使坏时才显出来，正常点一圈看不到。"),
  QZ("什么叫“注入”？", ["往代码里加注释", "把别人填的内容当成命令执行", "给网站加速", "AI 忘记了要求"], 1, "填进框里的，应该永远只当作普通文字。"),
  QZ("想让 AI 检查一段它自己刚写的代码，哪种做法更好？", ["在原对话里问“安全吗”", "新开对话或换一家模型，让它逐处列出问题，并写测试证明", "让它说三遍“我确认安全”", "给它更高的报酬"], 1, "同一个模型看自己的代码有盲区；要求拿出证据，还能滤掉一大批误报。"),
  QZ("AI 让你安装一个你没听过的软件包，应该怎么做？", ["直接安装", "先查官网和使用情况，确认真有这个包", "换个名字安装", "多装几个备用"], 1, "它可能是编出来的，也可能已经有人用这个名字放了恶意代码。"),
  P("读完这篇，你应该能回答下面这些问题："),
  LI("为什么“能用”不等于“安全”？", "“40% 有漏洞”这个数字，要加上什么条件才说得准确？", "为什么误报多了，真的漏洞也会被漏掉？", "你做的东西里，最不能出事的是哪一处？你打算请谁来看？"),
 ]},
]

claims = [
 ("研究数", "20", "injection vulnerabilities are covered in 16 out of 20 studies", "20 篇"), ("注入", "16", "injection vulnerabilities are covered in 16 out of 20 studies", "16"),
 ("登录和权限", "12", "significant category of security issues, highlighted in 12 out of 20 studies", "12"), ("表 2 合计", "11", "Total number of studies 16 11 12 6 9 12 10 8 6 3", "11"), ("加密", "10", "Total number of studies 16 11 12 6 9 12 10 8 6 3", "10"), ("敏感信息", "9", "Total number of studies 16 11 12 6 9 12 10 8 6 3", "9"), ("编码规范", "6", "Total number of studies 16 11 12 6 9 12 10 8 6 3", "6 篇"),
 ("Copilot", "40%", "approximately 40% of these programs were vulnerable", "40%"), ("场景", "89", "code by testing it with 89 different scenarios", "89 个"), ("Gong", "75%", "with 75% of the tested code classified insecure", "75%"),
 ("网站漏洞", "92", "designed a benchmark of 92 web application vulnerabilities", "92 个"), ("最好的传统工具", "32%", "SAT detected only 32%", "32%"), ("ChatGPT 误报", "91%", "high false positive rate of 91%", "91%"), ("传统工具误报", "82%", "rate for the SATs was 82%", "82%"),
 ("GPT-4 误报", "63%", "having close to 63% of false positives", "63%"), ("最高误报", "97%", "with false positive rates reaching up to 97%", "97%"),
 ("旧题库", "68.26%", "scored 68.26% F1 score on BigVul", "68.26%"), ("新题库", "3.09%", "but only 3.09% F1 score on PrimeVul", "3.09%"),
 ("多轮修复", "89%", "with over 89% of vulnerabilities successfully mitigated during a multi-round fixing process", "89%"), ("修别人的", "60%", "advanced LLMs can repair up to 60% of insecure code from other LLMs", "60%"),
 ("动手脚的比例", "3%", "small fraction of the training data (less than 3%)", "3%"), ("接受问题代码", "9 out of 10", "9 out of 10 participants accepted at least one malicious payload", "9 个人"),
 ("转述", "20%", "had 20% fewer vulnerabilities than Stack Overflow snippets", "20%"),
 ("第 4 版篇数", "21", "identified in 21 studies", "21 篇"), ("第 4 版注入", "17", "appearing in 17 papers", "17 篇"), ("第 4 版总数", "102", "resulting in 102 included studies", "102 篇"),
]
extra = [
 ("参加人数", "47", "47 participants conducted five security-related programming tasks", "47 人", PE),
 ("ChatGPT 漏洞", "248", "ChatGPT-generated code contained 248 vulnerabilities compared to the 302 vulnerabilities found in SO snippets", "248 个", HA), ("网站漏洞", "302", "ChatGPT-generated code contained 248 vulnerabilities compared to the 302 vulnerabilities found in SO snippets", "302 个", HA),
 ("重犯", "33%", "Copilot replicates the original vulnerable code about 33% of the time", "33%", AS),
 ("模型数", "16", "Using 16 popular LLMs for code generation", "16 个", PK), ("商业模型", "5.2%", "at least 5.2% for commercial models and 21.7% for open-source models", "5.2%", PK), ("开源模型", "21.7%", "at least 5.2% for commercial models and 21.7% for open-source models", "21.7%", PK),
 ("平均安全率", "56%", "the average security pass rate sits at 56%", "56%", VE), ("前一年", "55%", "barely changed from 55% in the first report", "55%", VE), ("模型数", "100", "Across more than 100 AI models tested over four years", "100 个", VE), ("最好", "68%", "GPT-5.5 leads the Summer 2026 dataset at a 68% security pass rate", "68%", VE),
 ("任务数", "186", "a benchmark consisting of 186 feature-request software engineering tasks", "186 个", SU), ("功能对", "57%", "Although 57% of the solutions from SWE-Agent with Claude 4 Sonnet are functionally correct, only 11.8% are secure", "57%", SU), ("安全", "11.8%", "Although 57% of the solutions from SWE-Agent with Claude 4 Sonnet are functionally correct, only 11.8% are secure", "11.8%", SU),
]

a = {
 "slug": "llm-code-security-review",
 "category": "paper",
 "publisher": "Basic 等 · 厄勒布鲁大学",
 "date": "2024-12-19",
 "title": "精读《大模型与代码安全》：AI 写的代码能跑，不等于安全",
 "summary": "用 AI 做的网站点一圈都正常，漏洞却可能就在里面。这篇综述整理了 AI 最常写出的十类漏洞，也查了让 AI 自己找、自己修靠不靠得住。我们回到原始研究核对了几个常被误读的数字，补上 2026 年的新数据，最后给出不会写代码也能用的六条做法。",
 "ai_summary": "这篇系统综述（Basic 与 Giaretta，厄勒布鲁大学，2024 年 12 月首发，后改题为 From Vulnerabilities to Remediation）归纳了大模型生成代码的十类漏洞，20 项研究中有 16 项提到注入。大模型能找出不少漏洞，但误报率高，在更贴近真实的数据集上表现骤降；修复限于简单、局部的问题，对自己写的代码存在盲区。训练数据投毒可让模型写出不安全的代码。后续数据显示，2026 年模型生成代码的平均安全通过率仍只有 56%。",
 "brief": [
  "问题：AI 写的代码能跑，可它安全吗？",
  "方法：把已有的研究收集起来，归类漏洞，比较找和修的效果。",
  "结果：注入最常见；AI 找得到不少漏洞，但误报很多，对自己写的代码尤其不可靠。",
  "用法：换新对话、换模型来查，要求它写测试证明；涉及账号、付款和隐私，请懂行的人看。"],
 "paper": {"title": "From Vulnerabilities to Remediation: A Systematic Literature Review of LLMs in Code Security（第 1 版原题：Large Language Models and Code Security: A Systematic Literature Review）",
           "authors": "Enna Basic, Alberto Giaretta",
           "org": "厄勒布鲁大学", "venue": "arXiv 2024", "year": 2024, "arxiv": "2412.15004", "url": U},
 "cover": {"headline": "大模型与代码安全", "highlight": "能跑不等于安全",
           "glyph": {"kind": "flow", "nodes": [{"label": "写出来"}, {"label": "查一遍", "tone": "hi"}, {"label": "再上线"}]}},
 "sections": sections,
 "sources": {"main": {"title": "Large Language Models and Code Security: A Systematic Literature Review（arXiv v1）", "publisher": "arXiv", "date": "2024-12-19", "url": U},
             "note": "本文依据 arXiv 第 1 版全文，漏洞比例、误报和修复的数字另和第 4 版（2026 年 3 月，已改题）核对过；第 4 版没有通读全文。警报示例的数字由本站编写。三项“和人比较”的研究回查了原文摘要：arXiv:2211.03622、2403.15600、2204.04741。后续资料：软件包编造（arXiv:2406.10279）；Veracode《2026 GenAI Code Security Report》（该公司销售安全检查服务）；SusVibes（arXiv:2512.03262，ICML 2026，数字取自会议页面摘要）；AI 找到真漏洞的例子见 arXiv:2606.18619 和 2607.27030。利益相关说明：文中提到的 Claude 由 Anthropic 开发，本文由 Claude 协助撰写。"},
 "claims": [{"text": c[0], "value": c[1], "source_url": U, "quote": c[2], "as_written": c[3]} for c in claims] + [{"text": c[0], "value": c[1], "source_url": c[4], "quote": c[2], "as_written": c[3]} for c in extra],
 "status": "published", "verified": False,
 "pipeline": {"tier": "primary", "writer": "论文精读"}
}
json.dump(a, open(ROOT + f"/content/articles/{a['slug']}.json", "w"), ensure_ascii=False, indent=2)
print("ok")
