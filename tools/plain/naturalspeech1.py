import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# nt-many：一句话，有很多种念法
b=T(120,14,"one line, many ways to say it",8,GREY,700)
b+=box(16,42,62,24,"#ffffff",GREY,3,1.5)+T(47,57,"“You came.”",8,INK,700)
for i,(t,c,f) in enumerate((("happy",GOLD,GOLD2),("tired",BLUE,BLUE2),("surprised",JADE,JADE2),("angry",RED,RED2))):
    y=24+i*17; b+=line(f"M80 54 L112 {y+6.5}",GREY,1.1)+box(114,y,52,13,f,c,3,1.2)+T(140,y+9.6,t,7.2,INK,700)
    w=[(5,3,7,4,9),(3,3,2,3,2),(2,4,8,10,6),(9,10,8,10,9)][i]
    for j,h in enumerate(w): b+=box(176+j*8,y+6.5-h/2,4.5,h,f,c,1,.9)
save("nt-many",240,98,b)

# nt-side：一个一个听，分不出；放在一起听，就分得出
b=T(120,14,"two ways to test",8,GREY,700)
b+=T(62,30,"one at a time",7.2,INK,700)+T(44,48,"4.52",9.4,INK,700)+T(80,48,"4.49",9.4,INK,700)+T(44,60,"person",7,GREY,700)+T(80,60,"AI",7,GREY,700)+T(62,82,"looks the same",7.4,GOLD,700)
b+=line("M120 24 V88",GREY,1)+T(180,30,"side by side",7.2,INK,700)+box(144,38,32,18,JADE2,JADE,3,1.4)+T(160,50,"person",7,INK,700)+box(184,38,32,18,"#ffffff",GREY,3,1.2)+T(200,50,"AI",7,INK,700)+T(180,82,"now you hear it",7.4,JADE,700)
save("nt-side",240,92,b)

# nt-gap：跟真人差多少
b=T(120,14,"how far behind a real person",8,GREY,700)
for i,(t,v,c,f) in enumerate((("A",0.30,RED,RED2),("B",0.23,RED,RED2),("C",0.23,RED,RED2),("D",0.19,GOLD,GOLD2),("this one",0.01,JADE,JADE2))):
    y=22+i*14; b+=T(66,y+8.4,t,7.2,INK,700,"end")+box(72,y,max(2.5,v*400),10.5,f,c,1.5,1.2)+T(78+max(2.5,v*400),y+8.6,f"{v:.2f}",7.2,c,700,"start")
save("nt-gap",240,97,b)

# nt-relay：以前是接力，一棒传一棒，错会越来越多
b=T(120,14,"a relay, or one runner",8,GREY,700)
for i in range(4):
    b+=box(20+i*50,24,34,16,RED2 if i else "#ffffff",RED if i else GREY,3,1.3)
    b+="".join(circ(26+i*50+j*7,49,2.2,RED,RED,0) for j in range(i))
    if i<3: b+=line(f"M{56+i*50} 32 H{67+i*50}",GREY,1.3,arrow=True)
b+=T(200,60,"mistakes add up",7,RED,700)
b+=box(20,68,184,16,JADE2,JADE,3,1.4)+T(112,79.5,"text in, sound out",7.4,INK,700)
save("nt-relay",240,92,b)

# nt-bad：拿掉念坏的那几句，结果就不一样
b=T(120,14,"which human readings count?",8,GREY,700)
for r,(n,t,v,c) in enumerate(((0,"bad ones removed","tie",JADE),(3,"all of them","AI ahead by 0.09",GOLD))):
    y=26+r*30
    for i in range(10):
        bad=i>6
        if bad and r==0: b+='<rect x="%d" y="%d" width="9" height="14" rx="1.5" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="2 2"/>'%(18+i*12,y,RED)
        else: b+=box(18+i*12,y,9,14,RED2 if bad else JADE2,RED if bad else JADE,1.5,1.1)
    b+=T(145,y+6,t,6.8,INK,700,"start")+T(145,y+15.5,v,7.4,c,700,"start")
b+=T(120,86,"how many were removed: the paper does not say",6.6,GREY,700)
save("nt-bad",240,93,b)

# nt-long：一句话过关，不等于一本书过关
b=T(120,14,"passed on one line",8,GREY,700)
b+=box(30,42,50,12,JADE2,JADE,2,1.4)+tick(55,68,JADE,1.1)+T(55,88,"one sentence",7.2,JADE,700)
b+=line("M96 48 H116",GREY,1.5,arrow=True)
for i in range(6): b+=box(132,24+i*9,76,6.5,"#eeeeee",GREY,1.5,.8)
b+=T(170,88,"a whole book: not tested",7.2,INK,700)
save("nt-long",240,96,b)
