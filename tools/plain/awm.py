import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))

# awm-recipe：做成一次，记成菜谱
b=T(120,14,"it worked once, so write it down",8,GREY,700)
b+=person(30,46,1.2,JADE2)+T(30,89,"it worked!",7.4,INK,700)+tick(48,34)
b+=line("M56 54 H76",GREY,1.5,arrow=True)
b+=box(82,26,62,50,"#ffffff",JADE,4,1.6)+T(113,38,"recipe",8,JADE,700)
for i,t in enumerate(("1. search","2. click","3. read")): b+=T(90,50+i*9.5,t,7.2,INK,700,"start")
b+=T(113,89,"kept in a notebook",7.4,INK,700)
b+=line("M149 54 H169",GREY,1.5,arrow=True)+person(190,46,1.2,JADE2)+T(194,89,"next time: faster",7.4,JADE,700)
save("awm-recipe",240,95,b)

# awm-blank：把“猫粮”换成空格
b=T(120,14,"cross out the details, leave a blank",8,GREY,700)
b+=box(14,28,90,40,"#ffffff",GREY,4,1.5)+T(59,45,"search for",7.8,INK,700)+T(59,57,"dry cat food",8.2,RED,700)+line("M34 54.5 H84",RED,1.6)+T(59,81,"good for one errand",7.4,INK,700)
b+=line("M110 48 H128",JADE,1.7,arrow=True)
b+=box(134,28,92,40,"#ffffff",JADE,4,1.7)+T(180,45,"search for",7.8,INK,700)+box(154,50,52,12,JADE2,JADE,3,1.3)+T(180,59,"any product",7.2,"#0a5a44",700)+T(180,81,"good for a thousand",7.4,JADE,700)
save("awm-blank",240,90,b)

# awm-steps：每一步对了，整件事未必做成
b=T(120,14,"most steps right, job not done",8,GREY,700)
for i in range(6):
    x=18+i*35; ok=i!=3; b+=box(x,28,26,24,JADE2 if ok else RED2,JADE if ok else RED,3,1.5)+(tick(x+13,40) if ok else cross(x+13,40))
    if i<5: b+=line(f"M{x+27} 40 H{x+34}",GREY,1.3)
b+=T(76,70,"5 of 6 steps right",7.8,JADE,700)+T(180,70,"parcel never sent",7.8,RED,700)
save("awm-steps",240,80,b)

# awm-two：两本笔记放一起，反而更差
def nb(x,y,f,c): return box(x,y,34,40,f,c,2,1.5)+line(f"M{x+5} {y+1} V{y+39}",c,1.2)+rows(x+11,y+10,17,4,c,7,2)
b=T(120,14,"two good notebooks, one confused cook",8,GREY,700)
b+=nb(22,26,BLUE2,BLUE)+T(39,79,"grandma's",7.3,BLUE,700)+T(72,50,"+",13,INK,700)+nb(86,26,JADE2,JADE)+T(103,79,"mine",7.3,JADE,700)
b+=line("M128 46 H148",GREY,1.5,arrow=True)+person(174,40,1.2,RED2)+T(206,36,"salt first?",7.2,INK,700)+T(208,46,"salt last?",7.2,INK,700)+T(182,83,"worse than either",7.3,RED,700)
save("awm-two",240,88,b)

# awm-popup：照着旧步骤按，没看见弹出来的选项
b=T(120,14,"the steps never mentioned this pop-up",8,GREY,700)
b+=box(16,26,62,46,"#ffffff",GREY,4,1.5)+T(47,38,"old steps",7.6,GREY,700)
for i,t in enumerate(("type New York","press Search")): b+=T(47,51+i*11,t,7,INK,700)
b+=line("M82 49 H100",GREY,1.5,arrow=True)
b+=box(106,24,78,62,"#ffffff",INK,4,1.6)+box(112,30,66,11,WARM,GREY,2,1.1)+T(145,38.3,"New York",7,INK,700)
for i,t in enumerate(("JFK","LGA","Newark")): b+=box(118,44+i*12.5,54,11,GOLD2,GOLD,2,1.1)+T(145,52.3+i*12.5,t,7,INK,700)
b+=T(208,50,"which",7.8,RED,700)+T(208,60,"airport?",7.8,RED,700)
save("awm-popup",240,96,b)

# awm-check：自己写的菜谱，要尝过才算数
b=T(120,14,"a recipe counts only after a taste test",8,GREY,700)
for i,(t,ok) in enumerate((("written, not tested",False),("tested and fixed",True))):
    x=20+i*110; c,f=(JADE,JADE2) if ok else (RED,RED2)
    b+=box(x,26,40,42,"#ffffff",c,3,1.6)+rows(x+7,35,26,4,c,7,3)
    b+=person(x+66,40,1.1,f)+(tick(x+84,34) if ok else T(x+84,38,"?",11,RED,700))+T(x+44,84,t,7.5,c,700)
b+=line("M120 26 V88",GREY,1,"3 3")
save("awm-check",240,94,b)
