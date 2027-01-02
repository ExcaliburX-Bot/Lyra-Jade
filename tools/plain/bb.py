import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
import math

# bb-crowd：一份考卷，四百五十人一起出
b=T(120,12,"a benchmark built by pull requests",7,GREY,700)
steps=[("write a task",JADE,JADE2),("open a PR",BLUE,BLUE2),("peer review",GOLD,GOLD2),("merged",JADE,JADE2)]
for i,(n,c,f) in enumerate(steps):
    x=12+i*56
    b+=box(x,22,48,17,f,c,3,.8)+T(x+24,33,n,5,c,700)
    if i<3: b+=line(f"M{x+48} 30.5 H{x+56}",GREY,.7,arrow=True)
b+=T(120,50,"task authors become paper authors: 450 people, 132 institutions",4.6,INK,700)
b+=sep(57)
b+=box(12,64,173,13,JADE2,JADE,2,.6)+T(98,72.8,"JSON tasks ~80%: inputs + targets, scored by a fixed metric",4.2,JADE,700)
b+=box(187,64,41,13,BLUE2,BLUE,2,.6)+T(207,72.8,"Python ~20%",4.2,BLUE,700)
b+=T(120,88,"BIG-bench Lite: 24 JSON tasks picked for a cheap, quick run",4.4,GOLD,700)
b+=T(120,97,"every file carries a canary string so it can be kept out of training data",4,GREY,700)
save("bb-crowd",240,104,b)

# bb-norm：归一化分数
b=T(120,12,"each task's preferred metric is rescaled to a common 0–100",6.4,GREY,700)
X=lambda v:30+v*1.8
b+=line(f"M{X(-5)} 44 H{X(105)}",INK,.8)
for v,lab,c in ((0,"low score",RED),(100,"high score",JADE)):
    b+=line(f"M{X(v)} 39 V49",c,1)+T(X(v),56,f"{v}",4.6,c,700)+T(X(v),62,lab,4,c,700)
b+=circ(X(24),44,2.6,GOLD2,GOLD,.9)+T(X(24),35,"24",4.6,GOLD,700)
b+=T(120,74,"example: 4 choices, chance 25% set as the low score",4.4,INK,700)
b+=T(120,82,"a raw 43% becomes 100 × (43 − 25) ÷ (100 − 25) = 24",4.6,GOLD,700)
b+=T(120,94,"below the low score goes negative; aggregate = mean over tasks",4.2,GREY,700)
save("bb-norm",240,102,b)

# bb-models：三家模型的尺寸
b=T(120,12,"three model families, by non-embedding parameters (log scale)",6.2,GREY,700)
lx=lambda p:24+(math.log10(p)-6)*33
for e,lab in ((6,"1M"),(7,"10M"),(8,"100M"),(9,"1B"),(10,"10B"),(11,"100B"),(12,"1T")):
    b+=line(f"M{lx(10**e)} 20 V78",GREY,.4,"1 2")+T(lx(10**e),86,lab,4.2,GREY,700)
fam=[("BIG-G dense",[2.1e6,16.8e6,56.6e6,134e6,262e6,453e6,1.07e9,2.1e9,3.6e9,8.6e9,29e9,137e9],JADE,JADE2,30),
     ("BIG-G sparse",[51e6,212e6,495e6,1.7e9,2.7e9,3.9e9,7.3e9,11.8e9,24.7e9,46e9],BLUE,BLUE2,46),
     ("GPT-3 family",[125e6,350e6,760e6,1.3e9,2.7e9,6.7e9,13e9,175e9],RED,RED2,62)]
for n,vals,c,f,y in fam:
    b+=T(lx(vals[0])-3,y+1.5,n,4.2,c,700,"end") if lx(vals[0])>60 else T(lx(vals[-1])+4,y+1.5,n,4.2,c,700,"start")
    for v in vals: b+=circ(lx(v),y,1.7,f,c,.7)
