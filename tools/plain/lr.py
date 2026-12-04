import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# lr-bypass：原路不动，旁边修一条小路
b=T(120,12,"freeze W, train a thin side path B·A",8,GREY,700)
b+=T(120,100,"x",9,INK,700)+line("M120 92 V82",INK,1.2,arrow=True)
b+=line("M120 82 L70 74",INK,1)+line("M120 82 L170 74",INK,1)
b+=box(30,34,80,40,BLUE2,BLUE,6,1.4)+T(70,52,"W₀  (d × d)",8,BLUE,700)+T(70,65,"frozen ❄",7,BLUE,700)
b+=f"<path d='M140 74 L200 74 L184 58 L156 58 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.2'/>"+T(170,69,"A (r × d)",6.5,JADE,700)
b+=f"<path d='M156 54 L184 54 L200 38 L140 38 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.2'/>"+T(170,48,"B (d × r)",6.5,GOLD,700)
b+=line("M70 34 L118 24",INK,1)+line("M170 38 L122 24",INK,1)+circ(120,22,5,PAPER,INK,1)+T(120,25,"+",8,INK,700)
b+=T(212,30,"B starts at 0",6.5,GOLD,700,"start") if False else T(208,62,"r ≪ d",8,JADE,700,"start")
save("lr-bypass",240,108,b)

# lr-lowrank：两根细条乘出一大块
b=T(120,12,"a big d×d update from two thin strips",8,GREY,700)
b+=box(14,26,62,62,PAPER,GREY,2,1)
for i in range(6):
    for j in range(6): b+=box(15+j*10,27+i*10,10,10,JADE2 if (i+j)%2==0 else GOLD2,"none",0,0)
b+=T(45,98,"ΔW: d × d",7.5,INK,700)
b+=T(90,60,"=",12,INK,700)
b+=box(104,26,10,62,GOLD2,GOLD,1,1.2)+T(109,98,"B",7.5,GOLD,700)
b+=T(124,60,"×",10,INK,700)
b+=box(136,52,62,10,JADE2,JADE,1,1.2)+T(167,74,"A",7.5,JADE,700)
b+=T(216,50,"d = 12288",6.5,INK,700)+T(216,62,"r = 1~8",6.5,JADE,700)
save("lr-lowrank",240,106,b)

# lr-merge：部署时合并
b=T(120,12,"after training: fold B·A into W, no extra step",8,GREY,700)
b+=box(10,32,54,36,BLUE2,BLUE,6,1.2)+T(37,54,"W₀",9,BLUE,700)
b+=T(72,54,"+",11,INK,700)
b+=box(82,38,40,24,GOLD2,GOLD,5,1.2)+T(102,54,"B·A",8,GOLD,700)
b+=line("M128 50 H150",INK,1.2,arrow=True)
b+=box(154,32,74,36,JADE2,JADE,6,1.4)+T(191,54,"W = W₀ + BA",8,JADE,700)
b+=T(120,88,"same size, same speed as a fully fine-tuned model",7,INK,700)
b+=T(120,100,"switch task: subtract BA, add B′A′",7,GREY,700)
save("lr-merge",240,106,b)

# lr-swap：一个底座，很多小插件
b=T(120,12,"one 350GB base + many 35MB plugs",8,GREY,700)
b+=box(70,62,100,32,BLUE2,BLUE,6,1.4)+T(120,82,"GPT-3 base (shared)",7.5,BLUE,700)
for i,t in enumerate(["SQL","summary","NLI","chat","…"]):
    x=24+i*42
    b+=box(x,26,32,18,GOLD2 if t!="…" else PAPER,GOLD,4,1)+T(x+16,38,t,6.5,GOLD,700)
    b+=line(f"M{x+16} 44 L120 60",GREY,0.8,dash="2 2")
b+=T(120,104,"100 tasks ≈ 354GB instead of 35TB",7,JADE,700)
save("lr-swap",240,110,b)

# lr-latency：串联 vs 并联
b=T(120,12,"batch 1, short input: adapters add a step in series",8,GREY,700)
for i,(l,v,c) in enumerate([("LoRA / FT",19.8,JADE),("Adapter L",23.9,GOLD),("Adapter H",25.8,RED)]):
    y=28+i*22; w=v/26*125
    b+=T(64,y+12,l,7,INK,700,"end")+box(70,y,w,15,[JADE2,GOLD2,RED2][i],c,2,1.1)+T(74+w,y+11,f"{v} ms",7,c,700,"start")
b+=T(120,100,"GPT-2 medium, one forward pass (Table 1)",6.5,GREY,700)
save("lr-latency",240,106,b)

# lr-rank：秩 1 就够
b=T(120,12,"GPT-3, adapt W_q and W_v: rank barely matters",8,GREY,700)
vals=[(1,73.4),(2,73.3),(4,73.7),(8,73.8),(64,73.5)]
for i,(r,v) in enumerate(vals):
    x=24+i*42; h=(v-70)/4*60
    b+=box(x,88-h,26,h,JADE2,JADE,2,1.1)+T(x+13,84-h,f"{v}",6.5,JADE,700)+T(x+13,98,f"r={r}",7,INK,700)
b+=line("M16 88 H230",GREY,1)+T(16,24,"WikiSQL acc. (axis from 70)",6.5,GREY,600,"start")
save("lr-rank",240,104,b)

# lr-amplify：放大被冷落的方向
b=T(120,12,"ΔW boosts directions W already has but downplays",8,GREY,700)
bars=[("along W's own top",21.67,BLUE),("along ΔW's",0.32,GOLD),("random",0.02,GREY)]
for i,(l,v,c) in enumerate(bars):
    y=28+i*20; w=max(2,v/21.67*110)
    b+=T(84,y+11,l,6.5,INK,700,"end")+box(90,y,w,13,PAPER,c,2,1.1)+T(94+w,y+10,f"{v}",6.5,c,700,"start")
b+=T(120,96,"W projected onto each set of directions (r = 4)",6.5,GREY,700)
b+=T(120,106,"‖ΔW‖ = 6.91 ≈ 21.5 × 0.32",7,JADE,700)
save("lr-amplify",240,112,b)
