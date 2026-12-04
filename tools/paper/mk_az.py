import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json, sys
from helpers import P, LI, CO, FX, QZ, FIG
U = "https://arxiv.org/abs/1712.01815"

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

sections = [
 {"h": "先说结论：这篇论文到底做了什么", "blocks": [
  P("2017 年 12 月 5 日，DeepMind 的 David Silver、Thomas Hubert、Julian Schrittwieser 等 13 位作者在 arXiv 上发布了这篇预印本。两个月前，同一团队的 AlphaGo Zero 已经证明：不用任何人类棋谱，只靠自我对弈，就能在围棋上超过所有旧版 AlphaGo。这篇论文把它推广成一个通用算法 AlphaZero，不改结构、不针对游戏调参，同时用于国际象棋、将棋和围棋。扩充后的正式版于 2018 年 12 月发表在《科学》杂志。"),
  P("国际象棋是人工智能史上研究最多的游戏。最强的程序（如 2016 年 TCEC 冠军 Stockfish）建立在 alpha-beta 搜索之上，再叠加几十年来由大师和工程师手工打磨的评估函数、剪枝规则、开局库和残局库。将棋更复杂：棋盘更大，吃掉的子可以反过来打入任意位置，最强程序（2017 年 CSA 冠军 Elmo）也才刚刚击败人类冠军。"),
  CO("takeaway", "一句话版本", "AlphaZero 只给一个深度网络 (p, v) ＝ fθ(s) 和游戏规则：网络输出走法概率 p 和局面评估 v；每步棋用 800 次蒙特卡洛树搜索选择；自我对弈的棋局用来训练网络，让 p 接近搜索给出的走法分布、让 v 接近最终胜负。从随机下棋开始，在国际象棋上 4 小时超过 Stockfish、将棋上不到 2 小时超过 Elmo、围棋上 8 小时超过 AlphaGo Lee；百局对抗中对 Stockfish 0 负，对 Elmo 90 胜 8 负，对训练 3 天的 AlphaGo Zero 胜 60 局。"),
  CO("prereq", "读这篇需要的三个小概念", None, [
   "**alpha-beta 搜索**：传统棋类程序的核心，按极小极大原则展开博弈树，并剪掉可以证明不会被选中的分支；效果高度依赖手工评估函数和走法排序。",
   "**蒙特卡洛树搜索（MCTS）**：反复从根节点模拟，用统计平均而不是极小极大来评估分支，逐步把计算集中到有希望的走法上（参见《AlphaGo》精读）。",
   "**白板学习（tabula rasa）**：从随机初始化开始，除规则外不提供任何人类知识。"]),
 ]},
 {"h": "算法：一个网络、一个循环", "blocks": [
  PL(P("AlphaZero 只有一个神经网络，输入是棋盘状态，输出两样东西：每个走法的概率 p 和当前局面的期望结果 v。下棋时，网络不直接决定走哪步，而是指导蒙特卡洛树搜索：每次模拟沿着“访问少、先验概率高、平均价值高”的分支往下走，走到叶节点就用网络评估，不再像 AlphaGo 那样用快速走子下到终局。每步做 800 次模拟后，按根节点各走法的访问次数得到一个概率分布 π，并按它选一步。"),
     "下棋、学习、再下棋", "网络指导搜索，搜索下出比网络本身更好的棋；这些棋局又反过来训练网络。网络越强，搜索越强，循环往复。", "az-loop"),
  FX("l ＝ (z − v)² − πᵀ log p ＋ c‖θ‖²", [
   ("z", "这盘棋的最终结果：赢 ＋1、和 0、输 −1"),
   ("π", "搜索在这一步给出的走法分布，比网络自己的 p 更好"),
   ("c‖θ‖²", "L2 正则，防止过拟合")],
   "第一项让价值 v 预测最终结果，第二项让策略 p 模仿搜索的结果。搜索在这里扮演“老师”：网络的作业就是追上自己加了搜索之后的水平。"),
  PL(P("与 AlphaGo Zero 相比，AlphaZero 做了四处“去围棋化”的改动：一是估计期望结果而不是赢的概率，因为国际象棋和将棋有和棋；二是不再利用棋盘的旋转、翻转对称做数据增强，因为象棋类规则不对称；三是不再每轮评估、只用胜率 55% 以上的“最佳选手”生成棋局，而是始终用最新的网络；四是所有游戏共用同一套超参数，不用贝叶斯优化逐个调。"),
     "一代比一代少用的东西", "AlphaGo 用了人类棋谱、手工围棋特征、快速走子和对称增强；AlphaGo Zero 去掉了前三样，但保留了对称和“最佳选手”关卡；AlphaZero 连这些也去掉了。", "az-diff"),
  PL(P("唯一按游戏缩放的超参数是加在根节点先验概率上的狄利克雷噪声，用来保证探索：它按一个局面里典型的合法走法数反比缩放，国际象棋、将棋、围棋分别取 α ＝ 0.3、0.15、0.03。"),
     "探索噪声按走法多少调", "可走的棋越多，噪声的参数 α 越小，随机性被摊得越薄；否则在两百多个落点的围棋里，噪声会把搜索搅得太乱。", "az-noise"),
 ]},
 {"h": "表示：把棋盘和走法都画成平面", "blocks": [
  PL(P("输入沿用 AlphaGo Zero 的做法：把最近 8 步的局面分别编码成若干张 N × N 的二值平面，再加上几张表示规则状态的常数平面，全部从当前执棋方的视角看。国际象棋每步用 14 张（己方 6 种棋子、对方 6 种、重复次数 2 张），另加 7 张（执棋方颜色、总步数、双方易位权利各 2 张、无进展步数）。"),
     "国际象棋的输入", "8 步历史 × 每步 14 张，再加 7 张规则信息，一共 119 张 8 × 8 的平面。", "az-planes"),
  FIG(type="table", title="手算：三种棋的输入和输出有多大", subtitle="平面数来自论文附表 S1、S2；乘法由本站计算",
      columns=["", "国际象棋", "将棋", "围棋"],
      rows=[["每步历史平面 × 8", "14 × 8 ＝ 112", "45 × 8 ＝ 360", "2 × 8 ＝ 16"],
            ["额外的规则平面", "7", "2", "1"],
            ["输入平面合计", "119", "362", "17"],
            ["输出走法表示", "8 × 8 × 73", "9 × 9 × 139", "19 × 19 ＋ 1"],
            ["可能的走法数", "4,672", "11,259", "362"]],
      note="国际象棋的 73 张输出平面：56 张表示沿 8 个方向走 1 到 7 格的“皇后式”走法，8 张表示马步，9 张表示兵升变为马、象、车（3 个方向 × 3 种棋子）；升变为后归入普通走法。将棋多出 64 ＋ 2 张“升变”平面和 7 张“打入”平面。非法走法的概率置零后重新归一化。"),
  P("作者还说，他们也试过把国际象棋和将棋的走法拍平成一个向量，最终效果几乎一样，只是训练稍慢。"),
 ]},
 {"h": "训练：几个小时追上世界冠军程序", "blocks": [
  PL(P("每种棋单独训练一个 AlphaZero 实例，都是七十万步、每步 4096 个样本的小批量，从随机参数开始。生成自我对弈用了 5000 块第一代 TPU，训练网络用了 64 块第二代 TPU。按论文附表 S3，三种棋的训练时间分别约为 9、12、34 小时，分别下了约四千四百万、两千四百万、两千一百万盘自我对弈。"),
     "追上冠军只要几个小时", "国际象棋 4 小时超过 Stockfish、将棋不到 2 小时超过 Elmo、围棋 8 小时超过 AlphaGo Lee；之后继续训练到七十万步。", "az-time"),
  P("本站按附表 S3 的训练时长核对了这几个时间点：国际象棋每小时约七万八千步，4 小时约三十一万步，与正文的 300k 步吻合；围棋每小时约两万一千步，8 小时约十六万五千步，与正文的 165k 步吻合；将棋每小时约五万八千步，110k 步约一点九小时，也对得上“不到 2 小时”。"),
 ]},
 {"h": "对局结果", "blocks": [
  P("正式对局每方每步 1 分钟，各打 100 局。AlphaZero 和对比用的 AlphaGo Zero 都只用一台装 4 块 TPU 的机器；Stockfish 8 和 Elmo 用最高难度、64 个线程、1GB 置换表。"),
  PL(FIG(type="table", title="百局对抗（从 AlphaZero 一方看）", subtitle="来自论文表 1；胜／和／负",
      columns=["棋种", "AlphaZero 执白", "AlphaZero 执黑", "合计"],
      rows=[["国际象棋 vs Stockfish", "25 ／ 25 ／ 0", "3 ／ 47 ／ 0", "28 ／ 72 ／ 0"],
            ["将棋 vs Elmo", "43 ／ 2 ／ 5", "47 ／ 0 ／ 3", "90 ／ 2 ／ 8"],
            ["围棋 vs AlphaGo Zero（3 天）", "31 ／ — ／ 19", "29 ／ — ／ 21", "60 ／ — ／ 40"]],
      note="按 Elo 公式粗算，国际象棋 64% 的得分率（胜 1 分、和 0.5 分）约相当于高出 100 分，将棋 91% 约高出 400 分，围棋 60% 约高出 70 分。论文脚注提醒，高水平国际象棋和棋很多，会压缩 Elo 差距。"),
     "国际象棋大多是和棋", "对 Stockfish 的 100 局里 72 局和棋、AlphaZero 赢 28 局、一局没输；将棋赢 90 局；围棋对上一代 AlphaGo Zero 也赢了 60 局。", "az-match"),
  PL(P("AlphaZero 每秒只搜索约八万个国际象棋局面、四万个将棋局面，而 Stockfish 和 Elmo 分别是 70 million 和 35 million（七千万和三千五百万），相差约八百七十五倍。它靠神经网络把计算集中在最有希望的变化上。图 2 还显示，随着每步思考时间增加，AlphaZero 的棋力增长得比 Stockfish 和 Elmo 更快，作者认为这动摇了“alpha-beta 搜索在这些领域天生更优”的看法。"),
     "看得少，挑得准", "Stockfish 每秒看七千万个局面，AlphaZero 只看八万个，少了八百多倍，但它看的都是网络认为值得看的。", "az-search"),
  P("作者对此给出了一个解释：神经网络的评估难免有零散的错误。MCTS 对子树里的评估取平均，这些错误倾向于相互抵消；alpha-beta 计算的是极小极大值，会把最大的那个错误一路传到根节点。"),
  PL(P("最后，作者统计了人类对局数据库中下过十万次以上的 12 种最常见开局：AlphaZero 在自我对弈中各自独立“发现”了它们，并在训练过程中不断调整使用频率。从每种开局出发与 Stockfish 各下 100 局（执白、执黑各 50 局），AlphaZero 执白胜 40.3%、和 58.8%、负 0.8%，执黑胜 8.0%、和 88.8%、负 3.2%。"),
     "执黑时并不轻松", "从人类常见开局出发，AlphaZero 执白四成胜、几乎不输；执黑时胜率只有 8.0%，在 3 种开局里输的比赢的多。", "az-openings"),
 ]},
 {"h": "局限", "blocks": [
  LI("**算力门槛极高**：自我对弈用了 5000 块 TPU，普通研究者无法复现；后来的开源项目 Leela Chess Zero 是靠社区志愿者贡献算力、分布式训练出来的。",
     "**对局设置有争议**：每步固定 1 分钟，Stockfish 无法使用自己的时间管理；1GB 置换表对 64 线程偏小；论文没有说明比赛中 Stockfish 是否使用了它方法部分提到的开局库和残局库。",
     "**只有 100 局**：国际象棋大多是和棋，100 局能区分的强弱差距有限。",
     "**预印本缺少细节**：网络结构、搜索参数大多写成“与 AlphaGo Zero 相同”，需要对照另一篇论文才能复现。",
     "**仍需完美规则模型**：搜索要靠规则模拟走棋，无法直接用于规则未知或信息不完全的问题。"),
 ]},
 {"h": "之后", "blocks": [
  LI("**《科学》正式版**：2018 年 12 月的正式论文补充了更多对局（与 Stockfish 下了一千局），调整了对手设置，并给出更完整的方法细节。",
     "**开源复现**：Leela Chess Zero（国际象棋）、KataGo（围棋）等社区项目按 AlphaZero 的思路训练，成为顶级引擎；Stockfish 自己后来也引入了神经网络评估（NNUE）。",
     "**不再需要规则**：2019 年的 MuZero 连游戏规则都不给，转而学习一个内部模型来做搜索，在棋类和雅达利游戏上都达到顶尖水平。",
     "**走向科学问题**：同一团队把“搜索 ＋ 学习”的思路用到矩阵乘法算法发现（AlphaTensor）等问题上；而深度学习在科学上最著名的突破之一是 AlphaFold 2（主线七下一篇）。"),
 ]},
 {"h": "几处值得留意的细节", "blocks": [
  LI("**“24 小时内”与附表的训练时间**：摘要说 AlphaZero 在 24 小时内达到三种棋的超人水平。超过各自的冠军程序确实都在 8 小时以内，但附表 S3 显示围棋完整训练用了约 34 小时，最终与 AlphaGo Zero 对局的就是这个 34 小时的版本；正文没有交代这一点。",
     "**“从每种开局都令人信服地击败 Stockfish”要看怎么算**：正文这样概括表 2。按表中逐项数字，把执白、执黑合起来，12 种开局 AlphaZero 都是胜多负少；但只看执黑，后翼弃兵（1 胜 2 负）、古印度防御（0 胜 2 负）、西西里防御 B40（3 胜 7 负）三种开局都是负多胜少。",
     "**将棋关掉了一条规则**：方法部分写明，Elmo 的“入玉”规则选项被设为 NoEnteringKing，也就是双方国王都进入敌阵时的宣言判胜规则不起作用。正文没有提这一点。",
     "**脚注里的“100 倍”指代不清**：脚注说 AlphaGo Master 和 AlphaGo Zero 最终训练了“这个时长的 100 倍”，但前文同一句话里提到了 8 小时和 165k 步，没有说明以哪个为基准。",
     "**“领域知识”清单之外的知识**：方法部分列出 AlphaZero 只用了五项领域知识，其中包括“按典型对局长度设定最大步数，超过判和”和“按典型合法走法数缩放噪声”。这两项其实都是针对具体游戏的经验数字，只是规模很小。"),
  CO("note", "本站复核过、对得上的数字", None, [
   "表 1 每行 50 局，合计 100 局；国际象棋 28 胜 72 和 0 负、将棋 90 胜 2 和 8 负，与正文“对 Stockfish 0 负、对 Elmo 输 8 局”一致。",
   "表 2 的十二种开局逐项相加：执白 242 胜 353 和 5 负，执黑 48 胜 533 和 19 负，与表底合计一致；除以 600 得到的百分比也与表中一致。",
   "输入平面数：国际象棋 14 × 8 ＋ 7 ＝ 119，将棋 (14 ＋ 14 ＋ 3 ＋ 7 ＋ 7) × 8 ＋ 2 ＝ 362，围棋 2 × 8 ＋ 1 ＝ 17，与附表 S1 一致。",
   "输出走法数：8 × 8 × 73 ＝ 4672，9 × 9 × 139 ＝ 11259，与正文一致。",
   "搜索速度：七千万 ÷ 八万 ＝ 875，三千五百万 ÷ 四万 ＝ 875，与“少一千倍左右”的说法相符。",
   "训练进度与附表 S3 的训练时间按匀速推算，三个“超过冠军”的时间点都对得上（见训练一节）。"]),
 ]},
 {"h": "检验一下：你吃透了吗", "blocks": [
  QZ("AlphaZero 的训练目标里，策略 p 要去接近什么？",
     ["人类高手的走法", "蒙特卡洛树搜索给出的走法分布 π", "随机走法", "Stockfish 的走法"],
     1, "搜索在这里是网络的“老师”。"),
  QZ("相比 AlphaGo Zero，AlphaZero 为什么改为估计期望结果？",
     ["计算更快", "国际象棋和将棋有和棋，结果不只有输赢", "围棋需要", "为了用对称增强"],
     1, "和棋记 0 分。"),
  QZ("AlphaZero 每秒搜索的局面比 Stockfish 少多少？",
     ["差不多", "约 875 倍", "约 10 倍", "多 875 倍"],
     1, "它靠网络挑选值得看的局面。"),
  QZ("哪个超参数是按游戏不同而调整的？",
     ["学习率", "每步模拟次数", "狄利克雷噪声的 α", "网络层数"],
     2, "按典型合法走法数反比缩放。"),
  P("读完这篇，你应该能回答下面这些问题："),
  LI("AlphaZero 与 AlphaGo、AlphaGo Zero 各差在哪里？",
     "损失函数的两项分别在学什么？",
     "为什么作者认为 MCTS 比 alpha-beta 更适合配合神经网络？",
     "国际象棋的走法是怎样编码成 4672 维输出的？",
     "论文的对局设置有哪些值得商榷的地方？"),
 ]},
]

