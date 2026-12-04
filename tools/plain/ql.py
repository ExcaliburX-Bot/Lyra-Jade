import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
import math

# ql-stack：65B 微调要多少显存
b=T(120,12,"finetuning LLaMA-65B: GPU memory",8,GREY,700)
k=0.6
rows=[("full 16-bit",780,RED2,RED,"> 780 GB"),("LoRA 16-bit",130,GOLD2,GOLD,"≥ 130 GB weights"),("QLoRA",45,JADE2,JADE,"≈ 45 GB")]
for i,(l,v,f,s,t) in enumerate(rows):
    y=26+i*22
    w=min(v*k,150)
    b+=T(14,y+11,l,7,s,700,"start")+box(70,y,w,14,f,s,2,1)
    if v>300:
        b+=line(f"M{70+w-90} {y-2} l4 18 M{70+w-84} {y-2} l4 18",PAPER,3)+T(70+w-4,y+11,t,6.5,s,700,"end")
    else:
        b+=T(70+max(w,48*k)+5,y+11,t,6.5,s,700,"start")
b+=line(f"M{70+48*k} 22 V94",INK,0.8,dash="3 3")+T(70+48*k+3,100,"one 48 GB GPU",6.5,INK,700,"start")
save("ql-stack",240,106,b)

# ql-nf4：格点贴着钟形曲线
b=T(120,12,"4-bit levels vs a bell-shaped weight distribution",7.5,GREY,700)
pts=" ".join(f"{50+i*1.7},{58-36*math.exp(-((i-50)/18)**2/2)}" for i in range(101))
b+=f"<polyline points='{pts}' fill='{JADE2}' fill-opacity='.5' stroke='{JADE}' stroke-width='1.4'/>"
b+=T(14,74,"Int4",7,RED,700,"start")
for j in range(-7,8):
    x=135+j*85/7
    b+=line(f"M{x} 68 V78",RED,1.2)
nf=[-1.0,-0.696,-0.525,-0.395,-0.284,-0.185,-0.091,0,0.080,0.161,0.246,0.338,0.441,0.563,0.723,1.0]
b+=T(14,92,"NF4",7,JADE,700,"start")
for v in nf:
    x=135+v*85
    b+=line(f"M{x} 86 V96",JADE,1.2)
b+=T(120,104,"NF4: denser where weights are dense",7,INK,700)
save("ql-nf4",240,110,b)

# ql-dq：给量化常数再量化一次
b=T(120,12,"double quantization: compress the scales too",7.5,GREY,700)
for i in range(16):
    b+=box(14+i*7,26,6,18,BLUE2,BLUE,1,0.5)
b+=T(70,54,"64 weights → 1 scale",7,BLUE,700)
b+=box(150,26,76,18,GOLD2,GOLD,3,1)+T(188,38,"fp32 scale: 32 bits",6.5,GOLD,700)
b+=line("M128 35 H146",GREY,1,arrow=True)
b+=T(120,72,"32 / 64 = 0.5 bit per weight",7,RED,700)
b+=T(120,86,"8 / 64 + 32 / (64·256) ≈ 0.127 bit",7,JADE,700)
b+=T(120,100,"(fp8 scales, grouped by 256, one fp32 each)",6.5,GREY,700)
save("ql-dq",240,106,b)

# ql-paged：显存不够时把优化器状态挪到内存
b=T(120,12,"paged optimizer: spill to CPU RAM on a memory spike",7.5,GREY,700)
b+=box(14,26,96,58,PAPER,JADE,6,1.4)+T(62,38,"GPU",8,JADE,700)
b+=box(22,44,80,12,JADE2,JADE,2,0.8)+T(62,53,"model + LoRA",6.5,JADE,700)
b+=box(22,60,80,16,RED2,RED,2,0.8)+T(62,71,"long-sequence spike",6.5,RED,700)
b+=box(136,26,90,58,PAPER,BLUE,6,1.4)+T(181,38,"CPU RAM",8,BLUE,700)
b+=box(146,48,70,16,GOLD2,GOLD,2,0.8)+T(181,59,"optimizer states",6.5,GOLD,700)
b+=line("M112 50 C122 44 128 50 142 54",GOLD,1.2,arrow=True)
b+=T(120,98,"paged back in when the update step needs them",7,INK,700)
save("ql-paged",240,104,b)

