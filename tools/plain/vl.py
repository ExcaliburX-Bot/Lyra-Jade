import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# vl-memory：A100 40GB 上 13B 模型的显存
b=T(120,12,"OPT-13B on one A100 40 GB",8,GREY,700)
W=200; x0=20
b+=box(x0,28,W*26/40,26,"#e4e1d8",GREY,2,1)+T(x0+W*26/80,45,"weights 26 GB",7,INK,700)
b+=box(x0+W*26/40,28,W*12/40,26,RED2,RED,2,1)+T(x0+W*26/40+W*6/40,45,"KV 12 GB",7,RED,700)
b+=box(x0+W*38/40,28,W*2/40,26,GOLD2,GOLD,2,1)
b+=T(x0+W*39/40,66,"other",6,GOLD,700)
b+=T(120,84,"weights are fixed; how many requests fit",7,INK,700)
b+=T(120,96,"depends on how well the KV slice is used",7,INK,700)
save("vl-memory",240,104,b)

# vl-waste：真正存了词的比例
b=T(120,12,"share of KV memory holding real token states (Fig. 2)",7,GREY,700)
rows=[("Orca (Max)",20.4,RED),("Orca (Pow2)",26.8,GOLD),("Orca (Oracle)",38.2,BLUE),("vLLM",96.3,JADE)]
for i,(l,v,c) in enumerate(rows):
    y=24+i*18
    b+=T(14,y+10,l,6.5,c,700,"start")+box(80,y,140,12,PAPER,GREY,2,0.6)+box(80,y,v*1.4,12,{RED:RED2,GOLD:GOLD2,BLUE:BLUE2,JADE:JADE2}[c],c,2,1)+T(80+v*1.4+(-4 if v>80 else 4),y+9,f"{v}%",6.5,c,700,"end" if v>80 else "start")
b+=T(120,104,"the rest: reserved, internal and external fragments",6.5,INK,700)
save("vl-waste",240,110,b)

# vl-frag：整层包下 vs 按需开房
b=T(120,12,"contiguous pre-allocation vs blocks on demand",7.5,GREY,700)
b+=T(14,30,"before",7,RED,700,"start")
for i in range(24):
    c=JADE2 if i<3 else ("#e4e1d8")
    b+=box(50+i*7,22,6,12,c,RED if i>=3 else JADE,1,0.5)
b+=T(132,46,"slots reserved up to max length, mostly empty",6.5,RED,700)
b+=T(14,70,"vLLM",7,JADE,700,"start")
for blk in range(3):
    for j in range(4):
        filled = blk*4+j < 11
        b+=box(50+blk*40+j*8,62,7,12,JADE2 if filled else "#e4e1d8",JADE,1,0.5)
b+=T(132,88,"new 4-slot block only when the last one is full",6.5,JADE,700)
save("vl-frag",240,96,b)

# vl-table：逻辑块到物理块的映射表
b=T(120,12,"block table: logical blocks → scattered physical blocks",7,GREY,700)
for i,(lab,ph) in enumerate([("L0",7),("L1",1),("L2",3)]):
    y=26+i*20
    b+=box(14,y,40,14,BLUE2,BLUE,2,1)+T(34,y+10,lab,7,BLUE,700)
for k in range(9):
    y=22+k*9
    hi = k in (7,1,3)
    b+=box(170,y,50,8,JADE2 if hi else "#e4e1d8",JADE if hi else GREY,1,0.6)+T(166,y+7,str(k),5.5,GREY,700,"end")
for i,ph in enumerate([7,1,3]):
    b+=line(f"M56 {33+i*20} L166 {26+ph*9}",INK,0.9,arrow=True)
b+=T(80,100,"like an OS page table",7,INK,700)
save("vl-table",240,106,b)

# vl-cow：两个样本共用提示词的块
b=T(120,12,"parallel sampling: share the prompt, copy on write",7.5,GREY,700)
b+=box(84,30,70,16,JADE2,JADE,3,1)+T(119,41,"prompt blocks",7,JADE,700)
b+=T(119,58,"ref count 2",6.5,JADE,700)
b+=box(14,70,60,14,BLUE2,BLUE,3,1)+T(44,80,"sample A1",6.5,BLUE,700)
b+=box(166,70,60,14,GOLD2,GOLD,3,1)+T(196,80,"sample A2",6.5,GOLD,700)
b+=line("M44 70 L96 47",BLUE,1)+line("M196 70 L142 47",GOLD,1)
b+=T(120,98,"only the last, partly filled block gets copied",6.5,INK,700)
save("vl-cow",240,104,b)

# vl-batch：同时能跑多少请求
b=T(120,12,"OPT-13B, ShareGPT: requests batched at once (Fig. 13a)",7,GREY,700)
rows=[("Orca (Max)",7.00,RED),("Orca (Pow2)",9.81,GOLD),("Orca (Oracle)",13.62,BLUE),("vLLM",30.42,JADE)]
for i,(l,v,c) in enumerate(rows):
    y=24+i*18
    b+=T(14,y+10,l,6.5,c,700,"start")+box(80,y,v*4.3,12,{RED:RED2,GOLD:GOLD2,BLUE:BLUE2,JADE:JADE2}[c],c,2,1)+T(80+v*4.3+(-4 if v>25 else 4),y+9,f"{v:.2f}",6.5,c,700,"end" if v>25 else "start")
b+=T(120,104,"2.2× the oracle, 4.3× the max-length reservation",6.5,INK,700)
save("vl-batch",240,110,b)

# vl-beam：共享省下的显存
b=T(120,12,"memory saved by sharing blocks (OPT-13B)",8,GREY,700)
rows=[("parallel sampling",6.1,9.8,16.2,30.5),("beam search",37.6,55.2,44.3,66.3)]
k=1.45
for i,(l,a1,a2,s1,s2) in enumerate(rows):
    y=26+i*30
    b+=T(14,y+12,l,7,INK,700,"start")
    b+=box(96+a1*k,y,(a2-a1)*k,9,GOLD2,GOLD,2,1)+T(96+a2*k+3,y+8,f"{a1}–{a2}%",6,GOLD,700,"start")
    b+=box(96+s1*k,y+12,(s2-s1)*k,9,JADE2,JADE,2,1)+T(96+s2*k+3,y+20,f"{s1}–{s2}%",6,JADE,700,"start")
b+=box(70,94,8,6,GOLD2,GOLD,1,0.6)+T(81,100,"Alpaca",6.5,GOLD,700,"start")+box(130,94,8,6,JADE2,JADE,1,0.6)+T(141,100,"ShareGPT",6.5,JADE,700,"start")
save("vl-beam",240,106,b)

# vl-prefix：系统提示像共享库
b=T(120,12,"shared prefix: cache the system prompt once",7.5,GREY,700)
b+=box(70,26,100,18,JADE2,JADE,3,1)+T(120,38,"instructions + examples",7,JADE,700)
for i,(t,c,f) in enumerate([("“cheese” =>",BLUE,BLUE2),("“I love you” =>",GOLD,GOLD2),("…",GREY,"#e4e1d8")]):
    x=20+i*74
    b+=box(x,64,64,16,f,c,3,1)+T(x+32,75,t,6.5,c,700)
    b+=line(f"M{x+32} 64 L120 46",c,0.9)
b+=T(120,98,"only each user's own input needs a prompt pass",6.5,INK,700)
save("vl-prefix",240,104,b)
