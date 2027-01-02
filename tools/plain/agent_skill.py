import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# ags-box：卡片盒，平时只看标题，用到才抽出来
b=T(66,14,"see only the titles",7.3,GREY,700)+T(180,14,"pull out the one you need",7.1,JADE,700)
for i,(t,c) in enumerate((("letters",GREY),("receipts",JADE),("recipes",GREY),("trips",GREY))): b+=box(28+i*7,21+i*11,62,20,JADE2 if c==JADE else "#ffffff",c,2,1.3)+T(33+i*7,29+i*11,t,6.8,INK,700,"start")
b+=box(24,65,94,17,GOLD2,GOLD,2,1.4)+line("M122 46 H140",GREY,1.5,arrow=True)
b+=box(148,22,64,58,"#ffffff",JADE,3,1.5)+T(180,34,"receipts",7.4,JADE,700)
for i,t in enumerate(("1. sort by date","2. add them up","3. mark odd ones")): b+=T(154,46+i*12,t,6.5,INK,700,"start")
save("ags-box",240,88,b)

# ags-who：谁写的，差很多
b=T(120,14,"how many more tasks got done",7.6,GREY,700)
b+=line("M96 24 V80",INK,1.4)
b+=T(90,40,"checked by people",7,INK,700,"end")+box(97,30,100,15,JADE2,JADE,1.5,1.3)+T(202,41,"+16",7.8,JADE,700,"start")
b+=T(84,68,"AI wrote it alone",7,INK,700,"end")+box(88,58,8,15,RED2,RED,1.5,1.3)+T(102,69,"about -1",7.8,RED,700,"start")
save("ags-who",240,88,b)

# ags-found：路边捡到的食物
b=T(62,14,"from a friend you know",7,JADE,700)+T(180,14,"found on the street",7,RED,700)
for x0,c,f in ((34,JADE,JADE2),(152,RED,RED2)): b+=box(x0,34,56,32,f,c,4,1.5)+line(f"M{x0} 45 H{x0+56}",c,1.3)+line(f"M{x0+28} 34 V66",c,1.3)
b+=tick(62,76,JADE,1)+T(180,80,"open and read it first",6.8,RED,700)
save("ags-found",240,86,b)
