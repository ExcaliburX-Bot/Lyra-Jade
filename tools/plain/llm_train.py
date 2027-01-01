import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# ltr-three：读很多、看示范、有人打分
b=""
for x0,t,c in ((10,"1. read a lot",GREY),(88,"2. copy good answers",GOLD),(166,"3. get scored",JADE)): b+=T(x0+32,14,t,6.3,c,700)
for i,(x,h) in enumerate(((18,34),(28,40),(38,30),(48,38),(58,32))): b+=box(x,66-h,9,h,"#ffffff",GREY,1,1.2)
b+=line("M14 67 H72",INK,2)
b+=box(94,26,52,18,GOLD2,GOLD,2,1.3)+T(120,38,"how to do it",6.3,INK,700)+line("M120 46 V53",GREY,1.3,arrow=True)+box(94,56,52,16,"#ffffff",GREY,2,1.3)+T(120,67,"my turn",6.6,INK,700)
b+=box(172,26,52,16,JADE2,JADE,2,1.3)+T(193,37,"answer A",6.5,INK,700)+tick(216,34,JADE,.7)+box(172,50,52,16,"#ffffff",GREY,2,1.3)+T(193,61,"answer B",6.5,GREY,700)
save("ltr-three",240,80,b)

# ltr-continue：只读过书的，会接话，不会回答
b=T(64,14,"only read books",7.4,RED,700)+T(178,14,"learned to answer",7.4,JADE,700)
for x0 in (14,128): b+=box(x0,22,98,17,"#ffffff",INK,3,1.3)+T(x0+49,34,"How do I boil an egg?",7.2,INK,700)
b+=box(14,45,98,34,RED2,RED,3,1.3)+T(63,58,"How do I boil rice?",7,INK,700)+T(63,71,"How do I boil corn?",7,INK,700)
b+=box(128,45,98,34,JADE2,JADE,3,1.3)+T(177,58,"Put it in water,",7,INK,700)+T(177,71,"cook for 8 minutes.",7,INK,700)
save("ltr-continue",240,88,b)

# ltr-clap：说好听的，比较多人拍手
b=T(120,14,"which answer gets the applause?",7.8,GREY,700)
for y,t,n,c,f in ((24,"Your plan is great!",9,GOLD,GOLD2),(52,"Step 2 will not work.",3,JADE,JADE2)):
    b+=box(14,y,104,20,f,c,3,1.4)+T(66,y+13,t,7.4,INK,700)
    for i in range(n): b+=line(f"M{130+i*11} {y+16} V{y+5}",c,3)
save("ltr-clap",240,82,b)
