import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

def axes(x0,y0,x1,y1):
    return line(f"M{x0} {y1} H{x1}",INK,.8)+line(f"M{x0} {y1} V{y0}",INK,.8)
def poly(pts,c,w=1.3,dash=None):
    pp=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    d=f" stroke-dasharray='{dash}'" if dash else ""
    return f"<polyline points='{pp}' fill='none' stroke='{c}' stroke-width='{w}'{d}/>"

ps=[0.30,0.45,0.58,0.69,0.78,0.85,0.90,0.94,0.97]

# mir-math：同一批输出，两种打分
b=T(120,12,"same model outputs, two ways to score them",7,GREY,700)
b+=T(64,25,"exact match (all L tokens right)",4.8,RED,700)+T(176,25,"− token edit distance (higher = better)",4.8,BLUE,700)
b+=axes(16,30,112,84)+axes(128,30,224,84)
X=lambda i,x0:x0+4+i*11
cols=[GREY,BLUE,GOLD,RED,JADE]
for L in (1,3,5):
    c={1:GREY,3:GOLD,5:RED}[L]
    b+=poly([(X(i,16),84-(p**L)*52) for i,p in enumerate(ps)],c)
    b+=poly([(X(i,128),32+L*(1-p)*10.4) for i,p in enumerate(ps)],{1:GREY,3:GOLD,5:BLUE}[L])
b+=T(22,62,"L=1",4.4,GREY,700,"start")+T(110,72,"L=5",4.4,RED,700,"end")
b+=T(134,46,"L=1",4.4,GREY,700,"start")+T(140,74,"L=5",4.4,BLUE,700,"start")
b+=T(64,92,"jumps late, looks emergent",4.8,RED,700)+T(176,92,"improves steadily",4.8,BLUE,700)
b+=T(120,101,"illustration: per-token accuracy rises smoothly with scale",4.4,GREY,700)
save("mir-math",240,104,b)

# mir-resolution：测试题太少，小模型看起来是零
b=T(120,12,"too few test questions hide small-but-real skill",6.8,GREY,700)
rows=[("small model",0.002),("medium model",0.02),("large model",0.3)]
b+=T(92,28,"true accuracy",5,INK,700)+T(150,28,"100 questions",5,RED,700)+T(204,28,"10,000 questions",5,JADE,700)
for i,(n,v) in enumerate(rows):
    y=40+i*14
    m100=round(v*100)/100; m10k=round(v*10000)/10000
    b+=T(52,y,n,5,INK,700,"end")+T(92,y,f"{v:.1%}",5,INK,700)+T(150,y,f"{m100:.0%}",5,RED,700)+T(204,y,f"{m10k:.2%}",5,JADE,700)
b+=T(120,90,"the smallest non-zero score you can see is 1 / (number of questions)",5,INK,700)
save("mir-resolution",240,96,b)

# mir-metrics：涌现集中在两种指标上
b=T(120,12,"where the claimed emergent abilities came from",6.8,GREY,700)
b+=box(14,26,212,16,"#e4e1d8",GREY,2,.6)
b+=box(14,26,212*0.92,16,RED2,RED,2,.8)+T(14+106*0.92,37,"> 92%: multiple choice grade or exact string match",4.8,RED,700)
b+=T(120,58,"BIG-Bench has 39 preferred metrics",5.4,INK,700)
for k in range(39):
    x=24+k*5.1; on=k<4
    b+=box(x,64,4,8,RED2 if on else "#e4e1d8",RED if on else GREY,.5,.4)
b+=T(120,84,"emergence shows up under only 4 of them (hand-labelled)",5,RED,700)
save("mir-metrics",240,92,b)

