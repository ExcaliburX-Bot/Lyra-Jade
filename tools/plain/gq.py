import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# gq-carry：舍入误差往后挪
b=T(120,12,"two weights 0.4, 0.4 · grid {0, 1} · inputs highly correlated",7.5,GREY,700)
b+=T(14,32,"round each",8,RED,700,"start")
for i,(v,q) in enumerate([(0.4,0),(0.4,0)]):
    x=92+i*44
    b+=box(x,22,34,16,RED2,RED,3,1)+T(x+17,34,f"{v}→{q}",7,RED,700)
b+=T(184,34,"error 0.61",7.5,RED,700,"start")
b+=T(14,62,"GPTQ",8,JADE,700,"start")
b+=box(92,52,34,16,JADE2,JADE,3,1)+T(109,64,"0.4→0",7,JADE,700)
b+=line("M127 60 H134",JADE,1.2,arrow=True)
b+=box(136,52,34,16,JADE2,JADE,3,1)+T(153,64,"0.76→1",7,JADE,700)
b+=T(184,64,"error 0.09",7.5,JADE,700,"start")
b+=T(120,86,"the 0.4 lost on w1 is pushed onto w2 (×0.9 correlation)",7,INK,700)
b+=T(120,98,"error = (w−q)ᵀH(w−q), H = [[1, .9], [.9, 1]]",6.5,GREY,700)
save("gq-carry",240,106,b)

# gq-order：每行各走各的 vs 所有行同一顺序
b=T(120,12,"OBQ: each row its own order · GPTQ: all rows, same column order",7,GREY,700)
import random; random.seed(3)
for r in range(4):
    order=random.sample(range(5),5)
    for c in range(5):
        x=14+c*18; y=24+r*16
        b+=box(x,y,15,13,BLUE2,BLUE,2,0.8)+T(x+7.5,y+10,str(order[c]+1),6.5,BLUE,700)
b+=T(59,96,"OBQ",8,BLUE,700)
for r in range(4):
    for c in range(5):
        x=136+c*18; y=24+r*16
        b+=box(x,y,15,13,JADE2,JADE,2,0.8)+T(x+7.5,y+10,str(c+1),6.5,JADE,700)
b+=T(181,96,"GPTQ: share one H⁻¹",8,JADE,700)
b+=line("M112 54 H128",GREY,1.2,arrow=True)
save("gq-order",240,104,b)

# gq-lazy：一批 128 列做完再统一更新
b=T(120,12,"lazy batch: finish a block of 128 columns, then update the rest once",7,GREY,700)
for c in range(16):
    x=14+c*13
    if c<4: f,s=GREY,GREY
    elif c<8: f,s=GOLD2,GOLD
    else: f,s=BLUE2,BLUE
    b+=box(x,26,11,44,f if c>=4 else "#e4e1d8",s,1,0.8)
b+=box(66,22,52,52,"none",GOLD,3,1.6)
b+=T(40,84,"done",7,GREY,700)+T(92,84,"block i",7,GOLD,700)+T(170,84,"updated after block",7,BLUE,700)
b+=line("M120 48 C140 40 150 40 166 46",BLUE,1.2,arrow=True)
b+=T(120,100,"same FLOPs, far fewer trips to memory",7,INK,700)
save("gq-lazy",240,106,b)

# gq-fit：OPT-175B 放进几块 A100
b=T(120,12,"OPT-175B weights vs 80 GB A100s",8,GREY,700)
k=0.42
rows=[("FP16",326,5,RED2,RED),("int8",163,3,BLUE2,BLUE),("4-bit",82,2,GOLD2,GOLD),("3-bit",72,1,JADE2,JADE)]
for i,(l,v,n,f,s) in enumerate(rows):
    y=24+i*18
    b+=T(14,y+11,l,7,s,700,"start")+box(46,y,v*k,13,f,s,2,1)
    b+=T(max(46+v*k,46+80*k)+5,y+10,f"{n} GPU" + ("s" if n>1 else ""),7,s,700,"start")
b+=line(f"M{46+80*k} 20 V98",INK,0.8,dash="3 3")+T(46+80*k+2,104,"80 GB",6.5,INK,700,"start")
b+=T(200,104,"3-bit incl. KV",6,GREY,700)
save("gq-fit",240,108,b)

# gq-speed：每个词元的延迟
b=T(120,12,"OPT-175B per-token latency, batch 1",8,GREY,700)
k=0.24
rows=[("A100 FP16 ×5",230,RED2,RED),("A100 3-bit ×1",71,JADE2,JADE),("A6000 FP16 ×8",589,RED2,RED),("A6000 3-bit ×2",130,JADE2,JADE)]
for i,(l,v,f,s) in enumerate(rows):
    y=24+i*19
    b+=T(14,y+10,l,6.5,s,700,"start")+box(80,y,v*k,13,f,s,2,1)+T(80+v*k+4 if v*k<120 else 80+v*k-4,y+10,f"{v} ms",6.5,s,700,"start" if v*k<120 else "end")
b+=T(120,104,"less memory to read per token ⇒ faster",7,INK,700)
save("gq-speed",240,108,b)

# gq-group：每 128 个权重一把小尺子
b=T(120,12,"grouping: each run of g weights gets its own scale + zero",7,GREY,700)
cols=[BLUE,GOLD,JADE,RED]
cols2=[BLUE2,GOLD2,JADE2,RED2]
for g in range(4):
    for j in range(8):
        x=14+g*54+j*6
        b+=box(x,30,5,30,cols2[g],cols[g],1,0.6)
    b+=T(14+g*54+24,74,f"s{g+1}, z{g+1}",6.5,cols[g],700)
b+=T(120,92,"3-bit, g=128: 3 + 19/128 ≈ 3.15 bits per weight",7,INK,700)
save("gq-group",240,100,b)

# gq-ppl：175B 上 RTN 与 GPTQ
b=T(120,12,"OPT-175B WikiText2 perplexity (lower is better)",8,GREY,700)
rows=[("FP16",8.34,INK),("4-bit RTN",10.54,RED),("4-bit GPTQ",8.37,JADE),("3-bit GPTQ",8.68,JADE)]
k=12
for i,(l,v,c) in enumerate(rows):
    y=24+i*17
    b+=T(14,y+10,l,6.5,c,700,"start")+box(70,y,v*k,12,PAPER if c==INK else (RED2 if c==RED else JADE2),c,2,1)+T(70+v*k+4,y+10,f"{v}",6.5,c,700,"start")
b+=T(120,104,"3-bit RTN: 7,300 (off the chart)",7,RED,700)
save("gq-ppl",240,110,b)

# gq-calib：尝几勺汤
b=T(120,12,"calibration: 128 random C4 snippets × 2048 tokens",7.5,GREY,700)
b+=box(24,28,80,50,GOLD2,GOLD,10,1.4)+T(64,58,"whole model",8,GOLD,700)
for i in range(4):
    b+=circ(132+i*24,52,7,JADE2,JADE,1.2)
b+=line("M106 52 H120",GREY,1.2,arrow=True)
b+=T(168,80,"no labels, no retraining",7,JADE,700)
b+=T(120,98,"only used to measure H = 2XXᵀ per layer",7,INK,700)
save("gq-calib",240,104,b)
