import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# mpr-options：4 选 1 变 10 选 1
b=T(120,12,"more options, less lucky guessing",7.2,GREY,700)
b+=T(64,26,"MMLU: 4 options",5.4,BLUE,700)+T(176,26,"MMLU-Pro: up to 10 options",5.4,JADE,700)
for k in range(4):
    b+=box(30+k*18,34,14,10,JADE2 if k==1 else BLUE2,JADE if k==1 else BLUE,1,.6)+T(37+k*18,41,"ABCD"[k],4.6,INK,700)
for k in range(10):
    x=128+(k%5)*19; y=34+(k//5)*13
    b+=box(x,y,15,10,JADE2 if k==7 else "#e4e1d8",JADE if k==7 else GREY,1,.6)+T(x+7.5,y+7,"ABCDEFGHIJ"[k],4.6,INK,700)
b+=T(64,70,"guessing: 25%",6,BLUE,700)+T(176,70,"guessing: about 10%",6,JADE,700)
b+=T(120,88,"6 extra distractors written by GPT-4-Turbo, then checked by people",4.8,INK,700)
b+=T(120,97,"83% of questions keep all 10 options; average 9.47",4.6,GREY,700)
save("mpr-options",240,102,b)

# mpr-pipeline：题目从哪来
b=T(120,12,"how the 12,032 questions were assembled",7,GREY,700)
b+=box(10,22,56,22,BLUE2,BLUE,3,.8)+T(38,31,"MMLU",5.2,BLUE,700)+T(38,39,"13,937",5,BLUE,700)
b+=line("M66 33 H78",GREY,.8,arrow=True)
b+=box(78,22,62,22,RED2,RED,3,.8)+T(109,31,"drop 'too easy'",4.8,RED,700)+T(109,39,"−5,886",5,RED,700)
b+=line("M140 33 H152",GREY,.8,arrow=True)
b+=box(152,22,78,22,BLUE2,BLUE,3,.8)+T(191,31,"after review, kept",4.8,BLUE,700)+T(191,39,"6,810 from MMLU",5,BLUE,700)
rows=[("STEM websites",4083,GOLD,GOLD2),("TheoremQA",598,JADE,JADE2),("SciBench",541,JADE,JADE2)]
for i,(n,v,c,f) in enumerate(rows):
    y=54+i*11
    b+=box(152,y,78,9,f,c,1,.6)+T(191,y+6.4,f"+ {v:,} {n}",4.6,c,700)
b+=T(80,64,"'too easy' = answered right by",4.6,INK,700)+T(80,72,"5 or more of 8 small open models",4.6,INK,700)
b+=T(120,98,"6,810 + 4,083 + 598 + 541 = 12,032",5.4,INK,700)
save("mpr-pipeline",240,102,b)

# mpr-spread：分数拉开了
b=T(120,12,"same models, MMLU vs MMLU-Pro (CoT, Table 3)",6.6,GREY,700)
rows=[("GPT-4o",88.7,72.6),("GPT-4-Turbo",86.5,63.7),("Phi-3-medium",79.4,55.7),("Llama-3-8B",62.7,35.4),("Gemma-7B",62.4,33.7)]
X=lambda v:72+(v-30)*2.4
b+=line(f"M{X(30)} 92 H{X(92)}",INK,.6)
for v in (30,50,70,90): b+=T(X(v),99,str(v),4.2,GREY,700)
for i,(n,a,p) in enumerate(rows):
    y=26+i*13
    b+=T(66,y+2,n,4.8,INK,700,"end")+line(f"M{X(p)} {y} H{X(a)}",GREY,.8)
    b+=circ(X(a),y,2.4,BLUE2,BLUE,.9)+circ(X(p),y,2.4,JADE2,JADE,.9)
b+=circ(110,20,2,BLUE2,BLUE,.8)+T(114,21.6,"MMLU",4.4,BLUE,700,"start")+circ(150,20,2,JADE2,JADE,.8)+T(154,21.6,"MMLU-Pro",4.4,JADE,700,"start")
save("mpr-spread",240,104,b)

# mpr-cot：思维链在 Pro 上帮助大得多
b=T(120,12,"chain of thought minus direct answer (points)",6.8,GREY,700)
rows=[("GPT-4o",1.5,19.1),("GPT-4-Turbo",-0.2,15.3),("Phi-3-medium",1.4,8.2),("Llama-3-8B",-3.9,3.9),("Gemma-7B",-3.6,6.7)]
x0=110
b+=line(f"M{x0} 20 V90",INK,.6)
for i,(n,m,p) in enumerate(rows):
    y=24+i*13
    b+=T(60,y+6,n,4.8,INK,700,"end")
    for dy,v,c,f in ((0,m,BLUE,BLUE2),(5,p,JADE,JADE2)):
        w=v*5
        b+=box(min(x0,x0+w),y+dy,abs(w),4.4,f,c,.6,.4)+T(x0+w+(2 if v>=0 else -2),y+dy+3.8,f"{v:+.1f}",3.8,c,700,"start" if v>=0 else "end")
b+=box(70,94,6,4,BLUE2,BLUE,1,.5)+T(79,97.6,"MMLU",4.4,BLUE,700,"start")+box(130,94,6,4,JADE2,JADE,1,.5)+T(139,97.6,"MMLU-Pro",4.4,JADE,700,"start")
save("mpr-cot",240,102,b)

# mpr-prompt：换提示词，分数抖多少
b=T(120,12,"score swing across 24 prompt styles",7,GREY,700)
b+=box(20,26,96,56,BLUE2,BLUE,4,1)+T(68,38,"MMLU",6,BLUE,700)+T(68,56,"4–5 pts",10,BLUE,700)+T(68,70,"worst case 10.98",5,BLUE,700)
b+=box(124,26,96,56,JADE2,JADE,4,1)+T(172,38,"MMLU-Pro",6,JADE,700)+T(172,56,"about 2 pts",10,JADE,700)+T(172,70,"worst case 3.74",5,JADE,700)
b+=T(120,94,"a leaderboard that reshuffles with the prompt is hard to trust",5,INK,700)
save("mpr-prompt",240,100,b)

# mpr-errors：GPT-4o 错在哪
b=T(120,12,"why GPT-4o got 120 sampled questions wrong",6.8,GREY,700)
rows=[("reasoning error",39,RED),("missing domain knowledge",35,GOLD),("calculation error",12,BLUE),("no answer chosen",5,GREY),("misread the question",4,GREY),("generation issue",2,GREY),("annotation error",2,GREY),("answer extraction",1,GREY)]
for i,(n,v,c) in enumerate(rows):
    y=22+i*9.4
    b+=T(96,y+5.4,n,4.6,c,700,"end")+box(100,y,v*2.6,6.4,"#fff",c,.9,.6)+T(103+v*2.6,y+5.4,f"{v}%",4.4,c,700,"start")
save("mpr-errors",240,100,b)

# mpr-keep：各学科从 MMLU 留下多少题
b=T(120,12,"MMLU questions kept after review (by discipline)",6.6,GREY,700)
rows=[("Law",96.6),("Comp. Sci.",96.1),("Biology",95.6),("Economics",95.1),("Math",94.9),("History",94.3),("Health",92.8),("Physics",89.3),("Business",89.1),("Other",88.9),("Chemistry",80.2),("Engineering",74.4),("Philosophy",40.0)]
for i,(n,v) in enumerate(rows):
    y=20+i*6.2
    c,f=(RED,RED2) if v<50 else (JADE,JADE2)
    b+=T(58,y+4.4,n,4.2,c,700,"end")+box(62,y,v*1.5,4.6,f,c,.6,.4)+T(65+v*1.5,y+4.2,f"{v:.0f}%",3.8,c,700,"start")
b+=T(120,107,"Philosophy lost 749 questions; the paper's review table accounts for far fewer",4.2,INK,700)
save("mpr-keep",240,112,b)
print("ok")
