import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lot-stairs：先走便宜的楼梯
b=T(120,13,"climb only as far as you need",7.5,GREY,700)
for i,(t,c,f) in enumerate((("say it clearly",JADE,JADE2),("show examples",JADE,JADE2),("give it files",GOLD,GOLD2),("train it",RED,RED2))):
    x=10+i*56; y=68-i*14; b+=box(x,y,54,82-y,f,c,1.5,1.3)+T(x+27,y+10,t,6.5,INK,700)
b+=T(20,40,"cheap",6.8,JADE,700,"start")+T(206,20,"costly",6.8,RED,700)
save("lot-stairs",240,90,b)

# lot-note：不改整本书，贴便条纸
b=T(62,13,"rewrite the whole book",7,RED,700)+T(180,13,"add sticky notes",7,JADE,700)
b+=box(30,24,64,46,RED2,RED,2,1.4)+T(62,45,"350 GB",9,INK,700)+T(62,57,"all changed",6.6,RED,700)
b+=box(148,24,64,46,"#ffffff",GREY,2,1.4)+T(172,50,"same book",6.8,GREY,700)+box(192,30,26,18,GOLD2,GOLD,1,1.3)+T(205,41.5,"35 MB",6.2,INK,700)
save("lot-note",240,80,b)

# lot-habit：教得会习惯，教不太会新的事实
b=T(62,13,"a habit: works well",7.2,JADE,700)+T(180,13,"new facts: risky",7.2,RED,700)
for x0,c,f,l in ((12,JADE,JADE2,("always 3 lines","always polite","always this form")),(130,RED,RED2,("prices from May","our new rules","who works here"))):
    for i,t in enumerate(l): b+=box(x0,22+i*18,98,14,f,c,2,1.2)+T(x0+49,31.8+i*18,t,7,INK,700)
b+=T(62,86,"train it",7,JADE,700)+T(180,86,"let it look them up",7,RED,700)
save("lot-habit",240,92,b)