claims = [
 ("AlphaZero 在 24 小时内达到超人水平。", "24", "except the game rules, AlphaZero achieved within 24 hours a superhuman level of play in", "within 24 hours"),
 ("训练 70 万步，批大小 4096。", "4,096", "for 700,000 steps (mini-batches of size 4,096) starting from randomly initialised parameters,", "4,096"),
 ("5000 块第一代 TPU、64 块第二代 TPU。", "5,000", "using 5,000 first-generation TPUs (15) to generate self-play games and 64 second-generation", "5,000 first-generation TPUs"),
 ("国际象棋 4 小时超过 Stockfish。", "4 hours", "after just 4 hours (300k steps); in shogi, AlphaZero outperformed Elmo after less than 2 hours", "4 hours"),
 ("将棋不到 2 小时。", "2 hours", "after just 4 hours (300k steps); in shogi, AlphaZero outperformed Elmo after less than 2 hours", "less than 2 hours"),
 ("围棋 8 小时。", "8 hours", "(110k steps); and in Go, AlphaZero outperformed AlphaGo Lee (29) after 8 hours (165k steps).2", "8 hours"),
 ("Stockfish 64 线程、1GB 置换表。", "1GB", "strongest skill level using 64 threads and a hash size of 1GB. AlphaZero convincingly defeated", "1GB"),
 ("AlphaGo Zero 胜率 55% 才替换。", "55%", "the best player; if it won by a margin of 55% then it replaced the best player and self-play games", "55%"),
 ("执白胜 40.3%。", "40.3", "Overall percentage: w 40.3/58.8/0.8, b 8.0/88.8/3.2", "40.3"),
 ("执白和 58.8%。", "58.8", "Overall percentage: w 40.3/58.8/0.8, b 8.0/88.8/3.2", "58.8"),
 ("执白负 0.8%。", "0.8", "Overall percentage: w 40.3/58.8/0.8, b 8.0/88.8/3.2", "0.8"),
 ("执黑胜 8.0%。", "8.0", "Overall percentage: w 40.3/58.8/0.8, b 8.0/88.8/3.2", "8.0"),
 ("执黑和 88.8%。", "88.8", "Overall percentage: w 40.3/58.8/0.8, b 8.0/88.8/3.2", "88.8"),
 ("执黑负 3.2%。", "3.2", "Overall percentage: w 40.3/58.8/0.8, b 8.0/88.8/3.2", "3.2"),
 ("每秒 8 万、4 万；Stockfish 7000 万。", "70 million", "80 thousand positions per second in chess and 40 thousand in shogi, compared to 70 million", "70 million"),
 ("Elmo 3500 万。", "35 million", "for Stockfish and 35 million for Elmo.", "35 million"),
 ("脚注说训练了 100 倍时长。", "100", "AlphaGo Master and AlphaGo Zero were ultimately trained for 100 times this length of time; we do not", "100 times"),
 ("AlphaZero 认输阈值 5% 胜率。", "5%", "consecutive moves for Stockfish and Elmo, 5% winrate for AlphaZero). Pondering was disabled", "5% winrate"),
]