# mir-brier：换成 Brier 分数，突变消失
b=T(120,12,"LaMDA on BIG-Bench: same outputs, different metric",6.6,GREY,700)
b+=T(64,25,"multiple choice grade",5,RED,700)+T(176,25,"Brier score (lower = better)",5,BLUE,700)
b+=axes(16,30,112,84)+axes(128,30,224,84)
xs=[22,34,46,58,70,82,94,106]
mc=[78,78,77.5,78,77,76,60,44]; br=[38,43,48,53,58,63,69,76]
b+=poly(list(zip(xs,mc)),RED)+poly([(x+112,y) for x,y in zip(xs,br)],BLUE)
for x,y in zip(xs,mc): b+=circ(x,y,1.6,"#fff",RED,.7)
for x,y in zip(xs,br): b+=circ(x+112,y,1.6,"#fff",BLUE,.7)
b+=T(64,93,"flat, then a jump",4.8,RED,700)+T(176,93,"steady improvement",4.8,BLUE,700)
b+=T(120,101,"sketch of the paper's Figure 6",4.4,GREY,700)
save("mir-brier",240,104,b)

# mir-vision：故意造出来的“涌现”
b=T(120,12,"manufacturing emergence in a vision model",7,GREY,700)
b+=axes(30,24,220,82)
acc=[0.2,0.35,0.5,0.62,0.72,0.8,0.86,0.9,0.93]
XX=lambda i:38+i*22
for K,c in ((1,BLUE),(3,GOLD),(5,RED)):
    b+=poly([(XX(i),82-(a**K)*54) for i,a in enumerate(acc)],c)
b+=T(218,30,"score per image",4.6,BLUE,700,"end")+T(218,52,"all 5 right",4.6,RED,700,"end")
b+=T(125,91,"model size →   (MNIST, Omniglot, CIFAR100 autoencoders)",4.6,INK,700)
b+=T(125,99,"redefine success as 'get all K right' and a jump appears",4.6,RED,700)
save("mir-vision",240,104,b)

# mir-sample：只有 4 个 GPT-3 尺寸可查
b=T(120,12,"how many model sizes the paper could query",6.8,GREY,700)
X=lambda n:24+(math.log10(n)-8)*56
b+=line("M20 54 H224",INK,.8)
for e in (8,9,10,11,12): b+=line(f"M{X(10**e)} 52 V56",INK,.6)+T(X(10**e),64,f"1e{e}",4.4,GREY,700)
for n,l in ((350e6,"350M"),(1.3e9,"1.3B"),(6.7e9,"6.7B"),(175e9,"175B")):
    b+=circ(X(n),54,3,JADE2,JADE,.9)+T(X(n),44,l,5,JADE,700)
b+=T(120,80,"4 points across ~500× in size: a big gap before 175B",5.2,INK,700)
b+=T(120,90,"OpenAI API, as of 2023-03-15",4.6,GREY,700)
save("mir-sample",240,96,b)

# mir-count：多重比较的数，算一算
b=T(120,12,"how many task-metric-model triplets?",7,GREY,700)
b+=box(16,24,208,22,WARM,GREY,3,.8)+T(120,38,"220 tasks × 40 metrics × 10 families = 88,000",5.6,INK,700)
b+=box(16,52,208,22,RED2,RED,3,.8)+T(120,66,"the paper writes ~10^6 (about 11× more)",5.6,RED,700)
b+=T(120,86,"and most tasks use 1–3 metrics, not ~40",5.2,INK,700)
save("mir-count",240,92,b)

# mir-debate：两边各说了什么
b=T(120,12,"the debate in one picture",7.2,GREY,700)
b+=box(10,22,108,66,BLUE2,BLUE,4,1)+T(64,33,"Mirage (Schaeffer et al.)",5.2,BLUE,700)
for i,s in enumerate(["the jump comes from the metric","smooth metric → smooth curve","more test data → no zeros","emergence may not be real"]):
    b+=T(64,45+i*10,s,4.6,INK,700)
b+=box(122,22,108,66,JADE2,JADE,4,1)+T(176,33,"Wei (reply, 2023)",5.2,JADE,700)
for i,s in enumerate(["users want exact answers","smooth metrics haven't","predicted the jump","some kinks persist"]):
    b+=T(176,45+i*10,s,4.6,INK,700)
b+=T(120,98,"both agree: per-token progress is smooth",5,INK,700)
save("mir-debate",240,104,b)
print("ok")
