import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

def house(x,y,c,f): return f"<path d='M{x} {y} L{x+26} {y-18} L{x+52} {y} V{y+34} H{x} Z' fill='{f}' stroke='{c}' stroke-width='1.5' stroke-linejoin='round'/>"
def cloud(x,y,c): return f"<path d='M{x} {y+16} a9 9 0 0 1 2 -17 a13 13 0 0 1 25 -3 a10 10 0 0 1 13 20 Z' fill='#ffffff' stroke='{c}' stroke-width='1.5'/>"

# lor-home：话要不要出门
b=T(62,13,"online AI",7.4,GREY,700)+T(180,13,"AI at home",7.4,JADE,700)
b+=house(10,52,GREY,"#ffffff")+T(36,70,"you",7.4,INK,700)+cloud(76,30,GOLD)+T(95,38,"AI",7.6,GOLD,700)+line("M62 52 C68 48 70 44 76 42",RED,1.5,arrow=True)+T(92,62,"your words",6.5,RED,700)+T(92,71,"leave home",6.5,RED,700)
b+=house(154,52,JADE,JADE2)+T(180,64,"you + AI",7.4,INK,700)+T(180,77,"nothing leaves",6.6,JADE,700)
save("lor-home",240,94,b)

# lor-wifi：拔掉网络试一次
b=T(120,14,"turn off the wifi and ask again",7.6,GREY,700)
for x0,t,s,c,f in ((14,"still answers","it lives here",JADE,JADE2),(130,"no answer","it lives elsewhere",RED,RED2)):
    b+=box(x0,24,96,38,f,c,4,1.4)+T(x0+48,40,t,8,INK,700)+T(x0+48,53,s,6.8,c,700)
b+=tick(62,74,JADE,1)+cross(178,73,RED,1)
save("lor-wifi",240,84,b)
