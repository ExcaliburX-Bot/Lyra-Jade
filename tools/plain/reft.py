import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# rf-tap：不改脑子，在想到一半的时候轻轻推一下
b=T(120,14,"nudge the thought, not the brain",8,GREY,700)
for i,(t,c,f) in enumerate((("reads",GREY,"#ffffff"),("thinks",JADE,JADE2),("answers",GREY,"#ffffff"))):
    x=22+i*72; b+=box(x,46,52,24,f,c,4,1.6)+T(x+26,61,t,8,INK,700)
    if i<2: b+=line(f"M{x+55} 58 H{x+68}",GREY,1.5,arrow=True)
b+=line("M120 26 V41",RED,2,arrow=True)+T(128,33,"small push",7,RED,700,"start")+T(120,86,"only this step is touched",7,JADE,700)
save("rf-tap",240,94,b)

# rf-where：一句话里，只碰开头几个字和最后几个字
b=T(120,14,"which words get the push",8,GREY,700)
for i in range(11):
    on=i<2 or i>8
    b+=box(22+i*18,34,14,18,JADE2 if on else "#ffffff",JADE if on else GREY,2,1.6 if on else 1)
b+=T(38,66,"first few",7,JADE,700)+T(202,66,"last few",7,JADE,700)+T(120,66,"left alone",7,GREY,700)
save("rf-where",240,76,b)

# rf-size：两种零件的大小
b=T(120,14,"how much you add",8,GREY,700)
b+=T(62,39,"LoRA",7.4,INK,700,"end")+box(68,28,133,16,GOLD2,GOLD,2,1.4)+T(206,39.5,"26",8,GOLD,700,"start")
b+=T(62,65,"this paper",7.4,INK,700,"end")+box(68,54,5,16,JADE2,JADE,1,1.4)+T(79,65.5,"1",8,JADE,700,"start")
save("rf-size",240,80,b)

# rf-far：推一下，走得越远越没有力
b=T(120,14,"one push at the start",8,GREY,700)
b+=T(20,38,"short",7.2,INK,700,"start")+line("M52 35 H92",JADE,2.4,arrow=True)+tick(108,35,JADE,1.1)
b+=T(20,64,"long",7.2,INK,700,"start")+line("M52 61 H92",JADE,2.4)+line("M96 61 H136",JADE,1.4)+line("M140 61 H196",GREY,0.8)+cross(210,61,RED,1.1)
b+=T(120,84,"the push gets weaker on the way",7,GREY,700)
save("rf-far",240,92,b)

# rf-key：小钥匙打开的是本来就有的柜子
b=T(120,14,"a small key",8,GREY,700)
b+=circ(30,48,7,GOLD2,GOLD,2)+line("M37 48 H56 M50 48 V54 M55 48 V53",GOLD,2.2)
b+=line("M66 48 H84",GREY,1.5,arrow=True)
b+=box(92,28,56,40,JADE2,JADE,3,1.6)+T(120,46,"a book",7.2,INK,700)+T(120,57,"it knows",7.2,INK,700)+T(120,82,"opens: 2048",7.4,JADE,700)
b+=box(162,28,56,40,RED2,RED,3,1.6)+T(190,46,"random",7.2,INK,700)+T(190,57,"pieces",7.2,INK,700)+T(190,82,"only 128",7.4,RED,700)
save("rf-key",240,91,b)

# rf-ask：先用讲的
b=T(120,14,"try these in order",8,GREY,700)
for i,(n,t,c,f) in enumerate((("1","just ask",JADE,JADE2),("2","train a part",GOLD,GOLD2),("3","push inside",GREY,"#ffffff"))):
    x=16+i*72; b+=box(x,30,62,30,f,c,4,1.5)+T(x+31,43,n,8,c,700)+T(x+31,54,t,7.2,INK,700)
    if i<2: b+=T(x+67,48,">",9,GREY,700)
b+=T(120,76,"steering test, 2025",7,GREY,700)
save("rf-ask",240,84,b)
