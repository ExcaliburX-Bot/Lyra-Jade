import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import math; from pic import *

# gm3-ratio：五层局部配一层全局
b=T(120,12,"which layers look at the whole context",7,GREY,700)
b+=T(36,30,"Gemma 2",5.6,BLUE,700,"end")
for i in range(12):
    g=i%2==1; b+=box(42+i*16,22,13,12,BLUE2 if g else JADE2,BLUE if g else JADE,2,.7)
b+=T(36,54,"Gemma 3",5.6,JADE,700,"end")
for i in range(12):
    g=i%6==5; b+=box(42+i*16,46,13,12,BLUE2 if g else JADE2,BLUE if g else JADE,2,.7)
b+=box(42,70,10,8,JADE2,JADE,2,.7)+T(56,76.5,"local (4,096 → 1,024 tokens)",5,JADE,700,"start")
b+=box(150,70,10,8,BLUE2,BLUE,2,.7)+T(164,76.5,"global (all)",5,BLUE,700,"start")
b+=T(120,96,"1 global layer for every 5 local ones, and a shorter window",5.4,INK,700)
save("gm3-ratio",240,102,b)

# gm3-kv：键值缓存省多少（本站估算）
b=T(120,12,"KV cache at 32K tokens, relative to all-global",7,GREY,700)
rows=[("all global",100,BLUE,BLUE2),("1:1, window 4096",56,GOLD,GOLD2),("5:1, window 1024",19,JADE,JADE2)]
for i,(l,v,c,f) in enumerate(rows):
    y=26+i*20
    b+=T(78,y+8,l,5.2,c,700,"end")+box(82,y,v*1.3,11,f,c,2,.7)+T(86+v*1.3,y+8,f"{v}%",5.2,c,700,"start")
b+=T(120,96,"estimate: global layers keep 32K, local layers keep only their window",4.8,INK,700)
save("gm3-kv",240,102,b)

# gm3-vision：图像怎么进模型
b=T(120,12,"how an image enters Gemma 3",7,GREY,700)
b+=box(10,30,44,44,BLUE2,BLUE,3,.8)+T(32,50,"image",5.4,BLUE,700)+T(32,60,"896 × 896",4.6,BLUE,700)
b+=line("M56 52 H72",GREY,.8,arrow=True)
b+=box(74,34,56,36,GOLD2,GOLD,3,.8)+T(102,50,"SigLIP encoder",5,GOLD,700)+T(102,60,"400M, frozen",4.6,GOLD,700)
b+=line("M132 52 H148",GREY,.8,arrow=True)
for i in range(4):
    for j in range(4): b+=box(150+i*7,34+j*7,5.5,5.5,JADE2,JADE,1,.6)
b+=T(164,70,"256 tokens",4.6,JADE,700)
b+=line("M182 52 H196",GREY,.8,arrow=True)
b+=box(198,34,34,36,"#fff",INK,3,.8)+T(215,50,"language",4.6,INK,700)+T(215,58,"model",4.6,INK,700)
b+=T(120,92,"every image becomes the same 256 “soft tokens”",5.4,INK,700)
save("gm3-vision",240,98,b)

# gm3-panscan：切块再看
b=T(120,12,"Pan &amp; Scan: cut a wide image into squares",7,GREY,700)
b+=box(14,28,96,48,BLUE2,BLUE,3,.8)+T(62,56,"wide receipt photo",5,BLUE,700)
b+=line("M114 52 H128",GREY,.8,arrow=True)
for i in range(2): b+=box(132+i*50,28,46,46,JADE2,JADE,3,.8)+T(155+i*50,54,f"crop {i+1}",5,JADE,700)
b+=T(120,90,"each crop goes through the encoder at full 896 × 896",5.2,INK,700)
b+=T(120,100,"helps most when the task is reading text in the image",5,GREY,700)
save("gm3-panscan",240,106,b)

