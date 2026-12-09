import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# mml-format：题目长什么样
b=T(120,12,"how a model takes the test (5-shot)",7.2,GREY,700)
b+=box(14,20,212,70,"#fff","#c9c4b6",3,.8)
lines=[("The following are multiple choice questions (with answers) about high school mathematics.",GREY),
       ("[5 solved example questions ...]",GREY),
       ("If 4 daps = 7 yaps, and 5 yaps = 3 baps,",INK),("how many daps equal 42 baps?",INK),
       ("(A) 28   (B) 21   (C) 40   (D) 30",INK),("Answer:",INK)]
for i,(t,c) in enumerate(lines): b+=T(20,30+i*9.5,t,4.6,c,700,"start")
b+=box(42,76,46,9,JADE2,JADE,2,.6)+T(65,82.4,"P(A) P(B) P(C) P(D)",3.8,JADE,700)
b+=T(92,82.4,"← pick the most likely letter",4.4,JADE,700,"start")
b+=T(120,99,"57 subjects, 4 choices each, random guessing = 25%",5,INK,700)
save("mml-format",240,104,b)

# mml-scale：GPT-3 四个尺寸
b=T(120,12,"average accuracy on the test (Table 1)",7,GREY,700)
rows=[("GPT-3 Small",25.9,GREY,"#e4e1d8"),("GPT-3 Medium",24.9,GREY,"#e4e1d8"),("GPT-3 Large",26.0,GREY,"#e4e1d8"),("GPT-3 175B",43.9,BLUE,BLUE2),("UnifiedQA 11B",48.9,JADE,JADE2),("MTurk workers",34.5,GOLD,GOLD2),("expert (est.)",89.8,RED,RED2)]
for i,(n,v,c,f) in enumerate(rows):
    y=22+i*10.5
    b+=T(62,y+6,n,4.8,c,700,"end")+box(66,y,v*1.6,7,f,c,1,.6)+T(69+v*1.6,y+6,f"{v}",4.6,c,700,"start")
b+=line("M106 20 V96",RED,.7,"2 2")+T(106,100,"random 25%",4.4,RED,700)
save("mml-scale",240,104,b)

# mml-cats：四大类
b=T(120,12,"by discipline: GPT-3 175B (few-shot) vs UnifiedQA",6.6,GREY,700)
cats=[("Humanities",40.8,45.6),("Social Sci.",50.4,56.6),("STEM",36.7,40.2),("Other",48.8,54.6)]
for i,(n,g,u) in enumerate(cats):
    x=28+i*52
    b+=box(x,84-g*1.1,16,g*1.1,BLUE2,BLUE,1,.6)+T(x+8,82-g*1.1,f"{g}",4.4,BLUE,700)
    b+=box(x+18,84-u*1.1,16,u*1.1,JADE2,JADE,1,.6)+T(x+26,82-u*1.1,f"{u}",4.4,JADE,700)
    b+=T(x+17,92,n,4.8,INK,700)
b+=line("M22 84 H228",INK,.8)+line(f"M22 {84-27.5} H228",RED,.6,"2 2")
b+=box(60,96,6,4,BLUE2,BLUE,1,.5)+T(69,99.6,"GPT-3",4.4,BLUE,700,"start")+box(130,96,6,4,JADE2,JADE,1,.5)+T(139,99.6,"UnifiedQA",4.4,JADE,700,"start")
save("mml-cats",240,104,b)

# mml-lopsided：偏科
b=T(120,12,"GPT-3 175B is lopsided across subjects",7,GREY,700)
rows=[("US Foreign Policy",69,JADE),("College Medicine",47.4,BLUE),("College Mathematics",35.0,BLUE),("Elementary Mathematics",29.9,RED),("College Chemistry",26,RED)]
for i,(n,v,c) in enumerate(rows):
    y=24+i*12
    b+=T(84,y+6,n,4.8,INK,700,"end")+box(88,y,v*1.6,7,"#fff",c,1,.8)+T(91+v*1.6,y+6,f"{v:g}",4.6,c,700,"start")
