import os as _os, sys as _sys, math
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# wk-chain：作者的论证链
b=T(120,12,"the argument, step by step",7,GREY,700)
steps=[("features, not products","labs ship a checkbox",JADE,JADE2),("clones in days","one person + AI",BLUE,BLUE2),("generated inline","no need to switch",BLUE,BLUE2),("focus is free","compute replaces headcount",GOLD,GOLD2),("seats vanish","agents buy cheapest",GOLD,GOLD2),("software = foil","thin margins for all",RED,RED2)]
for i,(a,s,c,f) in enumerate(steps):
    col,row=i%3,i//3
    x=10+col*76; y=22+row*38
    b+=box(x,y,68,28,f,c,3,.8)+T(x+34,y+12,a,4.6,c,700)+T(x+34,y+21,s,3.9,INK,700)
    if col<2: b+=line(f"M{x+68} {y+14} H{x+76}",GREY,.7,arrow=True)
b+=line("M200 50 V56 H44 V60",GREY,.7,arrow=True)
b+=T(120,108,"steps 1–3: what AI does to products · 4–6: what it does to the business",4.4,GREY,700)
save("wk-chain",240,114,b)

# wk-excel：作者的外推（对数轴）
pts=[("2026","50 h",50*3600,True),("2027","7 h",7*3600,False),("2028","57 min",57*60,False),("2029","8 min",8*60,False),("2030","1 min",60,False),("2031","8 s",8,False)]
b=T(120,12,"time to build an Excel clone: one data point, then a straight line",6.2,GREY,700)
Y=lambda sec:84-(math.log10(sec)-0.5)/(5.4-0.5)*62
for v,lab in ((10,"10 s"),(60,"1 min"),(600,"10 min"),(3600,"1 h"),(36000,"10 h"),(180000,"50 h")):
    b+=line(f"M34 {Y(v):.1f} H226",GREY,.3,"1 2")+T(30,Y(v)+1.4,lab,3.6,GREY,700,"end")
for i,(yr,lab,sec,real) in enumerate(pts):
    x=48+i*34; y=Y(sec)
    if i: b+=line(f"M{48+(i-1)*34} {Y(pts[i-1][2]):.1f} L{x} {y:.1f}",GOLD,.8,"2 1.5")
    b+=circ(x,y,2.6,JADE2 if real else GOLD2,JADE if real else GOLD,.9)+T(x,y-4.5,lab,4,JADE if real else GOLD,700)+T(x,92,yr,4.2,INK,700)
b+=T(48,101,"measured (Fable 5.2, ~50 h, est. $11,700)",3.9,JADE,700,"start")+T(226,101,"author's projection: ~7× faster every year",3.9,GOLD,700,"end")
save("wk-excel",240,106,b)

# wk-seat：按席位收费的算术
b=T(120,12,"per-seat pricing when agents do the work",7,GREY,700)
for i in range(30):
    x=14+(i%10)*9; y=24+(i//10)*9
    on=(i==0)
    b+=box(x,y,7,7,BLUE2 if on else "#fff",BLUE if on else GREY,1.2,.6)
b+=T(59,62,"before: 30 seats",4.6,INK,700)
b+=line("M110 36 H128",GREY,.8,arrow=True)
b+=box(140,30,7,7,BLUE2,BLUE,1.2,.6)
for j in range(5): b+=circ(156+j*9,33.5,3,GOLD2,GOLD,.6)
b+=T(170,62,"after: 1 seat + 5 agents",4.6,INK,700)
b+=T(120,80,"$100 × 29 seats ≈ $2,900 a month gone, per team",5,INK,700)
b+=T(120,92,"unless pricing moves to usage or outcomes",4.4,GREY,700)
save("wk-seat",240,98,b)
print("ok")
