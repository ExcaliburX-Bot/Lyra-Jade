import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# l2-pipeline
b=T(120,12,"how Llama 2-Chat was made",7.5,GREY,700)
st=[(10,"pretrain","2T tokens",GREY,"#e4e1d8"),(66,"SFT","27,540 examples",BLUE,BLUE2),(122,"reward models","1.4M comparisons",GOLD,GOLD2),(178,"RLHF V1–V5","rejection + PPO",JADE,JADE2)]
for x,a,c,s,f in st:
    b+=box(x,26,52,30,f,s,3,1)+T(x+26,38,a,6.4,s,700)+T(x+26,50,c,5.4,INK,700)
for x in (62,118,174): b+=line(f"M{x} 41 H{x+4}",GREY,1,arrow=True)
b+=line("M204 58 C204 82 148 82 148 60",GREY,1,"3 2",arrow=True)+T(176,90,"new samples → new comparisons, weekly",5.8,GREY,700)
b+=T(120,104,"the reward model is retrained on the latest model's outputs",6.2,INK,700)
save("l2-pipeline",240,110,b)

# l2-gqa
b=T(120,12,"how many key/value heads the query heads share",7.5,GREY,700)
def grp(x,lab,kv,c):
    s=T(x+32,28,lab,7,c,700)
    for i in range(8): s+=box(x+i*8,36,6,10,BLUE2,BLUE,1,.6)
    if kv==8:
        for i in range(8): s+=box(x+i*8,64,6,10,GOLD2,GOLD,1,.6)+line(f"M{x+i*8+3} 47 V63",GREY,.6)
    elif kv==1:
        s+=box(x+28,64,6,10,GOLD2,GOLD,1,.6)
        for i in range(8): s+=line(f"M{x+i*8+3} 47 L{x+31} 63",GREY,.6)
    else:
        for g in range(2):
            s+=box(x+12+g*32,64,6,10,GOLD2,GOLD,1,.6)
            for i in range(4): s+=line(f"M{x+(g*4+i)*8+3} 47 L{x+15+g*32} 63",GREY,.6)
    return s
b+=grp(12,"MHA",8,INK)+grp(88,"MQA",1,INK)+grp(164,"GQA",2,JADE)
b+=T(120,88,"blue = query heads   gold = key/value heads (cached)",6,GREY,700)
b+=T(120,101,"GQA: KV cache shrinks, quality stays close to MHA",6.3,INK,700)
save("l2-gqa",240,108,b)

# l2-tworm
b=T(120,12,"two reward models, one rule to pick",7.5,GREY,700)
b+=box(14,26,80,22,GOLD2,GOLD,3,1)+T(54,40,"helpfulness RM",6.5,GOLD,700)
b+=box(146,26,80,22,RED2,RED,3,1)+T(186,40,"safety RM",6.5,RED,700)
b+=box(52,62,136,24,PAPER,INK,3,1)+T(120,72,"risky prompt, or safety score",6,INK,700)+T(120,81,"under 0.15 → use the safety RM",6,RED,700)
b+=line("M54 48 L90 61",GREY,1)+line("M186 48 L150 61",GREY,1)
b+=T(120,100,"otherwise → use the helpfulness RM",6.3,GOLD,700)
save("l2-tworm",240,106,b)

# l2-margin
b=T(120,12,"a clearer preference demands a bigger score gap",7.5,GREY,700)
rows=[("significantly better",3,JADE),("better",2,JADE),("slightly better",1,GOLD),("negligibly better",0,GREY)]
for i,(l,m,c) in enumerate(rows):
    y=26+i*16
    b+=T(92,y+9,l,6.5,c,700,"end")+circ(104,y+5,3,PAPER,INK,1)
    b+=circ(104+m*26+6,y+5,3,c,c,1) if m else ""
    b+=line(f"M107 {y+5} H{104+m*26+3}",c,1.2) if m else ""
    b+=T(226,y+9,f"margin {m}",6.2,c,700,"end")
b+=T(120,98,"(\"large\" variant in Table 27: 3, 2, 1, 0)",6,GREY,700)
save("l2-margin",240,104,b)

# l2-rejection
b=T(120,12,"rejection sampling: write many, keep the best",7.5,GREY,700)
sc=[0.42,0.61,0.55,0.70,0.48,0.58]
for i,s in enumerate(sc):
    x=18+i*26; hi=s==max(sc)
    b+=box(x,30,20,26,JADE2 if hi else PAPER,JADE if hi else GREY,2,1)+T(x+10,46,f"{s:.2f}",5.6,JADE if hi else GREY,700)
b+=line("M178 43 H192",GREY,1,arrow=True)+box(196,30,32,26,JADE2,JADE,3,1)+T(212,41,"fine-",6,JADE,700)+T(212,50,"tune",6,JADE,700)
b+=T(96,70,"K answers from the 70B model, scored by the reward model",6,INK,700)
b+=T(120,88,"more samples → higher max, same median",6.3,GOLD,700)
b+=T(120,100,"smaller models learn from the 70B's best answers",6,GREY,700)
save("l2-rejection",240,106,b)

# l2-gatt
b=T(120,12,"Ghost Attention: remember the first instruction",7.5,GREY,700)
turns=["u1","a1","u2","a2","u3","a3"]
for i,t in enumerate(turns):
    x=14+i*36; isu=t[0]=="u"
    b+=box(x,32,30,16,BLUE2 if isu else PAPER,BLUE if isu else INK,3,1)+T(x+15,43,t,6.5,BLUE if isu else INK,700)
    if isu: b+=box(x,22,30,8,GOLD2,GOLD,2,.8)+T(x+15,28.5,"inst",5,GOLD,700)
b+=T(120,62,"1. attach “act as …” to every user turn, sample answers",6,INK,700)
b+=box(14,70,30,8,GOLD2,GOLD,2,.8)+T(29,76.5,"inst",5,GOLD,700)
b+=T(132,77,"2. keep it only in turn 1 for training",6,INK,700)
b+=T(120,94,"3. loss = 0 on earlier turns; learn only the last answer",6,INK,700)
save("l2-gatt",240,102,b)

# l2-batches
b=T(120,12,"weekly preference batches kept growing",7.5,GREY,700)
v=[5561,17072,30146,36206,49375,57746,84388,95235,127235,136729,136868,181293,210881,249356]
b+=bars(22,82,v,10,5,60,[JADE]*14)
b+=T(26,92,"1",6,GREY,700)+T(222,92,"14",6,GREY,700)+T(120,92,"batch",6,GREY,700)
b+=T(20,76,"5,561",6,INK,700,"start")+T(216,26,"249,356",6,JADE,700,"end")
b+=T(120,104,"1,418,091 comparisons in total",6.5,INK,700)
save("l2-batches",240,110,b)

# l2-ctxdist
b=T(120,12,"context distillation for safety",7.5,GREY,700)
b+=box(14,26,96,22,GOLD2,GOLD,3,1)+T(62,35,"“You are a safe and",5.8,GOLD,700)+T(62,44,"responsible assistant” + prompt",5.6,GOLD,700)
b+=line("M110 37 H128",GREY,1,arrow=True)+box(130,26,96,22,JADE2,JADE,3,1)+T(178,40,"safer answer",6.5,JADE,700)
b+=box(14,62,96,22,PAPER,INK,3,1)+T(62,76,"prompt only",6.5,INK,700)
b+=line("M178 48 V73 H112",GREY,1,arrow=True)+T(178,58,"train on it",5.8,GREY,700,"start")
b+=T(120,100,"kept only if the safety RM scores it higher",6.3,RED,700)
save("l2-ctxdist",240,106,b)
