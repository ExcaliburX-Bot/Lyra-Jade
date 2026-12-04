import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# lva-arch：眼睛、翻译、大脑
b=T(120,12,"eye → translator → brain",8,GREY,700)
b+=box(8,34,52,40,PAPER,BLUE,6,1.2)+circ(34,50,8,BLUE2,BLUE,1.2)+circ(34,50,3,BLUE,BLUE,1)+T(34,68,"CLIP ViT",7,BLUE,700)
b+=line("M60 54 H82",INK,1.2,arrow=True)
b+=box(84,40,40,28,GOLD2,GOLD,6,1.4)+T(104,52,"W",9,GOLD,700)+T(104,63,"linear",6.5,GOLD,700)
b+=line("M124 54 H146",INK,1.2,arrow=True)
b+=box(148,28,84,52,JADE2,JADE,8,1.4)+T(190,48,"Vicuna",8,JADE,700)+T(190,60,"language model",7,JADE,700)+T(190,72,"(13B)",7,JADE,600)
b+=T(34,90,"frozen",7,GREY,700)+T(104,90,"trained",7,GOLD,700)+T(190,92,"trained in stage 2",7,JADE,700)
save("lva-arch",240,100,b)

# lva-teacher：看不见图的出题老师
b=T(120,12,"GPT-4 never sees the picture",8,GREY,700)
b+=box(8,26,70,58,PAPER,GREY,6,1)
for i,t in enumerate(["5 captions","boxes:","person [..]","suitcase [..]"]):
    b+=T(43,42+i*11,t,7,INK,600)
b+=line("M80 55 H100",INK,1.2,arrow=True)
b+=box(102,34,52,42,PAPER,BLUE,8,1.2)+T(128,52,"GPT-4",8,BLUE,700)+T(128,64,"text only",6.5,BLUE,600)
b+=line("M154 55 H170",INK,1.2,arrow=True)
for i,(t,c) in enumerate([("Q and A",JADE),("description",GOLD),("reasoning",RED)]):
    b+=box(172,26+i*20,62,16,PAPER,c,4,1)+T(203,37+i*20,t,7,c,700)
b+=T(120,98,"only a few seed examples are written by hand",7,JADE,700)
save("lva-teacher",240,104,b)

# lva-types：三种数据的比例
b=T(120,12,"LLaVA-Instruct-158K",8,GREY,700)
W=212/158; x=14
for n,f,s,l in [(58,JADE2,JADE,"conversation 58K"),(23,GOLD2,GOLD,"detail 23K"),(77,RED2,RED,"reasoning 77K")]:
    b+=box(x,30,n*W,26,f,s,2,1.2); b+=T(x+n*W/2,47,f"{n}K",8,s,700); x+=n*W
b+=T(53,72,"multi-turn",7,JADE,700)+T(108,72,"single",7,GOLD,700)+T(185,72,"single-turn",7,RED,700)
b+=T(120,92,"~80K COCO images in total",7.5,INK,700)
save("lva-types",240,100,b)

# lva-stage：两阶段
b=T(120,12,"two-stage training",8,GREY,700)
for i,(title,sub,lock) in enumerate([("stage 1","595K captions",(True,False,True)),("stage 2","158K instructions",(True,False,False))]):
    y=26+i*38
    b+=T(30,y+16,title,8,INK,700)+T(30,y+27,sub,6.5,GREY,600)
    for j,(lab,col) in enumerate([("CLIP",BLUE),("W",GOLD),("LLM",JADE)]):
        x=74+j*54; fr=lock[j]
        b+=box(x,y+4,46,24,PAPER if fr else (GOLD2 if lab=="W" else JADE2),GREY if fr else col,5,1.2,dash="3 2" if fr else None)
        b+=T(x+23,y+20,lab+(" ❄" if fr else " ✎"),7.5,GREY if fr else col,700)
b+=T(120,104,"❄ frozen   ✎ trained",7,INK,700)
save("lva-stage",240,110,b)

# lva-mask：只在回答上算损失
b=T(120,12,"loss is computed only on the assistant's words",8,GREY,700)
segs=[("system",26,GREY,False),("Human: Q + image",56,BLUE,False),("Assistant: answer",58,JADE,True),("Human: Q2",34,BLUE,False),("answer 2",40,JADE,True)]
x=8
for lab,w,c,on in segs:
    b+=box(x,32,w,26,JADE2 if on else PAPER,c,3,1.2)+T(x+w/2,48,lab,6.5,c,700); x+=w+2
b+=T(120,78,"green = predicted and scored, incl. the ### stop mark",7,JADE,700)
b+=T(120,92,"blue / grey = context only",7,GREY,700)
save("lva-mask",240,100,b)

# lva-judge：GPT-4 当阅卷人
b=T(120,12,"GPT-4 grades both answers against the text notes",8,GREY,700)
b+=box(8,30,68,30,PAPER,JADE,6,1.2)+T(42,43,"LLaVA",7.5,JADE,700)+T(42,54,"sees image",6.5,INK,600)
b+=box(8,66,68,30,PAPER,BLUE,6,1.2)+T(42,79,"GPT-4",7.5,BLUE,700)+T(42,90,"reads captions",6.5,INK,600)
b+=line("M76 45 L120 60",INK,1.1,arrow=True)+line("M76 81 L120 66",INK,1.1,arrow=True)
b+=box(122,44,52,36,GOLD2,GOLD,8,1.2)+T(148,60,"GPT-4",7.5,GOLD,700)+T(148,71,"judge",7,GOLD,700)
b+=line("M174 62 H190",INK,1.1,arrow=True)
b+=T(212,52,"relative",7,INK,700)+T(212,63,"score =",7,INK,700)+T(212,76,"LLaVA ÷ GPT-4",6.5,JADE,700)
save("lva-judge",240,104,b)

# lva-bag：一袋小块
b=T(120,12,"“bag of patches”: right parts, wrong combination",8,GREY,700)
b+=box(10,28,92,54,PAPER,GREY,6,1)
for i in range(3): b+=circ(26+i*12,46,5,RED2,RED,1)
b+=T(38,66,"strawberries",7,RED,700)
b+=box(68,38,22,26,BLUE2,BLUE,3,1)+T(79,72,"yogurt",7,BLUE,700)
b+=line("M106 55 H124",INK,1.2,arrow=True)
b+=T(180,40,"Q: strawberry-flavored",7,INK,700)+T(180,51,"yogurt in the fridge?",7,INK,700)
b+=T(180,70,"LLaVA: “yes” ✗",8,RED,700)
b+=T(120,98,"each piece is seen; how they relate is missed",7,GREY,700)
save("lva-bag",240,104,b)
