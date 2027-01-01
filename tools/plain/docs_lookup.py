import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# rdk-exam：闭卷和开卷
b=T(62,14,"closed book",7.6,RED,700)+T(180,14,"open book",7.6,JADE,700)
b+=box(26,24,72,46,"#ffffff",GREY,3,1.4)+T(62,42,"from memory ...",7,INK,700)+T(62,58,"1987? 1989?",7.6,RED,700)
b+=box(130,24,44,46,"#ffffff",JADE,2,1.4)+line("M152 24 V70",JADE,1.2)
for i in range(4): b+=line(f"M135 {33+i*9} H148",GREY,1.2)+(line(f"M156 {33+i*9} H169",GREY,1.2) if i!=2 else box(154.5,47,17,7.5,GOLD2,GOLD,1,1))
b+=line("M178 50 H188",GREY,1.5,arrow=True)+T(207,48,"1988",8.4,JADE,700)+T(207,60,"page 12",6.6,GREY,700)
save("rdk-exam",240,80,b)

# rdk-find：按字找不到，按意思找得到
b=T(62,14,"same letters?",7.4,RED,700)+T(180,14,"same meaning?",7.4,JADE,700)
for x0,c,f in ((10,RED,RED2),(128,JADE,JADE2)):
    b+=box(x0,24,104,16,"#ffffff",INK,3,1.3)+T(x0+52,35,"you ask: my flat",7.2,INK,700)+box(x0,58,104,16,f,c,3,1.3)+T(x0+52,69,"the file: apartment",7.2,INK,700)
b+=cross(62,49,RED,1)+tick(180,50,JADE,1)
save("rdk-find",240,82,b)

# rdk-over：一个人说的，变成大家都说
b=T(62,14,"the file says",7.4,JADE,700)+T(180,14,"it writes",7.4,RED,700)
b+=circ(30,42,8,JADE2,JADE,1.5)+box(44,28,68,30,"#ffffff",JADE,4,1.3)+T(78,40,"Ms. Li: I think",6.9,INK,700)+T(78,51,"it is too slow",6.9,INK,700)+line("M116 44 H128",GREY,1.5,arrow=True)
b+=box(134,28,92,30,RED2,RED,4,1.3)+T(180,40,"Everyone agrees",6.9,INK,700)+T(180,51,"it is too slow.",6.9,INK,700)
b+=T(120,74,"no made-up words, and still not true",6.9,GREY,700)
save("rdk-over",240,82,b)
