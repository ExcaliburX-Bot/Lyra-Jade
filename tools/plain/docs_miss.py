import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# rdm-clip：剪下来的报纸，没有标题
b=T(62,14,"cut out, no heading",7.3,RED,700)+T(180,14,"with a label",7.3,JADE,700)
b+=box(16,34,92,26,"#ffffff",RED,1,1.3)+T(62,45,"sales went up 3%",7.2,INK,700)+T(62,55,"whose? when?",6.8,RED,700)
b+=box(134,24,92,13,GOLD2,GOLD,1,1.3)+T(180,33.5,"Rose Bakery, spring 2026",6.3,INK,700)+box(134,37,92,23,"#ffffff",JADE,1,1.3)+T(180,51,"sales went up 3%",7.2,INK,700)
save("rdm-clip",240,72,b)

# rdm-hop：要拐弯的问题，拆成两步
b=T(120,14,"who lent me the umbrella? his number?",7.3,GREY,700)
b+=box(10,26,64,20,RED2,RED,3,1.3)+T(42,39,"ask it all at once",6.5,INK,700)+line("M78 36 H96",GREY,1.5,arrow=True)+T(128,39,"not found",7.4,RED,700)
b+=box(10,56,64,20,JADE2,JADE,3,1.3)+T(42,69,"1. who was it?",6.8,INK,700)+line("M78 66 H88",GREY,1.5,arrow=True)+box(92,56,40,20,"#ffffff",JADE,3,1.3)+T(112,69,"Chen Wei",6.8,JADE,700)
b+=line("M136 66 H146",GREY,1.5,arrow=True)+box(150,56,80,20,JADE2,JADE,3,1.3)+T(190,69,"2. Chen Wei's number?",6.3,INK,700)
save("rdm-hop",240,84,b)

# rdm-forest：找得到一棵树，看不见整片森林
b=T(62,14,"find one line",7.4,JADE,700)+T(180,14,"what is it all about?",7.4,GOLD,700)
def tree(x,y,c,f,s=1): return f"<path d='M{x} {y-14*s} L{x+8*s} {y} H{x-8*s} Z' fill='{f}' stroke='{c}' stroke-width='1.3' stroke-linejoin='round'/>"+line(f"M{x} {y} V{y+5*s}",c,1.6)
for i in range(6): b+=tree(22+i*16,58,GREY if i!=3 else JADE,"#ffffff" if i!=3 else JADE2)
b+=circ(70,52,13,"none",JADE,1.8)+line("M79 62 L87 70",JADE,2.4)
for i in range(6): b+=tree(140+i*16,58,GOLD,GOLD2)
b+=box(128,38,104,30,"none",GOLD,4,1.4)+T(180,80,"read all of it",7,GOLD,700)+T(62,82,"search is enough",7,JADE,700)
save("rdm-forest",240,90,b)
