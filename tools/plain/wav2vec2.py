import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# wv-listen：先听六年，再看十分钟的字
b=T(120,14,"listen first, read a little later",8,GREY,700)
b+=T(62,38,"just listening",7.2,INK,700,"end")+box(68,27,128,16,JADE2,JADE,2,1.4)+T(202,38.5,"6 years",7.4,JADE,700,"start")
b+=T(62,64,"with the words",7.2,INK,700,"end")+box(68,53,2.4,16,GOLD2,GOLD,.6,1.2)+T(76,64.5,"10 minutes",7.4,GOLD,700,"start")
save("wv-listen",240,79,b)

# wv-hide：盖住一段，从一百零一个里挑对的
b=T(120,14,"cover some, then guess what was there",8,GREY,700)
hs=[6,14,22,12,0,0,0,18,10,20,8]
for i,h in enumerate(hs):
    x=22+i*10
    if h: b+=box(x,42-h/2,6,h,BLUE2,BLUE,1.5,1.1)
b+=box(60,27,31,30,"#eeeeee",GREY,3,1.4)+T(75.5,46,"?",11,GREY,700)
b+=line("M136 42 H152",GREY,1.5,arrow=True)
for i,(h,c,f) in enumerate(((10,GREY,"#ffffff"),(20,JADE,JADE2),(6,GREY,"#ffffff"),(14,GREY,"#ffffff"))): b+=box(160+i*17,42-h/2,8,h,f,c,1.5,1.3)
b+=tick(181,60,JADE,.9)+T(186,78,"1 right, 100 decoys",7,INK,700)+T(76,78,"half is covered",7,INK,700)
save("wv-hide",240,86,b)

# wv-bins：自己把声音分成一堆一堆
b=T(120,14,"it sorts sounds by itself",8,GREY,700)
for i,(t,c,f) in enumerate((("sss",BLUE,BLUE2),("mmm",JADE,JADE2),("ahh",GOLD,GOLD2),("silence",GREY,"#eeeeee"))):
    x=20+i*52
    for j in range(3): b+=box(x+6+j*11,28+(j%2)*4,8,8,f,c,2,1.1)
    b+=line(f"M{x} 40 V58 H{x+42} V40",c,1.8)+T(x+21,53,t,7.4,INK,700)
b+=T(120,74,"nobody told it the names",7,GREY,700)
save("wv-bins",240,82,b)

# wv-spell：听对了，字写错
b=T(120,14,"heard right, spelled wrong",8,GREY,700)
for i,(a,c) in enumerate((("food","fud"),("will","wil"),("bread","bred"))):
    x=20+i*70; b+=box(x,26,58,18,JADE2,JADE,3,1.3)+T(x+29,38,a,8,INK,700)+line(f"M{x+29} 46 V52",GREY,1.4,arrow=True)+box(x,56,58,18,RED2,RED,3,1.3)+T(x+29,68,c,8,INK,700)
save("wv-spell",240,82,b)

# wv-two：耳朵加上看过很多书的朋友
b=T(120,14,"words it got wrong, out of 100",8,GREY,700)
b+=T(84,37,"ears only",7.4,INK,700,"end")+box(90,26,100,16,RED2,RED,2,1.4)+T(196,37.5,"40",8.4,RED,700,"start")
b+=T(84,63,"ears + a reader",7.4,INK,700,"end")+box(90,52,12,16,JADE2,JADE,2,1.4)+T(108,63.5,"5",8.4,JADE,700,"start")
save("wv-two",240,78,b)

# wv-langs：世界上的语言，以前只听得懂一小角
b=T(120,14,"7,000 languages",8,GREY,700)
for r in range(5):
    for c in range(14):
        k=r*14+c; on=k<16; b+=box(29+c*13,23+r*11,9,7.5,JADE2 if on else "#eeeeee",JADE if on else GREY,1.5,1.1 if on else .7)
b+=T(120,90,"about 1,600 can be written down by one AI, 2025",7,JADE,700)
save("wv-langs",240,98,b)
