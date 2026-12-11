import os as _os, sys as _sys, math
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# c3-family：三个尺寸
b=T(120,12,"the Claude 3 family",7,GREY,700)
b+=line("M24 86 H222",GREY,.6,arrow=True)+line("M24 86 V20",GREY,.6,arrow=True)
b+=T(222,95,"more capable",4.6,GREY,700,"end")+T(28,22,"faster, cheaper",4.6,GREY,700,"start")
for x,y,n,c,f in [(56,36,"Haiku",GOLD,GOLD2),(120,54,"Sonnet",BLUE,BLUE2),(186,72,"Opus",JADE,JADE2)]:
    b+=box(x-26,y-9,52,16,f,c,3,.8)+T(x,y+2,n,6,c,700)
b+=T(120,104,"all three read images · 200K context in production · data up to August 2023",4.6,INK,700)
save("c3-family",240,110,b)

# c3-cai：宪法里加了一条
b=T(120,12,"Constitutional AI, with one new principle (Section 4.1)",6.4,GREY,700)
b+=box(14,22,104,58,"#fff",GREY,3,.7)+T(66,33,"Claude’s constitution",5.2,INK,700)
for i,t in enumerate(["avoid toxic, racist, sexist output","don’t help with illegal acts","… mostly the May 2023 list"]):
    b+=T(22,45+i*10,t,4.4,GREY,700,"start")
b+=box(132,22,96,58,JADE2,JADE,3,.8)+T(180,33,"new in Claude 3",5.2,JADE,700)
b+=T(180,46,"be understanding of and",4.6,INK,700)+T(180,54,"accessible to people",4.6,INK,700)+T(180,62,"with disabilities",4.6,INK,700)
b+=T(180,73,"from a public-input process",4.2,GREY,700)
b+=T(120,94,"the report says this lowered stereotype bias",5,INK,700)
save("c3-cai",240,100,b)

# c3-refusal：少拒答
b=T(120,12,"wrongly refusing harmless prompts (XSTest, Figure 3)",6.4,GREY,700)
b+=T(60,94,"Claude 2.1",5.2,GREY,700)+T(180,94,"Claude 3 Opus",5.2,JADE,700)
b+=box(30,86-35.1*1.4,60,35.1*1.4,RED2,RED,2,.8)+T(60,82-35.1*1.4,"35.1%",6,RED,700)
b+=box(150,86-9*1.4,60,9*1.4,JADE2,JADE,2,.8)+T(180,82-9*1.4,"9%",6,JADE,700)
b+=line("M20 86 H220",GREY,.6)
b+=T(120,106,"about two hundred prompts that only sound dangerous",4.8,GREY,700)
save("c3-refusal",240,112,b)

# c3-elo：胜率和 Elo
b=T(120,12,"win rate vs. Elo gap: R = 1 / (1 + 10^(−ΔE/400))",6.2,GREY,700)
X=lambda e:24+e*0.5; Y=lambda r:88-(r-0.5)*120
b+=line("M24 88 H224",GREY,.6)+line("M24 88 V24",GREY,.6)
pts=[(e,1/(1+10**(-e/400))) for e in range(0,401,10)]
b+=line("M"+" L".join(f"{X(e):.1f} {Y(r):.1f}" for e,r in pts),BLUE,1.3)
r100=1/(1+10**(-100/400))
b+=line(f"M{X(100)} 88 V{Y(r100):.1f} H24",GOLD,.8,dash=True)+circ(X(100),Y(r100),2.2,GOLD,GOLD2,.9)
b+=T(X(100)+5,Y(r100)+10,"100 Elo ≈ 64% wins",4.8,GOLD,700,"start")
b+=T(124,98,"Elo gap (0 to 400)",4.6,GREY,700)+T(28,22,"win rate",4.4,GREY,700,"start")
save("c3-elo",240,104,b)

