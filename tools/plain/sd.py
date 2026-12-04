import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# sd-draft：实习生打草稿，主编一次审
b=T(120,12,"small model drafts γ tokens, big model checks them in one pass",7,GREY,700)
words=["the","cat","sat","on","a"]
for i,w in enumerate(words):
    ok=i<3
    b+=box(14+i*38,26,34,16,JADE2 if ok else (RED2 if i==3 else "#e4e1d8"),JADE if ok else (RED if i==3 else GREY),3,1)+T(31+i*38,37,w,7,JADE if ok else (RED if i==3 else GREY),700)
b+=box(128,48,34,16,BLUE2,BLUE,3,1)+T(145,59,"the",7,BLUE,700)
b+=line("M145 44 V48",BLUE,1)
b+=T(14,80,"✓ accepted",7,JADE,700,"start")+T(84,80,"✗ rejected",7,RED,700,"start")+T(150,80,"→ big model's fix",7,BLUE,700,"start")
b+=T(120,98,"one big-model run → 4 tokens this time",7,INK,700)
save("sd-draft",240,104,b)

# sd-accept：三个词的玩具例子
b=T(120,12,"toy: target p vs draft q over 3 words",8,GREY,700)
p=[0.5,0.3,0.2]; q=[0.7,0.2,0.1]; names=["A","B","C"]
for i in range(3):
    x=24+i*72
    hp=p[i]*80; hq=q[i]*80
    b+=box(x,86-hq,22,hq,GOLD2,GOLD,2,1)+box(x+26,86-hp,22,hp,BLUE2,BLUE,2,1)
    b+=T(x+11,82-hq,f"q {q[i]}",6,GOLD,700)+T(x+37,82-hp,f"p {p[i]}",6,BLUE,700)
    b+=T(x+24,98,names[i],8,INK,700)
b+=line("M14 86 H226",GREY,1)
b+=T(120,108,"accept A with 0.5/0.7; B, C always; α = 0.5+0.2+0.1 = 0.8",6.5,JADE,700)
save("sd-accept",240,114,b)

# sd-geom：每轮期望产出几个词
b=T(120,12,"expected tokens per big-model run = (1−α^(γ+1)) / (1−α)",7,GREY,700)
import math
X0,Y0,W,H=30,90,190,66
def px(a): return X0+(a-0.5)/0.4*W
def py(v): return Y0-(v-1)/6*H
for g,c in [(1,GREY),(3,BLUE),(5,GOLD),(10,JADE)]:
    pts=" ".join(f"{px(a/100):.1f},{py((1-(a/100)**(g+1))/(1-a/100)):.1f}" for a in range(50,91,2))
    b+=f"<polyline points='{pts}' fill='none' stroke='{c}' stroke-width='1.6'/>"
    b+=T(px(0.9)+3,py((1-0.9**(g+1))/0.1)+3,f"γ={g}",6,c,700,"start")
b+=line(f"M{X0} {Y0} H{X0+W}",INK,0.8)+line(f"M{X0} {Y0} V{Y0-H-4}",INK,0.8)
for a in (0.5,0.7,0.9): b+=T(px(a),Y0+9,f"α={a}",6,INK,700)
for v in (1,4,7): b+=T(X0-3,py(v)+2,str(v),6,INK,700,"end")
save("sd-geom",240,104,b)

# sd-trace：时间线
b=T(120,12,"wall time: plain decoding vs speculative (γ = 3)",7.5,GREY,700)
b+=T(14,34,"plain",7,INK,700,"start")
for i in range(4):
    b+=box(50+i*44,26,40,12,RED2,RED,2,0.8)
b+=T(14,58,"spec.",7,INK,700,"start")
x=50
for r in range(2):
    for j in range(3):
        b+=box(x,50,8,12,GOLD2,GOLD,1,0.6); x+=9
    b+=box(x,50,40,12,JADE2,JADE,2,0.8); x+=44
b+=T(120,80,"each red/green block = one big-model run",6.5,INK,700)
b+=T(120,94,"4 runs → 4 tokens  vs  2 runs → up to 8 tokens",6.5,JADE,700)
save("sd-trace",240,100,b)

# sd-alpha：草稿模型越像，α 越高
b=T(120,12,"α for T5-XXL (EnDe, argmax) with different drafts",7.5,GREY,700)
rows=[("unigram",0.08),("bigram",0.20),("T5-small 77M",0.75),("T5-base 250M",0.80),("T5-large 800M",0.82)]
for i,(l,v) in enumerate(rows):
    y=22+i*15
    b+=T(14,y+9,l,6.5,INK,700,"start")+box(86,y,v*130,11,JADE2 if v>0.5 else GOLD2,JADE if v>0.5 else GOLD,2,0.8)+T(86+v*130+3,y+9,f"{v}",6.5,INK,700,"start")
b+=T(120,104,"even a bigram table gets 1 in 5 accepted",6.5,GOLD,700)
save("sd-alpha",240,108,b)

# sd-tradeoff：快了，但多算了
b=T(120,12,"speed vs extra arithmetic (Table 1, c = 0)",8,GREY,700)
rows=[("α .6, γ 2",1.96,1.53),("α .8, γ 2",2.44,1.23),("α .8, γ 5",3.69,1.63),("α .9, γ 10",6.86,1.60)]
for i,(l,s,o) in enumerate(rows):
    y=24+i*18
    b+=T(14,y+10,l,6.5,INK,700,"start")
    b+=box(70,y,s*14,7,JADE2,JADE,1,0.8)+T(70+s*14+3,y+7,f"{s}× faster",6,JADE,700,"start")
    b+=box(70,y+8,o*14,6,RED2,RED,1,0.6)+T(70+o*14+3,y+14,f"{o:.2f}× ops",6,RED,700,"start")
b+=T(120,104,"spare compute is traded for lower latency",7,INK,700)
save("sd-tradeoff",240,110,b)

# sd-memory：读一次权重，验好几个词
b=T(120,12,"decoding is memory-bound: weights are read once per run",7,GREY,700)
b+=box(14,28,70,40,BLUE2,BLUE,4,1)+T(49,46,"big model",7,BLUE,700)+T(49,58,"weights + KV",6.5,BLUE,700)
b+=line("M86 48 H112",BLUE,1.4,arrow=True)
for i in range(4):
    b+=box(118+i*28,38,24,20,JADE2,JADE,3,1)+T(130+i*28,51,f"x{i+1}",7,JADE,700)
b+=T(120,84,"checking 4 positions costs about the same time as 1",7,INK,700)
b+=T(120,98,"(the GPU was mostly waiting for memory anyway)",6.5,GREY,700)
save("sd-memory",240,104,b)