# ql-lora：4 位冻结主干 + 16 位旁路
b=T(120,12,"QLoRA layer: frozen 4-bit base + trainable 16-bit LoRA",7,GREY,700)
b+=box(14,40,30,18,BLUE2,BLUE,3,1)+T(29,52,"X",8,BLUE,700)
b+=box(70,24,74,22,PAPER,INK,3,1.2)+T(107,34,"W (NF4, frozen)",6.5,INK,700)+T(107,42,"→ bf16 on the fly",6,GREY,700)
b+=box(70,56,32,18,JADE2,JADE,3,1)+T(86,68,"L₁",7,JADE,700)
b+=box(112,56,32,18,JADE2,JADE,3,1)+T(128,68,"L₂",7,JADE,700)
b+=line("M44 46 L68 36",INK,1,arrow=True)+line("M44 52 L68 64",JADE,1,arrow=True)+line("M102 65 H110",JADE,1,arrow=True)
b+=circ(170,50,8,PAPER,INK,1.2)+T(170,53,"+",9,INK,700)
b+=line("M144 36 L162 46",INK,1,arrow=True)+line("M144 64 L162 54",JADE,1,arrow=True)
b+=line("M178 50 H198",INK,1,arrow=True)+T(212,53,"Y",8,INK,700)
b+=T(120,92,"gradients flow through W, but only L₁, L₂ are updated",7,INK,700)
save("ql-lora",240,100,b)

# ql-mmlu：三种格式的平均 MMLU
b=T(120,12,"mean 5-shot MMLU, LLaMA 7B–65B (Table 4)",8,GREY,700)
rows=[("BFloat16 LoRA",53.0,PAPER,INK),("QLoRA FP4",52.2,RED2,RED),("QLoRA NF4 + DQ",53.1,JADE2,JADE)]
for i,(l,v,f,s) in enumerate(rows):
    y=26+i*20
    w=(v-48)*24
    b+=T(14,y+11,l,6.5,s,700,"start")+box(90,y,w,14,f,s,2,1)+T(90+w+4,y+11,f"{v}",7,s,700,"start")
b+=T(120,96,"axis starts at 48",6.5,GREY,700)
save("ql-mmlu",240,102,b)

# ql-data：数据合不合适比多少重要
b=T(120,12,"LLaMA-65B + QLoRA: which data?",8,GREY,700)
b+=T(70,30,"Vicuna (vs ChatGPT)",7,INK,700)+T(180,30,"MMLU",7,INK,700)
rows=[("OASST1 · 9k",99.3,62.2,JADE),("FLAN v2 · big",48.4,63.9,BLUE)]
for i,(l,v,m,c) in enumerate(rows):
    y=40+i*24
    b+=T(14,y+10,l,6.5,c,700,"start")
    b+=box(64,y,v*0.6,13,JADE2 if c==JADE else BLUE2,c,2,1)+T(64+v*0.6+3,y+10,f"{v}%",6.5,c,700,"start")
    b+=box(160,y,(m-55)*6,13,JADE2 if c==JADE else BLUE2,c,2,1)+T(160+(m-55)*6+3,y+10,f"{m}",6.5,c,700,"start")
b+=T(120,100,"good at chatting ≠ good at exams",7,INK,700)
save("ql-data",240,106,b)

# ql-elo：换个评委，排名就变
b=T(120,12,"Guanaco-7B on the Vicuna benchmark",8,GREY,700)
b+=box(20,28,90,52,PAPER,BLUE,6,1.2)+T(65,44,"human raters",7.5,BLUE,700)+T(65,62,"rank 3 of 8",9,BLUE,700)
b+=box(130,28,90,52,PAPER,GOLD,6,1.2)+T(175,44,"GPT-4 judge",7.5,GOLD,700)+T(175,62,"rank 8 of 8",9,GOLD,700)
b+=T(120,96,"GPT-4 also rates its own answers higher (Elo 1348 vs 1176)",6.5,INK,700)
save("ql-elo",240,104,b)
