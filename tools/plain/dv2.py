import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# dv2-kv：每层每个 token 要缓存多少个数
b=T(120,12,"numbers cached per token, per layer (128 heads × 128 dims)",6.6,GREY,700)
rows=[("MHA",32768,GREY,"#e4e1d8","32,768"),("GQA, 8 groups",2048,BLUE,BLUE2,"2,048"),("MLA",576,JADE,JADE2,"576 = 512 + 64"),("MQA",256,RED,RED2,"256")]
for i,(l,v,s,f,lab) in enumerate(rows):
    y=24+i*18
    w=max(2,math.sqrt(v)*0.75)
    b+=T(62,y+8,l,5.8,s,700,"end")+box(68,y,w,11,f,s,2,.8)+T(72+w,y+8,lab,5.4,s,700,"start")
b+=T(120,100,"bar length ∝ √(numbers) · MLA ≈ GQA with 2.25 groups",5.4,INK,700)
save("dv2-kv",240,106,b)

# dv2-mla：先压成一个小向量，用的时候再展开
b=T(120,12,"MLA: squeeze keys and values into one small vector",7,GREY,700)
b+=box(10,40,36,22,BLUE2,BLUE,3,1)+T(28,50,"token",5.4,BLUE,700)+T(28,57,"5,120",5,BLUE,700)
b+=line("M47 51 H66",GREY,1,arrow=True)+T(56,46,"down",4.4,GREY,700)
b+=box(68,40,40,22,JADE2,JADE,3,1.4)+T(88,50,"latent",5.6,JADE,700)+T(88,57,"512",5.6,JADE,700)
b+=box(68,68,40,14,GOLD2,GOLD,3,1)+T(88,77.5,"RoPE key 64",5,GOLD,700)
b+=box(64,36,48,50,"none",JADE,4,1)+T(88,94,"cached",5.6,JADE,700)
b+=line("M109 51 H130",GREY,1,arrow=True)+T(120,46,"up",4.4,GREY,700)
for i in range(6):
    b+=box(134+i*16,28,13,12,"#e4e1d8",GREY,2,.6)+box(134+i*16,44,13,12,"#e4e1d8",GREY,2,.6)
b+=T(184,24,"keys and values for 128 heads",4.8,GREY,700)+T(184,64,"rebuilt when needed",5,GREY,700)
b+=T(184,74,"(or folded into the",4.8,GREY,700)+T(184,81,"query/output matrices)",4.8,GREY,700)
save("dv2-mla",240,102,b)

# dv2-rope：位置信息单独走一条小路
b=T(120,12,"decoupled RoPE: position rides on a separate small key",6.8,GREY,700)
b+=box(16,26,96,30,JADE2,JADE,3,1)+T(64,38,"content part",5.8,JADE,700)+T(64,48,"from latent, no rotation",5,JADE,700)
b+=box(128,26,96,30,GOLD2,GOLD,3,1)+T(176,38,"position part",5.8,GOLD,700)+T(176,48,"64 dims, rotated, shared",5,GOLD,700)
b+=T(120,44,"+",9,INK,700)
b+=T(64,68,"up-projection can be folded",5.2,JADE,700)+T(64,76,"into the query → no recompute",5.2,JADE,700)
b+=T(176,68,"one copy for all 128 heads",5.2,GOLD,700)+T(176,76,"→ only 64 extra numbers",5.2,GOLD,700)
b+=T(120,96,"rotating the content part would block the fold",5.6,RED,700)
save("dv2-rope",240,104,b)

