import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import math; from pic import *

# gm2-distill：答案从“唯一正确”变成“概率分布”
b=T(120,12,"what the small model learns to predict",7,GREY,700)
words=["mat","sofa","floor","bed"]
b+=T(60,26,"next-token training",5.6,BLUE,700)+T(180,26,"distillation",5.6,JADE,700)
for i,w in enumerate(words):
    y=34+i*14
    b+=T(22,y+7,w,5,INK,700,"start")
    v1=1.0 if i==0 else 0
    if v1: b+=box(44,y,70,9,BLUE2,BLUE,2,.7)
    else: b+=line(f"M44 {y+4.5} H46",BLUE,.6)
    v2=[.55,.25,.15,.05][i]
    b+=T(142,y+7,w,5,INK,700,"start")+box(164,y,v2*100,9,JADE2,JADE,2,.7)+T(168+v2*100,y+7,f"{int(v2*100)}%",4.6,JADE,700,"start")
b+=T(120,98,"illustration: “the cat sat on the …”, one answer vs. a spread",5,INK,700)
save("gm2-distill",240,104,b)

# gm2-tokens：训练量对比“够用”的量
b=T(120,12,"training tokens vs. about 20 per parameter",7,GREY,700)
rows=[("2B (distilled)",2.0,0.052,JADE),("9B (distilled)",8.0,0.185,JADE),("27B (from scratch)",13.0,0.545,BLUE)]
for i,(l,t,o,c) in enumerate(rows):
    y=24+i*22
    b+=T(72,y+8,l,5.2,c,700,"end")
    b+=box(76,y,t*11,10,JADE2 if c==JADE else BLUE2,c,2,.7)+T(80+t*11,y+8,f"{t:g}T",5,c,700,"start")
    b+=box(76,y+11,max(o*11,1.2),4,GOLD2,GOLD,1,.7)
b+=box(76,92,8,4,GOLD2,GOLD,1,.7)+T(88,96,"≈ compute-optimal amount (20 tokens / parameter)",4.6,GOLD,700,"start")
save("gm2-tokens",240,104,b)

# gm2-window：局部和全局交替
b=T(120,12,"layers alternate: local window, then global",7,GREY,700)
for i in range(6):
    y=22+i*12; glob=i%2==1
    b+=T(30,y+7,f"layer {i+1}",4.8,INK,700,"end")
    b+=box(36,y,190,8,"#fff",GREY,1.5,.4)
    if glob: b+=box(36,y,190,8,BLUE2,BLUE,1.5,.7)+T(131,y+6,"global: all 8,192 tokens",4.4,BLUE,700)
    else: b+=box(131,y,95,8,JADE2,JADE,1.5,.7)+T(178,y+6,"local: last 4,096",4.4,JADE,700)
b+=T(120,100,"half the layers only look nearby → cheaper long inputs",5.2,INK,700)
save("gm2-window",240,106,b)

# gm2-gqa：两个查询头共用一组键值
b=T(120,12,"grouped-query attention, groups of 2",7,GREY,700)
for i in range(8):
    x=22+i*26
    b+=box(x,24,20,12,BLUE2,BLUE,2,.7)+T(x+10,32,"Q",5.4,BLUE,700)
for j in range(4):
    x=35+j*52
    b+=box(x,62,20,12,JADE2,JADE,2,.7)+T(x+10,70,"KV",5,JADE,700)
    b+=line(f"M{32+j*52} 36 L{45+j*52} 62",GREY,.7)+line(f"M{58+j*52} 36 L{45+j*52} 62",GREY,.7)
b+=T(120,90,"8 query heads share 4 key/value heads (2B model)",5.4,INK,700)
b+=T(120,100,"half the KV-cache memory, about the same scores",5.2,JADE,700)
save("gm2-gqa",240,106,b)