b+=line("M128 22 V84",RED,.6,"2 2")+T(128,90,"random",4.2,RED,700)
b+=T(120,99,"better at college medicine than at grade-school arithmetic",4.8,INK,700)
save("mml-lopsided",240,104,b)

# mml-calib：信心和正确率对不上
b=T(120,12,"does GPT-3 know when it is right? (zero-shot)",6.8,GREY,700)
X=lambda v:40+(v-20)*2.6; Y=lambda v:84-(v-20)*1.2
b+=line("M40 84 H222",INK,.8)+line("M40 84 V22",INK,.8)
b+=line(f"M{X(20)} {Y(20)} L{X(70)} {Y(70)}",GREY,.7,"3 2")+T(X(68),Y(70)-3,"perfect calibration",4.2,GREY,700,"end")
import random
random.seed(3)
for k in range(30):
    acc=random.uniform(24,68); conf=acc+random.uniform(-18,14)
    b+=circ(X(conf),Y(acc),1.5,BLUE2,BLUE,.5)
b+=T(131,93,"confidence (%) — illustrative dots, not the paper's data",4.4,INK,700)+T(26,54,"accuracy",4.4,INK,700)
b+=T(131,101,"gap up to 24 points; few-shot is better but still off by up to 14",4.4,RED,700)
save("mml-calib",240,104,b)

# mml-split：题目怎么分
b=T(120,12,"how the questions are split",7.2,GREY,700)
segs=[("dev 285",285,GOLD,GOLD2),("val 1,540",1540,BLUE,BLUE2),("test 14,079",14079,JADE,JADE2)]
x=14; W=212/15904
for n,v,c,f in segs:
    w=max(v*W,10)
    b+=box(x,28,w,16,f,c,1,.7); x+=w
b+=T(20,52,"dev: 5 per subject × 57",4.6,GOLD,700,"start")+T(20,61,"val: for tuning",4.6,BLUE,700,"start")+T(226,52,"test: ≥100 per subject",4.6,JADE,700,"end")
b+=T(120,78,"285 + 1,540 + 14,079 = 15,904",5.6,INK,700)
b+=T(120,88,"the paper says 15,908 in total",5,RED,700)
save("mml-split",240,94,b)

# mml-subjects：57 个科目，题量不均
b=T(120,12,"57 subjects vs. share of test questions",7,GREY,700)
cats=[("STEM",19,21.2,BLUE,BLUE2),("Humanities",13,33.4,GOLD,GOLD2),("Social Sci.",12,20.1,JADE,JADE2),("Other",13,25.3,GREY,"#e4e1d8")]
b+=T(60,26,"subjects",4.8,GREY,700)+T(176,26,"share of questions (inferred)",4.8,GREY,700)
for i,(n,s,q,c,f) in enumerate(cats):
    y=34+i*13
    b+=T(36,y+6,n,4.6,c,700,"end")+box(40,y,s*3.6,8,f,c,1,.6)+T(43+s*3.6,y+6.4,str(s),4.6,c,700,"start")
    b+=box(140,y,q*2.1,8,f,c,1,.6)+T(143+q*2.1,y+6.4,f"~{q:.0f}%",4.6,c,700,"start")
b+=T(120,96,"few humanities subjects, but they hold about a third of the questions",4.6,INK,700)
save("mml-subjects",240,100,b)

# mml-law：专门训练法律也没多大用
b=T(120,12,"trying to teach a model Professional Law",7,GREY,700)
rows=[("random guessing",25,GREY,"#e4e1d8"),("RoBERTa + 2,000 law questions",32.8,BLUE,BLUE2),("+ 1.6M case summaries pretraining",36.1,JADE,JADE2),("expert level (paper's estimate)",90,RED,RED2)]
for i,(n,v,c,f) in enumerate(rows):
    y=26+i*15
    b+=T(98,y+6,n,4.6,c,700,"end")+box(102,y,v*1.3,8,f,c,1,.6)+T(105+v*1.3,y+6.4,f"{v:g}",4.6,c,700,"start")
b+=T(120,96,"more law text helped only a little",5,INK,700)
save("mml-law",240,100,b)
print("ok")