a = {
 "slug": "alphazero-chess-shogi-self-play",
 "category": "paper",
 "publisher": "Google DeepMind",
 "date": "2017-12-05",
 "title": "精读《AlphaZero》：只给规则、从零自学，几小时超过 Stockfish 和 Elmo",
 "summary": "AlphaZero 把 AlphaGo Zero 推广成通用算法：一个网络同时输出走法概率和局面评估，指导蒙特卡洛树搜索自我对弈，再用棋局训练自己。它只用规则，在国际象棋 4 小时超过 Stockfish、将棋不到 2 小时超过 Elmo。我们复核了对局表和开局表的全部数字，也指出执黑时的表现、将棋关掉的规则等细节。",
 "ai_summary": "《Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm》（Silver 等，arXiv 2017）提出 AlphaZero：一个输出走法概率与局面价值的深度网络配合蒙特卡洛树搜索自我对弈，策略逼近搜索分布、价值逼近最终结果，除规则外不用领域知识，三种棋共用一套超参数。它在国际象棋 4 小时、将棋不到 2 小时、围棋 8 小时分别超过 Stockfish、Elmo 和 AlphaGo Lee；百局对抗中对 Stockfish 28 胜 72 和、对 Elmo 90 胜 8 负。",
 "brief": [
  "问题：最强的国际象棋、将棋程序依赖几十年手工打磨的评估函数和搜索技巧，无法迁移到别的问题。",
  "方法：一个网络输出走法概率和局面评估，指导蒙特卡洛树搜索自我对弈；策略学搜索结果、价值学最终胜负；三种棋共用一套设置。",
  "结果：国际象棋 4 小时超过 Stockfish，百局 28 胜 72 和 0 负；将棋 90 胜 8 负；围棋胜 3 天版 AlphaGo Zero 60 局。",
  "细节：从人类开局出发时执黑在 3 种开局里负多胜少；将棋对局关掉了“入玉”宣言规则；围棋完整训练用了约 34 小时。"],
 "paper": {"title": "Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm",
           "authors": "David Silver, Thomas Hubert, Julian Schrittwieser 等（共 13 位作者）",
           "org": "Google DeepMind", "venue": "arXiv 预印本（正式版见 Science 2018）", "year": 2017, "arxiv": "1712.01815", "url": U},
 "cover": {"headline": "从零自学三种棋", "highlight": "网络 ＋ 搜索 ＋ 自我对弈",
           "glyph": {"kind": "flow", "nodes": [{"label": "只给规则"}, {"label": "自我对弈", "tone": "hi"}, {"label": "超过冠军程序"}]}},
 "sections": sections,
 "sources": {"main": {"title": "Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm（arXiv v1）", "publisher": "arXiv", "date": "2017-12-05", "url": U},
             "note": "本文依据 arXiv 第 1 版预印本，不是 2018 年《科学》正式版。Elo 差距换算、训练进度推算、输入输出规模乘法、开局表逐项加总由本站计算。《科学》正式版、Leela Chess Zero、KataGo、NNUE、MuZero、AlphaTensor 等后续情况来自其他公开资料，不在本文里。"},
 "claims": [{"text": c[0], "value": c[1], "source_url": U, "quote": c[2], "as_written": c[3]} for c in claims],
 "status": "published", "verified": False,
 "pipeline": {"tier": "primary", "writer": "论文精读"}
}
json.dump(a, open(ROOT + f"/content/articles/{a['slug']}.json", "w"), ensure_ascii=False, indent=2)
print("ok")
