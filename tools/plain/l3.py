import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# l3-scale
b=T(120,12,"pre-training compute (FLOPs, log scale)",7.5,GREY,700)
rows=[("Llama 1 65B",5.5e23,GREY),("Llama 2 70B",8.4e23,BLUE),("Llama 3 405B",3.8e25,JADE)]
for i,(l,v,c) in enumerate(rows):
    y=26+i*20; w=(math.log10(v)-22)*32
    b+=T(70,y+10,l,6.8,c,700,"end")+box(76,y,w,13,{GREY:"#e4e1d8",BLUE:BLUE2,JADE:JADE2}[c],c,2,1)+T(76+w+4,y+10,"%.1e"%v,6.2,c,700,"start")
b+=T(120,98,"≈45× Llama 2 70B: 405B params × 15.6T tokens",6.3,INK,700)
save("l3-scale",240,104,b)

# l3-tokenizer
b=T(120,12,"a bigger vocabulary packs more text per token",7.5,GREY,700)
b+=T(20,40,"Llama 2",7,GREY,700,"start")+box(70,30,3.17*30,14,"#e4e1d8",GREY,2,1)+T(70+3.17*30+4,41,"3.17 chars/token",6.2,GREY,700,"start")
b+=T(20,64,"Llama 3",7,JADE,700,"start")+box(70,54,3.94*30,14,JADE2,JADE,2,1)+T(70+3.94*30+4,65,"3.94",6.2,JADE,700,"start")
b+=T(120,86,"32K → 128K tokens (100K tiktoken + 28K multilingual)",6.2,INK,700)
b+=T(120,99,"same compute, about a quarter more English text",6,GREY,700)
save("l3-tokenizer",240,106,b)

# l3-isoflop
b=T(120,12,"IsoFLOP curves: pick the bottom of each bowl",7.5,GREY,700)
for i,(c,depth) in enumerate([(RED,22),(GOLD,14),(BLUE,8),(JADE,4)]):
    x0=60+i*36; y0=40+i*12
    pts=" ".join(f"{x0+dx},{y0-depth*(dx/30)**2+depth:.1f}" for dx in range(-30,31,3))
    b+=f"<polyline points='{pts}' fill='none' stroke='{c}' stroke-width='1.4'/>"+circ(x0,y0+depth,2.4,c,c,1)
b+=line("M60 62 L168 80",INK,0.8,"2 2")
b+=T(26,96,"tokens →",6,GREY,700,"start")+T(226,30,"more compute",6,JADE,700,"end")+T(226,40,"= flatter bottom",6,JADE,700,"end")
b+=T(120,104,"fit: optimal tokens ∝ C^0.537 → 402B params on 16.55T",6,INK,700)
save("l3-isoflop",240,110,b)

# l3-recipe
b=T(120,12,"three stages of pre-training (405B)",7.5,GREY,700)
st=[(10,96,"initial","8K context, 15.6T total",BLUE,BLUE2),(110,72,"long context","8K → 128K, 6 steps",GOLD,GOLD2),(186,44,"anneal","LR → 0",JADE,JADE2)]
for x,w,a,c,s,f in st:
    b+=box(x,28,w,30,f,s,3,1)+T(x+w/2,40,a,6.6,s,700)+T(x+w/2,52,c,5.4,INK,700)
b+=T(58,74,"batch 4M → 8M → 16M",6,BLUE,700)+T(146,74,"≈800B tokens",6,GOLD,700)+T(208,74,"average ckpts",5.6,JADE,700)
b+=T(120,96,"long sequences come last: attention cost grows with length²",6.2,INK,700)
save("l3-recipe",240,104,b)

# l3-4d
b=T(120,12,"4D parallelism: innermost needs the fastest link",7.5,GREY,700)
lv=[("DP (FSDP)",BLUE2,BLUE,"across pods"),("PP",GOLD2,GOLD,"across servers"),("CP",RED2,RED,"long sequences"),("TP",JADE2,JADE,"within 8-GPU server")]
for i,(l,f,s,n) in enumerate(lv):
    x=14+i*14; y=24+i*12; w=212-i*28; h=64-i*16
    b+=box(x,y,w,max(h,14),f,s,4,1)+T(x+6,y+10,l,6.4,s,700,"start")+T(x+w-6,y+10,n,5.6,INK,700,"end")
b+=T(120,104,"16,384 GPUs = TP 8 × CP 16 × PP 16 × DP 8 (128K stage)",6,INK,700)
save("l3-4d",240,110,b)

# l3-failures
b=T(120,12,"419 unexpected interruptions in 54 days",7.5,GREY,700)
rows=[("GPU &amp; HBM",268,RED),("software bug",54,GOLD),("network",35,BLUE),("host maint.",32,GREY),("other host",30,GREY)]
for i,(l,v,c) in enumerate(rows):
    y=22+i*14
    b+=T(70,y+9,l,6.5,c,700,"end")+box(76,y,v*0.5,10,{RED:RED2,GOLD:GOLD2,BLUE:BLUE2,GREY:"#e4e1d8"}[c],c,2,1)+T(76+v*0.5+4,y+9,str(v),6.2,c,700,"start")
b+=T(120,100,"≈ 8 a day; >90% of time still spent training",6.3,INK,700)
save("l3-failures",240,106,b)

# l3-posttrain
b=T(120,12,"one round of post-training (×6)",7.5,GREY,700)
st=[(10,"reward model",GOLD,GOLD2),(68,"rejection sampling","K = 10–30",BLUE,BLUE2),(126,"SFT","",JADE,JADE2),(184,"DPO","β = 0.1",RED,RED2)]
for item in st:
    x,a,*rest=item
    if len(rest)==3: c,s,f=rest
    else: s,f=rest; c=""
    b+=box(x,28,48,26,f,s,3,1)+T(x+24,40,a if len(a)<14 else "rej. sampling",6,s,700)+(T(x+24,50,c,5.4,INK,700) if c else "")
for x in (58,116,174): b+=line(f"M{x} 41 H{x+8}",GREY,1,arrow=True)
b+=line("M208 56 C208 74 34 74 34 57",GREY,1,"3 2",arrow=True)+T(120,86,"new preferences from the best models",5.8,GREY,700)
b+=T(120,100,"no PPO: DPO was cheaper and did better on IFEval",6.2,INK,700)
save("l3-posttrain",240,106,b)

# l3-fp8
b=T(120,12,"FP8 only where most of the weights are",7.5,GREY,700)
b+=box(14,28,212*0.82,16,GOLD2,GOLD,2,1)+T(14+212*0.41,39,"feed-forward ≈ 82% of weights → FP8",6.3,GOLD,700)
b+=box(14+212*0.82,28,212*0.18,16,BLUE2,BLUE,2,1)+T(14+212*0.91,39,"attn",6,BLUE,700)
b+=T(20,64,"BF16 weights ≈ 812 GB",6.8,RED,700,"start")+T(220,64,"> 640 GB (8 × H100)",6.4,RED,700,"end")
b+=T(20,80,"FP8 FFN ≈ 487 GB",6.8,JADE,700,"start")+T(220,80,"fits one machine",6.4,JADE,700,"end")
b+=T(120,100,"row-wise scales, capped at 1200; first/last layers kept BF16",5.8,INK,700)
save("l3-fp8",240,106,b)