b+=circ(lx(540e9),74,2,GOLD2,GOLD,.8)+T(lx(540e9)-4,75.5,"PaLM (later added)",4,GOLD,700,"end")
b+=T(120,97,"sparse: total parameters shown; compute per token is far smaller",4.2,INK,700)
save("bb-models",240,104,b)

# bb-sparse：稀疏模型
b=T(120,12,"sparse layer: 32 experts, each token goes to 2",6.6,GREY,700)
b+=box(14,34,30,14,GOLD2,GOLD,3,.8)+T(29,43,"token",4.6,GOLD,700)
b+=box(54,34,26,14,PAPER,INK,3,.6)+T(67,43,"router",4.4,INK,700)
b+=line("M44 41 H54",GREY,.7,arrow=True)
for i in range(16):
    x=92+i*8.6; on=i in (2,11)
    b+=box(x,24 if i%2==0 else 44,7,12,JADE2 if on else WARM,JADE if on else GREY,1.5,.5)
b+=line("M80 41 L111 37",JADE,.8,arrow=True)+line("M80 41 L185 49",JADE,.8,arrow=True)
b+=T(160,66,"(16 of the 32 drawn)",3.8,GREY,700)
b+=sep(72)
b+=T(120,82,"parameters grow ~32×, compute per token only ~1.25×",4.6,INK,700)
b+=T(120,92,"same score at ~half the compute; same calibration at ~1/10 the FLOP-matched size",4.4,BLUE,700)
save("bb-sparse",240,100,b)

# bb-lb：线性度与突破度（示意）
b=T(120,12,"two shapes of improvement (schematic, not data)",6.6,GREY,700)
def curve(x0,ys,c,dx=11):
    pts=" ".join(f"{x0+i*dx},{80-y*0.5}" for i,y in enumerate(ys))
    s=f"<polyline points='{pts}' fill='none' stroke='{c}' stroke-width='1.4' stroke-linejoin='round'/>"
    for i,y in enumerate(ys): s+=circ(x0+i*dx,80-y*0.5,1.5,PAPER,c,.7)
    return s
b+=line("M16 80 H112",INK,.5)+line("M128 80 H224",INK,.5)
b+=curve(20,[5,14,22,31,40,48,57,66,75],JADE)+curve(132,[4,5,3,5,4,6,5,48,82],RED)
b+=T(64,26,"high linearity",5,JADE,700)+T(176,26,"high breakthroughness",5,RED,700)
b+=T(64,88,"every step up is about the same size",4.1,INK,700)+T(176,88,"flat steps, then a jump",4.1,INK,700)
b+=T(64,96,"often knowledge / memorization",4,GREY,700)+T(176,96,"often multi-step, or all-or-nothing scoring",4,GREY,700)
save("bb-lb",240,102,b)

# bb-steps：k 步连乘
b=T(120,12,"five steps, each must be right: per-step accuracy rises evenly",6.2,GREY,700)
X=lambda v:34+(v-0.5)*400; Y=lambda v:82-v*0.6
b+=line(f"M{X(.5)} 82 H{X(.9)}",INK,.6)+line(f"M{X(.5)} 82 V20",INK,.6)
for p in (.5,.6,.7,.8,.9): b+=T(X(p),89,f"{int(p*100)}%",4.2,GREY,700)
b+=T(120,96,"per-step accuracy",4.2,GREY,700)
pts1=" ".join(f"{X(p)},{Y(p*100)}" for p in (.5,.6,.7,.8,.9))
pts5=" ".join(f"{X(p)},{Y(p**5*100)}" for p in (.5,.6,.7,.8,.9))
b+=f"<polyline points='{pts1}' fill='none' stroke='{BLUE}' stroke-width='1.3' stroke-dasharray='2 2'/>"
b+=f"<polyline points='{pts5}' fill='none' stroke='{RED}' stroke-width='1.6'/>"
for p in (.5,.6,.7,.8,.9):
    v=p**5*100; b+=circ(X(p),Y(v),1.7,RED2,RED,.7)+T(X(p)+2,Y(v)-3,f"{v:.0f}%",4,RED,700,"start")
