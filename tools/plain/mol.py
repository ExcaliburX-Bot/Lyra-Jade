import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# mol-voice：说一分钟，比写一段详细
b=T(120,12,"speak, don't type: how PixMo-Cap was collected",7,GREY,700)
steps=[("image",BLUE2,BLUE),("speak 60–90 s",GOLD2,GOLD),("speech-to-text",WARM,GREY),("text-only LLM tidies",JADE2,JADE)]
for i,(s,f,c) in enumerate(steps):
    x=10+i*57
    b+=box(x,22,50,18,f,c,3,1)+T(x+25,33.5,s,4.8,c,700)
    if i<3: b+=line(f"M{x+51} 31 H{x+56}",GREY,.8,arrow=True)
b+=T(120,54,"average caption length (words)",5.6,INK,700)
for i,(n,v,s,f) in enumerate([("COCO",11,GREY,"#e4e1d8"),("Localized Narratives",37,BLUE,BLUE2),("PixMo-Cap",196,JADE,JADE2)]):
    y=62+i*12
    b+=T(78,y+6.5,n,5.2,s,700,"end")+box(82,y,v*0.7,8,f,s,1,.6)+T(86+v*0.7,y+6.5,str(v),5.2,s,700,"start")
save("mol-voice",240,104,b)

# mol-arch：结构
b=T(120,12,"Molmo: image in, text (and points) out",7.5,GREY,700)
b+=box(8,30,34,30,BLUE2,BLUE,3,1)+T(25,43,"image",5.4,BLUE,700)+T(25,52,"→ crops",4.8,BLUE,700)
b+=box(50,30,34,30,WARM,GREY,3,1)+T(67,43,"ViT",5.6,GREY,700)+T(67,52,"CLIP L/14",4.6,GREY,700)
b+=box(92,30,46,30,GOLD2,GOLD,3,1)+T(115,41,"connector",5.4,GOLD,700)+T(115,49,"2×2 attention pool",4.4,GOLD,700)+T(115,56,"+ MLP",4.4,GOLD,700)
b+=box(146,30,34,30,JADE2,JADE,3,1)+T(163,43,"LLM",5.8,JADE,700)+T(163,52,"OLMo / Qwen2",4.4,JADE,700)
b+=box(188,30,44,30,"#fff","#c9c4b6",3,.8)+T(210,41,"text",5,INK,700)+T(210,51,"&lt;point x= y=&gt;",4.4,RED,700)
for x in (43,85,139,181): b+=line(f"M{x} 45 H{x+6}",GREY,.8,arrow=True)
b+=T(120,78,"one low-res view + up to 12 overlapping high-res crops",5.4,INK,700)
b+=T(120,90,"each crop: 24×24 patches → pooled to 12×12 = 144 tokens",5.2,GREY,700)
save("mol-arch",240,98,b)

# mol-crop：重叠切图
b=T(120,12,"crops that overlap keep edges in context",7,GREY,700)
def grid(x0,ov,lab,c,score):
    o=""
    for i in range(2):
        for j in range(2):
            o+=box(x0+i*(30-ov),24+j*(30-ov),30,30,"none",c,2,.9)
    o+=T(x0+30-ov/2,90,lab,5.4,c,700)+T(x0+30-ov/2,98,score,5.2,c,700)
    return o
b+=box(14,24,52,52,"#e4e1d8",GREY,2,.8)+T(40,52,"1 view",5.4,GREY,700)+T(40,90,"single",5.4,GREY,700)+T(40,98,"62.8",5.2,GREY,700)
b+=grid(88,0,"no overlap",BLUE,"75.7")
b+=grid(160,8,"overlap",JADE,"76.9")
b+=T(232,104,"11-benchmark average",4.6,INK,700,"end")
save("mol-crop",240,108,b)

# mol-point：边指边数
b=T(120,12,"count by pointing first",7.5,GREY,700)
pts=[(30,34),(52,30),(44,52),(70,48),(28,64),(62,70)]
b+=box(12,24,76,56,WARM,GREY,3,.8)
for k,(x,y) in enumerate(pts):
    b+=circ(x,y,3.4,RED2,RED,.8)+T(x,y+1.8,str(k+1),4.2,RED,700)
b+=T(50,90,"answer: 6 tables",5.6,RED,700)
rows=[("point, then count",89.4,86.3,JADE),("count only",87.9,80.2,GREY),("count, then point",81.5,77.6,BLUE)]
b+=T(196,30,"CountBench",4.6,GREY,700)+T(226,30,"PixMo-Count",4.6,GREY,700)
for i,(n,a,c,s) in enumerate(rows):
    y=44+i*14
    b+=T(176,y,n,5.2,s,700,"end")+T(196,y,f"{a}",5.4,s,700)+T(226,y,f"{c}",5.4,s,700)
b+=T(170,94,"points are plain text: x, y from 0 to 100",5,INK,700)
save("mol-point",240,100,b)

# mol-pixmo：七个数据集
b=T(120,12,"PixMo: 3 human-annotated + 4 synthetic datasets",6.8,GREY,700)
hum=[("Cap","712k images, long captions"),("AskModelAnything","162k Q&amp;A, human-edited"),("Points","2.3M pointing pairs")]
syn=[("CapQA","214k Q&amp;A from captions"),("Docs","255k rendered docs, 2.3M Q&amp;A"),("Clocks","826k synthetic watches"),("Count","36k counting images")]
b+=T(60,26,"people",5.6,JADE,700)+T(180,26,"generated (no VLM)",5.6,BLUE,700)
for i,(n,d) in enumerate(hum):
    y=32+i*20
    b+=box(8,y,104,17,JADE2,JADE,3,.8)+T(14,y+7.4,n,5.4,JADE,700,"start")+T(14,y+14,d,4.6,INK,700,"start")
