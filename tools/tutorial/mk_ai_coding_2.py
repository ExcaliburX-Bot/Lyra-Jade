"""教程系列「用 AI 写代码」第二批：第 5–7 课（进阶）。
依据 GitHub Copilot、OpenAI Codex、Anthropic Claude Code、Google Gemini CLI 的官方文档重写，几家对照着讲。
运行：python3 tools/tutorial/mk_ai_coding_2.py → content/articles/tut-code-*.json
示例提示词、计划、说明文件都是本站写的示意。"""
import os, sys, json
ROOT = os.environ.get("LYRA_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "paper"))
from helpers import P, LI, CO, QZ, FIG

GH_BP = "https://docs.github.com/en/copilot/get-started/best-practices"
GH_CLI = "https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices"
GH_CI = "https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions"
CX_BP = "https://learn.chatgpt.com/guides/best-practices"
CX_PLANS = "https://developers.openai.com/cookbook/articles/codex_exec_plans"
CX_AGENTS = "https://learn.chatgpt.com/docs/agent-configuration/agents-md"
CC_BP = "https://code.claude.com/docs/zh-CN/best-practices"
CC_WF = "https://code.claude.com/docs/zh-CN/common-workflows"
CC_MEM = "https://code.claude.com/docs/en/memory"
GEM = "https://geminicli.com/docs/cli/gemini-md/"

SRC = {
 GH_CLI: {"title": "Best practices for GitHub Copilot CLI", "publisher": "GitHub Docs", "date": "2026-12-10", "url": GH_CLI},
 CC_BP: {"title": "Claude Code 最佳实践", "publisher": "Anthropic", "date": "2026-12-10", "url": CC_BP},
 CX_AGENTS: {"title": "Custom instructions with AGENTS.md", "publisher": "OpenAI", "date": "2026-12-10", "url": CX_AGENTS},
}
LBL = {GH_BP: "GitHub：Best practices for using GitHub Copilot", GH_CLI: "GitHub：Best practices for GitHub Copilot CLI",
       GH_CI: "GitHub：Adding repository custom instructions", CX_BP: "OpenAI：Codex Best practices",
       CX_PLANS: "OpenAI Cookbook：Using PLANS.md for multi-hour problem solving", CX_AGENTS: "OpenAI：Custom instructions with AGENTS.md",
       CC_BP: "Anthropic：Claude Code 最佳实践", CC_WF: "Anthropic：Claude Code 常见工作流程", CC_MEM: "Anthropic：How Claude remembers your project",
       GEM: "Google：Provide context with GEMINI.md files"}
COI = "利益相关说明：本课引用了 Anthropic（Claude Code）的官方文档；本站由 Anthropic 的 Claude 参与整理。我们对照了 GitHub、OpenAI 和 Google 的同类文档，讲的做法在几家工具里都适用，具体命令以各家文档为准。"
BASE_NOTE = "示例提示词、计划和说明文件都是本站写的示意，换成你自己的项目即可。几家工具的功能更新很快，按钮和命令以各家最新文档为准（本课核对于 2026-12-10）。"

def claim(text, value, url, quote, as_written):
    return {"text": text, "value": value, "source_url": url, "quote": quote, "as_written": as_written}

def art(slug, title, summary, ai, brief, sections, claims, main, more, level, coi=True):
    return {"slug": slug, "category": "tutorial", "publisher": "GitHub · OpenAI · Anthropic · Google", "date": "2026-12-10",
            "title": title, "summary": summary, "ai_summary": ai, "brief": brief, "readMinutes": 13,
            "tutorial": {"series": "ai-coding", "level": level},
            "sections": sections, "sources": {"main": SRC[main], "more": [{"label": LBL[u], "url": u} for u in more], "note": BASE_NOTE + (" " + COI if coi else "")},
            "claims": claims, "status": "published", "verified": False, "pipeline": {"tier": "official", "writer": "教程"}}

# ═══════════════════════════ 第 5 课 ═══════════════════════════
L5 = art("tut-code-plan-first",
 "写代码第 5 课：先计划、再动手：探索、计划、实现、提交",
 "让 AI 直接开写，复杂一点的活常常写到一半才发现方向错了。几家工具都给了同一套解法：先让它只读不写，摸清代码；再出一份你能审的计划；批准后小步实现、跑测试、提交。",
 "这一课讲“先计划后动手”的完整流程，以及什么时候不必这么麻烦。GitHub 的 Copilot CLI 文档说，给模型一份具体的计划去执行，成功率更高，并给出了“探索、计划、审阅、实现、验证、提交”六步；OpenAI Codex 建议复杂、模糊或难以描述的任务先出计划；Claude Code 也有只读不改的计划模式。多文件改动、重构、新功能适合先计划，小 bug 和单文件改动不必。更大的活可以把计划写成文件，OpenAI 的示例里，这样一份活的计划文档让 Codex 从一条指令出发连续工作了七个多小时。",
 ["六步：探索（只读不写）、计划、审阅、实现、验证、提交。",
  "多文件改动、重构、新功能先计划；小 bug、单文件改动直接做。",
  "审计划看五件事：理解对不对、改哪些文件、有没有多余步骤、怎么验证、出错怎么退。",
  "大活把计划写成文件，记下决定和进度，换个会话也能接着干。"],
 [
  {"h": "为什么复杂的活要先计划", "blocks": [
    P("你让 AI “给网站加上用户登录”，它会马上开写：建数据表、写接口、改页面。二十分钟后你发现，它选的登录方式不是你要的，还顺手改了三个你没想动的文件。问题不在代码写得好不好，而在**方向是在写之前就定错了**。"),
    P("GitHub 的 Copilot CLI 文档开门见山：**给模型一份具体的计划去执行，它的成功率更高。** OpenAI 的 Codex 最佳实践也建议，任务复杂、模糊或者难以描述清楚时，让它先出计划再写代码。计划的价值是把“方向对不对”这个最贵的问题，提前到最便宜的时候解决：还没改任何一行代码的时候。"),
    FIG(type="table", title="哪些活值得先计划", subtitle="依据 GitHub Copilot CLI 最佳实践里的对照表整理",
        columns=["场景", "先计划？"],
        rows=[["跨多个文件的复杂改动", "要"], ["牵动很多地方的重构", "要"], ["实现一个新功能", "要"], ["快速修一个小 bug", "不必"], ["只改一个文件", "不必"]]),
  ]},
  {"h": "照着做：六步走完一个功能", "blocks": [
    P("Copilot CLI 文档把复杂任务的最佳流程写成“探索 → 计划 → 审阅 → 实现 → 验证 → 提交”。这套流程不依赖哪一家工具，下面每一步都配了一句可以直接用的指令（本站写的示例）："),
    FIG(type="steps", title="一个功能的六步：先只读，后动手，最后存档", subtitle="示意：步骤依据 GitHub Copilot CLI 最佳实践，示例指令为本站编写",
        steps=[{"name": "探索", "tool": "只读不写", "desc": "“先读一下 auth 目录里的文件，讲讲登录现在怎么走的，先别写代码。”"},
               {"name": "计划", "tool": "计划模式", "desc": "“出一份实现‘找回密码’的计划：改哪些文件、加哪些、怎么测。”"},
               {"name": "审阅", "tool": "你来改计划", "desc": "“第 3 步不要用短信，用邮件；数据库迁移单独一步。”"},
               {"name": "实现", "tool": "按计划做", "desc": "“按改好的计划做。”"},
               {"name": "验证", "tool": "跑测试", "desc": "“跑测试，失败的修好再跑，把输出给我看。”"},
               {"name": "提交", "tool": "写清提交说明", "desc": "“提交这些改动，说明写清做了什么、为什么。”"}]),
    P("几家工具都有专门的**计划模式**：它在这个模式下只读文件、提问、出计划，不改代码，等你批准才动手。"),
    FIG(type="table", title="打开计划模式：几家工具的入口", subtitle="依据各家官方文档整理；以各家最新文档为准",
        columns=["工具", "怎么进入", "计划去哪了"],
        rows=[["GitHub Copilot CLI", "Shift+Tab 切换，或输入 /plan", "存成会话文件夹里的 plan.md，Ctrl+y 用编辑器打开修改"],
              ["OpenAI Codex", "/plan 或 Shift+Tab", "它会先收集上下文、问澄清问题，再出计划"],
              ["Claude Code", "Shift+Tab 直到状态栏显示 plan mode on，或用 --permission-mode plan 启动", "先读文件、提方案，你批准后才开始改"]]),
    P("Copilot CLI 的文档描述了计划模式里发生的事：分析你的请求和代码库，**问你澄清问题**，生成一份带勾选框的结构化计划，**等你批准**再实现。那几个澄清问题很关键，认真答，别嫌烦。"),
  ]},
  {"h": "探索：先让它讲给你听", "blocks": [
    P("探索这一步最容易被跳过，却决定了计划的质量。Claude Code 的常见工作流文档建议：**从宽泛的问题开始，再收窄到具体区域**；问问项目用了哪些约定和模式；让它整理一份项目专有名词的词汇表。找某个功能相关的代码时，用项目自己的叫法去问，再让它“从前端一路追到数据库”讲清楚执行流程。"),
    LI("“给我讲讲这个代码库的整体结构。”",
       "“登录是怎么处理的？涉及哪几个文件，它们怎么配合？”",
       "“从用户点‘登录’开始，一路追到数据库，讲清每一步。”"),
    CO("note", "已经会用了？把探索交给子智能体", "探索一个大代码库会读进大量文件，把主对话的上下文塞满。Claude Code 的文档建议把调查交给子智能体，它在自己的上下文里读文件，只把结论带回来（第 4 课讲过为什么这很重要）。Codex 的文档也建议把探索、测试、排查这类有边界的工作交给子智能体。"),
  ]},
  {"h": "审计划：五个问题", "blocks": [
    P("计划摆在你面前，不用懂每一行技术细节，问自己五个问题就能挡住大部分问题（本站总结）："),
    FIG(type="cards", title="批准计划前，问这五个问题", subtitle="本站总结的审阅清单",
        items=[{"title": "它理解对了吗", "desc": "计划开头复述的需求，和你想的一样吗？漏了什么、多了什么？"},
               {"title": "改哪些文件", "desc": "列出来的文件里，有没有你不想让它动的？"},
               {"title": "有没有多余的步骤", "desc": "顺手的重构、引入新库、改配置，不是这次要的就划掉"},
               {"title": "怎么证明做对了", "desc": "每一步完成后跑什么测试、看什么结果？没写就让它补上"},
               {"title": "出错怎么退", "desc": "数据库迁移、删数据这类不可逆的步骤，有没有单独拎出来"}]),
    CO("myth", "常见误区：计划不看就点批准", "计划模式的价值全在“审”这一步。直接批准等于跳过了它。也别走另一个极端：小 bug 也要先出计划，反而浪费时间。按上面那张表判断。"),
  ]},
  {"h": "大活：把计划写成一份活的文档", "blocks": [
    P("要干好几个小时、跨好几个会话的活，计划就不该只存在于对话里。OpenAI 的 Cookbook 介绍了一种做法：在仓库里放一份 PLANS.md，规定“执行计划”该怎么写，再在 AGENTS.md 里写一句“做复杂功能或大重构时，用执行计划”。文中说，类似的一份计划文档，曾让 Codex 从一条指令出发**连续工作了七个多小时**。"),
    P("这份文档的几条要求，对任何工具都适用："),
    LI("**自给自足**：假设读它的人对这个仓库一无所知，计划里要有成功所需的全部信息。",
       "**活的文档**：每到一个停顿点，就更新进度和下一步；有新发现、做了设计决定，都要改进去。",
       "**记下决定的理由**：为什么改了计划，写进日志，以后一看就明白。",
       "**能从计划重新开始**：只拿这一份文件，不靠任何聊天记录，也能接着干下去。",
       "**难点先做小原型**：需求里有大的未知，先用里程碑做个“玩具版本”验证可行。"),
    P("Claude Code 的文档有一个相近的做法：先让它采访你、写出 SPEC.md，然后**开一个新会话**照着它做（第 2 课讲过）。共同点是：**把计划落到文件里，不依赖对话的记忆**。"),
  ]},
  {"h": "实现和提交：小步、可测、能回退", "blocks": [
    LI("**小步实现**：Claude Code 的文档建议重构时按小的、可测试的增量来，每一步都能单独跑测试。",
       "**每步验证**：按计划里写好的验证方法跑，失败了就修，修完把输出给你看。",
       "**写清提交说明**：Copilot CLI 流程的最后一步就是“用描述性的说明提交”。以后回头看，或者要回退，都靠它。",
       "**提交前再审一遍**：Claude Code 的文档建议在提交 PR 前，让它把潜在的风险和需要注意的地方标出来。"),
  ]},
  {"h": "练手和自测", "blocks": [
    CO("takeaway", "练手：给你的小项目加一个“跨三个文件”的功能", "在第 2 课做的网页上加一个“按月统计”的功能。严格走六步：先让它只读讲解现在的结构；打开计划模式出计划；用“五个问题”审一遍，至少改一处；批准后实现；跑测试或按完成标准试用；最后提交。回头看：审计划时你改掉的那一处，如果没改，会造成什么返工？"),
    QZ("按 GitHub Copilot CLI 的文档，下面哪个任务最不需要先进入计划模式？",
       ["给整个项目换一套登录方式", "把一个函数里拼错的变量名改对", "把一个功能拆到三个新文件里"], 1,
       "单文件的小修小改直接做；多文件改动、牵动很多地方的重构、新功能才值得先出计划。"),
    QZ("一份写得好的“执行计划”文档，最重要的特点是什么？",
       ["越短越好，只写目标", "自给自足、随进度更新，只拿它就能从头接着干", "写成代码注释放进源文件"], 1,
       "OpenAI Cookbook 的要求：计划要自给自足、是随时更新的活文档，并且只凭它就能重新开始。"),
  ]},
 ],
 [claim("一份计划文档曾让 Codex 从一条指令出发连续工作七个多小时", "seven hours", CX_PLANS, "work for more than seven hours from a single prompt", "七个多小时")],
 GH_CLI, [CX_BP, CX_PLANS, CC_WF, CC_BP], "进阶")

# ═══════════════════════════ 第 6 课 ═══════════════════════════
L6 = art("tut-code-verify",
 "写代码第 6 课：给 AI 一个检查自己的办法：测试、截图、类型检查",
 "AI 说“做完了”，你一试还差一截，于是你成了它的人肉测试。办法是给它一个能跑、会说“通过”或“失败”的检查，从一句提示到工具强制拦截，按严格程度分四档。",
 "这一课讲怎样让 AI 自己发现并修好自己的错。Claude Code 的文档指出：工作看起来完成时，AI 就会停下；如果没有能运行的检查，“看起来完成”就是它唯一的依据，你就成了测试套件。检查可以是测试、构建结果、代码检查工具、与固定数据比对的脚本，或者和设计稿并排的截图。按严格程度分四档：写进提示词、设成目标、用钩子强制（退出码 2 会让它回去继续干）、交给没看过编写过程的审查者。OpenAI Codex 的文档也要求它在你接受前写测试、跑检查、确认结果、审一遍改动。",
 ["AI 在“看起来完成”时就停；没有检查，你就成了它的测试员。",
  "检查可以是测试、构建、代码检查、比对脚本，或者和设计稿并排的截图。",
  "四档严格程度：写进提示词 → 设成目标 → 钩子强制 → 独立审查者。",
  "让它拿证据：运行的命令和输出。审查时对照需求，跳过风格之争。"],
 [
  {"h": "为什么它说做完了，其实没做完", "blocks": [
    P("Claude Code 的文档把这件事讲得很透：**工作看起来完成时，AI 就会停下来。** 如果它手里没有一个能运行、能告诉它“到底完成没有”的东西，“看起来完成”就是它唯一的判断依据。结果就是：**你成了测试套件**，每个错误都留在那里，直到你碰巧发现。"),
    P("反过来，只要给它一个会返回“通过”或“失败”的东西，它就能自己闭环：改代码、跑检查、看到失败就读输出、修、再跑，直到通过。你不用盯着。OpenAI 的 Codex 文档说法一致：它能替你走完这个循环，**前提是它知道“好”是什么样**。"),
    FIG(type="steps", title="有了检查，AI 就能自己闭环", subtitle="示意：依据 Claude Code 和 Codex 官方文档的描述",
        steps=[{"name": "改", "tool": "动手", "desc": "按任务修改代码"},
               {"name": "跑检查", "tool": "测试、构建、lint", "desc": "得到一个明确的“通过”或“失败”"},
               {"name": "读输出", "tool": "失败时", "desc": "从报错里找到哪里不对"},
               {"name": "修，再跑", "tool": "直到通过", "desc": "全部通过才算完成，并把输出交给你"}]),
  ]},
  {"h": "检查可以是什么", "blocks": [
    P("Claude Code 的文档说，检查几乎可以是任何东西，**只要 AI 能读到结果**："),
    FIG(type="table", title="五种常见的检查，各抓哪类问题", subtitle="检查种类依据 Claude Code 最佳实践；“抓什么问题”一列为本站说明",
        columns=["检查", "抓什么问题", "适合谁"],
        rows=[["测试文件", "功能逻辑对不对、边界情况有没有处理", "所有项目，越早有越好"],
              ["构建的结果", "能不能编译、打包成功", "需要构建的项目"],
              ["代码检查（linter）", "语法隐患、明显的坏写法", "所有项目"],
              ["与固定数据比对的脚本", "输出和预期是否一字不差", "数据处理、报表、转换工具"],
              ["和设计稿并排的截图", "页面长得对不对", "网页和界面"]]),
    P("Codex 的文档列的是同一类东西：为这次改动写或更新测试、跑对的测试集、检查 lint、格式化或类型检查、确认最终行为符合要求、审一遍改动找 bug 和风险。"),
    CO("prereq", "不会写测试？让 AI 先把“检查命令”搭起来", "第一次可以直接说：“给这个项目搭一个最简单的测试，用一条命令就能跑全部测试，并告诉我这条命令。”之后每次布置任务，都在完成标准里写上“这条命令全部通过”。"),
  ]},
  {"h": "四档严格程度：从提示词到强制", "blocks": [
    P("检查要多严格由你决定。Claude Code 的文档把选项从“由 AI 自己决定”排到“由工具强制执行”："),
    FIG(type="table", title="同一个检查，四种严格程度", subtitle="依据 Claude Code 最佳实践整理；其他工具有对应的做法，命令以各家文档为准",
        columns=["档位", "怎么做", "谁说了算", "适合"],
        rows=[["写进提示词", "“改完跑 auth 测试，一直改到全部通过”", "AI 自己判断", "任何任务，今天就能用"],
              ["设成目标", "Claude Code 的 /goal：另一个模型每轮对照目标检查", "另一个模型", "长时间在后台跑的任务"],
              ["钩子强制", "Stop 钩子：脚本以退出码 2 结束，就不让它收工", "工具本身", "必须通过的检查，比如类型检查"],
              ["独立审查者", "/code-review，或另开一个会话来审", "没看过编写过程的人", "上线前、合并前"]]),
    LI("**钩子是硬的**：Claude Code 的 Stop 钩子在它每次想结束时跑你的脚本，脚本**以退出码 2 退出**就让它回去继续干，直到检查通过。为防死循环，文档写明：连续拦了**八次**且期间没有任何工具调用，就会放它结束。",
       "**能写成钩子的，就别只靠叮嘱**：文档的原话意思是，如果你不断在说明文件里加强语气而它仍然漏掉，这一条就该放进钩子；反过来，只是偏好的事情别做成钩子。第 8 课会细讲。"),
    CO("note", "已经会用了？无论哪一档，都要证据", "Claude Code 的文档要求向它索要证据：它运行的命令和输出，或截图。只有一句“所有测试都通过了”信息量很少，而读输出比你自己重跑一遍快。对于你没盯着的会话，这也是你唯一的证据。做完界面，还可以让它把应用跑起来亲自看结果，这能发现测试和类型检查漏掉的那类问题。"),
  ]},
  {"h": "让 AI 写出有用的测试", "blocks": [
    P("让 AI 写测试很容易，写出**真能抓住问题**的测试需要一点要求。Claude Code 的常见工作流文档给了一个四步法：先找出没被测试覆盖的函数，再生成测试框架，然后专门补边界情况，最后运行并修好失败的测试。"),
    LI("**说清你要验证的行为**，而不是只说“写点测试”。文档建议请求测试时明确要验证什么。",
       "**跟着项目已有的风格**：它会参照你现有的测试文件，用同样的框架和写法。",
       "**专门要边界情况**：错误条件、边界值、意料之外的输入，这些最容易被漏掉。",
       "**检查测试本身靠不靠谱**（本站建议）：让它故意改坏被测的代码，看测试会不会变红。一个怎么改都通过的测试，等于没有。"),
  ]},
  {"h": "审查：对照需求，跳过风格之争", "blocks": [
    P("最后一道检查是审查，最好由**没看过编写过程的人**来做。Claude Code 的文档说，第二个会话就是你能找到的最简单的独立审查者：一个会话写代码，另一个在没看过编写过程的情况下审，你把发现的问题贴回第一个会话。Codex 有 /review 命令，可以对照主分支审、审还没提交的改动、审某一次提交，或用你自己的审查说明。OpenAI 说，在他们内部，**Codex 会审查 100% 的 PR**。"),
    FIG(type="code", title="一条好的审查指令：对照需求，只报影响正确性的问题", subtitle="示意：思路依据 Claude Code 最佳实践中的示例，文字为本站编写", lang="text",
        code="请审查这次改动，对照 SPEC.md：\n1. 每一条需求是否都实现了？\n2. 需求里列出的边界情况，是否都有测试？\n只报告会影响正确性的问题，跳过代码风格。"),
    P("最后那句“跳过代码风格”不要删。文档的解释很实在：**被要求找问题的审查者总能找到一些**，如果每一条都改，你最后会得到多余的抽象层，和针对不可能发生的情况写的测试。"),
  ]},
  {"h": "练手和自测", "blocks": [
    CO("takeaway", "练手：给你的项目装上一条“必须通过”的检查", "1. 让 AI 给第 2 课的网页搭好测试，告诉你跑全部测试的那一条命令。2. 把这条命令写进项目说明文件（第 7 课细讲）。3. 布置一个小改动，完成标准写“这条命令全部通过”，并要求它贴出运行输出。4. 让它故意改坏一处代码，看测试会不会变红。5. 另开一个会话，用上面的审查指令审一遍。"),
    QZ("为什么 AI 经常在“还差一点”的时候就说做完了？",
       ["模型偷懒", "它在“看起来完成”时停下；没有能运行的检查，这就是它唯一的依据", "上下文窗口不够大"], 1,
       "Claude Code 的文档：给它一个返回通过或失败的检查，它才能自己闭环。"),
    QZ("让 AI 审查代码时，为什么建议加一句“跳过代码风格”？",
       ["风格不重要", "被要求找问题的审查者总能找到一些，全改会带来多余的抽象和无用的测试", "AI 看不懂代码风格"], 1,
       "把审查集中在影响正确性的问题上，才不会被大量无关紧要的建议牵着走。"),
  ]},
 ],
 [claim("Stop 钩子以退出码 2 退出时，AI 会被送回去继续工作", "退出码 2", CC_BP, "如果脚本以退出码 2 退出，就让 Claude 回去继续工作", "退出码 2"),
  claim("连续拦截八次且无工具调用，会放行结束", "八次", CC_BP, "如果该 hook 连续阻止了八次停止且期间没有任何工具调用", "八次"),
  claim("OpenAI 内部 Codex 审查全部 PR", "100% of PRs", CX_BP, "At OpenAI, Codex reviews 100% of PRs.", "100% 的 PR")],
 CC_BP, [CX_BP, CC_WF, GH_BP], "进阶")

# ═══════════════════════════ 第 7 课 ═══════════════════════════
L7 = art("tut-code-agents-md",
 "写代码第 7 课：项目说明书：AGENTS.md、CLAUDE.md 怎么写",
 "每开一个新会话，AI 都像第一天上班的新同事。项目说明书就是你写给它的入职手册：怎么跑测试、哪些坑别踩、怎样算做完。写短、写具体、只写它自己看不出来的。",
 "这一课讲项目说明文件：AGENTS.md、CLAUDE.md、GEMINI.md 和 GitHub 的 copilot-instructions.md。它们会在每次会话开始时自动加载，用来记下你原本每次都要重新交代的事。OpenAI 把 AGENTS.md 称为“写给智能体的开放格式 README”，建议写清目录布局、怎么运行、构建测试和检查的命令、开发约定、禁止事项，以及怎样算完成。Claude Code 建议每个文件控制在 200 行以内、写得具体到能核对，只写它读代码也看不出来的东西。几家工具都能读 AGENTS.md，一个项目用一份就能通用。同一个错犯了两次，就把规则补进去。",
 ["说明文件每次会话自动加载：写下你本来每次都要重新交代的事。",
  "写：怎么跑测试和检查、哪些旧写法别照抄、团队定下的规矩、怎样算完成。",
  "不写：它读代码就能看出来的结构，以及“写好代码”这类空话。",
  "要短、要具体；同一个错犯两次就补一条；几家工具都能读 AGENTS.md。"],
 [
  {"h": "它是什么：写给 AI 的入职手册", "blocks": [
    P("Claude Code 的文档开头就点明：**每个会话都从一个全新的上下文开始。** 上一次你花半小时跟它讲清楚的测试命令、部署流程、那个不能碰的目录，这一次它全都不记得。项目说明文件就是为此而生的：一个放在仓库里的 Markdown 文件，每次会话开始时自动读进去。"),
    P("OpenAI 把 AGENTS.md 形容为**写给智能体的、开放格式的 README**：它自动加载进上下文，是写下“你和团队希望 AI 在这个仓库里怎么干活”的最佳位置。Claude Code 的文档给了一句更好记的判断标准：**把它当作写下“你本来每次都要重新解释的事”的地方。**"),
    CO("prereq", "零基础？先知道这三件事", None, [
     "它就是一个普通的文本文件，放在项目文件夹的最外层，名字叫 AGENTS.md（或 CLAUDE.md 等）。",
     "你不用从零写：几家工具都能用 /init 根据你的项目生成一份初稿，你再删改。",
     "它是“建议”，不是“命令”：AI 会尽量遵守，但不保证。绝对不能违反的规则，第 8 课讲怎么强制。"]),
  ]},
  {"h": "几家工具各叫什么、放在哪", "blocks": [
    FIG(type="table", title="项目说明文件：四家工具对照", subtitle="依据各家官方文档整理（核对于 2026-12-10）；以各家最新文档为准",
        columns=["工具", "文件和位置", "值得知道的细节"],
        rows=[["OpenAI Codex", "AGENTS.md：全局 ~/.codex/、仓库根目录、子目录", "从根目录往下合并，越近越优先；合并后默认上限 32 KiB"],
              ["Claude Code", "CLAUDE.md（个人偏好放 CLAUDE.local.md）：根目录或 .claude/ 下，子目录按需加载", "没有 CLAUDE.md 时直接读 AGENTS.md；可用 @路径 引入其他文件"],
              ["GitHub Copilot", ".github/copilot-instructions.md；按路径生效的 .github/instructions/ 下的文件", "也支持 AGENTS.md（最近的优先），或根目录的 CLAUDE.md、GEMINI.md"],
              ["Gemini CLI", "GEMINI.md：全局 ~/.gemini/、工作区、用到某目录时再加载", "可在设置里加上 AGENTS.md；/memory show 查看实际加载了什么"]]),
    P("注意 Gemini CLI 文档页顶部的一条说明：免费层和 Google One 用户的 Gemini CLI 已在 2026 年 6 月 18 日被 Antigravity CLI 取代。用哪个工具，以你手上的版本为准。"),
    CO("intuition", "一个项目，一份说明，几家通用", "Claude Code 在没有 CLAUDE.md 时会读 AGENTS.md；GitHub Copilot 支持 AGENTS.md；Gemini CLI 可以把 AGENTS.md 加进要读的文件名。所以团队里有人用 Codex、有人用 Claude Code、有人用 Copilot，**写一份 AGENTS.md 就够了**。需要某家特有的设置，再在它自己的文件里用一行引入 AGENTS.md。"),
  ]},
  {"h": "写什么：只写它自己看不出来的", "blocks": [
    P("OpenAI 列出了一份好的 AGENTS.md 应该覆盖的内容；Claude Code 的文档则给了一条筛选标准。两者合起来用："),
    FIG(type="table", title="该写进说明文件的六类内容", subtitle="依据 OpenAI Codex 和 Claude Code 官方文档整理",
        columns=["类别", "写什么", "例子"],
        rows=[["怎么确认工作", "确切的测试、类型检查、lint 命令，怎么只跑一个测试文件", "跑全部测试：npm test"],
              ["怎么运行项目", "安装、启动的命令，需要的环境变量", "集成测试要先设好 DATABASE_URL"],
              ["代码里会误导人的地方", "随处可见但新代码不许照抄的旧写法；看似没用其实在用的目录", "legacy/ 还在用，但别照它的写法"],
              ["仓库里没有的决定", "会上定的规矩、部署流程、哪些改动需要额外审查", "数据库迁移必须单独提 PR"],
              ["约束和禁止事项", "不许做的事", "不要新增生产依赖，先问"],
              ["怎样算完成", "完成标准和验证方法", "测试全过、lint 干净、页面截图对照设计稿"]]),
    P("Claude Code 的筛选标准是两个问题：**它读代码能找到这个吗？它真的会去找吗？** 两个都是“会”，就不用写。比如项目的文件结构，它自己一读就知道，写了反而白占地方。还有一类必写：**任何你已经纠正过它两次的事**。"),
  ]},
  {"h": "怎么写，它才真的照做", "blocks": [
    LI("**写到能核对**：Claude Code 的文档举例：写“用 2 个空格缩进”，别写“代码格式要规范”；写“提交前跑 npm test”，别写“记得测试”；写“接口处理函数放在 src/api/handlers/”，别写“文件要整理好”。",
       "**写短**：Claude Code 建议每个 CLAUDE.md **控制在 200 行以内**，越长越占上下文、越不容易被遵守。只对部分代码有效的规则，挪到按路径加载的规则文件里。OpenAI 的说法是：一份短而准的 AGENTS.md，比一份写满模糊规则的长文件有用。",
       "**有结构**：相关的规则放在同一个标题下，用短条目，别写成大段文字。",
       "**别自相矛盾**：两条规则冲突时，它可能随便挑一条。",
       "**不是这次任务的事别写**：GitHub 给 Copilot 生成说明文件的官方提示词里写着两条限制：**不超过 2 页**，不写针对某个具体任务的内容。"),
    CO("myth", "常见误区：越写越长，越写越凶", "加 IMPORTANT、全大写，往往解决不了问题。Claude Code 的文档说，一条规则总被忽略，要么是文件太长把它淹没了，要么它是一条不允许例外的规则，应该交给工具强制执行（钩子、拒绝规则），而不是靠语气。"),
  ]},
  {"h": "一份示例：记账网页的 AGENTS.md", "blocks": [
    FIG(type="code", title="一份 30 行以内的说明文件就够用", subtitle="示意：本站为第 2 课的记账网页写的示例", lang="markdown",
        code="# 项目：个人记账网页\n\n## 命令\n- 安装：npm install\n- 本地预览：npm run dev（打开 http://localhost:5173）\n- 跑全部测试：npm test\n- 只跑一个文件：npx vitest run tests/stats.test.js\n\n## 约定\n- 所有金额以“分”为单位的整数存储，显示时再除以 100\n- 日期一律用 YYYY-MM-DD 字符串，不用 Date 对象存储\n- 数据只存在浏览器本地（localStorage），不加后端\n\n## 别做的事\n- 不引入新的 UI 框架或组件库\n- 不改 data/sample.json，它是测试用的固定数据\n\n## 怎样算完成\n- npm test 全部通过，贴出输出\n- 改了界面的，附一张截图\n- SPEC.md 里对应的“完成标准”逐条对照过"),
    P("注意它没写什么：没有介绍项目有哪些文件（它自己看得见），没有“写出高质量代码”这类空话，每一条都能被核对。"),
  ]},
  {"h": "让它活起来：生成、修剪、补充、核对", "blocks": [
    FIG(type="steps", title="说明文件的一生", subtitle="示意：依据 Codex、Claude Code、Gemini CLI 官方文档整理",
        steps=[{"name": "生成初稿", "tool": "/init", "desc": "Codex 和 Claude Code 都能用 /init 按你的项目生成一份；它只是起点"},
               {"name": "修剪", "tool": "你来删", "desc": "删掉它读代码就能知道的内容，改成你们团队真实的做法"},
               {"name": "补充", "tool": "犯错两次就补", "desc": "同一个错犯了两次，让它复盘，把教训补成一条规则"},
               {"name": "核对", "tool": "看实际加载了什么", "desc": "Claude Code 用 /context all；Codex 让它总结当前指令；Gemini CLI 用 /memory show"}]),
    LI("**个人偏好别放进团队文件**：Claude Code 用 CLAUDE.local.md 放个人设置，并加进 .gitignore；Codex 的个人默认放在 ~/.codex/AGENTS.md。",
       "**子目录可以有自己的规则**：Codex 会从仓库根目录一路合并到当前目录，越近越优先；某个服务有特别的测试命令，就在那个目录里放一份。",
       "**文件太大就拆**：Claude Code 和 Gemini CLI 都支持用 @路径 引入其他文件；但 Claude Code 的文档提醒，引入的文件会一起加载，**拆分不会减少上下文占用**。真正减负的办法是按路径加载的规则，只在用到那部分代码时才读。"),
  ]},
  {"h": "练手和自测", "blocks": [
    CO("takeaway", "练手：给你的项目写一份 AGENTS.md，并验证它生效", "1. 在项目里用 /init 生成初稿（或者让 AI 按本课的六类内容起草）。2. 逐条用“它读代码能找到吗？它会去找吗？”筛一遍，删到 30 行以内。3. 开一个新会话，让它复述当前加载的项目规则，看是否完整。4. 布置一个小任务，观察它有没有主动跑你写的测试命令。5. 之后每当它同一个错犯第二次，就补一条。"),
    QZ("下面哪一条最适合写进项目说明文件？",
       ["“这个项目有 src、tests、docs 三个文件夹”", "“只跑一个测试文件：npx vitest run 路径”", "“请写出优雅、高质量的代码”"], 1,
       "文件结构它自己读得到，“高质量”无法核对；具体的命令它看不出来、又每次都要用，最该写。"),
    QZ("团队里有人用 Codex，有人用 Claude Code，有人用 Copilot。说明文件怎么放最省事？",
       ["每个工具各写一份，内容各不相同", "写一份 AGENTS.md，需要时在各家自己的文件里引入它", "不写说明文件，每次在对话里讲"], 1,
       "Codex 读 AGENTS.md；Claude Code 在没有 CLAUDE.md 时读它；Copilot 支持它；Gemini CLI 可以配置去读它。"),
  ]},
 ],
 [claim("Codex 合并说明文件的默认上限是 32 KiB", "32 KiB", CX_AGENTS, "project_doc_max_bytes (32 KiB by default)", "32 KiB"),
  claim("Claude Code 建议每个 CLAUDE.md 控制在 200 行以内", "200 lines", CC_MEM, "target under 200 lines per CLAUDE.md file", "200 行"),
  claim("GitHub 生成说明文件的提示词要求不超过 2 页", "2 pages", GH_CI, "Instructions must be no longer than 2 pages.", "2 页"),
  claim("免费层和 Google One 用户的 Gemini CLI 已于 2026 年 6 月 18 日被 Antigravity CLI 取代", "June 18th, 2026", GEM, "Gemini CLI was replaced by Antigravity CLI on June 18th, 2026", "2026 年 6 月 18 日")],
 CX_AGENTS, [CX_BP, CC_MEM, CC_BP, GH_CI, GEM], "进阶")

for a in (L5, L6, L7):
    json.dump(a, open(os.path.join(ROOT, "content/articles", a["slug"] + ".json"), "w"), ensure_ascii=False, indent=2)
    print("ok", a["slug"], len(a["title"]), len(a["summary"]), len(a["ai_summary"].replace(" ", "")))
