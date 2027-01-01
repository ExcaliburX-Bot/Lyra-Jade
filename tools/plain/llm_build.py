import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lbd-count：用纸笔练一个：数一数，“爱”后面接过什么
b=T(62,13,"count what came next",7.4,GREY,700)+T(186,13,"then draw one",7.4,JADE,700)
b+=box(10,36,34,18,GOLD2,GOLD,3,1.4)+T(27,48,"loves",7.4,INK,700)
for y,t,n in ((24,"to eat",2),(56,"to sleep",1)):
    b+=line(f"M46 45 C54 45 54 {y+8} 60 {y+8}",GREY,1.4,arrow=True)+box(64,y,38,16,"#ffffff",GREY,3,1.2)+T(83,y+11,t,6.8,INK,700)
    for i in range(n): b+=line(f"M{108+i*5} {y+3} V{y+13}",JADE,2)
b+=line("M122 45 H142",GREY,1.5,arrow=True)
for i,(t,c,f) in enumerate((("eat",JADE,JADE2),("eat",JADE,JADE2),("sleep",GOLD,GOLD2))): b+=box(150+i*26,28-i%2*3,22,30,f,c,2,1.3)+T(161+i*26,46-i%2*3,t,6.8,INK,700)
b+=T(187,74,"2 out of 3: eat",6.8,GREY,700)
save("lbd-count",240,84,b)

# lbd-memo：背书和学会
b=T(62,13,"20 poems: it memorizes",7.2,RED,700)+T(180,13,"many poems: it learns",7.2,JADE,700)
for i in range(3): b+=box(16,22+i*16,92,12,RED2,RED,2,1.2)+T(62,31+i*16,"the same line again",6.8,INK,700)
for i,t in enumerate(("a new line","another new line","and another")): b+=box(134,22+i*16,92,12,JADE2,JADE,2,1.2)+T(180,31+i*16,t,6.8,INK,700)
b+=T(62,80,"new question: lost",6.8,RED,700)+T(180,80,"new question: can try",6.8,JADE,700)
save("lbd-memo",240,88,b)

# lbd-scale：同一种做法，大小差很多
b=T(120,13,"same recipe, very different size",7.5,GREY,700)
b+=circ(40,52,2.2,GOLD,GOLD,1)+T(40,72,"ours",7.4,GOLD,700)+T(40,82,"1.2 million",6.5,GREY,700)
b+=box(96,22,128,44,JADE2,JADE,3,1.5)+T(160,42,"GPT-3",10,JADE,700)+T(160,55,"175 billion",7.4,INK,700)+T(160,80,"about 150,000 times as many",6.8,GREY,700)
save("lbd-scale",240,90,b)
