import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# scm-steps：一百二十六次，还是两次
b=T(120,14,"how many times it computes per picture",7.8,GREY,700)
for i,(t,v,c,f) in enumerate((("the teacher",126,GREY,"#ffffff"),("this one",2,JADE,JADE2))):
    y=24+i*20; b+=T(72,y+10,t,7.2,INK,700,"end")+box(78,y,max(v*1.02,2.4),13,f,c,1.2,1.2)+T(83+v*1.02,y+10,str(v),7.4,c if c==JADE else INK,700,"start")
save("scm-steps",240,70,b)

# scm-slide：楼梯和滑梯
b=T(62,14,"stairs: small bumps",7.4,GREY,700)+T(180,14,"slide: needs rails",7.4,JADE,700)
b+=line("M20 26 H34 V37 H48 V48 H62 V59 H76 V70 H96",GOLD,2.4)
b+=line("M132 26 C160 30 172 64 222 70",JADE,2.6)+line("M136 19 C166 23 178 55 222 61",JADE,1.3,dash="3 3")
for x,y0,y1 in ((150,23,31),(170,36,46),(192,50,61)): b+=line(f"M{x} {y0} V{y1}",JADE,1.3)
b+=T(62,86,"never quite exact",7,GOLD,700)+T(180,86,"smooth, but fast",7,JADE,700)
save("scm-slide",240,94,b)

# scm-clock：报时忽大忽小，还是一直很稳
import math
b=T(62,14,"old clock signal",7.6,GREY,700)+T(180,14,"new clock signal",7.6,JADE,700)
hs=(6,30,9,4,18,3,7,26,5,12,40)
for i,hh in enumerate(hs): b+=line(f"M{18+i*9} 62 V{62-hh}",RED,3)
pts=" ".join(f"{'M' if i==0 else 'L'}{136+i*4} {round(50-4*math.sin(i/3.2),1)}" for i in range(23))
b+=line("M12 62 H114",GREY,1)+line("M132 62 H228",GREY,1)+line(pts,JADE,2.6)
b+=T(62,78,"sudden shouts",7.2,RED,700)+T(180,78,"one calm voice",7.2,JADE,700)
save("scm-clock",240,88,b)

# scm-cap：每次改的力气，先调成差不多大
b=T(62,14,"how hard to pull",7.6,GREY,700)+T(180,14,"about the same each time",7.4,JADE,700)
for i,w in enumerate((18,84,6,48)):
    y=27+i*12; b+=line(f"M18 {y} H{18+w}",GOLD,2.4,arrow=True)
    b+=line(f"M154 {y} H188",JADE,2.4,arrow=True)
b+=line("M118 45 H134",GREY,1.6,arrow=True)
save("scm-cap",240,76,b)

# scm-ruler：两把尺，差距不一样
b=T(120,14,"how far behind the teacher, in percent",7.6,GREY,700)
for i,(t,v,s,c,f) in enumerate((("the usual ruler",8.7,"about 9",JADE,JADE2),("a second ruler",25.2,"about 25",RED,RED2))):
    y=24+i*20; b+=T(84,y+10,t,7.2,INK,700,"end")+box(90,y,v*4,13,f,c,1.5,1.2)+T(95+v*4,y+10,s,7.4,c,700,"start")
save("scm-ruler",240,70,b)

# scm-start：说从零开始，其实起点在前面
b=T(120,14,"where did it really start?",8,GREY,700)
b+=line("M22 48 H214",GREY,1.6)+line("M22 40 V56",GREY,1.8)+line("M214 40 V56",JADE,1.8)
b+=T(22,68,"zero",7.2,GREY,700)+T(210,68,"done",7.2,JADE,700)
b+=circ(132,48,5,GOLD2,GOLD)+T(132,68,"it began here",7.2,GOLD,700)+line("M140 48 H208",JADE,2.6,arrow=True)
b+=line("M28 34 H126",GOLD,1.2,dash="3 3")+T(77,29,"already trained",7,GOLD,700)
save("scm-start",240,78,b)
