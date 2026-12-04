import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# zs-magic：老师一句话，学生开始打草稿
b=person(34,44,1.7)+T(34,100,"teacher",8,GREY,600)+box(64,14,104,30,PAPER,JADE,8,1.5)+T(116,34,"step by step!",10,JADE,700)
b+=line("M66 40 L56 50",JADE,1.4)
b+=box(150,56,78,40,PAPER,INK,5,1.3)+T(189,70,"16 ÷ 2 = 8",8,INK,600)+T(189,84,"8 ÷ 2 = 4",8,INK,600)
save("zs-magic",240,104,b)

# zs-twostage：草稿 → 答题卡
b=box(10,20,104,64,PAPER,INK,6,1.4)+T(62,14,"1st: reasoning",8,JADE,700)
b+=T(62,40,"25 × 3 = 75",9,INK,600)+T(62,56,"5 × 75 = 375",9,INK,600)+T(62,74,"...",9,GREY,600)
b+=line("M118 52 H142",INK,1.6,arrow=True)
b+=box(146,30,84,44,PAPER,GOLD,6,1.6)+T(188,24,"2nd: answer",8,GOLD,700)+T(188,58,"375",16,INK,700)
save("zs-twostage",240,96,b)

# zs-template：几种触发语的准确率条
rows=[("step by step",78.7,JADE),("First,",77.3,JADE),("Let's think",57.5,JADE2),("no trigger",17.7,GREY),("Abrakadabra!",15.5,RED)]
b=""
for i,(lab,v,c) in enumerate(rows):
    y=14+i*18
    b+=T(70,y+11,lab,8,INK,600,"end")+f"<rect x='76' y='{y}' width='{v*1.7:.1f}' height='12' rx='3' fill='{c}'/>"+T(80+v*1.7,y+10,str(v),8,INK,700,"start")
save("zs-template",240,106,b)

# zs-sys12：快思考 vs 慢思考
b=box(12,22,96,56,PAPER,RED,8,1.4)+T(60,16,"fast",9,RED,700)+T(60,46,"17 × 24 = ?",9,INK,600)+T(60,66,"“about 400!”",9,RED,700)
b+=box(132,22,96,56,PAPER,JADE,8,1.4)+T(180,16,"slow",9,JADE,700)+T(180,42,"17 × 20 = 340",8,INK,600)+T(180,56,"17 × 4 = 68",8,INK,600)+T(180,70,"= 408",9,JADE,700)
save("zs-sys12",240,90,b)

# zs-overthink：对了以后又多写一步改错
steps=[("8 golf",JADE),("4 blue ✓",JADE),("more...",GOLD),("2 ✗",RED)]
b=""
for i,(s,c) in enumerate(steps):
    x=6+i*58
    b+=box(x,36,52,26,PAPER,c,5,1.5)+T(x+26,53,s,8,c,700)
    if i<3: b+=line(f"M{x+52} 49 H{x+58}",INK,1.3,arrow=True)
b+=T(120,24,"one step too many",9,INK,700)
save("zs-overthink",240,80,b)
