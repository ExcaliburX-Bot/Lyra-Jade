import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

def steps(x0,y0,marks,w=92):
    b=""
    for i,(t,m,c) in enumerate(marks):
        y=y0+i*13
        b+=T(x0,y,t,7.5,INK,600,"start")+T(x0+w,y,m,8.5,c,700,"end")
    return b

# lv-grade：只看答案 vs 一步步批改
b=T(60,14,"grade the answer",8,GREY,700)+T(180,14,"grade every step",8,JADE,700)
b+=box(8,22,104,70,PAPER,GREY,6,1.2)+box(128,22,104,70,PAPER,JADE,6,1.4)
lines=["step 1","step 2","step 3","step 4","answer: 7"]
b+=steps(16,35,[(l,"",INK) for l in lines[:-1]]+[("answer: 7","✗",RED)])
b+=steps(136,35,[("step 1","✓",JADE),("step 2","✓",JADE),("step 3","✗",RED),("step 4","",INK),("answer: 7","",INK)])
b+=line("M120 20 V94",GREY,1,dash="3 3")
save("lv-grade",240,98,b)

# lv-bestofn：从一摞答卷里挑一份
b=T(120,14,"N answers → judge picks one",8,GREY,700)
for i in range(6):
    x=6+(i%3)*38; y=24+(i//3)*34
    b+=box(x,y,32,30,PAPER,INK,3,1)+T(x+16,y+20,"✓" if i in (1,4) else "✗",9,JADE if i in (1,4) else RED,700)
b+=line("M132 52 H150",INK,1.4,arrow=True)+person(166,60,0.9)+T(166,98,"reward model",7,INK,700)
b+=line("M182 52 H198",INK,1.4,arrow=True)+box(200,34,30,38,PAPER,JADE,3,1.6)+T(215,58,"✓",11,JADE,700)
save("lv-bestofn",240,104,b)

# lv-first：批到第一个错为止
b=T(120,14,"label until the first mistake",8,GREY,700)
labs=[("1","+",JADE),("2","+",JADE),("3","−",RED),("4","",GREY),("5","",GREY)]
for i,(n,m,c) in enumerate(labs):
    x=14+i*44
    b+=box(x,28,36,30,PAPER,c,5,1.4 if m else 1,dash=None if m else "3 3")+T(x+18,40,"step "+n,7,INK,600)+T(x+18,54,m if m else "—",10,c,700)
b+=T(160,78,"stop labelling here",7.5,RED,700)+line("M106 72 V62",RED,1.2,arrow=True)
save("lv-first",240,88,b)

# lv-lucky：蒙对的答案
b=box(10,20,112,64,PAPER,GOLD,6,1.4)+T(66,34,"wrong work…",8,INK,700)+T(66,48,"2 × 3 = 5  ✗",8,RED,700)+T(66,62,"5 + 1 = 6",8,INK,600)+T(66,78,"answer 6 ✓ (lucky)",8,GOLD,700)
b+=T(180,36,"answer-only:",7.5,INK,700)+T(180,50,"full marks ✓",8,GOLD,700)+T(180,66,"step-by-step:",7.5,INK,700)+T(180,80,"caught at step 1 ✗",8,JADE,700)
save("lv-lucky",240,92,b)

# lv-chain：链条每一环
b=T(120,14,"score = product of step scores",8,GREY,700)
ps=[0.99,0.98,0.97,0.40,0.95]
for i,p in enumerate(ps):
    x=16+i*42; c=RED if p<0.5 else JADE
    b+=f"<ellipse cx='{x+16}' cy='44' rx='18' ry='11' fill='none' stroke='{c}' stroke-width='{3 if p<0.5 else 2}' {'stroke-dasharray=\"4 3\"' if p<0.5 else ''}/>"+T(x+16,68,f"{p:.2f}",8,c,700)
b+=T(120,88,"0.99×0.98×0.97×0.40×0.95 ≈ 0.36",8,INK,700)
save("lv-chain",240,96,b)

# lv-teacher：大老师代替人工批改
b=person(30,56,1.1)+T(30,98,"humans",7.5,INK,700)+T(30,18,"costly",7.5,RED,700)
b+=line("M50 50 H76",GREY,1.3,arrow=True)+box(80,30,64,34,PAPER,JADE,6,1.5)+T(112,45,"PRM-large",8,JADE,700)+T(112,57,"labels for",7,INK,600)
b+=line("M146 47 H170",JADE,1.3,arrow=True)+box(172,30,60,34,PAPER,BLUE,6,1.3)+T(202,45,"small RMs",8,BLUE,700)+T(202,57,"cheap trials",7,INK,600)
b+=T(140,84,"one strong grader stands in for people",7.5,GREY,700)
save("lv-teacher",240,104,b)

# lv-active：错题本收难缠的题
b=T(120,14,"which wrong answers to label?",8,GREY,700)
b+=box(10,24,100,56,PAPER,GREY,6,1.2)+T(60,40,"obvious mistakes",7.5,GREY,700)+T(60,56,"easy to spot",7.5,INK,600)+T(60,70,"little to learn",7.5,GREY,600)
b+=box(130,24,100,56,PAPER,JADE,6,1.6)+T(180,40,"convincing but wrong",7.5,JADE,700)+T(180,56,"fooled the PRM",7.5,INK,600)+T(180,70,"label these ✓",7.5,JADE,700)
save("lv-active",240,88,b)

# lv-credit：输了比赛找原因
b=box(10,24,96,52,PAPER,GREY,6,1.2)+T(58,40,"final score",8,GREY,700)+T(58,60,"1 : 2",12,INK,700)+T(58,90,"who erred? ?",7.5,GREY,700)
b+=box(124,24,108,52,PAPER,JADE,6,1.4)+T(178,38,"replay",8,JADE,700)
for i,(t,c) in enumerate([("10' ok",JADE),("35' ok",JADE),("60' slip!",RED)]):
    b+=T(178,52+i*10,t,7.5,c,700)
b+=T(178,90,"error located ✓",7.5,JADE,700)
save("lv-credit",240,96,b)
