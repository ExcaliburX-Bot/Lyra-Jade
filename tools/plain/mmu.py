import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# mmu-split：题目构成
b=T(120,12,"11,550 college-level questions with images",7,GREY,700)
segs=[("dev 150",150,GOLD,GOLD2),("val 900",900,BLUE,BLUE2),("test 10,500",10500,JADE,JADE2)]
x=14; W=212/11550
for n,v,c,f in segs:
    w=max(v*W,8); b+=box(x,24,w,14,f,c,1,.7); x+=w
b+=T(20,48,"dev: 5 per subject",4.6,GOLD,700,"start")+T(20,56,"val: 30 per subject",4.6,BLUE,700,"start")+T(226,48,"test: scored on EvalAI",4.6,JADE,700,"end")
b+=box(14,66,212*0.9403,10,BLUE2,BLUE,1,.6)+box(14+212*0.9403,66,212*0.0597,10,GOLD2,GOLD,1,.6)
b+=T(110,73,"multiple choice 94%",4.8,BLUE,700)+T(224,85,"open 6%",4.6,GOLD,700,"end")
b+=T(120,97,"6 disciplines · 30 subjects · 183 subfields · 30 image types",4.8,INK,700)
save("mmu-split",240,102,b)

# mmu-disc：六大学科的测试题数
b=T(120,12,"test questions per discipline",7.2,GREY,700)
rows=[("Tech &amp; Engineering",2784),("Science",2426),("Health &amp; Medicine",1752),("Business",1428),("Art &amp; Design",1163),("Humanities &amp; Social Sci.",947)]
for i,(n,v) in enumerate(rows):
    y=22+i*12
    b+=T(88,y+6.4,n,4.8,INK,700,"end")+box(92,y,v/24,8,JADE2,JADE,1,.6)+T(95+v/24,y+6.4,f"{v:,}",4.6,JADE,700,"start")
b+=T(120,99,"law and linguistics were left out: too few questions need images",4.6,GREY,700)
save("mmu-disc",240,104,b)

# mmu-scores：模型和人
b=T(120,12,"how far models were from people (accuracy %)",6.8,GREY,700)
rows=[("random guess (test)",23.9,GREY,"#e4e1d8"),("best open model at release",34.0,BLUE,BLUE2),("GPT-4 with text only",33.8,BLUE,BLUE2),("GPT-4V (test)",55.7,JADE,JADE2),("GPT-4o (val, added later)",69.1,JADE,JADE2),("expert, worst (val)",76.2,RED,RED2),("expert, median (val)",82.6,RED,RED2),("expert, best (val)",88.6,RED,RED2)]
for i,(n,v,c,f) in enumerate(rows):
    y=21+i*9.6
    b+=T(84,y+5.4,n,4.4,c,700,"end")+box(88,y,v*1.45,6.6,f,c,.8,.5)+T(91+v*1.45,y+5.4,f"{v}",4.2,c,700,"start")
b+=T(120,101,"experts could use their textbooks; models answered zero-shot",4.4,GREY,700)
save("mmu-scores",240,104,b)

# mmu-discscore：GPT-4V 各学科
b=T(120,12,"GPT-4V vs. the best open model at release, by discipline (test)",6.2,GREY,700)
cats=[("Art",65.3,49.2),("Business",64.3,28.6),("Science",48.4,27.3),("Health",63.5,33.7),("Human.",76.3,51.5),("Tech &amp; Eng.",41.7,30.4)]
for i,(n,g,o) in enumerate(cats):
    x=20+i*36
    b+=box(x,86-g*0.85,13,g*0.85,JADE2,JADE,1,.6)+T(x+6.5,84-g*0.85,f"{g}",4,JADE,700)
    b+=box(x+15,86-o*0.85,13,o*0.85,BLUE2,BLUE,1,.6)+T(x+21.5,84-o*0.85,f"{o}",4,BLUE,700)
    b+=T(x+14,93,n,4.4,INK,700)
b+=line("M16 86 H232",INK,.8)
b+=box(70,97,6,4,JADE2,JADE,1,.5)+T(79,100.6,"GPT-4V",4.4,JADE,700,"start")+box(130,97,6,4,BLUE2,BLUE,1,.5)+T(139,100.6,"BLIP-2 FLAN-T5-XXL",4.4,BLUE,700,"start")
save("mmu-discscore",240,104,b)

# mmu-difficulty：越难，差距越小
b=T(120,12,"by difficulty: the lead shrinks on hard questions (test)",6.4,GREY,700)
cats=[("Easy (2,946)",76.1,41.0),("Medium (4,917)",55.6,32.7),("Hard (2,637)",31.2,28.5)]
for i,(n,g,o) in enumerate(cats):
    x=30+i*66
    b+=box(x,86-g*0.8,22,g*0.8,JADE2,JADE,1,.6)+T(x+11,84-g*0.8,f"{g}",4.6,JADE,700)
    b+=box(x+25,86-o*0.8,22,o*0.8,BLUE2,BLUE,1,.6)+T(x+36,84-o*0.8,f"{o}",4.6,BLUE,700)
    b+=T(x+23.5,94,n,4.6,INK,700)
b+=line("M20 86 H226",INK,.8)
b+=box(70,97,6,4,JADE2,JADE,1,.5)+T(79,100.6,"GPT-4V",4.4,JADE,700,"start")+box(130,97,6,4,BLUE2,BLUE,1,.5)+T(139,100.6,"BLIP-2 FLAN-T5-XXL",4.4,BLUE,700,"start")
save("mmu-difficulty",240,104,b)

# mmu-textonly：只看文字也能拿三成多
b=T(120,12,"how much do the images matter? (test accuracy)",6.8,GREY,700)
rows=[("random guess",23.9,GREY,"#e4e1d8"),("Vicuna-13B, text only",31.0,BLUE,BLUE2),("+ OCR text from the image",31.9,BLUE,BLUE2),("+ caption from LLaVA",32.7,BLUE,BLUE2),("GPT-4, text only",33.8,GOLD,GOLD2),("BLIP-2, sees the image",34.0,JADE,JADE2),("GPT-4V, sees the image",55.7,JADE,JADE2)]
for i,(n,v,c,f) in enumerate(rows):
    y=22+i*10.4
    b+=T(98,y+5.8,n,4.6,c,700,"end")+box(102,y,v*2,7,f,c,.8,.5)+T(105+v*2,y+5.8,f"{v}",4.4,c,700,"start")
b+=T(120,100,"OCR or captions barely help; many open models were no better than text-only GPT-4",4.2,INK,700)
save("mmu-textonly",240,104,b)

# mmu-errors：GPT-4V 错在哪
b=T(120,12,"why GPT-4V got 150 sampled questions wrong",6.8,GREY,700)
rows=[("perception error",35,RED),("lack of knowledge",29,GOLD),("reasoning error",26,BLUE),("misread the text",4,GREY),("refused to answer",3,GREY),("annotation error",2,GREY),("answer extraction",1,GREY)]
for i,(n,v,c) in enumerate(rows):
    y=22+i*10
    b+=T(90,y+5.6,n,4.8,c,700,"end")+box(94,y,v*3,6.8,"#fff",c,.9,.6)+T(97+v*3,y+5.6,f"{v}%",4.4,c,700,"start")
b+=T(120,99,"figure 5 says 4% for misreading the text; the main text says 6%",4.4,RED,700)
save("mmu-errors",240,104,b)
print("ok")