# dv2-moe：每个 token 最多去 3 台机器
b=T(120,12,"each token: 2 shared + 6 of 160 routed, on ≤ 3 of 8 GPUs",6.6,GREY,700)
b+=box(10,24,26,48,GOLD2,GOLD,3,1)+T(23,46,"S",8,GOLD,700)+T(23,56,"×2",5,GOLD,700)
lit={(1,3),(1,11),(4,0),(4,17),(6,6),(6,15)}
for d in range(8):
    x=42+d*24
    used=d in {1,4,6}
    b+=box(x,24,21,48,JADE2 if used else WARM,JADE if used else GREY,3,1 if used else .5)
    for k in range(20):
        cx=x+3+(k%4)*4.4; cy=28+(k//4)*8.6
        on=(d,k) in lit
        b+=f"<rect x='{cx:.1f}' y='{cy:.1f}' width='3.4' height='6' rx='.8' fill='{JADE if on else '#d9d5ca'}'/>"
    b+=T(x+10.5,80,f"GPU {d+1}",4.4,JADE if used else GREY,700)
b+=T(120,96,"lit = chosen experts · 20 experts per GPU · at most 3 GPUs",5.4,INK,700)
save("dv2-moe",240,104,b)

# dv2-cost：算力省了七成，GPU 小时只省四成
b=T(120,12,"per trillion tokens: DeepSeek 67B = 100%",7,GREY,700)
rows=[("compute (6 × active params)",100,31.3),("H800 GPU hours",100,57.5)]
for i,(l,a,v) in enumerate(rows):
    y=26+i*34
    b+=T(14,y+2,l,5.8,INK,700,"start")
    b+=box(14,y+6,a*2.0,9,"#e4e1d8",GREY,2,.6)+T(18+a*2.0,y+13,"67B",4.8,GREY,700,"start")
    b+=box(14,y+17,v*2.0,9,JADE2,JADE,2,.8)+T(18+v*2.0,y+24,f"V2 ≈ {v:g}%",5,JADE,700,"start")
b+=T(120,100,"MoE saves FLOPs, but each FLOP runs less efficiently",5.6,INK,700)
save("dv2-cost",240,106,b)

# dv2-93：93.3% 是怎么来的
b=T(120,12,"KV cache per token for generation (bytes)",7,GREY,700)
rows=[("67B, GQA, 16-bit",389120,GREY,"#e4e1d8","≈ 389 KB"),("V2 MLA, 16-bit",69120,BLUE,BLUE2,"≈ 69 KB  (−82%)"),("V2 MLA, 6-bit",25920,JADE,JADE2,"≈ 26 KB  (−93.3%)")]
for i,(l,v,s,f,lab) in enumerate(rows):
    y=24+i*22
    w=v/389120*150
    b+=T(14,y,l,5.6,s,700,"start")+box(14,y+3,max(w,2),10,f,s,2,.8)+T(20+w,y+11,lab,5.4,s,700,"start")
b+=T(120,98,"architecture ≈ 82% · 6-bit quantization does the rest",5.6,INK,700)
save("dv2-93",240,104,b)

# dv2-lc：4K 训练，YaRN 扩到 128K
b=T(120,12,"long context: 4K pre-training → 128K with YaRN",7,GREY,700)
b+=box(14,26,12,12,BLUE2,BLUE,2,1)+T(20,46,"4K",5.4,BLUE,700)
b+=box(34,26,40,12,GOLD2,GOLD,2,1)+T(54,46,"32K",5.4,GOLD,700)+T(54,54,"1,000 steps",4.6,GOLD,700)
b+=box(82,26,144,12,JADE2,JADE,2,1)+T(154,46,"tested up to 128K",5.4,JADE,700)
b+=line("M27 32 H33",GREY,1,arrow=True)+line("M75 32 H81",GREY,1,arrow=True)
b+=T(120,72,"only the 64-dim RoPE key is stretched (scale 40)",5.6,INK,700)
b+=T(120,84,"needle-in-a-haystack: found at every length and depth",5.6,JADE,700)
save("dv2-lc",240,94,b)

# dv2-rl：强化学习后的涨跌
b=T(120,12,"Chat (RL) minus Chat (SFT), 19 benchmarks",7,GREY,700)
data=[("HumanEval",4.3),("LiveCode",3.8),("CRUX-O",2.3),("CRUX-I",2.0),("MBPP",1.6),("NQ",1.5),("GSM8K",1.4),("Trivia",1.3),("CLUEWSC",1.3),("MATH",1.2),("ARC-E",0.5),
      ("CMath",-0.1),("ARC-C",-0.2),("IFEval",-0.3),("MMLU",-0.6),("CMMLU",-0.8),("BBH",-1.6),("AGIEval",-1.8),("C-Eval",-2.9)]
y0=58
for i,(l,v) in enumerate(data):
    x=14+i*11.4
    h=v*7
    up=v>0
    b+=box(x,y0-h if up else y0,8,abs(h) if abs(h)>0.6 else 0.8,JADE2 if up else RED2,JADE if up else RED,1,.5)
    b+=f"<text x='{x+4:.1f}' y='{(y0+6 if up else y0-3):.1f}' font-family='Space Grotesk,Helvetica,Arial,sans-serif' font-size='3.6' font-weight='700' fill='{GREY}' text-anchor='{'start' if up else 'end'}' transform='rotate(90 {x+4:.1f} {(y0+6 if up else y0-3):.1f})'>{l}</text>"
b+=line(f"M12 {y0} H228",INK,.6,op=.4)
b+=T(70,100,"11 up: code and math",5.6,JADE,700)+T(176,100,"8 down: exams, BBH",5.6,RED,700)
save("dv2-rl",240,106,b)

# dv2-abl：MLA 和 MHA 对比
b=T(120,12,"same MoE model, swap the attention (appendix D.2)",6.8,GREY,700)
grp=[("small MoE",110.6,15.6,"14%"),("large MoE",860.2,34.6,"4%")]
for i,(l,m,a,p) in enumerate(grp):
    y=26+i*34
    b+=T(14,y+2,l,5.8,INK,700,"start")
    b+=box(14,y+6,m/860.2*170,9,"#e4e1d8",GREY,2,.6)+T(18+m/860.2*170,y+13,f"MHA {m:g}K",4.8,GREY,700,"start")
    b+=box(14,y+17,max(a/860.2*170,2),9,JADE2,JADE,2,.8)+T(18+max(a/860.2*170,2),y+24,f"MLA {a:g}K ({p})",4.8,JADE,700,"start")
b+=T(120,100,"numbers cached per token · MLA also scores higher on 7 of 8",5.2,INK,700)
save("dv2-abl",240,106,b)
print("ok")
