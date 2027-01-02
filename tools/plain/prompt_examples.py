import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

def plane(x,y,c,f):
    return f'<path d="M{x} {y+9} L{x+30} {y} L{x+14} {y+20} L{x+12} {y+12} Z M{x+12} {y+12} L{x+30} {y}" fill="{f}" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>'
def dog(x,y,f):
    return f'<path d="M{x-10} {y-7} L{x-15} {y+6} L{x-7} {y+2} Z M{x+10} {y-7} L{x+15} {y+6} L{x+7} {y+2} Z" fill="{f}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'+circ(x,y,10,f,INK,1.3)+circ(x-3.5,y-2,1.2,INK,INK,.5)+circ(x+3.5,y-2,1.2,INK,INK,.5)+circ(x,y+3.5,1.8,INK,INK,.5)

# pex-fold：念十句，不如折一个给他看
b=T(62,14,"ten sentences",7.6,GREY,700)+T(180,14,"one to copy",7.6,JADE,700)
for i in range(5): b+=line(f"M24 {26+i*9} H{72-(i%2)*10}",GREY,1.6)
b+=line("M78 44 H92",GREY,1.4,arrow=True)+T(104,50,"?",17,GOLD,700)
b+=plane(136,34,JADE,JADE2)+line("M172 44 H188",GREY,1.4,arrow=True)+plane(194,34,JADE,JADE2)
save("pex-fold",240,76,b)

# pex-dogs：只给看白狗，它就以为白的才是狗
b=T(70,14,"you showed it",7.6,GREY,700)+T(186,14,"then this one",7.6,GREY,700)
for x in (28,70,112): b+=dog(x,40,"#ffffff")
b+=T(70,68,"dog, dog, dog",7.6,INK,700)+line("M134 40 H154",GREY,1.5,arrow=True)+dog(186,40,GOLD)+T(186,68,"not a dog?",7.8,RED,700)
save("pex-dogs",240,78,b)

# pex-echo：前面都点草莓，它也跟着点草莓
b=T(84,14,"the examples",7.6,GREY,700)+T(204,14,"its answer",7.6,GREY,700)
for i in range(3): b+=box(12+i*50,24,46,20,RED2,RED,3,1.2)+T(35+i*50,37,"strawberry",6.9,INK,700)
b+=line("M162 34 H174",GREY,1.5,arrow=True)+box(178,24,54,20,RED2,RED,3,1.2)+T(205,37,"strawberry",6.9,INK,700)
b+=T(120,62,"is that a choice, or just an echo?",7.6,GOLD,700)
save("pex-echo",240,72,b)
