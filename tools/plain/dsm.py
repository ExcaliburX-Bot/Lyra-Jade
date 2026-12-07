import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# dsm-pipeline：从网页里一轮轮捞数学
b=T(120,12,"mining math pages from Common Crawl, 4 rounds",7.2,GREY,700)
nodes=[(40,36,"math seed",GOLD,GOLD2),(120,36,"fastText filter",BLUE,BLUE2),(200,36,"math pages",JADE,JADE2),(160,76,"math domains",BLUE,BLUE2),(80,76,"label URLs",GOLD,GOLD2)]
for x,y,l,s,f in nodes: b+=box(x-30,y-9,60,18,f,s,3,1)+T(x,y+2,l,5.6,s,700)
b+=line("M70 36 H90",GREY,1,arrow=True)+line("M150 36 H170",GREY,1,arrow=True)+line("M200 45 L178 67",GREY,1,arrow=True)+line("M130 76 H110",GREY,1,arrow=True)+line("M60 67 L44 45",GREY,1,arrow=True)
b+=T(200,24,"from 40B pages",4.8,GREY,700)
b+=T(120,100,"→ 35.5M pages, 120B tokens (round 4 added ~2%)",5.8,INK,700)
save("dsm-pipeline",240,106,b)

# dsm-corpus：同样训 150B token，用哪份数学语料
b=T(120,12,"1.3B model, 150B tokens on each math corpus: GSM8K",7,GREY,700)
rows=[("no math",2.9,"–"),("MathPile",2.7,"8.9B"),("OpenWebMath",11.5,"13.6B"),("Proof-Pile-2",14.3,"51.9B"),("DeepSeekMath",23.8,"120.2B")]
for i,(l,v,sz) in enumerate(rows):
    y=24+i*15
    c=JADE if i==4 else GREY
    b+=T(66,y+8,l,5.6,c,700,"end")+box(72,y,v*4.6,9,JADE2 if i==4 else "#e4e1d8",c,1.5,.8)+T(76+v*4.6,y+7.5,f"{v}%",5.2,c,700,"start")
    b+=T(226,y+7.5,sz,5,GREY,700,"end")
b+=T(226,20,"corpus size",4.8,GREY,700,"end")
b+=T(120,104,"bigger and cleaner wins; small corpora get repeated",5.8,INK,700)
save("dsm-corpus",240,110,b)

# dsm-mix：500B 继续预训练的配方
b=T(120,12,"500B tokens of continued pre-training",7.5,GREY,700)
segs=[("DeepSeekMath web 56%",56,JADE,JADE2),("Algebraic 4%",4,GOLD,GOLD2),("arXiv 10%",10,RED,RED2),("code 20%",20,BLUE,BLUE2),("text 10%",10,GREY,"#e4e1d8")]
x=14
for l,v,s,f in segs:
    w=v*2.12; b+=box(x,26,w,18,f,s,1,.8); x+=w
labs=[(14+56*1.06,"math web 56%",JADE),(14+56*2.12+2,"4%",GOLD),(14+60*2.12+10.6,"arXiv 10%",RED),(14+70*2.12+21.2,"code 20%",BLUE),(14+90*2.12+10.6,"text 10%",GREY)]
for x,l,c in labs: b+=T(x,58 if l!="4%" else 22,l,5.4,c,700)
b+=T(120,78,"start: DeepSeek-Coder-v1.5 7B (code first)",6,INK,700)
b+=T(120,94,"the 120B math corpus is read about 2.3 times",5.8,JADE,700)
save("dsm-mix",240,100,b)

# dsm-ppo-grpo：去掉价值模型
b=T(120,12,"PPO keeps 4 models; GRPO drops the critic",7.5,GREY,700)
b+=T(20,30,"PPO",6.4,INK,700,"start")
for i,(l,s,f) in enumerate([("policy",JADE,JADE2),("reference",GREY,"#e4e1d8"),("reward",GOLD,GOLD2),("value",RED,RED2)]):
    b+=box(48+i*46,22,42,14,f,s,3,1)+T(69+i*46,32,l,5.4,s,700)
b+=T(20,62,"GRPO",6.4,INK,700,"start")
for i,(l,s,f) in enumerate([("policy",JADE,JADE2),("reference",GREY,"#e4e1d8"),("reward",GOLD,GOLD2)]):
    b+=box(48+i*46,54,42,14,f,s,3,1)+T(69+i*46,64,l,5.4,s,700)
b+=box(186,54,42,14,"none",RED,3,1,"3 2")+T(207,64,"no value",5.2,RED,700)
b+=T(120,86,"baseline = average reward of G answers to the same question",5.6,INK,700)
b+=T(120,98,"(G = 64 in DeepSeekMath)",5.2,GREY,700)
save("dsm-ppo-grpo",240,104,b)

# dsm-adv：答对的人越少，奖励越大
b=T(120,12,"advantage when k of 64 answers are correct",7.2,GREY,700)
ks=[1,8,32,56]
z=62
for i,k in enumerate(ks):
    p=k/64; up=math.sqrt((1-p)/p); dn=math.sqrt(p/(1-p))
    x=30+i*52
    b+=box(x,z-up*4.2,14,up*4.2,JADE2,JADE,1,.6)+box(x+16,z,14,dn*4.2,RED2,RED,1,.6)
    b+=T(x+7,z-up*4.2-2,f"+{up:.2f}",4.8,JADE,700)+T(x+23,z+dn*4.2+6,f"−{dn:.2f}",4.8,RED,700)+T(x+15,100,f"k = {k}",5.4,INK,700)
