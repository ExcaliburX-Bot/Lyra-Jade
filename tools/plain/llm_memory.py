import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lmm-three：脑子里学过的、桌上摆着的、小本子上记的
for x0,t,c in ((12,"learned in school",GREY),(90,"on the desk now",JADE),(168,"in a notebook",GOLD)): b=(b if x0>12 else "")+T(x0+30,14,t,6.8,c,700)
b+=circ(42,46,19,"#ffffff",GREY,1.5)+T(42,49,"A B C",7,INK,700)
b+=line("M92 66 H148 M98 66 V78 M142 66 V78",JADE,2)+box(99,50,18,14,"#ffffff",INK,1,1.2)+box(112,40,18,24,JADE2,JADE,1,1.2)+box(126,48,16,16,"#ffffff",INK,1,1.2)
b+=box(178,28,40,46,GOLD2,GOLD,3,1.4)+line("M186 28 V74",GOLD,1.2)+line("M192 40 H212 M192 49 H208 M192 58 H212",INK,1.3)
save("lmm-three",240,86,b)

# lmm-desk：桌子满了，最早的掉下去
b=T(120,14,"the desk is full. the oldest page falls off",7.5,GREY,700)
b+=line("M62 62 H214",INK,2.4)+line("M74 62 V80 M202 62 V80",INK,2)
for i in range(6): b+=box(68+i*24,38,20,23,JADE2 if i==5 else "#ffffff",JADE if i==5 else GREY,1.5,1.3)+T(78+i*24,53,str(i+2),7.6,INK,700)
b+="<g transform='rotate(-24 36 62)'>"+box(26,50,20,23,RED2,RED,1.5,1.3)+T(36,65,"1",7.6,RED,700)+"</g>"+T(188,32,"new",6.9,JADE,700)
save("lmm-desk",240,86,b)

# lmm-stack：夹在中间的那一张最容易漏
b=T(120,14,"same page, different place in the pile",7.6,GREY,700)
for x0,k,t,c in ((28,0,"on top",JADE),(134,3,"in the middle",RED)):
    for i in range(7): b+=box(x0,24+i*7,78,6,(JADE2 if c==JADE else RED2) if i==k else "#ffffff",c if i==k else GREY,1,1.1)
    b+=T(x0+39,84,t,7.2,c,700)
save("lmm-stack",240,90,b)

# lmm-note：换一个人接班，留一张纸条
b=T(120,14,"new chat? leave a note",7.8,GREY,700)
b+=box(16,26,62,46,"#ffffff",GREY,4,1.4)+T(47,46,"old chat",7.4,GREY,700)+T(47,58,"2 hours long",6.6,GREY,700)
b+=line("M82 49 H92",GREY,1.5)+box(95,32,46,34,GOLD2,GOLD,2,1.4)+line("M102 42 H134 M102 49 H130 M102 56 H134",INK,1.3)+line("M145 49 H158",GREY,1.5,arrow=True)
b+=box(162,26,62,46,JADE2,JADE,4,1.4)+T(193,46,"new chat",7.4,JADE,700)+T(193,58,"clean desk",6.6,JADE,700)
save("lmm-note",240,80,b)
