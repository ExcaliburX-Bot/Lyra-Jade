# 小诗人 tiny_poet.py：从零练一个很小的 Transformer，看它从乱写，到写得像五言诗。
# 玲珑玉 Lyra-Jade 教程「大模型第 6 课」用的程序。在 Google Colab 里两行就能跑：
#   !curl -sO <本文件的网址>
#   !python tiny_poet.py
# 教材：github.com/Werneror/Poetry（MIT 许可）里的唐诗，程序会自己下载。
import csv, math, os, random, sys, time, urllib.request
import torch, torch.nn as nn, torch.nn.functional as F

# ── 可以改的地方 ─────────────────────────────
STEPS = 3000        # 练几次。越多越像，也越久
LOOK_BACK = True    # 准不准它“回头看”前面的字。改成 False，看看会怎样
POEMS = None        # 只给它几首诗来练。None 是全部；改成 20，看它背书
WIDTH, HEADS, LAYERS, BATCH = 128, 4, 3, 64
START = "举头望明"  # 给它一个开头，看它接什么
SEED = 1            # 换一个数字，结果会有一点不一样
for a in sys.argv[1:]:                     # 也可以写在命令后面：POEMS=20 START=明月
    k, v = a.split("="); globals()[k] = {"True": True, "False": False}.get(v, int(v) if v.isdigit() else v)
torch.manual_seed(SEED); random.seed(1)

# ── 1. 教材：只留每句五个字的诗，四句切成一段 ──────
URL = "https://raw.githubusercontent.com/Werneror/Poetry/4cfe49c06858e00d15f84d192fe5294295f79689/%E5%94%90.csv"
if not os.path.exists("tang.csv"): urllib.request.urlretrieve(URL, "tang.csv")
poems = []
for row in csv.DictReader(open("tang.csv", encoding="utf-8")):
    lines = row["内容"].replace("。", "，").strip("，").split("，")
    if len(lines) % 4 == 0 and all(len(s) == 5 and all("\u4e00" <= c <= "\u9fff" for c in s) for s in lines):
        poems.append(["{}，{}。{}，{}。".format(*lines[i:i + 4]) for i in range(0, len(lines), 4)])
random.shuffle(poems)
def cut(p): return [s for s in p.replace("。", "，").split("，") if s]      # 一段切成一句一句
exam, study = poems[:500], poems[500:]     # 留五百首当考题，不给它练
seen = {s for x in study for p in x for s in cut(p)}
exam = [x for x in exam if not any(s in seen for p in x for s in cut(p))]  # 有一句在教材里出现过的，不能当考题
if POEMS: study = study[:POEMS]
study, exam = [p for x in study for p in x], [p for x in exam for p in x]
count = {}
for p in study:
    for c in p: count[c] = count.get(c, 0) + 1
chars = ["□"] + sorted(c for c in count if POEMS or count[c] >= 5)   # □ 代表太少见的字，也当开头
idx = {c: i for i, c in enumerate(chars)}
def encode(ps): return torch.tensor([[0] + [idx.get(c, 0) for c in p] for p in ps])
study_t, exam_t = encode(study), encode(exam)
print(f"练习 {len(study)} 段，考题 {len(exam)} 段，认识 {len(chars)} 个字")

# ── 2. 模型：一个很小的 Transformer ───────────────
class Layer(nn.Module):
    def __init__(self):
        super().__init__()
        self.ask, self.label, self.give = (nn.Linear(WIDTH, WIDTH, bias=False) for _ in range(3))
        self.join = nn.Linear(WIDTH, WIDTH)
        self.think = nn.Sequential(nn.Linear(WIDTH, 4 * WIDTH), nn.GELU(), nn.Linear(4 * WIDTH, WIDTH))
        self.n1, self.n2 = nn.LayerNorm(WIDTH), nn.LayerNorm(WIDTH)
    def forward(self, x):
        B, T, _ = x.shape; h = self.n1(x)
        q, k, v = (f(h).view(B, T, HEADS, -1).transpose(1, 2) for f in (self.ask, self.label, self.give))
        score = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))          # 每个字跟每个字，合不合
        may = torch.ones(T, T).tril() if LOOK_BACK else torch.eye(T)     # 只准看前面；或者只准看自己
        look = score.masked_fill(may == 0, -1e9).softmax(-1)             # 变成比例，加起来是一
        x = x + self.join((look @ v).transpose(1, 2).reshape(B, T, -1))  # 照比例，把别人的意思拿过来
        return x + self.think(self.n2(x))                                # 再自己想一想

class TinyPoet(nn.Module):
    def __init__(self):
        super().__init__()
        self.word, self.seat = nn.Embedding(len(chars), WIDTH), nn.Embedding(25, WIDTH)
        self.layers = nn.Sequential(*[Layer() for _ in range(LAYERS)])
        self.norm, self.guess = nn.LayerNorm(WIDTH), nn.Linear(WIDTH, len(chars), bias=False)
        self.guess.weight = self.word.weight
        nn.init.normal_(self.word.weight, std=0.02); nn.init.normal_(self.seat.weight, std=0.02)
    def forward(self, t):
        x = self.word(t) + self.seat(torch.arange(t.size(1)))            # 是什么字 + 坐在第几位
        return self.guess(self.norm(self.layers(x)))

def loss_on(model, t): return F.cross_entropy(model(t[:, :-1]).flatten(0, 1), t[:, 1:].flatten())

@torch.no_grad()
def write(model, n, start="", heat=0.8):
    t = encode([start] * n)
    for _ in range(24 - len(start)):
        p = (model(t)[:, -1] / heat).softmax(-1); p[:, 0] = 0            # 猜下一个字，按可能的大小来抽
        t = torch.cat([t, torch.multinomial(p, 1)], 1)
    return ["".join(chars[i] for i in r[1:]) for r in t.tolist()]

@torch.no_grad()
def exam_score(model): return sum(loss_on(model, b).item() * len(b) for b in exam_t.split(256)) / len(exam_t)

# ── 3. 练：看前面，猜下一个字，猜错就改一点点 ─────────
if __name__ == "__main__":
    model = TinyPoet(); print(f"模型里有 {sum(p.numel() for p in model.parameters()):,} 个可以调的数字")
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3); start = time.time()
    for step in range(STEPS + 1):
        if step in (0, 100, 300, 1000, 3000, 10000) or step == STEPS:
            s = exam_score(model)
            print(f"\n第 {step} 次（{time.time() - start:.0f} 秒）  考题分数 {s:.2f}（越低越好），好像在 {math.exp(s):.0f} 个字里面挑一个")
            for p in write(model, 2): print("   ", p)
        if step == STEPS: break
        loss = loss_on(model, study_t[torch.randint(len(study_t), (BATCH,))])
        opt.zero_grad(); loss.backward(); opt.step()
    lines, seen = [s for p in write(model, 500) for s in cut(p)], {s for p in study for s in cut(p)}
    print(f"\n它写了 {len(lines)} 句，其中 {sum(s in seen for s in lines) / len(lines):.1%} 跟教材里的句子一模一样")
    with torch.no_grad(): p, i = model(encode([START]))[0, -1].softmax(-1).topk(5)
    print(f"接在“{START}”后面，它最想写：" + "，".join(f"{chars[j]} {x:.1%}" for x, j in zip(p.tolist(), i.tolist())))
    for p in write(model, 3, START): print("   ", p)
