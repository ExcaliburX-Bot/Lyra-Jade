import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# prp-map：六个抽屉
b=T(120,16,"58 techniques, 6 drawers",8,GREY,700)
for i,(t,c) in enumerate([("just ask",GREY),("show examples",GOLD),("think first",BLUE),("break it up",JADE),("ask many times",GOLD),("check itself",RED)]):
    x=10+(i%3)*75; y=26+(i//3)*34; b+=box(x,y,70,28,PAPER,c,4,1.5)+T(x+35,y+13,t,7.2,c if c!=GREY else INK,700)+line(f"M{x+29} {y+20} H{x+41}",c,1.8)
b+=T(120,106,"open one drawer at a time",7.5,GREY,700)
save("prp-map",240,114,b)

# prp-show：讲规则，不如给例子
b=T(62,16,"telling",8,GREY,700)+T(178,16,"showing",8,JADE,700)
b+=box(12,24,100,50,PAPER,GREY,5,1.3)+T(62,44,"make it short,",7.5,INK,600)+T(62,57,"friendly, not stiff",7.5,INK,600)
b+=box(128,24,100,50,JADE2,JADE,5,1.4)+T(178,38,"Hi Ann, got it!",7.5,INK,700)+T(178,51,"See you at 3.",7.5,INK,700)+T(178,65,"(like this)",7.5,JADE,700)
b+=T(120,92,"one good sample says a lot",7.5,GREY,700)
save("prp-show",240,100,b)

# prp-order：同样的例子，换个顺序
b=T(120,16,"same examples, new order",8,GREY,700)
for r,(o,v,c) in enumerate([("ABAB",90,JADE),("AABB",50,RED)]):
    y=26+r*30
    for k,ch in enumerate(o): b+=box(14+k*20,y,17,18,JADE2 if ch=="A" else PAPER,JADE if ch=="A" else GOLD,3,1.2)+T(22.5+k*20,y+12,ch,8,INK,700)
    b+=box(102,y+2,v*.85,14,c,c,2,0)+T(107+v*.85,y+12,("90%+" if v==90 else "under 50%"),8,c,700,"start")
b+=T(120,98,"made-up orders, real range",7.5,GREY,700)
save("prp-order",240,108,b)

# prp-bench：六种办法的成绩
b=T(120,14,"2,800 questions, one old model",8,GREY,700)
for i,(t,v,c) in enumerate([("just ask",62.7,GREY),("\"think step by step\"",54.7,RED),("give examples",65.2,JADE2),("examples + steps",69.2,JADE)]):
    y=22+i*20; b+=T(98,y+11,t,7.2,INK,700,"end")+box(103,y+1,(v-40)*3.4,14,c,JADE if c==JADE2 else c,2,.8)+T(round(107+(v-40)*3.4,1),y+11,f"{v}",7.5,INK,700,"start")
b+=T(120,110,"bars start at 40, not 0",7,GREY,600)
save("prp-bench",240,116,b)

# prp-email：贴了两遍的邮件
b=T(120,16,"the same email, pasted twice",8,GREY,700)
for i,(t,v,c,n) in enumerate([("twice",53,JADE,2),("once",45,GOLD,1),("removed",39,RED,0)]):
    y=26+i*24; b+=T(50,y+12,t,7.5,INK,700,"end")
    for k in range(n): b+=box(58+k*22,y+2,18,13,PAPER,BLUE,2,1.2)+line(f"M{58+k*22} {y+2} L {67+k*22} {y+9} L {76+k*22} {y+2}",BLUE,1)
    b+=box(106,y+2,v*1.8,13,c,c,2,0)+T(111+v*1.8,y+12,f"0.{v}",7.5,INK,700,"start")
b+=T(120,108,"nobody could explain why",7.5,GREY,700)
save("prp-email",240,116,b)

# prp-sure：你确定吗
b=box(12,20,96,22,PAPER,BLUE,8,1.3)+T(60,34,"It's Tuesday.",7.5,INK,700)
b+=box(132,46,96,22,GOLD2 if "GOLD2" in globals() else PAPER,GOLD,8,1.3)+T(180,60,"Are you sure?",7.5,INK,700)
b+=box(12,72,120,22,RED2,RED,8,1.3)+T(72,86,"Sorry! Wednesday.",7.5,RED,700)
b+=T(120,110,"it was Tuesday",7.5,GREY,700)
save("prp-sure",240,118,b)
