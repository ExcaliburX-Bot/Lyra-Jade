"""教程系列「上线和分享：把做好的东西放到网上」六课（learn: coding 的第二条主线）。
依据 MDN、GitHub Docs、Cloudflare Docs、Vite 和 Next.js 的官方文档重写；原文摘录见 ship_sources.py（存档在 data 分支）。
示例的文件夹、域名、命令和提示词都是本站写的示意。用法：python3 tools/tutorial/mk_ship.py"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "paper"))
from helpers import P, LI, CO, QZ, FIG  # noqa: E402

MDN_LOCAL = "https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/set_up_a_local_testing_server"
GHP_LIM = "https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits"
GHP_NEW = "https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site"
GHP_404 = "https://docs.github.com/en/pages/getting-started-with-github-pages/troubleshooting-404-errors-for-github-pages-sites"
GHP_DOM = "https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site"
GHP_TLS = "https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https"
CF_DU = "https://developers.cloudflare.com/pages/get-started/direct-upload/"
CF_LIM = "https://developers.cloudflare.com/pages/platform/limits/"
CF_RB = "https://developers.cloudflare.com/pages/configuration/rollbacks/"
MDN_DOM = "https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name"
MDN_DNS = "https://developer.mozilla.org/en-US/docs/Glossary/DNS"
GIT = "https://docs.github.com/en/get-started/using-git/about-git"
REVERT = "https://docs.github.com/en/desktop/managing-commits/reverting-a-commit-in-github-desktop"
IGNORE = "https://docs.github.com/en/get-started/git-basics/ignoring-files"
VITE = "https://vite.dev/guide/env-and-mode"
NEXT = "https://nextjs.org/docs/pages/guides/environment-variables"
PUSHP = "https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection"
PUSHU = "https://docs.github.com/en/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/push-protection-for-users"
RMSEC = "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository"
DT_OPEN = "https://developer.chrome.com/docs/devtools/open"
DT_CON = "https://developer.chrome.com/docs/devtools/console"

SRC = {
 MDN_LOCAL: ("How do you set up a local testing server?", "MDN", "2026-11-02"),
 GIT: ("About Git", "GitHub Docs", "2026-12-16"),
 GHP_NEW: ("Creating a GitHub Pages site", "GitHub Docs", "2026-12-16"),
 GHP_DOM: ("Managing a custom domain for your GitHub Pages site", "GitHub Docs", "2026-12-16"),
 VITE: ("Env Variables and Modes", "Vite", "2026-12-16"),
 DT_OPEN: ("Open Chrome DevTools", "Chrome for Developers", "2026-12-16"),
}
LBL = {
 MDN_LOCAL: "MDN：How do you set up a local testing server?", GHP_LIM: "GitHub Docs：GitHub Pages limits",
 GHP_NEW: "GitHub Docs：Creating a GitHub Pages site", GHP_404: "GitHub Docs：Troubleshooting 404 errors for GitHub Pages sites",
 GHP_DOM: "GitHub Docs：Managing a custom domain for your GitHub Pages site", GHP_TLS: "GitHub Docs：Securing your GitHub Pages site with HTTPS",
 CF_DU: "Cloudflare Docs：Pages Direct Upload", CF_LIM: "Cloudflare Docs：Pages Limits", CF_RB: "Cloudflare Docs：Pages Rollbacks",
 MDN_DOM: "MDN：What is a Domain Name?", MDN_DNS: "MDN 术语表：DNS", GIT: "GitHub Docs：About Git",
 REVERT: "GitHub Docs：Reverting a commit in GitHub Desktop", IGNORE: "GitHub Docs：Ignoring files",
 VITE: "Vite：Env Variables and Modes", NEXT: "Next.js：How to use environment variables",
 PUSHP: "GitHub Docs：Push protection", PUSHU: "GitHub Docs：Managing push protection for users",
 RMSEC: "GitHub Docs：Removing sensitive data from a repository", DT_OPEN: "Chrome for Developers：Open Chrome DevTools",
 DT_CON: "Chrome for Developers：Console overview",
}
NOTE = "课里的文件夹、域名（example.com）、命令和提示词都是本站写的示意，换成你自己的项目即可。各平台的按钮位置和限制会变，以官方文档为准（本课核对于 2026-12-16）。本课不涉及在中国大陆服务器上建站的备案等要求，需要时以服务商和主管部门的说明为准。"
SAY_T = "本站按这一课写的示例，省略号处换成你的内容"

def C(text, value, url, quote, as_written=None):
    c = {"text": text, "value": value, "source_url": url, "quote": quote}
    if as_written: c["as_written"] = as_written
    return c
def PL(b, title, text):
    b["plain"] = {"title": title, "text": text}; return b
def SAY(items): return {"h": "卡住时：直接发给 AI 的几句话", "blocks": [{"say": {"title": SAY_T, "items": [{"when": w, "text": t} for w, t in items]}}]}
def PRACTICE(title, text, quizzes): return {"h": "练手和自测", "blocks": [CO("takeaway", title, text), *quizzes]}

def art(n, slug, title, summary, ai, brief, sections, claims, main, more, level, mins):
    t, pub, d = SRC[main]
    return {"slug": slug, "category": "tutorial", "publisher": "MDN · GitHub · Cloudflare", "date": "2026-12-16",
            "title": title, "summary": summary, "ai_summary": ai, "brief": brief, "readMinutes": mins,
            "tutorial": {"series": "ai-ship", "level": level}, "sections": sections,
            "sources": {"main": {"title": t, "publisher": pub, "date": d, "url": main}, "more": [{"label": LBL[u], "url": u} for u in more], "note": NOTE},
            "claims": claims, "status": "published", "verified": False, "pipeline": {"tier": "official", "writer": "教程"}}

L = []
# ---------------------------------------------------------------- 第 1 课
L.append(art(1, "tut-ship-local", "上线第 1 课：我这儿能打开，别人为什么打不开",
 "双击打开的网页只在你自己的电脑上。分清 file://、localhost 和真正的网址，学会用本地服务器预览，并在上线前把要发布的文件夹整理好。",
 "很多人用 AI 做出网页后，把地址发给朋友，对方却打不开。原因是 file:// 和 localhost 开头的地址都指向你自己的电脑。本课依据 MDN 的说明，讲清三种地址分别在哪、为什么有些网页双击打开会出错、怎样用一行命令开一个本地服务器预览，以及上线前要把入口文件和素材整理成一个文件夹。",
 ["地址栏以 file:// 开头，文件就在你的硬盘上；localhost 也只指你自己这台电脑。别人要打开，文件得放到联网的服务器上。",
  "有些网页双击打开会坏：发网络请求、引用别的文件时，浏览器会按安全规则拦下。用本地服务器预览，才接近上线后的样子。",
  "上线前先整理出“一个文件夹”：入口文件叫 index.html，用到的图片、样式、脚本都在里面，用相对路径引用。"],
 [
 {"h": "三种地址，指向三个地方", "blocks": [
  P("你让 AI 做了一个网页，双击打开，一切正常。把地址栏里的链接复制给朋友，对方却说打不开。问题不在网页，而在**地址指向哪里**。"),
  PL(P("MDN 的说法很直接：地址以 `file://` 开头，后面跟着你硬盘上的路径，文件就在你自己的电脑上；`localhost` 或 `127.0.0.1` 也一样，指的是本机。只有放到联网服务器上的文件，地址才是 `https://` 开头、别人也能打开的网址。"),
     "localhost 是什么", "localhost 的意思是“这台电脑自己”。就像家里人说“咱家”，家里每个人都知道指哪儿；但你把“咱家”两个字发给朋友，他找不到你家。"),
  FIG(type="table", title="三种地址，谁能打开", subtitle="依据 MDN 的说明整理；例子里的文件名和用户名是示意",
      columns=["地址长什么样", "文件在哪", "谁能打开"],
      rows=[["file:///Users/me/site/index.html", "你电脑的硬盘上", "只有你，在这台电脑上"],
            ["http://localhost:8000", "你电脑上跑着的一个小服务器", "只有你，在这台电脑上"],
            ["https://me.github.io/site/", "网上的服务器", "任何人"]]),
 ]},
 {"h": "为什么有些网页双击打开会坏", "blocks": [
  P("就算只给自己看，双击打开也不总是靠谱。MDN 列了三种最常见的情况："),
  LI("**网页要发网络请求。** 比如去读一个数据文件、调一个接口。Chrome 等浏览器出于安全限制，不会让从本地文件打开的网页发这类请求。",
     "**网页需要服务器端语言。** PHP、Python 这类代码要有专门的服务器来运行，浏览器自己跑不了。",
     "**网页引用了别的本地文件。** 浏览器常把 `file://` 之间的引用当作“跨来源”请求，可能报 CORS 错误。"),
  P("所以 AI 做出来的网页一旦有“读取数据”“加载另一个文件”这类功能，双击打开时出错很正常，不代表代码有问题。正确的做法是像上线后那样，让一个服务器把文件发给浏览器。"),
  CO("intuition", "AI 工具常常已经帮你开了服务器", "如果你的项目用了 Vite、Next.js 这类框架，AI 通常会运行一个“开发服务器”，再给你一个 localhost 开头的地址。MDN 也提到，框架一般自带开发服务器。它很方便，但同样只在你自己的电脑上能打开。"),
 ]},
 {"h": "照着做：开一个本地服务器预览", "blocks": [
  P("只有 HTML、CSS、JavaScript 的网页，用电脑上自带或常见的工具一行命令就能预览。下面用 MDN 介绍的 Python 方法；没装 Python，也可以直接让 AI 帮你开一个。"),
  FIG(type="steps", title="五分钟开一个本地服务器", subtitle="示意：命令依据 MDN；文件夹名是示例",
      steps=[{"name": "打开终端，进到网页所在的文件夹", "desc": "用 cd 命令进到放 index.html 的那个文件夹。不会就让 AI 告诉你具体命令。"},
             {"name": "运行一行命令", "tool": "Python 3", "desc": "macOS 和 Linux：python3 -m http.server；Windows：py -3 -m http.server。"},
             {"name": "在浏览器打开 localhost:8000", "desc": "默认端口是 8000，会自动打开文件夹里的 index.html；没有 index.html 就会列出文件让你挑。"},
             {"name": "端口被占用就换一个", "desc": "比如 python3 -m http.server 7800，然后打开 localhost:7800。"},
             {"name": "用完关掉", "desc": "回到终端按 Ctrl+C 停止。改了文件刷新浏览器就能看到，不用重开。"}]),
  FIG(type="code", title="预览命令", subtitle="示意：依据 MDN 的说明", lang="bash",
      code="cd ~/my-site            # 进到放 index.html 的文件夹（换成你的路径）\npython3 -m http.server  # Windows 用：py -3 -m http.server\n# 然后在浏览器打开 http://localhost:8000"),
 ]},
 {"h": "上线前，把东西整理成“一个文件夹”", "blocks": [
  P("后面几课不管用哪个平台上线，交出去的都是一个文件夹。现在就把它整理好，能省掉上线后一半的麻烦："),
  LI("**入口文件叫 `index.html`，全小写。** 服务器打开网址时默认找它。",
     "**用到的东西都在这个文件夹里。** 图片、样式、脚本、字体，一个都不能留在文件夹外面。",
     "**用相对路径引用。** 写 `images/logo.png`，不要写 `C:/Users/me/Desktop/logo.png` 这种只在你电脑上存在的路径。",
     "**用了框架的，上线的是“构建出来的文件夹”。** 让 AI 运行构建命令，它会生成一个专门用来发布的文件夹（常见名字是 dist、build 或 out），上线的是这个，不是源码文件夹。"),
  FIG(type="code", title="一个可以直接上线的文件夹", subtitle="示意：文件名是示例", lang="text",
      code="my-site/\n├── index.html        ← 入口，必须叫这个名字\n├── about.html\n├── style.css\n├── app.js\n└── images/\n    └── logo.png      ← 在 index.html 里写 images/logo.png"),
 ]},
 {"h": "常见坑", "blocks": [LI(
  "**把 localhost 链接发给别人。** 那是你家的门牌，别人那里指向的是他自己的电脑。",
  "**图片路径写成了你电脑上的完整路径。** 在你这儿能显示，换台电脑全是裂图。让 AI 把所有路径改成相对路径。",
  "**文件名大小写不一致。** 你电脑上 `Logo.PNG` 和 `logo.png` 可能被当成同一个文件，网上的服务器多半会区分大小写。",
  "**只交了 index.html，没带 images 文件夹。** 上线前在一个干净的文件夹里预览一遍，缺什么一眼就能看出来。")]},
 SAY([("想在本地预览，但不会开服务器", "请在这个项目文件夹里开一个本地服务器，让我能在浏览器里预览 index.html。告诉我要打开的地址，以及用完怎么关掉。"),
      ("准备上线，想检查文件夹", "我准备把这个网页发布到网上。请检查：入口文件是不是叫 index.html；所有图片、样式、脚本是不是都在这个文件夹里；有没有用到只在我电脑上存在的绝对路径。列出问题再改。"),
      ("用了框架，不知道该上传哪个文件夹", "这个项目要发布成静态网页。请运行构建命令，告诉我生成的是哪个文件夹，并在本地用服务器预览一遍构建结果。")]),
 PRACTICE("练手：让朋友在他的手机上打开你的网页之前",
  "拿你用 AI 做过的一个网页：先双击打开，看看地址栏是什么开头；再用本课的命令开一个本地服务器预览，对比两种方式有没有区别。然后按“一个文件夹”的四条整理好，在一个新文件夹里预览确认没有裂图。下一课把它存进 Git。",
  [QZ("朋友打不开你发的 http://localhost:8000 链接，最可能的原因是？", ["朋友的网速太慢", "localhost 指的是“这台电脑自己”，在朋友那里指向他自己的电脑", "端口号 8000 被他的防火墙拦了"], 1, "localhost 永远指本机。你电脑上的服务器只有你能访问，要让别人打开，得把文件放到联网的服务器上。"),
   QZ("网页里有“读取 data.json 显示列表”的功能，双击打开时列表一直是空的。最先该做什么？", ["重写读取数据的代码", "用本地服务器打开再试", "把 data.json 改名"], 1, "按 MDN 的说明，从本地文件打开时，浏览器会拦下网络请求和对其他文件的引用。先用本地服务器打开，排除这个原因，再看代码。")]),
 ],
 [C("用 Python 开本地服务器时默认端口是 8000", "localhost:8000", MDN_LOCAL, "this hosts all files in the current directory on localhost:8000"),
  C("端口被占用可以换成 7800", "7800", MDN_LOCAL, "python3 -m http.server 7800")],
 MDN_LOCAL, [MDN_LOCAL], "入门", 9))

# ---------------------------------------------------------------- 第 2 课
L.append(art(2, "tut-ship-git", "上线第 2 课：用 Git 和 GitHub 把每一版存好",
 "改坏了能退回去，才敢放手让 AI 改。弄懂仓库、提交、推送，让 AI 帮你建好仓库，学会用“撤销提交”退掉坏的一版，并用 .gitignore 挡住不该上传的文件。",
 "让 AI 改网页很快，但它也可能一次改坏好几处。本课依据 GitHub 的官方文档，用不写代码的人也能懂的方式讲清 Git 和 GitHub：仓库、提交、推送分别是什么；怎样让 AI 帮你初始化仓库并推到 GitHub；提交说明怎么写；改坏了怎样用撤销提交退回去，而且旧记录还在；以及怎样用 .gitignore 从一开始就挡住密钥等不该上传的文件。",
 ["Git 记下项目的每一版，之前任何一版都能找回来；GitHub 是放在网上的那一份，也是下一课上线的起点。",
  "每做完一小步就提交一次，说明写清楚这一步做了什么。改坏了，就“撤销那次提交”：会新增一次提交把改动退掉，原来的记录还留着。",
  "密钥、本地配置这类文件写进 .gitignore，一开始就别让它们进仓库。"],
 [
 {"h": "为什么上线前要先学 Git", "blocks": [
  P("用 AI 做东西，最怕的是“刚才还好好的”。它改一个按钮，顺手把导航栏也改坏了，你又说不清它改了哪里。GitHub 的文档这样描述版本控制：它记录项目的修改历史，**之前任何一个版本都能随时找回来**。"),
  PL(P("Git 就是最常用的版本控制工具，GitHub 是存放 Git 仓库的网站。下一课的 GitHub Pages，就是直接从 GitHub 上的仓库发布网站。所以这一课的东西，上线时立刻用得上。"),
     "提交就是存档", "玩游戏打 Boss 前先存个档，打输了读档重来。Git 的“提交”就是存档：每存一次都会留下记录，想回到哪一次都可以。不同的是，Git 会记清每次存档改了哪些地方。"),
  FIG(type="table", title="上线前要懂的五个词", subtitle="依据 GitHub Docs 整理；比喻是本站写的",
      columns=["词", "是什么", "打个比方"],
      rows=[["仓库（repository）", "项目的全部文件，加上每个文件的修改历史", "一个带完整存档记录的文件夹"],
            ["提交（commit）", "某一时刻的快照，附一句说明", "一次存档"],
            ["推送（push）", "把本地的提交传到 GitHub 上", "把存档同步到云端"],
            ["分支（branch）", "从某一版岔出去的另一条开发线", "另开一个存档位，试新玩法"],
            ["撤销提交（revert）", "新增一次提交，把某次提交的改动退掉", "读档，但读档这件事也记在案"]]),
 ]},
 {"h": "照着做：让 AI 帮你建好仓库", "blocks": [
  P("这些命令你不用背。下面每一步都可以直接让 AI 来做，你负责看懂它在干什么、在需要的时候登录授权。"),
  FIG(type="steps", title="从文件夹到 GitHub 上的仓库", subtitle="示意：具体按钮和命令以 GitHub 最新文档为准",
      steps=[{"name": "初始化", "tool": "git init", "desc": "在项目文件夹里建一个 Git 仓库。Git 会加一个隐藏的子文件夹来记录历史。"},
             {"name": "先写 .gitignore", "desc": "在第一次提交前，把不该上传的文件写进去（见本课最后一节）。"},
             {"name": "第一次提交", "desc": "把现在的所有文件存成第一个版本，说明写“第一版：……”。"},
             {"name": "在 GitHub 上新建一个空仓库", "desc": "在 GitHub 网页上点 New repository。选公开还是私有，下一课和第 5 课会讲到。"},
             {"name": "关联并推送", "desc": "让 AI 把本地仓库关联到 GitHub，然后推送。第一次推送要你登录授权：密码和令牌你自己在浏览器或系统弹窗里输入，不要贴进聊天框。"}]),
  CO("intuition", "不想碰命令行？", "GitHub 有一个叫 GitHub Desktop 的图形界面程序，提交、推送、撤销都能点按钮完成。本课后面讲撤销时，就用它来演示。"),
 ]},
 {"h": "一步一提交，说明写人话", "blocks": [
  P("提交太少，退回去时会连好的改动一起丢掉；说明写成“update”“改了点东西”，过一周你自己都看不懂。好的习惯是：**AI 每做完一个能独立验收的小功能，就提交一次，说明写清楚这一步做了什么。**"),
  FIG(type="table", title="提交说明：反例和正例", subtitle="示意：本站写的例子",
      columns=["不好的说明", "好的说明"],
      rows=[["update", "首页加上联系方式表单"],
            ["fix", "修好手机上导航菜单点不开的问题"],
            ["改了很多", "把所有图片路径改成相对路径，方便上线"]]),
  P("这件事也可以交给 AI：让它每次提交前先用一句话总结这次改动，再用这句话做说明。"),
 ]},
 {"h": "改坏了：撤销提交，而不是删掉重来", "blocks": [
  P("GitHub 的文档讲了撤销提交的两个要点：**撤销本身也是一次新的提交，原来那次提交还留在历史里**；要撤销好几次提交时，最好**从最新的往旧的依次撤销**，顺序乱了可能出现冲突。"),
  P("这意味着撤销是安全的：你随时还能看到当初改了什么，后悔了还能再改回来。用 GitHub Desktop 的话，在左侧栏点 History，右键点要撤销的那次提交，选 Revert Changes in Commit。让 AI 做的话，明确告诉它用撤销提交（git revert），不要改写历史。"),
  CO("myth", "别让 AI 随手“重置”或“强制推送”", "有些命令（比如 git reset --hard、git push --force）会直接抹掉提交记录，抹掉的东西很难找回。除非你清楚自己在做什么，否则看到 AI 要执行这类命令，先让它停下来，说明为什么要这么做。"),
 ]},
 {"h": ".gitignore：一开始就挡住不该上传的文件", "blocks": [
  P("在仓库最上层放一个叫 `.gitignore` 的文件，写上要忽略的文件和文件夹，Git 提交时就会跳过它们。GitHub 还在 github/gitignore 仓库里整理了各种语言和环境的推荐模板，可以让 AI 照着挑一个。"),
  FIG(type="code", title="一个够用的起步 .gitignore", subtitle="示意：按你的项目增减", lang="text",
      code="# 密钥和本地配置：绝不上传（第 5 课细讲）\n.env\n.env.local\n*.local\n\n# 依赖和构建产物：可以重新生成，不用上传\nnode_modules/\n\n# 系统自动生成的杂物\n.DS_Store\nThumbs.db"),
  CO("note", "已经提交过的文件，加进去也没用", "GitHub 的文档提醒：如果一个文件已经提交进仓库，要先让 Git 停止跟踪它，再加忽略规则才有效。所以 .gitignore 最好在第一次提交前就写好。万一密钥已经提交了，看第 5 课的处理顺序。"),
 ]},
 {"h": "常见坑", "blocks": [LI(
  "**攒了一整天才提交一次。** 中间哪一步改坏了，就只能连好的改动一起退回去。",
  "**提交说明全是 update。** 想退回“加表单之前”那一版时，根本找不到是哪一次。",
  "**先提交，后想起写 .gitignore。** 密钥已经进了历史记录，删文件也删不掉。",
  "**把 GitHub 的密码或令牌贴给 AI。** 登录授权你自己来，AI 只需要知道“已经登录好了”。")]},
 SAY([("项目还没有 Git", "请在这个项目文件夹里初始化 Git 仓库。先帮我写好 .gitignore（至少忽略 .env、*.local、node_modules），确认无误后再做第一次提交，说明写“第一版”。"),
      ("做完一个小功能", "这个功能我验收过了。请先用一句话总结这次改动，再用这句话做说明提交一次，然后推送到 GitHub。"),
      ("刚才那次改动改坏了", "上一次提交把……改坏了。请用 git revert 撤销那一次提交，不要用 reset 或强制推送。撤销后告诉我现在的状态，并在本地预览确认恢复正常。")]),
 PRACTICE("练手：存档、改坏、读档",
  "用上一课整理好的网页：初始化仓库、写好 .gitignore、做第一次提交并推送到 GitHub。然后故意让 AI 改一处（比如换个标题颜色）并提交；再撤销这次提交，在 GitHub 的提交记录里看看：改动没了，但两次提交都还在。",
  [QZ("按 GitHub 文档，撤销（revert）一次提交之后，原来那次提交会怎样？", ["被彻底删除", "还留在历史里，撤销本身是一次新的提交", "变成一个新分支"], 1, "撤销不会抹掉历史，而是新增一次提交把改动退掉。所以它是安全的，之后还能查到、还能改回来。"),
   QZ("你发现 .env 文件已经提交进仓库了。只在 .gitignore 里加一行 .env 能解决吗？", ["能，下次提交就会自动删掉", "不能，已经提交的文件要先停止跟踪；而且密钥已在历史里，要按第 5 课先作废密钥", "能，GitHub 会自动帮你隐藏"], 1, "GitHub 文档说明，已经提交的文件要先停止跟踪，忽略规则才有效。密钥已经进了历史，最要紧的是先去服务商那里作废、换新。")]),
 ],
 [C("撤销多次提交时，建议从最新的往旧的撤销", "newest to oldest", REVERT, "it's best to revert in order from newest to oldest")],
 GIT, [GIT, REVERT, IGNORE], "入门", 11))

# ---------------------------------------------------------------- 第 3 课
L.append(art(3, "tut-ship-pages", "上线第 3 课：用 GitHub Pages 把网页放到网上",
 "静态网页最省事的上线方式：仓库里有 index.html，在设置里打开 Pages，几分钟后就有一个人人能打开的网址。讲清步骤、限制、常见的 404，以及什么时候该换平台。",
 "这一课把前两课整理好的网页真正放到网上。依据 GitHub 和 Cloudflare 的官方文档，先分清哪些项目能当静态网页直接发布、哪些需要后端；再一步步在 GitHub Pages 上发布，等待几分钟后得到公开网址；然后讲清它的限制：站点不超过 1 GB、每月带宽软上限 100 GB、不能当网店或收密码；最后列出打开是 404 时要查的地方，以及 Cloudflare Pages 拖拽上传这种替代做法。",
 ["GitHub Pages 把仓库里的 HTML、CSS、JavaScript 直接发布成网站。免费账号的仓库要设为公开。",
  "步骤：确认入口文件 index.html → Settings → Pages 选发布来源 → 等几分钟 → 点 Visit site。推送改动后，最多可能要 10 分钟才能在网上看到。",
  "它只放静态文件：没有后端，不能当网店，不能收密码和银行卡号；发布的站点不超过 1 GB，每月带宽软上限 100 GB。"],
 [
 {"h": "先判断：你的项目能直接放吗", "blocks": [
  P("GitHub Pages 是一个**静态网站托管**服务：它把仓库里的 HTML、CSS、JavaScript 文件原样发给访问者，最多先跑一遍构建。它不会替你运行后端程序，也没有数据库。"),
  PL(P("所以上线前先看看你的项目属于哪一类。左边这些直接放就行；右边这些需要一个能运行代码、能保管密钥的后端，只靠静态托管不够，第 5 课会讲为什么。"),
     "静态网页是什么", "静态网页像一本印好的小册子：服务器只负责把册子递给你，册子里写什么在印刷时就定了。要“根据你是谁显示不同内容”“把你填的东西存起来”，就得有人在后台现场处理，那就是后端。"),
  FIG(type="compare", title="能直接放，还是需要后端", subtitle="示意：本站按常见项目归类",
      left={"label": "静态托管就够", "items": ["个人主页、作品集", "活动页、介绍页", "计算器、小游戏这类只在浏览器里跑的小工具", "文档、博客（预先生成好的页面）"]},
      right={"label": "需要后端", "items": ["登录注册、用户账号", "把用户填的数据存起来", "调用需要密钥的 AI 接口", "收款、下单"]}),
 ]},
 {"h": "照着做：五步上线", "blocks": [
  FIG(type="steps", title="在 GitHub Pages 上发布网页", subtitle="示意：依据 GitHub Docs，按钮名称以最新界面为准",
      steps=[{"name": "确认入口文件", "desc": "仓库里要有 index.html（也可以是 index.md 或 README.md），放在你要发布的位置的最上层。"},
             {"name": "确认仓库是公开的", "desc": "用免费账号时，仓库必须是公开的；付费方案可以从私有仓库发布，但发布出来的网站依然对所有人公开。"},
             {"name": "打开 Pages 设置", "tool": "Settings → Pages", "desc": "在仓库页面点 Settings，再在侧栏的“Code, planning, and automation”里点 Pages。"},
             {"name": "选发布来源", "desc": "最简单的是选一个分支（比如 main）和文件夹（根目录或 /docs）。用了需要构建的框架，就选 GitHub Actions，让 AI 帮你配好工作流。"},
             {"name": "等一会儿，点 Visit site", "desc": "发布完成后，Pages 设置页会出现 Visit site 按钮。之后每次推送改动，最多可能要 10 分钟才能在网上看到。"}]),
  P("网址一般是“用户名.github.io/仓库名”这种样子。把它发到手机上打开试试：这是你第一个真正在网上的作品。"),
 ]},
 {"h": "这些限制要提前知道", "blocks": [
  FIG(type="table", title="GitHub Pages 的主要限制", subtitle="依据 GitHub Docs（核对于 2026-12-16），以最新文档为准",
      columns=["项目", "规定"],
      rows=[["仓库大小", "建议不超过 1 GB"], ["发布出来的站点", "不超过 1 GB"], ["带宽", "软上限每月 100 GB"],
            ["构建次数", "软上限每小时 10 次；用自定义 GitHub Actions 工作流发布时不受这条限制"],
            ["用途", "不能当免费主机跑网店、电商或 SaaS；不能用来传送密码、信用卡号这类敏感信息"],
            ["可见范围", "发布出来的网站对所有人公开，即使仓库是私有的"]]),
  CO("note", "“软上限”是什么意思", "软上限不是一超就封，而是超出太多、太频繁时，GitHub 可能会限速或联系你。个人主页和小工具一般远远用不到。"),
 ]},
 {"h": "打开是 404？先查这几处", "blocks": [LI(
  "**入口文件名不对。** 必须是 `index.html`，大小写敏感：`Index.html`、`index.HTML` 都不行。",
  "**入口文件不在发布位置的最上层。** 比如发布来源选的是 main 分支的 /docs 文件夹，index.html 就必须在 /docs 里面，而不是在 /docs/site 里面。",
  "**还没发布完。** 刚推送完就刷新，看到的可能还是旧的。去仓库的 Actions 页面看部署有没有跑完、有没有报错。",
  "**网页里的链接和图片路径不对。** 页面打开了但样式全丢，多半是路径问题，第 6 课教你用开发者工具查。")]},
 {"h": "什么时候换别的平台", "blocks": [
  P("GitHub Pages 适合“代码已经在 GitHub 上”的情况。同类平台还有不少，比如 Cloudflare Pages、Netlify、Vercel，大多也有免费额度。挑一个先跑通，别同时折腾好几个。"),
  P("以 Cloudflare Pages 为例，它的“直接上传”方式可以把整个文件夹或一个 zip 压缩包拖进网页上线，不需要 Git。但要注意两点：选了直接上传，以后不能改成连接 Git 自动部署，只能新建项目；免费方案每个站最多 20,000 个文件，单个文件不超过 25 MiB。另外，Cloudflare 的文档现在建议新的静态网站优先用它的 Workers 静态资源功能。"),
  CO("intuition", "怎么选", "已经按第 2 课把代码放在 GitHub 上了，就用 GitHub Pages：推送即发布，历史和撤销都在一起。只想把一个文件夹临时放上网给人看一眼，拖拽上传更快。需要后端的项目，要选能跑服务器代码或云函数的平台。"),
 ]},
 {"h": "常见坑", "blocks": [LI(
  "**仓库是私有的，就以为网站也是私有的。** Pages 发布出来的网站对所有人公开。不想公开的内容，别放进发布的文件夹。",
  "**刚改完就说“没生效”。** 推送后最多可能要等 10 分钟，先看部署记录。",
  "**把需要后端的项目硬塞进静态托管。** 比如把 AI 接口的密钥写进网页让它“直接调用”，这会把密钥公开给所有人（第 5 课）。",
  "**拿它做网店收款。** 这违反 GitHub Pages 的使用规定。")]},
 SAY([("准备用 GitHub Pages 上线", "我要用 GitHub Pages 发布这个项目。请检查：入口文件 index.html 是否在发布位置的最上层、文件名大小写是否正确、所有路径是不是相对路径。如果项目需要构建，帮我配好用 GitHub Actions 发布的工作流，并告诉我在 Pages 设置里该怎么选。"),
      ("上线后打开是 404", "GitHub Pages 上的网站打开是 404。仓库是……，发布来源是……。请按这几项逐一检查：入口文件名和大小写、入口文件是否在发布位置的最上层、最近一次部署是否成功。先说你的判断，再改。"),
      ("不确定项目能不能用静态托管", "请判断这个项目能不能作为静态网页发布：有没有登录、数据库、需要密钥的接口调用这类必须在服务器上跑的功能？列出来，并说明每一项如果要上线需要什么。")]),
 PRACTICE("练手：拿到你的第一个公开网址",
  "把前两课的网页按五步发布到 GitHub Pages，拿到网址后在手机上打开。然后改一处文字、提交并推送，记下从推送到网上能看到用了多久。最后检查一遍：仓库和发布的文件夹里，有没有不想让别人看到的东西？",
  [QZ("你用免费账号把网站发布在 GitHub Pages 上，下面哪个说法对？", ["可以把仓库设为私有，网站就只有自己能看", "仓库必须公开，发布出来的网站所有人都能访问", "网站可以拿来收款"], 1, "按 GitHub 文档，免费账号的仓库必须公开；而且即使在付费方案里用私有仓库发布，网站本身也对所有人公开。Pages 不能用作网店。"),
   QZ("网站打开是 404，仓库里的入口文件名是 Index.html。问题出在哪？", ["文件名大小写敏感，必须是 index.html", "要等 24 小时才能生效", "GitHub Pages 不支持 HTML"], 0, "GitHub 的 404 排查文档专门写了：入口文件名大小写敏感，Index.html 不行。")]),
 ],
 [C("推送后最多可能要 10 分钟才能在网上看到", "10 minutes", GHP_NEW, "It can take up to 10 minutes for changes to your site to publish", "10 分钟"),
  C("发布的站点不超过 1 GB", "1 GB", GHP_LIM, "Published GitHub Pages sites may be no larger than 1 GB."),
  C("带宽软上限每月 100 GB", "100 GB", GHP_LIM, "soft bandwidth limit of 100 GB per month"),
  C("构建软上限每小时 10 次", "10 builds per hour", GHP_LIM, "soft limit of 10 builds per hour", "每小时 10 次"),
  C("Cloudflare Pages 免费方案每个站最多 20,000 个文件", "20,000 files", CF_LIM, "can contain up to 20,000 files on the Free plan", "20,000 个文件"),
  C("单个文件不超过 25 MiB", "25 MiB", CF_LIM, "The maximum file size for a single Cloudflare Pages site asset is 25 MiB.")],
 GHP_NEW, [GHP_NEW, GHP_LIM, GHP_404, CF_DU, CF_LIM], "入门", 12))

# ---------------------------------------------------------------- 第 4 课
L.append(art(4, "tut-ship-domain", "上线第 4 课：换成自己的域名，弄懂 DNS 和 HTTPS",
 "github.io 的地址能用，但不好记。买一个域名，先在 GitHub 里填好，再去域名服务商加记录，最后打开强制 HTTPS。讲清每一步在干什么、为什么要等。",
 "这一课把 GitHub Pages 上的网站换成你自己的域名。依据 MDN 和 GitHub 的官方文档，先用打电话查号码的比喻讲清域名、DNS 和 IP 地址的关系；再按正确顺序操作：先在 Pages 设置里填自定义域名，再去域名服务商添加 A 记录和 CNAME 记录，等待最多 24 小时生效，最后勾选强制 HTTPS；还讲清为什么顺序反了会有被人抢用子域名的风险，以及混合内容等常见问题。",
 ["域名是给人看的门牌，DNS 负责把它翻译成服务器的 IP 地址。",
  "顺序很重要：先在 GitHub Pages 设置里填好自定义域名，再去域名服务商加记录。顺序反了，别人可能用你的子域名挂网站。",
  "根域名加 A 记录指向 GitHub 的 IP，www 加 CNAME 指向“用户名.github.io”。DNS 生效最多要 24 小时，之后勾选 Enforce HTTPS。"],
 [
 {"h": "域名、DNS、IP 是什么关系", "blocks": [
  P("联网的每台服务器都有一个 IP 地址，比如 192.0.2.172 这样的一串数字。MDN 说，电脑处理这种地址毫不费力，人却很难记住，而且 IP 地址还可能变。于是有了**域名**：给人看的、好记的地址。"),
  PL(P("把域名换成 IP 地址的，是 **DNS**（域名系统）。它维护着“域名对应哪个 IP”的清单；你在浏览器里输入域名，背后先做一次 DNS 查询，拿到 IP，再去连那台服务器。"),
     "DNS 像查号台", "你记得朋友的名字，记不住他的电话号码。打电话前先查通讯录，拿到号码再拨出去。域名是名字，IP 是号码，DNS 就是那本大家共用的通讯录。你买了域名之后要做的，就是在通讯录里登记“我的名字对应哪个号码”。"),
  FIG(type="table", title="这一课会用到的三种记录", subtitle="依据 GitHub Docs 整理；记录的值以示例域名 example.com 为例",
      columns=["记录类型", "做什么", "这一课的用法"],
      rows=[["A", "把域名指向一个 IPv4 地址", "根域名 example.com 指向 GitHub Pages 的 IP"],
            ["AAAA", "把域名指向一个 IPv6 地址", "可选，加的话也要同时保留 A 记录"],
            ["CNAME", "把一个域名指向另一个域名", "www.example.com 指向 你的用户名.github.io"]]),
 ]},
 {"h": "照着做：把域名接到 GitHub Pages", "blocks": [
  P("先在任意一家域名注册商买好域名。下面五步的顺序不要换，原因在下一节。"),
  FIG(type="steps", title="接入自定义域名", subtitle="示意：依据 GitHub Docs；example.com 和用户名是示例",
      steps=[{"name": "先在 GitHub 里填域名", "tool": "Settings → Pages → Custom domain", "desc": "填 example.com，点 Save。从分支发布的话，GitHub 会自动在仓库里加一个叫 CNAME 的文件，别删它。"},
             {"name": "清掉服务商的默认记录", "desc": "进域名服务商的 DNS 设置。如果它自动加了默认记录（比如指向停放页），先删掉。"},
             {"name": "根域名加四条 A 记录", "desc": "主机记录填 @（代表 example.com 本身），分别指向 185.199.108.153、185.199.109.153、185.199.110.153、185.199.111.153。"},
             {"name": "www 加一条 CNAME", "desc": "主机记录填 www，指向 你的用户名.github.io。两种都配好，GitHub 会自动在 example.com 和 www.example.com 之间跳转。"},
             {"name": "等生效，再勾 Enforce HTTPS", "desc": "DNS 改动最多要 24 小时才能各处生效；强制 HTTPS 的选项也可能要等最多 24 小时才能勾选。"}]),
  FIG(type="table", title="在域名服务商那里要加的记录", subtitle="示意：IP 依据 GitHub Docs（核对于 2026-12-16），以最新文档为准",
      columns=["主机记录", "类型", "值"],
      rows=[["@", "A", "185.199.108.153"], ["@", "A", "185.199.109.153"], ["@", "A", "185.199.110.153"], ["@", "A", "185.199.111.153"], ["www", "CNAME", "你的用户名.github.io"]]),
 ]},
 {"h": "为什么一定要先在 GitHub 里填", "blocks": [
  CO("myth", "“先把记录加好，回头再去 GitHub 填也一样”", "不一样。GitHub 的文档特别提醒：如果你先在服务商那里把域名指向 GitHub Pages，却还没在自己的仓库里认领这个域名，别人可能抢先在他的仓库里填上你的子域名，用它挂他的网站。先填、后加记录，域名从一开始就只认你的仓库。"),
  P("同理，以后不用这个域名了，记得把服务商那边指向 GitHub 的记录也删掉，别留着“空门牌”。"),
 ]},
 {"h": "HTTPS：地址栏那把锁", "blocks": [
  P("HTTPS 给网站的数据加了一层加密，别人没法在中途偷看或篡改。GitHub 的文档说，用 github.io 地址的网站会自动走 HTTPS；接了自定义域名后，GitHub 会在 DNS 检查通过后，自动向 Let's Encrypt 申请证书。勾上 **Enforce HTTPS**，所有 http:// 访问都会被自动跳转到 https://。"),
  P("还有一个常见问题叫**混合内容**：网页本身是 https，里面的图片、样式或脚本却还用 http:// 的地址加载。这会让网站不够安全，还可能有东西加载不出来。解决办法很简单：把网页里的 `http://` 都改成 `https://`。"),
  CO("note", "域名别太长", "GitHub 申请证书时，整个域名要少于 64 个字符，否则证书建不出来。正常的域名一般都远远不到。"),
 ]},
 {"h": "常见坑", "blocks": [LI(
  "**改完记录马上刷新，以为配错了。** DNS 生效需要时间，最多 24 小时。先等，再查。",
  "**只配了 www，没配根域名（或者反过来）。** 一个能打开、另一个打不开。两种都配上，GitHub 会自动互相跳转。",
  "**服务商的默认记录没删。** 新旧记录打架，时好时坏。",
  "**网页里还写着 http:// 的图片地址。** 开了 HTTPS 后出现混合内容，图片可能显示不出来。",
  "**删了仓库里的 CNAME 文件。** 从分支发布时，这个文件记着你的自定义域名，删了域名就失效了。")]},
 SAY([("不知道域名服务商那里该怎么填", "我要把 example.com（换成你的域名）接到 GitHub Pages，站点在 用户名.github.io。我已经在 Pages 设置里填好了自定义域名。请告诉我在域名服务商那里要加哪几条记录（主机记录、类型、值），并对照 GitHub 最新文档核对 IP 地址。"),
      ("配好了但打不开", "我按 GitHub Pages 的说明配了自定义域名，已经过了……小时还是打不开。请告诉我怎么用 dig 或在线工具查这个域名现在解析到哪里，我把结果贴给你，你再判断是哪一步的问题。"),
      ("开了 HTTPS 后图片不显示", "网站开了 HTTPS 以后有些图片和样式加载不出来。请在代码里找出所有用 http:// 加载的资源，改成 https://（或相对路径），改之前先列给我看。")]),
 PRACTICE("练手：画出你的域名“通讯录”",
  "就算暂时不买域名，也先在纸上把这一课的流程走一遍：写下你想用的域名、它要指向的 GitHub Pages 地址、要加的五条记录，以及每一步的先后顺序。真买了域名后，照着这张纸操作，并在 24 小时内回来勾上 Enforce HTTPS。",
  [QZ("接入自定义域名时，为什么要先在 GitHub Pages 设置里填域名，再去服务商加记录？", ["这样 DNS 生效更快", "避免别人抢先在他的仓库里认领你的子域名", "不先填，GitHub 会另外收费"], 1, "GitHub 文档提醒：先在服务商那里指向 GitHub、却没在自己仓库认领，别人可能用你的子域名挂网站。"),
   QZ("网站开了 HTTPS，但有几张图片显示不出来，网页里图片地址是 http:// 开头。这叫什么问题？", ["DNS 没生效", "混合内容", "证书过期"], 1, "https 页面里用 http 加载资源，就是混合内容。按 GitHub 文档，把 http:// 改成 https:// 即可。")]),
 ],
 [C("DNS 改动最多要 24 小时生效", "24 hours", GHP_DOM, "DNS changes can take up to 24 hours to propagate.", "24 小时"),
  C("GitHub Pages 的 A 记录 IP 之一", "185.199.108.153", GHP_DOM, "185.199.108.153"),
  C("GitHub Pages 的 A 记录 IP 之二", "185.199.109.153", GHP_DOM, "185.199.109.153"),
  C("GitHub Pages 的 A 记录 IP 之三", "185.199.110.153", GHP_DOM, "185.199.110.153"),
  C("GitHub Pages 的 A 记录 IP 之四", "185.199.111.153", GHP_DOM, "185.199.111.153"),
  C("整个域名要少于 64 个字符才能申请证书", "64 characters", GHP_TLS, "must be less than 64 characters long", "64 个字符"),
  C("MDN 用作示例的 IP 地址", "192.0.2.172", MDN_DOM, "192.0.2.172")],
 GHP_DOM, [MDN_DOM, MDN_DNS, GHP_DOM, GHP_TLS], "入门", 12))

# ---------------------------------------------------------------- 第 5 课
L.append(art(5, "tut-ship-secrets", "上线第 5 课：密钥别上网，网页前端里没有秘密",
 "做了调用 AI 接口的小工具，最容易犯的错是把 API 密钥写进网页或传上 GitHub。讲清为什么网页里的东西谁都看得见、密钥该放在哪、泄露了第一件事做什么。",
 "用 AI 做的小工具常常要调用付费接口，比如大模型 API。本课依据 Vite、Next.js 和 GitHub 的官方文档，讲清为什么浏览器拿到的一切访问者都能看到；VITE_ 和 NEXT_PUBLIC_ 开头的变量会在构建时写进网页，不能放密钥；密钥应该放在不进 Git 的 .env.local 和后端或云函数里；GitHub 的推送保护在公开仓库默认开启，会拦下含密钥的推送；万一泄露，第一件事是去服务商那里作废和更换密钥，而不是先改写提交历史。",
 ["浏览器拿到的每一行代码，访问者都能看到。VITE_、NEXT_PUBLIC_ 开头的变量会在构建时写进网页，不能放密钥。",
  "本地开发用的密钥放在 .env.local 这类不进 Git 的文件里；网页要用付费接口，得经过一个后端或云函数转一手，密钥只放在那里。",
  "万一泄露：第一件事是去服务商那里作废、换新密钥。作废之后，一般不需要再去改写仓库历史。"],
 [
 {"h": "为什么网页前端里没有秘密", "blocks": [
  P("你让 AI 做了一个“输入问题、调用大模型回答”的小网页。最省事的写法是把 API 密钥直接写进 JavaScript，网页自己去调接口。在你电脑上一切正常，可一旦上线，**任何访问者都能拿到这把密钥**，用它花你的钱。"),
  PL(P("原因很简单：网页的 HTML、CSS、JavaScript 都要完整地发到访问者的浏览器里才能运行。浏览器拿到的东西，访问者按一下 F12 就能看到（第 6 课会讲怎么打开）。所谓“藏在代码里”“压缩混淆一下”，都只是让人多找几分钟。"),
     "网页像寄出去的明信片", "网页发到浏览器，就像寄出一张明信片：上面写的每个字，经手的人都能看到。密钥只能写在“不寄出去”的地方，比如只有你的服务器能读的配置。"),
  P("框架的文档对这一点说得很明确。Vite：以 `VITE_` 开头的变量会在打包后出现在客户端代码里，不应该放 API 密钥这类敏感信息，正式上线要靠后端或云函数来保管密钥。Next.js：以 `NEXT_PUBLIC_` 开头的变量会在构建时被直接写进发给浏览器的 JavaScript 里。还记得上一课吗：GitHub Pages 发布出来的网站对所有人公开，即使仓库是私有的。"),
 ]},
 {"h": "密钥该放在哪", "blocks": [
  FIG(type="table", title="不同位置，谁能看到", subtitle="依据 Vite、Next.js、GitHub 的文档整理；“适合放什么”是本站的建议",
      columns=["放在哪", "访问者能看到吗", "适合放什么"],
      rows=[["网页的 HTML、JavaScript 里", "能", "不放任何密钥"],
            ["VITE_ 或 NEXT_PUBLIC_ 开头的变量", "能，构建时会写进网页", "只放本来就公开的配置，比如统计代码的 ID"],
            [".env.local（写进 .gitignore，不提交）", "不能，只在你的电脑上", "本地开发时用的密钥"],
            ["后端或云函数的环境变量", "不能，只在服务器上", "正式上线用的密钥"]]),
  FIG(type="compare", title="调用付费接口：危险的做法和安全的做法", subtitle="示意：本站画的结构",
      left={"label": "危险：浏览器直接带着密钥调接口", "items": ["密钥写在网页的 JavaScript 里", "访问者打开开发者工具就能复制走", "别人用你的密钥调用，账单算你的"]},
      right={"label": "安全：经过你自己的后端转一手", "items": ["网页只把问题发给你的云函数", "云函数从环境变量读密钥，再去调接口", "访问者只看得到你的云函数地址，看不到密钥"]}),
  CO("intuition", "纯静态网站怎么办", "像 GitHub Pages 这样的静态托管不能运行后端代码。要调用付费接口，可以另外用一个支持云函数的平台放那一小段“转一手”的代码，网页去调它；或者干脆让每个使用者填自己的密钥，只存在他自己的浏览器里，不经过你。"),
 ]},
 {"h": "照着做：上线前的密钥体检", "blocks": [
  FIG(type="steps", title="五步密钥体检", subtitle="示意：本站整理的检查顺序",
      steps=[{"name": "列出所有可能有密钥的地方", "desc": "让 AI 找出项目里的 .env 文件、配置文件、CI 设置，只报位置和变量名，不显示具体的值。"},
             {"name": "确认 .gitignore 挡住了它们", "desc": "至少要有 .env、*.local。Vite 的文档就建议把 *.local 加进 .gitignore；Next.js 的默认模板会把 .env 文件都加进去。"},
             {"name": "搜一遍写死在代码里的密钥", "desc": "让 AI 搜索代码里像密钥的字符串（各家密钥常有固定的开头），以及 VITE_、NEXT_PUBLIC_ 变量里有没有放了不该放的东西。"},
             {"name": "看看构建出来的网页", "desc": "构建后在浏览器里打开，用开发者工具搜一下密钥的开头几个字符，确认搜不到。"},
             {"name": "推送被拦下时，去掉密钥再推", "desc": "GitHub 的推送保护在公开仓库默认开启：发现推送里有密钥，会直接拦下并说明原因。照提示把密钥拿掉再推，不要想办法绕过。"}]),
 ]},
 {"h": "万一泄露了：先作废，再收拾", "blocks": [
  P("发现密钥已经提交到 GitHub，或者写进了已经上线的网页，很多人的第一反应是去删那次提交。GitHub 的文档给的顺序正好相反：**先去服务商那里作废（revoke）或更换（rotate）这个密钥。** 密钥作废、再也用不了之后，一般就不需要去改写仓库历史了。"),
  FIG(type="steps", title="密钥泄露后的处理顺序", subtitle="示意：依据 GitHub Docs 的建议整理",
      steps=[{"name": "立刻作废或更换密钥", "desc": "登录接口服务商的控制台，删掉或停用泄露的那一把，生成一把新的。"},
             {"name": "把新密钥放到正确的位置", "desc": "按上面那张表，放进后端或云函数的环境变量，或者不提交的 .env.local。"},
             {"name": "查用量和账单", "desc": "看看泄露期间有没有异常调用，有的话联系服务商。"},
             {"name": "再决定要不要清理历史", "desc": "改写历史很麻烦，也容易被别人的旧副本重新推上来。密钥已经作废的话，一般不需要做。"}]),
 ]},
 {"h": "常见坑", "blocks": [LI(
  "**把密钥贴进聊天框，让 AI 帮你写进代码。** 密钥你自己放进 .env.local，AI 只需要知道变量名。",
  "**以为私有仓库就安全。** 仓库私有，发布出来的网页照样公开；网页里写着的密钥照样能被拿走。",
  "**给密钥变量加上 VITE_ 或 NEXT_PUBLIC_ 前缀，只为了“让网页能读到”。** 网页能读到，就是所有人能读到。",
  "**泄露后先删提交，没作废密钥。** 别人可能早就复制走了，删提交挡不住。",
  "**推送被拦下后，想办法绕过推送保护。** 它拦你，正说明里面有不该上传的东西。")]},
 SAY([("想检查项目里有没有泄露的密钥", "请检查这个项目有没有密钥泄露的风险：列出所有 .env 和配置文件的位置和变量名（不要显示值）；确认 .gitignore 是否挡住了它们；搜索代码里有没有写死的密钥；检查 VITE_ 或 NEXT_PUBLIC_ 开头的变量里有没有放敏感信息。"),
      ("网页要调用付费的 AI 接口", "这个网页要调用一个需要密钥的 AI 接口。请不要把密钥写进前端。帮我设计一个最小的云函数：网页把用户输入发给它，它从环境变量读取密钥去调接口，再把结果返回。告诉我密钥该在平台的哪里配置，我自己去填。"),
      ("发现密钥已经推到 GitHub 上了", "我的 API 密钥被提交并推送到了 GitHub。我会先去服务商那里作废并更换它。请帮我：把代码改成从环境变量读取密钥，把 .env 加进 .gitignore，并告诉我新密钥应该放在哪里。先不要改写 Git 历史。")]),
 PRACTICE("练手：给你的项目做一次密钥体检",
  "拿一个用到 API 密钥的项目（没有的话，就假设你要给第 3 课的网页加一个“问 AI”按钮）：按五步体检走一遍，再画出“网页 → 云函数 → 接口”的结构，写清密钥放在哪一格。",
  [QZ("在 Vite 项目里，把 API 密钥放进 VITE_API_KEY 这个变量，会怎样？", ["很安全，因为写在 .env 文件里", "它会在构建时写进网页代码，访问者能看到", "只有在开发时能用，上线后自动消失"], 1, "Vite 文档说明，VITE_ 开头的变量会出现在打包后的客户端代码里，不应该放 API 密钥。"),
   QZ("发现密钥被推到了公开仓库，按 GitHub 文档，第一件事做什么？", ["改写 Git 历史，删掉那次提交", "去服务商那里作废或更换这个密钥", "把仓库改成私有"], 1, "GitHub 文档建议先作废或更换密钥；作废后它再也用不了，一般就不需要改写历史。")]),
 ],
 [C("推送保护在公开仓库默认开启", "on by default", PUSHU, "Push protection for users is on by default for public repositories", "默认开启")],
 VITE, [VITE, NEXT, IGNORE, PUSHP, PUSHU, RMSEC], "进阶", 12))

# ---------------------------------------------------------------- 第 6 课
L.append(art(6, "tut-ship-after", "上线第 6 课：上线以后，出错了去哪看、怎么退回",
 "网页上线后打不开、样式乱了、按钮没反应，先别急着让 AI 乱改。学会打开开发者工具看报错，按现象分类排查，把证据交给 AI；修不好就先退回上一版。",
 "网站上线不是终点。本课依据 Chrome 开发者工具、GitHub 和 Cloudflare 的官方文档，讲清上线后最常见的四类问题和各自先查哪里；一步步教你用快捷键打开开发者工具，在控制台和网络面板里找到报错原文，把它交给 AI；线上出问题时先止血：在 GitHub 用撤销提交退回上一版，或在 Cloudflare Pages 一键回滚到之前的部署；最后给一份上线前的检查清单。",
 ["按 F12，或 Windows 上 Ctrl+Shift+J、Mac 上 Cmd+Option+J，打开开发者工具。控制台里的红字通常就是线索。",
  "先分清是“没发布上去”“文件找不到”还是“代码出错”，再决定怎么修，并把报错原文交给 AI。",
  "线上坏了先止血：用撤销提交退回上一版，或在托管平台上回滚到之前的部署，再慢慢查。"],
 [
 {"h": "上线后最常见的四类问题", "blocks": [
  P("网页在你电脑上好好的，上线后出了状况。别急着让 AI “再改改”，先看现象属于哪一类，每一类先查的地方不一样："),
  FIG(type="table", title="看现象，找方向", subtitle="本站整理；对应的课在最后一列",
      columns=["现象", "多半是", "先查哪里"],
      rows=[["整页 404", "入口文件或发布设置不对", "第 3 课的 404 清单"],
            ["页面出来了，图片或样式缺了", "路径不对、文件名大小写不一致、混合内容", "开发者工具的网络面板（第 1、4 课）"],
            ["按钮没反应、数据出不来", "JavaScript 报错，或者请求被拦了", "开发者工具的控制台"],
            ["改了东西，线上没变", "还没发布完，或者浏览器用了缓存", "部署记录，然后强制刷新"]]),
 ]},
 {"h": "照着做：打开开发者工具看报错", "blocks": [
  PL(P("每个浏览器都带着一套开发者工具。Chrome 的文档说，控制台（Console）有两个主要用途：看网页输出的消息，以及运行 JavaScript。对我们来说，最有用的是看里面的**红色报错**。"),
     "控制台像仪表盘的故障灯", "车出了问题，仪表盘会亮故障灯。你不用会修车，但把“哪个灯亮了”准确地告诉修车师傅，他就能少猜很多。控制台的红字就是网页的故障灯，你要做的是把它原样抄给 AI。"),
  FIG(type="steps", title="五步拿到报错证据", subtitle="示意：快捷键依据 Chrome 文档，其他浏览器类似",
      steps=[{"name": "打开开发者工具", "desc": "按 F12；或直接打开控制台：Windows 和 Linux 按 Ctrl+Shift+J，Mac 按 Cmd+Option+J。也可以右键页面，选“检查”。"},
             {"name": "看控制台（Console）里的红字", "desc": "刷新页面，重做一遍出问题的操作，看出现了哪些红色报错。"},
             {"name": "看网络（Network）面板", "desc": "刷新页面，找标红的、状态是 404 的请求，看看是哪个文件没找到、它的地址对不对。"},
             {"name": "复制原文，记下网址和操作步骤", "desc": "报错原文整段复制，不要自己概括；再写下在哪个页面、做了什么操作。"},
             {"name": "交给 AI", "desc": "用写代码第 3 课的报错单格式：现象、报错原文、复现步骤、你期望的结果。先让它说判断，再让它改。"}]),
 ]},
 {"h": "线上坏了：先止血，再修", "blocks": [
  P("如果网站已经有人在用，修复又不是一两分钟能搞定，最稳的做法是**先退回到上一个正常的版本**，再在本地慢慢查。不要在线上反复试错。"),
  FIG(type="cards", title="两种退回上一版的办法", subtitle="依据 GitHub Docs 和 Cloudflare Docs 整理",
      items=[{"title": "GitHub Pages：撤销提交", "desc": "用第 2 课的撤销提交，把出问题的那次提交退掉，推送上去，等它重新发布。原来的提交还在历史里，修好后可以再改回来。"},
             {"title": "Cloudflare Pages：回滚部署", "desc": "在项目的 Deployments 里，找到之前正常的一次部署，从右边的菜单选 Rollback to this deployment，确认后立刻切回去。超过 30 天的部署会被删除，但最近 100 次和当前正在用的那次会保留。"}]),
  CO("note", "退回去之后别忘了修", "退回只是止血。问题还在那次提交里，下次改动时可能又带回来。在本地复现、修好、验收，再重新发布。"),
 ]},
 {"h": "上线前的小检查清单", "blocks": [
  P("很多线上问题，在发布前花五分钟就能发现。每次上线前按这张单子过一遍："),
  LI("**换个窗口打开。** 用浏览器的无痕（隐私）窗口打开网址，排除缓存和登录状态的干扰。",
     "**换台设备打开。** 至少在手机上看一遍，排版和按钮都点一点。",
     "**换个网络打开。** 关掉 Wi-Fi 用手机流量试一次，确认不是只有你家能打开。",
     "**所有链接点一遍。** 导航、按钮、外链，看有没有 404。",
     "**控制台没有红字。** 打开开发者工具，刷新一遍，确认没有报错。"),
 ]},
 {"h": "常见坑", "blocks": [LI(
  "**只说“网站坏了”。** AI 只能猜。给它报错原文、出错的网址和操作步骤。",
  "**在线上直接试错。** 每试一次就发布一次，访问者看到的是一个反复变化的半成品。先退回，再在本地修。",
  "**改完立刻刷新，看到旧页面就以为没改成。** 先看部署是否完成，再强制刷新或用无痕窗口。",
  "**只在自己电脑上测。** 你的浏览器有缓存、有登录状态、可能还有插件，看到的和别人不一样。")]},
 SAY([("网站上线后有问题", "网站 ……（网址）上线后出现问题：现象是……，在……页面做……操作时出现。控制台的报错原文如下：……。网络面板里标红的请求是……。请先说你的判断和打算怎么验证，再改代码。"),
      ("线上问题一时修不好", "线上版本有问题，一时修不好。请先用 git revert 撤销最近那次出问题的提交并推送，让网站恢复到上一版；然后在本地复现这个问题，修好、验证后再重新发布。"),
      ("准备发布新版本", "我准备发布新版本。请帮我列一份这次改动的上线检查清单：要在哪些页面、哪些设备上点哪些地方，控制台里应该没有哪些报错。我照着检查完再发布。")]),
 PRACTICE("练手：故意弄坏一次，再救回来",
  "在你第 3 课发布的网站上：故意改错一个图片路径，提交推送，等它发布后，用开发者工具找到那条 404 请求；然后用撤销提交退回上一版，确认网站恢复。最后按“上线前的小检查清单”把网站过一遍。整个系列到这里就走完了：你的网页从自己电脑上的一个文件，变成了一个能放心改、坏了能退回的公开网站。",
  [QZ("网站页面能打开，但所有图片都不显示。最先该看哪里？", ["DNS 设置", "开发者工具的网络面板，看图片请求是不是 404、地址对不对", "重新买一个域名"], 1, "页面能打开说明发布和域名没问题。图片缺失多半是路径或文件名大小写不对，网络面板里能直接看到是哪个文件没找到。"),
   QZ("线上网站出了问题，一时修不好。最稳的做法是？", ["在线上反复改，直到修好", "先撤销提交或回滚到上一个正常版本，再在本地修", "把网站删掉重建"], 1, "先止血：退回到正常版本，访问者不受影响；然后在本地复现、修复、验收，再重新发布。")]),
 ],
 [C("Cloudflare Pages 超过 30 天的部署会被删除", "30 days", CF_RB, "Deployments older than 30 days are deleted", "30 天"),
  C("但会保留最近 100 次部署", "100 most recent", CF_RB, "except your 100 most recent and your current production deployment", "最近 100 次")],
 DT_OPEN, [DT_OPEN, DT_CON, GHP_404, REVERT, CF_RB], "进阶", 11))

def _fix(a):
    """compare 图的条目要写成 {"label": …}；上面为了好读写成了字符串，这里统一转换"""
    for sec in a["sections"]:
        for b in sec["blocks"]:
            f = b.get("fig")
            if f and f["type"] == "compare":
                for side in ("left", "right"):
                    f[side]["items"] = [x if isinstance(x, dict) else {"label": x} for x in f[side]["items"]]
    return a

if __name__ == "__main__":
    for a in map(_fix, L):
        open(os.path.join(ROOT, "content", "articles", a["slug"] + ".json"), "w").write(json.dumps(a, ensure_ascii=False, indent=2))
    print(len(L), "lessons:", ", ".join(a["slug"] for a in L))
