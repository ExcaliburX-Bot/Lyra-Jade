import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# s1-time：多给点考试时间
b=T(120,14,"same student, more time",8,GREY,700)
b+=circ(48,50,22,PAPER,INK,1.4)+line("M48 50 L48 36",INK,1.6)+line("M48 50 L58 54",INK,1.6)+T(48,88,"30 minutes",8,INK,700)
b+=line("M82 50 H150",GREY,1.3,arrow=True)
b+=circ(186,50,22,PAPER,JADE,1.6)+line("M186 50 L186 36",JADE,1.6)+line("M186 50 L176 58",JADE,1.6)+T(186,88,"2 hours: better",8,JADE,700)
save("s1-time",240,96,b)

# s1-distill：照着学霸草稿学
b=box(10,22,92,60,PAPER,BLUE,6,1.4)+T(56,36,"Gemini's notes",8,BLUE,700)
for i,t in enumerate(["try x=3… no","Wait, check","→ answer 809"]):
    b+=T(56,52+i*12,t,7.5,INK,600)
b+=line("M106 52 H132",INK,1.3,arrow=True)
b+=box(136,22,94,60,PAPER,JADE,6,1.4)+T(183,36,"s1 copies the",8,JADE,700)+T(183,50,"thinking, not",7.5,INK,600)+T(183,62,"just the answer",7.5,INK,600)
b+=T(120,94,"distillation",8,GREY,700)
save("s1-distill",240,100,b)

# s1-funnel：筛选漏斗
rows=[("59,029",200,GREY),("51,581 good format",172,BLUE),("24,496 hard",120,GOLD),("1,000 diverse",64,JADE)]
b=""
for i,(t,w,c) in enumerate(rows):
    y=10+i*22
    b+=box(120-w/2,y,w,18,PAPER,c,5,1.4)+T(120,y+12.5,t,7.5,c,700)
save("s1-funnel",240,100,b)

# s1-wait：监考老师两句话
b=box(8,18,108,66,PAPER,RED,6,1.4)+T(62,32,"too long?",8,RED,700)+T(62,50,"…thinking…",7.5,GREY,600)+T(62,64,"[end think]",7.5,RED,700)+T(62,78,"→ answer now",7.5,INK,600)
b+=box(124,18,108,66,PAPER,JADE,6,1.4)+T(178,32,"too short?",8,JADE,700)+T(178,50,"…so it's 2.",7.5,GREY,600)+T(178,64,"“Wait”",9,JADE,700)+T(178,78,"→ recount: 3 ✓",7.5,INK,600)
save("s1-wait",240,92,b)

# s1-wake：唤醒已有能力
b=box(10,26,96,48,PAPER,GREY,6,1.2)+T(58,42,"pretraining",8,INK,700)+T(58,56,"trillions of tokens",7.5,INK,600)+T(58,68,"skill is there",7.5,GREY,600)
b+=line("M110 50 H130",INK,1.3,arrow=True)+T(120,42,"1K",8,JADE,700)
b+=box(134,26,96,48,PAPER,JADE,6,1.5)+T(182,42,"s1",9,JADE,700)+T(182,56,"thinks long,",7.5,INK,600)+T(182,68,"then answers",7.5,INK,600)
b+=T(120,92,"fine-tuning wakes it up",8,GREY,700)
save("s1-wake",240,98,b)

# s1-seqpar：顺序 vs 并行
b=T(60,14,"sequential",8,JADE,700)+T(180,14,"parallel",8,BLUE,700)
for i in range(4):
    y=26+i*16
    b+=box(30,y,60,12,PAPER,JADE,3,1.2)+(line(f"M60 {y+12} V{y+16}",JADE,1,arrow=False) if i<3 else "")
b+=T(60,98,"builds on itself",7.5,INK,600)
for i in range(5):
    x=134+i*18
    b+=box(x,30,14,40,PAPER,BLUE,3,1.1)
b+=line("M180 72 V80",BLUE,1.2,arrow=True)+T(180,92,"vote",8,BLUE,700)
b+=line("M120 20 V100",GREY,1,dash="3 3")
save("s1-seqpar",240,104,b)

# s1-count：说好 200 字
b=box(10,24,100,52,PAPER,GOLD,6,1.4)+T(60,40,"“think ≤ 1024”",8,INK,700)+T(60,58,"actual: ~7,900",8,RED,700)+T(60,70,"can't count",7.5,GREY,600)
b+=line("M114 50 H130",INK,1.3,arrow=True)
b+=box(134,24,96,52,PAPER,JADE,6,1.4)+T(182,40,"budget forcing",8,JADE,700)+T(182,58,"cut at 1,024",8,INK,700)+T(182,70,"100% control",7.5,JADE,600)
save("s1-count",240,88,b)

# s1-reject：快答的往往是会的
b=T(120,14,"filter by length, not by effort",8,GREY,700)
b+=box(10,24,104,58,PAPER,JADE,6,1.4)+T(62,40,"short trace",8,JADE,700)+T(62,56,"right track",7.5,INK,600)+T(62,70,"from the start",7.5,INK,600)
b+=box(126,24,104,58,PAPER,RED,6,1.4)+T(178,40,"long trace",8,RED,700)+T(178,56,"backtracks,",7.5,INK,600)+T(178,70,"doubts itself",7.5,INK,600)
save("s1-reject",240,90,b)