b+=line(f"M22 {z} H226",INK,.8,op=.5)
b+=T(212,30,"right",5,JADE,700)+T(212,84,"wrong",5,RED,700)
save("dsm-adv",240,106,b)

# dsm-rlgain：强化学习前后
b=T(120,12,"DeepSeekMath-Instruct → after GRPO (no tools)",7.2,GREY,700)
data=[("GSM8K",82.9,88.2),("MATH",46.8,51.7),("MGSM-zh",73.2,79.6),("CMATH",84.6,88.8)]
for i,(l,a,m) in enumerate(data):
    x=24+i*52
    b+=box(x,86-a*0.65,16,a*0.65,"#e4e1d8",GREY,1,.6)+box(x+18,86-m*0.65,16,m*0.65,JADE2,JADE,1,.6)
    b+=T(x+26,84-m*0.65,f"{m}",4.8,JADE,700)+T(x+8,84-a*0.65,f"{a}",4.6,GREY,700)+T(x+17,95,l,5.4,INK,700)
b+=T(120,105,"RL only saw GSM8K and MATH questions",5.6,JADE,700)
save("dsm-rlgain",240,110,b)

# dsm-arxiv：arXiv 论文的作用很混杂
b=T(120,12,"7B trained 40B tokens on arXiv-only data",7.2,GREY,700)
data=[("GSM8K",29.0,23.6,28.1),("MMLU-STEM",38.1,35.8,35.2),("SAT",40.6,46.9,50.0),("Gaokao QA",21.1,25.6,24.8)]
for i,(l,a,b1,c) in enumerate(data):
    x=20+i*52
    for k,(v,s,f) in enumerate([(a,GREY,"#e4e1d8"),(b1,BLUE,BLUE2),(c,GOLD,GOLD2)]):
        b+=box(x+k*14,84-v*1.1,12,v*1.1,f,s,1,.6)
    b+=T(x+20,94,l,5,INK,700)
b+=box(28,100,6,5,"#e4e1d8",GREY,1,.5)+T(37,104.5,"no arXiv",4.8,GREY,700,"start")+box(90,100,6,5,BLUE2,BLUE,1,.5)+T(99,104.5,"MathPile",4.8,BLUE,700,"start")+box(150,100,6,5,GOLD2,GOLD,1,.5)+T(159,104.5,"ArXiv-RedPajama",4.8,GOLD,700,"start")
save("dsm-arxiv",240,110,b)

# dsm-code：先学代码再学数学
b=T(120,12,"1.3B: what to train before 150B math tokens",7.2,GREY,700)
data=[("GSM8K",19.1,21.9),("MATH",14.4,15.3),("GSM8K+Python",14.3,17.4),("MATH+Python",6.7,9.4)]
for i,(l,a,m) in enumerate(data):
    x=22+i*52
    b+=box(x,84-a*2.6,16,a*2.6,"#e4e1d8",GREY,1,.6)+box(x+18,84-m*2.6,16,m*2.6,JADE2,JADE,1,.6)
    b+=T(x+26,82-m*2.6,f"{m}",4.8,JADE,700)+T(x+8,82-a*2.6,f"{a}",4.6,GREY,700)+T(x+17,94,l,4.8,INK,700)
b+=box(40,100,6,5,"#e4e1d8",GREY,1,.5)+T(49,104.5,"400B general text first",4.8,GREY,700,"start")+box(140,100,6,5,JADE2,JADE,1,.5)+T(149,104.5,"400B code first",4.8,JADE,700,"start")
save("dsm-code",240,110,b)

# dsm-majpass：强化学习提高的是“多数票”，不是“上限”（示意）
b=T(120,12,"what RL changed (illustration of Figure 7)",7.2,GREY,700)
X=lambda k:30+math.log2(k)/6*190
b+=line("M"+" L".join(f"{X(k):.1f} {80-28*math.log2(k)/6-30:.1f}" for k in [1,2,4,8,16,32,64]),BLUE,1.4,"3 2")
b+=line("M"+" L".join(f"{X(k):.1f} {80-28*math.log2(k)/6-30:.1f}" for k in [1,2,4,8,16,32,64]),JADE,1.4,op=.6)
b+=line("M"+" L".join(f"{X(k):.1f} {84-14*math.log2(k)/6:.1f}" for k in [1,2,4,8,16,32,64]),GREY,1.4,"3 2")
b+=line("M"+" L".join(f"{X(k):.1f} {76-12*math.log2(k)/6:.1f}" for k in [1,2,4,8,16,32,64]),JADE,1.6)
b+=T(110,26,"pass@K: about the same",5.4,BLUE,700)
b+=T(150,96,"maj@K: RL higher",5.4,JADE,700)
for k in [1,4,16,64]: b+=T(X(k),104,str(k),5,GREY,700)
save("dsm-majpass",240,108,b)
print("ok")
