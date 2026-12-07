import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# dmoe-fine：把专家切细
b=T(120,12,"same parameters, cut into smaller experts",7.5,GREY,700)
b+=T(20,30,"16 experts, pick 2",5.6,INK,700,"start")
for i in range(16):
    on=i in (3,10)
    b+=box(20+i*12.5,34,10.5,12,JADE2 if on else "#e4e1d8",JADE if on else GREY,1.5,.8)
b+=T(226,30,"120 combos",5.6,GREY,700,"end")
b+=T(20,62,"64 experts, pick 8",5.6,INK,700,"start")
picks={2,9,14,27,33,41,50,58}
for i in range(64):
    on=i in picks
    b+=box(20+i*3.125,66,2.6,12,JADE2 if on else "#e4e1d8",JADE if on else GREY,.6,.5)
b+=T(226,62,"4.4 billion combos",5.6,JADE,700,"end")
b+=T(120,96,"same compute per token, far more ways to mix",6,INK,700)
save("dmoe-fine",240,102,b)

# dmoe-shared：共享专家
b=T(120,12,"one expert everyone uses, the rest chosen per token",7.2,GREY,700)
b+=box(16,28,48,30,GOLD2,GOLD,4,1.4)+T(40,41,"shared",6,GOLD,700)+T(40,51,"always on",5,GOLD,700)
for i in range(12):
    on=i in (1,5,8)
    b+=box(78+i*12,32,10,22,JADE2 if on else "#e4e1d8",JADE if on else GREY,1.5,.8)
b+=T(148,66,"routed: pick a few",5.6,JADE,700)
b+=T(40,72,"grammar, common words…",5,GOLD,700)
b+=T(120,90,"common knowledge stops being copied into every expert",5.8,INK,700)
save("dmoe-shared",240,98,b)

# dmoe-val：2B 验证实验的 Pile 损失
b=T(120,12,"2B-scale models, 100B tokens: Pile loss (lower is better)",6.8,GREY,700)
rows=[("Dense 0.2B",2.060),("Hash Layer",1.932),("Switch",1.881),("GShard",1.867),("DeepSeekMoE",1.808)]
for i,(l,v) in enumerate(rows):
    y=24+i*15
    c=JADE if i==4 else GREY
    w=(v-1.7)*400
    b+=T(66,y+8,l,5.6,c,700,"end")+box(72,y,w,9,JADE2 if i==4 else "#e4e1d8",c,1.5,.8)+T(76+w,y+7.5,f"{v}",5.2,c,700,"start")
b+=T(120,104,"GShard and DeepSeekMoE use the same compute",5.8,INK,700)
save("dmoe-val",240,110,b)

# dmoe-upper：同样的损失，要多少计算
b=T(120,12,"compute needed to reach Pile loss ≈ 1.81",7.2,GREY,700)
rows=[("DeepSeekMoE",4.3,JADE,JADE2),("GShard ×1.5",5.8,BLUE,BLUE2),("Dense ×16",24.6,RED,RED2)]
for i,(l,v,s,f) in enumerate(rows):
    y=28+i*20
    b+=T(66,y+9,l,5.8,s,700,"end")+box(72,y,v*5.4,12,f,s,1.5,.8)+T(76+v*5.4,y+9,f"{v}T",5.6,s,700,"start")
b+=T(120,96,"FLOPs per 2K tokens; GShard at 4.3T only reaches 1.867",5.6,INK,700)
save("dmoe-upper",240,102,b)

# dmoe-sharedoff：关掉共享专家
b=T(120,12,"turn off the shared expert, add one routed expert",7,GREY,700)
b+=box(40,90-1.808*24,40,1.808*24,JADE2,JADE,2,1)+T(60,84-1.808*24,"1.808",6,JADE,700)+T(60,98,"normal",5.6,INK,700)
b+=box(150,90-2.414*24,40,2.414*24,RED2,RED,2,1)+T(170,84-2.414*24,"2.414",6,RED,700)+T(170,98,"shared off",5.6,INK,700)
b+=T(120,106,"same compute, much worse: routed experts can't stand in",5.4,GREY,700)
save("dmoe-sharedoff",240,112,b)

# dmoe-16b：16B 对 7B 稠密模型
b=T(120,12,"16B MoE minus 7B dense (same 2T data)",7.5,GREY,700)
rows=[("TriviaQA",5.1),("NaturalQ",3.3),("HellaSwag",1.7),("ARC-C",1.7),("GSM8K",1.4),("DROP",-2.0),("MMLU",-3.2),("C-Eval",-4.4),("CMMLU",-4.7)]
z=136
for i,(l,v) in enumerate(rows):
    y=20+i*9
    c=JADE if v>0 else RED
    b+=T(64,y+6,l,5,INK,700,"end")
    x=z if v>0 else z+v*10
    b+=box(x,y,abs(v)*10,6.5,JADE2 if v>0 else RED2,c,1,.6)
    b+=T(z+v*10+3,y+5.6,f"{v:+.1f}",4.8,c,700,"start") if v>0 else T(z+v*10-3,y+5.6,f"{v:+.1f}",4.8,c,700,"end")
b+=line(f"M{z} 18 V102",INK,.8,op=.5)
b+=T(206,40,"knowledge: up",5.2,JADE,700)+T(200,90,"multiple choice: down",5.2,RED,700)
save("dmoe-16b",240,108,b)

# dmoe-compute：计算量对比
b=T(120,12,"compute per token compared with the dense model",7.2,GREY,700)
rows=[("16B vs 7B",40.5),("145B vs 67B",28.5),("142B half vs 67B",18.2)]
for i,(l,v) in enumerate(rows):
    y=28+i*20
    b+=T(76,y+9,l,5.6,INK,700,"end")+box(82,y,100*1.3,12,"none",GREY,2,.6,"3 2")+box(82,y,v*1.3,12,JADE2,JADE,2,1)+T(86+v*1.3,y+9,f"{v}%",5.6,JADE,700,"start")
b+=T(147,96,"dashed = 100% (the dense model)",5.2,GREY,700)
save("dmoe-compute",240,102,b)

# dmoe-balance：两种负载均衡
b=T(120,12,"two balance losses: per expert (light), per GPU (strong)",6.8,GREY,700)
for d in range(4):
    x=18+d*54
    b+=box(x,26,48,40,PAPER,GREY,4,.8)+T(x+24,74,f"GPU {d+1}",5.2,GREY,700)
    for k in range(4):
        h=[10,22,6,16,14,12,18,8,20,4,12,16,9,15,13,11][d*4+k]
        b+=box(x+4+k*11,62-h,8,h,JADE2,JADE,1,.6)
b+=T(120,88,"experts may differ a bit; each GPU should get similar work",5.8,INK,700)
b+=T(120,100,"145B: expert factor 0.003, device factor 0.05",5.4,GREY,700)
save("dmoe-balance",240,106,b)
print("ok")