for i,(n,d) in enumerate(syn):
    y=32+i*15
    b+=box(128,y,104,13,BLUE2,BLUE,3,.8)+T(134,y+8.8,n,5.2,BLUE,700,"start")+T(228,y+8.8,d,4.4,INK,700,"end")
save("mol-pixmo",240,98,b)

# mol-rank：去掉计数题再排
b=T(120,12,"average score, with and without the 2 counting tests",6.6,GREY,700)
data=[("Molmo-72B",81.2,79.6),("Qwen2-VL-72B",79.4,82.0),("GPT-4o",78.5,79.6),("Gemini 1.5 Pro",78.3,79.0),("InternVL2-76B",77.1,79.8),("Claude 3.5 Sonnet",76.7,77.3)]
for i,(n,a,c) in enumerate(data):
    y=22+i*13
    hi=n=="Molmo-72B"
    b+=T(70,y+5,n,5.2,JADE if hi else INK,700,"end")
    b+=box(74,y,(a-70)*12,5,"#e4e1d8",GREY,1,.5)+T(78+(a-70)*12,y+4.6,f"{a}",4.4,GREY,700,"start")
    b+=box(74,y+5.5,(c-70)*12,5,JADE2 if hi else BLUE2,JADE if hi else BLUE,1,.5)+T(78+(c-70)*12,y+10,f"{c}",4.4,JADE if hi else BLUE,700,"start")
b+=box(40,100,6,4,"#e4e1d8",GREY,1,.5)+T(49,103.6,"all 11 tests",4.8,GREY,700,"start")+box(130,100,6,4,BLUE2,BLUE,1,.5)+T(139,103.6,"without counting",4.8,BLUE,700,"start")
save("mol-rank",240,108,b)

# mol-elo：两份排名
b=T(120,12,"Molmo-72B in two human rankings",7.5,GREY,700)
b+=box(12,24,104,62,JADE2,JADE,4,1)+T(64,36,"the paper's own study",5.6,JADE,700)+T(64,54,"2nd",11,JADE,700)+T(64,66,"1077 vs GPT-4o 1079",5,JADE,700)+T(64,77,"many counting &amp; captions",4.6,JADE,700)
b+=box(124,24,104,62,BLUE2,BLUE,4,1)+T(176,36,"Chatbot Arena (vision)",5.6,BLUE,700)+T(176,54,"best open",8,BLUE,700)+T(176,66,"behind 13 API model versions",5,BLUE,700)+T(176,77,"incl. Claude 3.5 Sonnet",4.6,BLUE,700)
b+=T(120,98,"which questions you ask changes the ranking",5.6,INK,700)
save("mol-elo",240,104,b)

# mol-cap：说出来的描述 vs GPT-4o 写的描述
b=T(120,12,"pre-training captions: what helps (11-benchmark avg)",6.6,GREY,700)
rows=[("no PixMo-Cap",74.9,GREY,"#e4e1d8"),("ShareGPT4V/o (158k)",74.9,RED,RED2),("PixMo-Cap 178k",76.3,BLUE,BLUE2),("PixMo-Cap 712k (human)",76.9,JADE,JADE2),("same images, GPT-4o captions",77.5,GOLD,GOLD2)]
for i,(n,v,s,f) in enumerate(rows):
    y=24+i*14
    b+=T(98,y+7,n,5,s,700,"end")+box(102,y,(v-73)*24,9,f,s,1,.6)+T(106+(v-73)*24,y+7,f"{v}",5,s,700,"start")
b+=T(120,100,"axis starts at 73",4.8,GREY,700)
save("mol-cap",240,104,b)

# mol-text：纯文本能力掉了多少
b=T(120,12,"text-only skills after vision training (7B)",7,GREY,700)
mets=[("MMLU",[70.2,64.6,65.4]),("GSM8K",[71.8,58.8,71.2]),("MATH",[40.3,11.5,27.5]),("HumanEval",[47.6,36.6,55.5])]
cs=[("#e4e1d8",GREY),(RED2,RED),(JADE2,JADE)]
for i,(n,vs) in enumerate(mets):
    x=18+i*54
    for k,v in enumerate(vs):
        f,s=cs[k]
        b+=box(x+k*14,84-v*0.8,12,v*0.8,f,s,1,.6)+T(x+k*14+6,82-v*0.8,f"{v:g}",4.2,s,700)
    b+=T(x+20,93,n,5.2,INK,700)
b+=box(24,98,6,5,"#e4e1d8",GREY,1,.5)+T(33,102.5,"Qwen2-7B alone",4.6,GREY,700,"start")+box(96,98,6,5,RED2,RED,1,.5)+T(105,102.5,"Molmo-7B-D",4.6,RED,700,"start")+box(156,98,6,5,JADE2,JADE,1,.5)+T(165,102.5,"+ 10% Tülu 3 text",4.6,JADE,700,"start")
save("mol-text",240,108,b)
print("ok")
