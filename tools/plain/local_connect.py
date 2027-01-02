import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

def house(x,y,c,f): return f"<path d='M{x} {y} L{x+26} {y-18} L{x+52} {y} V{y+34} H{x} Z' fill='{f}' stroke='{c}' stroke-width='1.5' stroke-linejoin='round'/>"

# loc-ext：家里的分机，一个 AI，几个软件都打得到
b=T(120,13,"one AI at home, many apps can call it",7.5,GREY,700)
b+=box(8,24,224,62,"none",JADE,8,1.5)+box(92,38,56,32,JADE2,JADE,4,1.5)+T(120,52,"AI",9,JADE,700)+T(120,63,"ext. 11434",6.4,INK,700)
for x,y,t,to in ((16,34,"notes","M68 42 H88"),(16,60,"editor","M68 68 H88"),(172,34,"translate","M172 42 H152"),(172,60,"your script","M172 68 H152")):
    b+=box(x,y,52,16,"#ffffff",GREY,3,1.2)+T(x+26,y+11,t,6.6,INK,700)+line(to,GREY,1.3,arrow=True)
save("loc-ext",240,92,b)

# loc-door：门开在街上，谁都进得来
b=T(62,13,"door to the street",7.3,RED,700)+T(180,13,"inside the house only",7.3,JADE,700)
b+=house(14,50,RED,"#ffffff")+box(34,62,12,22,"#ffffff",RED,1,1.3)
for i,x in enumerate((80,96,112)): b+=circ(x,58,5,RED2,RED,1.3)+line(f"M{x} 63 V74 M{x-5} 68 H{x+5}",RED,1.4)
b+=line("M74 78 H52",RED,1.4,arrow=True)
b+=house(150,50,JADE,JADE2)+box(170,62,12,22,JADE,JADE,1,1.3)+circ(179,74,1.2,"#ffffff","#ffffff",1)+T(217,66,"locked",7,JADE,700)
save("loc-door",240,92,b)
