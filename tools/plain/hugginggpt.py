import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# hug-lead：组长不自己动手，把事情分出去
b=T(120,14,"one leader, many helpers",8,GREY,700)
b+=box(84,24,72,20,JADE2,JADE,3,1.4)+T(120,37,"the leader",7.6,INK,700)
for x,t in ((16,"sees"),(92,"draws"),(168,"speaks")): b+=line(f"M120 45 L{x+28} 60",GREY,1.2)+box(x,61,56,20,GOLD2,GOLD,3,1.4)+T(x+28,74,t,7.6,INK,700)
save("hug-lead",240,90,b)

# hug-note：条子上写着要等谁
b=T(120,14,"each note says who to wait for",8,GREY,700)
for i,(n,t,w) in enumerate((("1","copy the pose","start now"),("2","draw the girl","wait for 1"),("3","say it aloud","wait for 2"))):
    x=12+i*76; b+=box(x,26,64,34,"#ffffff",JADE,2,1.4)+T(x+32,39,n+". "+t,6.8,INK,700)+T(x+32,52,w,6.8,GOLD if i else JADE,700)
    if i<2: b+=line(f"M{x+65} 43 H{x+75}",GREY,1.4,arrow=True)
save("hug-note",240,70,b)

# hug-shop：先看卖得多的几个，再挑
b=T(120,14,"look at the popular ones first",8,GREY,700)
for i,(h,p) in enumerate(((40,1),(32,1),(25,1),(12,0),(8,0),(5,0))):
    x=48+i*25; b+=box(x,66-h,16,h,JADE2 if p else "#ffffff",JADE if p else GREY,1.5,1.3)
b+=line("M42 72 H120",JADE,1.6)+T(81,84,"the short list",7,JADE,700)+T(156,84,"never seen",7,GREY,700)
save("hug-shop",240,92,b)

# hug-chain：每一关都不错，走到最后
b=T(120,14,"out of 100 requests",8,GREY,700)
for i,(t,v,c,f) in enumerate((("the plan runs",91,JADE,JADE2),("the helper runs",94,JADE,JADE2),("you got it",63,RED,RED2))):
    y=24+i*19; b+=T(84,y+10,t,7.2,INK,700,"end")+box(90,y,v*1.25,13,f,c,1.5,1.2)+T(95+v*1.25,y+10,str(v),7.4,c,700,"start")
save("hug-chain",240,87,b)

# hug-brief：给帮手的条子，要写四行
b=T(120,14,"a good note for a helper",8,GREY,700)+box(44,22,152,62,"#ffffff",JADE,3,1.4)
for i,(k,v) in enumerate((("goal","what I need"),("shape","how to hand it back"),("tools","where to look"),("edge","what to leave alone"))):
    y=35+i*13.5; b+=T(54,y,k,7.4,JADE,700,"start")+T(92,y,v,7.2,INK,400,"start")
save("hug-brief",240,92,b)

# hug-report：帮手说的，和组长报告的
b=T(120,14,"is the tiger lying down?",8,GREY,700)
b+=box(18,28,86,32,GOLD2,GOLD,3,1.4)+T(61,42,"sitting 82.9",7.4,INK,700)+T(61,54,"lying down 73.9",7.4,INK,700)+T(61,74,"the helper found",7,GOLD,700)
b+=line("M107 44 H131",GREY,1.4,arrow=True)+box(136,28,86,32,RED2,RED,3,1.4)+T(179,48,"lying down 77.8",7.4,INK,700)+T(179,74,"the leader told you",7,RED,700)
save("hug-report",240,83,b)
