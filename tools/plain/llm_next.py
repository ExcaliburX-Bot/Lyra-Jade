import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lnw-loop：猜一个，接上去，从头再看一遍
b=T(120,14,"guess one, add it, read it all again",7.8,GREY,700)
for i,(w,g) in enumerate((("I drank a","cup"),("I drank a cup","of"),("I drank a cup of","tea"))):
    y=24+i*20; b+=box(40,y,104,15,"#ffffff",GREY,3,1.3)+T(48,y+11,w,7.4,INK,700,"start")+line(f"M148 {y+7.5} H162",GREY,1.3,arrow=True)+box(168,y,34,15,JADE2,JADE,3,1.3)+T(185,y+11,g,7.4,JADE,700)
save("lnw-loop",240,90,b)

# lnw-draw：签筒里的签不一样多
b=T(120,14,"more slips, more chances. still a draw",7.6,GREY,700)
b+=box(34,24,84,56,"#ffffff",INK,4,1.5)
for i,(x,y) in enumerate(((40,64),(56,64),(72,64),(88,64),(48,52),(64,52),(80,52),(56,40),(72,40),(96,52))):
    c,f=((JADE,JADE2) if i<4 else (GOLD,GOLD2) if i<7 else (RED,RED2) if i<9 else (GREY,"#ffffff")); b+=box(x,y,14,9,f,c,1.5,1.1)
for i,(t,c,f) in enumerate((("water",JADE,JADE2),("coffee",GOLD,GOLD2),("soy milk",RED,RED2),("others",GREY,"#ffffff"))): b+=box(136,26+i*14,14,9,f,c,1.5,1.1)+T(156,33.5+i*14,t,7.4,INK,700,"start")
save("lnw-draw",240,88,b)

# lnw-fork：同一条路，一个路口走岔，越走越远
b=T(120,14,"one different word, and the rest follows it",7.4,GREY,700)
b+=line("M16 50 H92",INK,2.4)+T(54,42,"the same words",7,INK,700)+circ(96,50,4,GOLD2,GOLD,1.6)
b+=line("M101 47 C130 30 160 28 184 28",JADE,2.2,arrow=True)+line("M101 53 C130 72 160 74 184 74",RED,2.2,arrow=True)
b+=T(192,31,"story A",7.6,JADE,700,"start")+T(192,77,"story B",7.6,RED,700,"start")
save("lnw-fork",240,88,b)

# lnw-ahead：先想好最后一个字，再写过去
b=T(120,14,"it picks the last word first, then writes toward it",7.1,GREY,700)
b+=T(28,36,"... he had to grab it,",7.8,INK,700,"start")
b+=T(28,62,"his hunger was like a starving",7.4,GREY,700,"start")+box(156,52,40,15,JADE2,JADE,3,1.4)+T(176,62.5,"rabbit",7.6,JADE,700)
b+=line("M112 33 C146 26 176 32 176 48",JADE,1.8,arrow=True)
save("lnw-ahead",240,76,b)