# gm2-softcap：软上限
b=T(120,12,"logit soft-capping: cap × tanh(x / cap)",7,GREY,700)
X=lambda v:120+v*1.3; Y=lambda v:56-v*0.8
b+=line(f"M{X(-80)} 56 H{X(80)}",GREY,.5,op=.6)+line(f"M120 20 V92",GREY,.5,op=.6)
b+=line(f"M{X(-45)} {Y(-45)} L{X(45)} {Y(45)}",GREY,.8,op=.6)
pts=[(v,30*math.tanh(v/30)) for v in range(-80,81,4)]
b+=line("M"+" L".join(f"{X(v):.1f} {Y(w):.1f}" for v,w in pts),JADE,1.4)
b+=line(f"M{X(-80)} {Y(30)} H{X(80)}",GOLD,.6,op=.7)+line(f"M{X(-80)} {Y(-30)} H{X(80)}",GOLD,.6,op=.7)
b+=T(X(80),Y(30)-3,"+30",5,GOLD,700,"end")+T(X(80),Y(-30)+7,"−30",5,GOLD,700,"end")
b+=T(X(-78),Y(45),"raw value",4.6,GREY,700,"start")+T(X(40),Y(18),"capped",5,JADE,700,"start")
b+=T(120,100,"big scores are squeezed smoothly, never past the cap",5.2,INK,700)
save("gm2-softcap",240,106,b)

# gm2-norm：前后都归一化
b=T(120,12,"each sub-layer is wrapped in RMSNorm on both sides",7,GREY,700)
steps=[("norm",GOLD,GOLD2),("attention",BLUE,BLUE2),("norm",GOLD,GOLD2),("+",GREY,"#fff"),("norm",GOLD,GOLD2),("feed-forward",BLUE,BLUE2),("norm",GOLD,GOLD2),("+",GREY,"#fff")]
x=8
for l,c,f in steps:
    w=36 if l in("attention","feed-forward") else (14 if l=="+" else 22)
    b+=box(x,34,w,16,f,c,3,.8)+T(x+w/2,44.5,l,4.8 if len(l)>4 else 5.4,c,700)
    x+=w+4
b+=T(120,72,"pre-norm keeps inputs tame; post-norm keeps outputs tame",5.4,INK,700)
b+=T(120,84,"both are there to stop training from blowing up",5.2,GREY,700)
save("gm2-norm",240,92,b)

# gm2-embed：词表参数占比
b=T(120,12,"share of parameters in the 256k-word vocabulary",7,GREY,700)
rows=[("2B",0.590,2.615),("9B",0.918,9.242),("27B",1.180,27.228)]
for i,(l,e,t) in enumerate(rows):
    y=26+i*20; w=180
    b+=T(22,y+8,l,6,INK,700,"end")+box(28,y,w,11,BLUE2,BLUE,2,.6)+box(28,y,w*e/t,11,GOLD2,GOLD,2,.9)
    b+=T(32+w,y+8,f"{e/t*100:.0f}%",5.2,GOLD,700,"start")
b+=T(120,96,"gold = embedding table; the smaller the model, the bigger the share",5,INK,700)
save("gm2-embed",240,102,b)

# gm2-arena：盲评 Elo
b=T(120,12,"Chatbot Arena Elo (Table 14)",7,GREY,700)
pairs=[("Gemma 2 27B",1218,"Llama 3 70B",1206),("Gemma 2 9B",1187,"GPT-4-0314",1186),("Gemma 2 2.6B",1126,"GPT-3.5-Turbo-0613",1116)]
for i,(a,va,c,vc) in enumerate(pairs):
    y=24+i*24; s=lambda v:(v-1080)*1.0
    b+=T(70,y+7,a,5,JADE,700,"end")+box(74,y,s(va),8,JADE2,JADE,2,.7)+T(78+s(va),y+7,str(va),5,JADE,700,"start")
    b+=T(70,y+17,c,4.6,GREY,700,"end")+box(74,y+10,s(vc),8,"#fff",GREY,2,.6)+T(78+s(vc),y+17,str(vc),4.6,GREY,700,"start")
b+=T(120,100,"bars start at 1,080; each size matches a bigger, well-known model",4.8,INK,700)
save("gm2-arena",240,106,b)

# gm2-turns：对话格式
b=T(120,12,"how a Gemma 2 chat is written down",7,GREY,700)
lines_=[("<start_of_turn>user",BLUE),("Knock knock.<end_of_turn>",INK),("<start_of_turn>model",JADE),("Who’s there?<end_of_turn><eos>",INK)]
b+=box(20,20,200,56,"#fff",GREY,3,.6)
for i,(t,c) in enumerate(lines_): b+=T(28,32+i*12,t.replace("<","&lt;").replace(">","&gt;"),5.4,c,700,"start")
b+=T(120,88,"each turn is wrapped in control tokens; the model now",5,INK,700)
b+=T(120,97,"ends its reply with &lt;end_of_turn&gt; and then &lt;eos&gt;",5,INK,700)
save("gm2-turns",240,102,b)
print("ok")
