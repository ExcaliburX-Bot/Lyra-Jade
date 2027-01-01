import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# agc-plug：一种插头，接很多东西
b=T(120,14,"one kind of plug, many things",7.8,GREY,700)
b+=box(18,36,46,28,JADE2,JADE,5,1.5)+T(41,53,"AI",9,JADE,700)+line("M64 50 H104",JADE,2)+box(104,43,14,14,"#ffffff",JADE,2,1.5)
for i,t in enumerate(("calendar","files","email")): b+=line(f"M118 50 C136 50 136 {30+i*20} 152 {30+i*20}",GREY,1.4)+box(152,22+i*20,62,16,"#ffffff",GREY,3,1.3)+T(183,33+i*20,t,7.2,INK,700)
save("agc-plug",240,86,b)

# agc-three：三样不要凑齐
b=T(120,13,"any two: careful. all three: stop",7.5,GREY,700)
for x,y,c,f,t,tx,ty in ((103,42,JADE,JADE2,"your secrets",50,34),(137,42,GOLD,GOLD2,"strangers' words",198,34),(120,67,RED,RED2,"can send things out",186,88)):
    b+=f"<circle cx='{x}' cy='{y}' r='24' fill='{f}' fill-opacity='.55' stroke='{c}' stroke-width='1.5'/>"
b+=T(40,40,"your secrets",6.8,JADE,700)+T(202,40,"strangers' words",6.8,GOLD,700)+T(192,82,"can send things out",6.8,RED,700)+T(120,55,"!",13,RED,700)
save("agc-three",240,98,b)

# agc-doors：看、写草稿、动手
b=""
for x0,t,s,c,f in ((8,"1. look","read only",JADE,JADE2),(86,"2. draft","you press send",GOLD,GOLD2),(164,"3. act","it presses send",RED,RED2)):
    b+=box(x0,24,68,40,f,c,3,1.4)+T(x0+34,40,t,8,INK,700)+T(x0+34,54,s,6.7,INK,700)
b+=T(120,14,"open one door at a time",7.6,GREY,700)+line("M77 44 H83",GREY,1.4)+line("M155 44 H161",GREY,1.4)
save("agc-doors",240,74,b)