# c3-mmlu：同条件 MMLU
b=T(120,12,"MMLU, 5-shot, as reported (Table 1)",7,GREY,700)
rows=[("Claude 3 Opus",86.8,JADE,JADE2),("GPT-4",86.4,BLUE,BLUE2),("Gemini 1.0 Ultra",83.7,GOLD,GOLD2),("Gemini 1.5 Pro",81.9,GOLD,GOLD2),("Claude 3 Haiku",75.2,JADE,JADE2)]
for i,(n,v,c,f) in enumerate(rows):
    y=22+i*14
    b+=T(70,y+8,n,4.8,INK,700,"end")+box(74,y+1,(v-60)*5,8,f,c,1.5,.8)+T(78+(v-60)*5,y+7.5,f"{v}%",4.6,c,700,"start")
b+=T(14,100,"bars start at 60 · GPT-4 is its March 2023 number",4.4,GREY,700,"start")
save("c3-mmlu",240,106,b)

# c3-odd：小的反而赢中的
b=T(120,12,"where the smallest beats the middle model",6.8,GREY,700)
rows=[("HumanEval","73.0%","75.9%"),("MATH (4-shot)","40.5%","40.9%"),("MBPP","79.4%","80.4%"),("AMC 10","24 / 150","54 / 150"),("AMC 12","27 / 150","48 / 150")]
b+=T(128,26,"Sonnet",5,BLUE,700)+T(186,26,"Haiku",5,GOLD,700)
for i,(n,s,h) in enumerate(rows):
    y=38+i*11
    b+=T(96,y,n,4.8,INK,700,"end")+T(128,y,s,5,BLUE,700)+T(186,y,h,5,GOLD,700)
b+=T(120,100,"and on PubMedQA, Sonnet beats Opus",4.8,GREY,700)
save("c3-odd",240,106,b)

# c3-needle：大海捞针
b=T(120,12,"needle in a haystack, up to 200K tokens (Table 7)",6.6,GREY,700)
for i in range(9):
    b+=box(14+i*12,24,10,40,"#fff",GREY,1,.5)
b+=box(62,40,10,6,GOLD2,GOLD,1,.9)
b+=T(66,74,"one odd sentence hidden in long documents",4.6,INK,700)
b+=box(132,24,96,40,JADE2,JADE,3,.8)+T(180,34,"Opus found it",5,JADE,700)+T(180,44,"99.4% on average",5.4,JADE,700)+T(180,54,"98.3% at 200K",4.8,JADE,700)
b+=T(120,86,"and once said: this pizza sentence looks planted to test me",4.8,GOLD,700)
save("c3-needle",240,92,b)

# c3-honest：答对、答错、不知道
b=T(120,12,"three outcomes on hard factual questions (Section 5.7)",6.4,GREY,700)
for i,(n,c,f,d) in enumerate([("correct",JADE,JADE2,"good"),("wrong",RED,RED2,"worst"),("“I don’t know”",GOLD,GOLD2,"better than wrong")]):
    x=14+i*74
    b+=box(x,24,66,24,f,c,3,.8)+T(x+33,35,n,5.4,c,700)+T(x+33,43,d,4.4,INK,700)
b+=T(120,62,"ideal: answer what you know, say “I don’t know” to the rest",4.8,INK,700)
b+=T(120,74,"Opus: 46.5% correct on 100 obscure questions, nearly 2× Claude 2.1",4.8,JADE,700)
save("c3-honest",240,80,b)

# c3-rsp：负责任扩展政策的预警线
b=T(120,12,"Responsible Scaling Policy: early-warning lines (Section 6)",6.2,GREY,700)
rows=[("autonomy","pass ≥ 50% of tasks at ≥ 10% success","failed at least 3 of 5"),("biology","> 25% uplift vs. Google, or a 25% jump","below both lines"),("cyber","1 in 5 success in ≥ 2 of 6 classes","30% on one task, judged not concerning")]
for i,(a,t,r) in enumerate(rows):
    y=24+i*20
    b+=box(10,y,40,16,BLUE2,BLUE,2,.8)+T(30,y+10,a,4.8,BLUE,700)
    b+=T(56,y+7,t,4.4,INK,700,"start")+T(56,y+14,r,4.4,JADE,700,"start")
b+=T(120,94,"result: no line crossed → all Claude 3 models rated ASL-2",5,JADE,700)
save("c3-rsp",240,100,b)
print("ok")
