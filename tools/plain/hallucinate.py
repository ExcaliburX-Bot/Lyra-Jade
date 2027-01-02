import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
# hl-road：不知道，又不好意思说，随手指一边
b=person(44,40,1)+box(64,22,62,20,"#ffffff",INK,6,1.2)+T(95,35,"the station?",7.6,INK,700)+person(160,40,1,GOLD2)
b+=line("M150 46 L130 62",GOLD,2,arrow=True)+line("M170 46 L192 62",GOLD,2,arrow=True)+T(204,30,"this way.",7.2,GREY,700)+T(204,40,"no, that way.",7.2,GREY,700)+T(160,84,"?",11,GOLD,700)
save("hl-road",240,92,b)
# hl-once：有规律的记得住，只听过一次的记不住
b=T(62,15,"has a pattern",7.8,JADE,700)+T(180,15,"heard only once",7.8,GOLD,700)+line("M120 20 V82",INK,1,"4 4",op=.25)
for i,t in enumerate(("2 x 2 = 4","2 x 3 = 6","2 x 4 = 8")): b+=T(56,35+i*17,t,9,INK,700)+tick(92,32+i*17,JADE,.9)
for i,t in enumerate(("Ana: Mar 7","Ben: ?","Cleo: ?")): b+=T(146,35+i*17,t,8.6,INK if i==0 else GREY,700,"start")
save("hl-once",240,90,b)
# hl-two：会的一样多，爱猜的分数高
b=T(120,14,"both know 6 of 10",8,GREY,700)
for r,(n,extra,c,s) in enumerate((("leaves blanks","#ffffff",GREY,"6"),("guesses",GOLD2,GOLD,"7"))):
    y=26+r*30; b+=T(74,y+13,n,7.8,INK,700,"end")
    for i in range(10): b+=box(82+i*11.5,y+3,9.5,14,JADE2 if i<6 else extra,JADE if i<6 else c,2,1.1)+(tick(82+i*11.5+4.5,y+10,JADE,.6) if r==1 and i==7 else "")
    b+=T(212,y+14,s,11,JADE if r else INK,700)
save("hl-two",240,88,b)
# hl-minus：倒扣的考卷
b=box(20,14,92,66,"#ffffff",INK,4,1.5)
for i,(t,c) in enumerate((("right   +1",JADE),("blank    0",GREY),("wrong  -9",RED))): b+=T(66,33+i*19,t,9.6,c,700)
b+=line("M118 47 H140",GREY,1.6,arrow=True)+box(148,30,76,34,JADE2,JADE,6,1.4)+T(186,45,"am I sure?",8,INK,700)+T(186,57,"if not, stop",7.4,JADE,700)
save("hl-minus",240,92,b)