# gm3-rope：位置编码分两种
b=T(120,12,"two position settings, then stretch for long text",7,GREY,700)
b+=box(14,26,100,32,JADE2,JADE,3,.8)+T(64,38,"local layers",5.4,JADE,700)+T(64,49,"RoPE base 10,000",5,JADE,700)
b+=box(126,26,100,32,BLUE2,BLUE,3,.8)+T(176,38,"global layers",5.4,BLUE,700)+T(176,49,"RoPE base 1,000,000",5,BLUE,700)
b+=box(20,68,60,14,GOLD2,GOLD,2,.8)+T(50,77.5,"train at 32K",5,GOLD,700)
b+=line("M82 75 H104",GREY,.8,arrow=True)+T(93,71,"× 8",4.8,GREY,700)
b+=box(106,68,114,14,GOLD2,GOLD,2,.8)+T(163,77.5,"rescale → works to 128K",5,GOLD,700)
b+=T(120,98,"beyond 128K, quality drops quickly",5.2,INK,700)
save("gm3-rope",240,104,b)

# gm3-distill：只取 256 个候选
b=T(120,12,"distillation with 256 sampled candidates",7,GREY,700)
for i in range(18):
    h=max(2,40*math.exp(-i/3.2)); x=16+i*6
    b+=box(x,70-h,4.5,h,JADE2 if i%3==0 else "#fff",JADE if i%3==0 else GREY,1,.6)
b+=T(70,80,"teacher’s full distribution (262k words)",4.6,GREY,700)
b+=line("M128 48 H146",GREY,.8,arrow=True)
for i in range(6):
    h=max(3,44*math.exp(-i/1.8)); x=154+i*12
    b+=box(x,70-h,8,h,JADE2,JADE,1,.7)
b+=T(186,80,"keep 256, renormalise",4.6,JADE,700)
b+=T(120,98,"illustration: the rest is set to zero probability",5,INK,700)
save("gm3-distill",240,104,b)

# gm3-memory：量化后能省多少显存
b=T(120,12,"27B memory in GB (Table 3), with a 32K KV cache",7,GREY,700)
rows=[("bf16",54.0),("SFP8",27.4),("int4 (blocks)",15.3),("int4",14.1)]
for i,(l,v) in enumerate(rows):
    y=24+i*16
    b+=T(52,y+8,l,5.2,INK,700,"end")+box(56,y,v*2.2,10,BLUE2,BLUE,2,.7)+box(56+v*2.2,y,18.7*2.2,10,GOLD2,GOLD,2,.7)
    b+=T(60+(v+18.7)*2.2,y+8,f"{v+18.7:.1f}",5,INK,700,"start")
b+=box(56,92,8,5,BLUE2,BLUE,1,.7)+T(68,96.5,"weights",4.6,BLUE,700,"start")+box(110,92,8,5,GOLD2,GOLD,1,.7)+T(122,96.5,"KV cache (18.7 GB in every row)",4.6,GOLD,700,"start")
save("gm3-memory",240,102,b)

# gm3-teacher：大老师还是小老师（示意）
b=T(120,12,"small or large teacher? depends on training length",7,GREY,700)
X=lambda t:24+t*190; Y=lambda v:52-v*28
b+=line(f"M24 52 H214",GREY,.6,op=.6)
pts=[(t,0.6-1.3*t) for t in [i/20 for i in range(21)]]
b+=line("M"+" L".join(f"{X(t):.1f} {Y(max(-0.9,min(0.9,v))):.1f}" for t,v in pts),INK,1.3)
b+=T(28,24,"small teacher better",5,GOLD,700,"start")+T(214,60,"more training tokens →",4.6,GREY,700,"end")+T(212,86,"large teacher better",5,JADE,700,"end")
b+=T(120,98,"illustration of Fig. 8: short training → small teacher; long → large",4.8,INK,700)
save("gm3-teacher",240,104,b)

# gm3-arena：Arena 分数
b=T(120,12,"Chatbot Arena Elo (Table 5, preliminary)",7,GREY,700)
rows=[("Gemma 3 27B",1338,JADE,JADE2),("DeepSeek-V3 (671B)",1318,GREY,"#fff"),("Llama 3.1 405B",1269,GREY,"#fff"),("Qwen2.5-72B",1257,GREY,"#fff"),("Gemma 2 27B",1220,BLUE,BLUE2)]
for i,(l,v,c,f) in enumerate(rows):
    y=22+i*15; s=(v-1180)*0.8
    b+=T(78,y+8,l,5,c,700,"end")+box(82,y,s,10,f,c,2,.7)+T(86+s,y+8,str(v),5,c,700,"start")
b+=T(120,100,"bars start at 1,180; text-only scores, no images",4.8,INK,700)
save("gm3-arena",240,106,b)
print("ok")
