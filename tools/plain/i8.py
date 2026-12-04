import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# i8-ruler：一把尺子量大象和蚂蚁
b=T(120,12,"one scale for everything: the giant crushes the rest",8,GREY,700)
vals=[(0.1,0),(-0.5,-1),(1.2,3),(60,127)]
for i,(v,q) in enumerate(vals):
    x=22+i*54
    b+=T(x+16,32,f"{v}",8,INK,700)
    b+=line(f"M{x+16} 38 V50",GREY,1,arrow=True)
    b+=box(x,54,32,20,RED2 if i<3 else JADE2,RED if i<3 else JADE,3,1.2)+T(x+16,68,f"{q}",8,RED if i<3 else JADE,700)
b+=T(120,90,"scale = 127 / 60: small values become 0, −1, 3",7,RED,700)
b+=T(120,102,"(int8 can only hold −127 … 127)",6.5,GREY,700)
save("i8-ruler",240,108,b)

# i8-vector：每行每列各配一把尺子
b=T(120,12,"vector-wise: one scale per row of X, per column of W",8,GREY,700)
for r in range(4):
    b+=box(14,26+r*14,60,12,BLUE2,BLUE,2,0.8)+T(84,35+r*14,f"c_x{r+1}",6.5,BLUE,700,"start")
b+=T(44,92,"X rows",7,BLUE,700)
for c in range(4):
    b+=box(140+c*16,26,12,56,GOLD2,GOLD,2,0.8)+T(146+c*16,92,f"c_w{c+1}",6,GOLD,700)
b+=T(120,104,"undo by multiplying back c_x ⊗ c_w",7,JADE,700)
save("i8-vector",240,110,b)

# i8-split：离群列单独走 16 位
b=T(120,12,"mixed-precision decomposition",8,GREY,700)
for c in range(10):
    out = c in (3,7)
    b+=box(14+c*12,26,11,44,RED2 if out else BLUE2,RED if out else BLUE,1,0.8)
b+=T(74,80,"hidden-state columns",7,INK,700)
b+=line("M136 40 H156",RED,1.2,arrow=True)+box(160,30,72,18,RED2,RED,4,1)+T(196,42,"2 columns · fp16",7,RED,700)
b+=line("M136 60 H156",BLUE,1.2,arrow=True)+box(160,52,72,18,BLUE2,BLUE,4,1)+T(196,64,"the rest · int8",7,BLUE,700)
b+=T(120,98,"≈0.1% of features in 16-bit, 99.9% in 8-bit, then add",7,JADE,700)
save("i8-split",240,104,b)

# i8-phase：6.7B 的相变
b=T(120,12,"% of layers with the same outlier feature",8,GREY,700)
data=[("125M",25),("1.3B",64),("2.7B",52),("6.0B",62),("6.7B",100),("13B",100)]
for i,(l,v) in enumerate(data):
    x=20+i*36; h=v*0.6
    c=JADE if v==100 else BLUE
    b+=box(x,86-h,22,h,JADE2 if v==100 else BLUE2,c,2,1.1)+T(x+11,82-h,f"{v}%",6.5,c,700)+T(x+11,98,l,6.5,INK,700)
b+=line("M14 86 H230",GREY,1)
save("i8-phase",240,104,b)

# i8-zero：抹掉 6 个维度
b=T(120,12,"zero out just ~6 of 4096 feature dims…",8,GREY,700)
b+=box(16,30,96,46,PAPER,RED,6,1.2)+T(64,46,"outlier dims removed",7,RED,700)+T(64,60,"perplexity ×7 to ×11",8,RED,700)
b+=box(128,30,96,46,PAPER,GREY,6,1.2)+T(176,46,"7 random dims removed",7,GREY,700)+T(176,60,"perplexity +0.1%",8,GREY,700)
b+=T(120,94,"top-1 attention prob: ~40% → ~20%",7,INK,700)
save("i8-zero",240,100,b)

# i8-fit：能放下多大的模型
b=T(120,12,"8× RTX 3090: 192GB in total",8,GREY,700)
k=0.6
b+=box(14,28,192*k,16,PAPER,INK,2,1.2)+T(14+192*k+4,40,"192 GB GPU memory",7,INK,700,"start")
b+=box(14,52,350*k,16,RED2,RED,2,1)+T(20,64,"OPT-175B fp16: 350 GB ✗",7,RED,700,"start")
b+=box(14,76,175*k,16,JADE2,JADE,2,1)+T(14+192*k+4,88,"int8: ~175 GB ✓",7,JADE,700,"start")
b+=line(f"M{14+192*k} 24 V96",INK,0.8,dash="3 3")
save("i8-fit",240,102,b)

# i8-speed：小模型反而变慢
b=T(120,12,"LLM.int8() matmul speed vs fp16 (GPT-3 sizes)",8,GREY,700)
data=[("Small",0.14),("XL",0.51),("2.7B",0.64),("6.7B",0.86),("13B",1.22),("175B",1.81)]
for i,(l,v) in enumerate(data):
    x=20+i*36; h=v*32
    c=JADE if v>=1 else RED
    ly=84-h if abs((88-h)-56)>6 else 80
    b+=box(x,88-h,22,h,JADE2 if v>=1 else RED2,c,2,1.1)+T(x+11,ly,f"{v}×",6.5,c,700)+T(x+11,100,l,6.5,INK,700)
b+=line("M14 88 H230",GREY,1)+line("M14 56 H230",INK,0.7,dash="3 3")+T(16,52,"1.0× = fp16",6,INK,700,"start")
save("i8-speed",240,106,b)