b+=T(X(.9)+4,Y(90)+1,"one step",4.2,BLUE,700,"start")+T(X(.9)+4,Y(59)+8,"whole task",4.2,RED,700,"start")
save("bb-steps",240,102,b)

# bb-chess：合法着法在涨，将杀没涨（示意）
b=T(120,12,"checkmate_in_one: the same answers, two ways to score (schematic)",6,GREY,700)
xs=[24+i*17 for i in range(12)]
legal=[0,8,15,22,30,38,46,55,63,72,80,88]
mate=[0,0,0,0,0,0,0,0,0,0,0,1]
b+=line("M20 80 H220",INK,.5)
b+="<polyline points='"+" ".join(f"{x},{80-v*0.6}" for x,v in zip(xs,legal))+f"' fill='none' stroke='{JADE}' stroke-width='1.5'/>"
b+="<polyline points='"+" ".join(f"{x},{80-v*0.6}" for x,v in zip(xs,mate))+f"' fill='none' stroke='{RED}' stroke-width='1.5'/>"
b+=T(150,34,"share of legal moves: climbs smoothly",4.6,JADE,700)
b+=T(150,74,"checkmates found: flat (largest model 6 of 1,024)",4.6,RED,700)
b+=T(24,88,"16M",4,GREY,700)+T(211,88,"128B",4,GREY,700)+T(120,88,"model size →",4,GREY,700)
b+=T(120,97,"a flat curve can hide a capability that is still growing",4.4,INK,700)
save("bb-chess",240,102,b)

# bb-format：同一个能力，三种问法（示意）
b=T(120,12,"cause_and_effect: one skill, three ways to ask (schematic)",6.2,GREY,700)
rows=[("score the sentence “A because B”",JADE,"rises with scale"),("ask which event caused the other",RED,"stays at chance"),("ask which event is the effect",RED,"stays at chance")]
for i,(q,c,r) in enumerate(rows):
    y=26+i*16
    b+=box(14,y,136,12,PAPER,c,3,.7)+T(18,y+7.8,q,4.3,c,700,"start")+line(f"M150 {y+6} H162",GREY,.7,arrow=True)+T(166,y+7.8,r,4.4,c,700,"start")
b+=sep(76)
b+=T(120,86,"listing the answer choices in the question also lowered scores",4.4,INK,700)
b+=T(120,95,"PaLM, added later, was much less sensitive to the format",4.3,GOLD,700)
save("bb-format",240,102,b)

# bb-lang：非英语任务（归一化后）
b=T(120,12,"low-resource language tasks, best model (raw → rescaled)",6.2,GREY,700)
rows=[("Swahili proverbs, 4 choices",43,25),("Kannada riddles, 4 choices",None,25),("language ID, 10 choices",17,10)]
X=lambda v:96+v*1.2
b+=line(f"M{X(0)} 72 H{X(100)}",INK,.6)
for v in (0,25,50,75,100): b+=T(X(v),79,str(v),4,GREY,700)
for i,(n,raw,ch) in enumerate(rows):
    y=26+i*15
    b+=T(92,y+3,n,4.3,INK,700,"end")+line(f"M{X(ch)} {y-4} V{y+4}",GREY,.8,"1.5 1.5")
    if raw is None:
        b+=T(X(ch)+4,y+2.4,"near chance",4.2,RED,700,"start")
    else:
        b+=circ(X(raw),y,2.2,BLUE2,BLUE,.8)+T(X(raw)+4,y+1.6,f"{raw}% → {(raw-ch)/(100-ch)*100:.0f}",4.2,BLUE,700,"start")
b+=T(120,90,"dashed tick = chance; rescaled with chance as the low score",4.2,GREY,700)
b+=T(120,98,"the models were trained on text with only ~6% non-English",4.2,INK,700)
save("bb-lang",240,104,b)
print("ok")
