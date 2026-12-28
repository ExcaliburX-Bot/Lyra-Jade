import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# ba-hide：一句话，藏在一整本书里
b=T(120,14,"one small line in a whole book",8,GREY,700)
b+=box(40,24,76,56,"#ffffff",GREY,3,1.4)+box(120,24,76,56,"#ffffff",GREY,3,1.4)
for x in (47,127):
    for i in range(6): b+=line(f"M{x} {32+i*8} H{x+62-(i%3)*8}",GREY,1.3)
b+=box(125,50,66,11,GOLD2,GOLD,2,1.4)+T(158,58.2,"Mary went to the hall",5.6,INK,700)
b+=T(120,94,"where is Mary?",7.6,GOLD,700)
save("ba-hide",240,102,b)

# ba-fall：同一个问题，书越长，越答不出
b=T(120,14,"same question, longer book",8,GREY,700)
for i,(t,n,c,f) in enumerate((("just the lines",99,JADE,JADE2),("long article",84,GOLD,GOLD2),("whole novel",39,RED,RED2))):
    y=26+i*19; b+=T(66,y+10,t,7.2,INK,700,"end")+box(72,y,n*1.25,14,f,c,2,1.4)+T(78+n*1.25,y+10.2,str(n),8,c,700,"start")
b+=T(120,94,"right answers out of 100",7,GREY,700)
save("ba-fall",240,102,b)

# ba-cup：标着能装一大桶，好好用到的只有底下一点
b=T(120,14,"the label and what it can use",8,GREY,700)
b+=box(50,24,48,62,"#ffffff",INK,3,1.6)+box(52,76,44,8,BLUE2,BLUE,1,1.2)+T(74,46,"holds",6.8,GREY,700)+T(74,56,"a novel",6.8,GREY,700)
b+=line("M104 80 H120",BLUE,1.5)+T(125,83,"used well: 1 or 2 parts in 10",7,BLUE,700,"start")
save("ba-cup",240,96,b)

# ba-notes：纸条都找到了，可是忘了先后
b=T(120,14,"found every note, lost the order",8,GREY,700)
for x,t in ((14,"garden"),(78,"kitchen"),(142,"hallway")): b+=box(x,30,56,30,GOLD2,GOLD,2,1.3)+T(x+28,43,"Mary:",6.4,GREY,700)+T(x+28,53,t,7.2,INK,700)
b+=T(218,54,"?",22,RED,700)+T(106,80,"which one came last?",7.8,RED,700)
save("ba-notes",240,89,b)

# ba-dog：只练过找一个球的小狗
b=T(120,14,"trained for one thing only",8,GREY,700)
b+=f"<ellipse cx='48' cy='52' rx='20' ry='11' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.6'/>"+circ(70,42,8,GOLD2,GOLD,1.6)+line("M66 34 L63 27 M74 34 L77 27",GOLD,2.4)+line("M34 62 V72 M42 63 V73 M54 63 V73 M62 61 V71 M28 48 L20 40",GOLD,2.2)+circ(72,41,1.1,INK,INK,1)
b+=circ(116,48,9,RED2,RED,1.6)+tick(116,72,JADE,1.2)
b+=line("M146 26 V80",GREY,1)+box(166,34,22,26,BLUE2,BLUE,2,1.4)+T(177,50,"book",6,BLUE,700)+T(208,51,"key",8,GREY,700)+cross(190,72,RED,1.2)
b+=T(80,92,"its ball: finds it",7.2,JADE,700)+T(190,92,"the rest: lost",7.2,RED,700)
save("ba-dog",240,99,b)

# ba-slip：老师示范，自己写错了一个词
b=T(120,14,"the teacher's own example",8,GREY,700)
b+=box(20,26,200,20,"#ffffff",GREY,3,1.2)+T(28,39,"Q: where was it before the",7,INK,700,"start")+T(119,39,"bedroom?",7.4,JADE,700,"start")
b+=box(20,52,200,20,"#ffffff",GREY,3,1.2)+T(28,65,"A: before the",7,INK,700,"start")+T(74,65,"kitchen,",7.4,RED,700,"start")+T(106,65,"in the garden",7,INK,700,"start")
b+=T(120,88,"one word does not match",7.4,RED,700)
save("ba-slip",240,96,b)
