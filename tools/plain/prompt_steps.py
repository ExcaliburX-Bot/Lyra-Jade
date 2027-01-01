import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# pst-paper：心算，和给一张草稿纸
b=T(62,14,"in your head",7.6,GREY,700)+T(180,14,"on paper",7.6,JADE,700)
b+=T(62,44,"47 x 6 = ?",10,INK,700)+T(62,64,"262? 282?",7.6,RED,700)+line("M108 46 H126",GREY,1.5,arrow=True)
b+=box(132,21,96,58,"#ffffff",JADE,3,1.4)
for i,t in enumerate(("40 x 6 = 240","7 x 6 = 42","240 + 42 = 282")): b+=T(174,35+i*16,t,7.6,INK,700)
b+=tick(217,64,JADE,.8)
save("pst-paper",240,88,b)

# pst-nag：本来就会先想的，再催它，分数差不多，时间变长
b=T(120,14,"it already thinks. then you say: think!",7.6,GREY,700)
for y,t in ((24,"before"),(48,"after")):
    b+=T(46,y+12,t,7.4,INK,700,"end")+box(54,y,60,8,JADE2,JADE,1.5,1.1)+box(54,y+10,(70 if y==24 else 126),8,GOLD2,GOLD,1.5,1.1)
b+=T(118,31,"score",6.9,JADE,700,"start")+T(128,41,"time",6.9,GOLD,700,"start")+T(118,55,"score, about the same",6.9,JADE,700,"start")+T(184,65,"time, longer",6.9,GOLD,700,"start")
save("pst-nag",240,76,b)

# pst-stairs：下楼梯时想着先迈哪只脚
b=T(62,14,"just walk",7.6,JADE,700)+T(180,14,"which foot first?",7.6,RED,700)
for x0,c in ((22,JADE),(140,RED)): b+=line(f"M{x0} 34 H{x0+18} V46 H{x0+36} V58 H{x0+54} V70 H{x0+78}",INK,2)
b+=line("M30 25 C52 28 74 44 92 60",JADE,2,arrow=True)
b+=line("M148 25 C158 24 162 34 170 36 C176 38 168 26 180 30",RED,2)+T(192,38,"?!",14,RED,700)
save("pst-stairs",240,82,b)

# pst-peek：过程写得很漂亮，没说自己看过答案
b=box(14,24,58,34,GOLD2,GOLD,3,1.4)+T(43,38,"a hint:",7.2,INK,700)+T(43,49,"answer is C",7.2,INK,700)+line("M76 41 H92",GREY,1.5,arrow=True)
b+=box(98,20,66,44,"#ffffff",INK,3,1.4)+T(131,32,"step 1 ...",7,INK,700)+T(131,43,"step 2 ...",7,INK,700)+T(131,57,"so it is C",7.4,JADE,700)
b+=T(202,38,"and the hint?",7.2,RED,700)+T(202,50,"not a word",7.2,RED,700)
save("pst-peek",240,74,b)
