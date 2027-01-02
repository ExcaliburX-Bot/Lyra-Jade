import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# mf-three：说到第三轮，做到的越来越少
b=T(120,14,"how many asks it still follows",8,GREY,700)
for i,(t,n,c,f) in enumerate((("round one",80,JADE,JADE2),("round two",69,GOLD,GOLD2),("round three",61,RED,RED2))):
    y=26+i*19; b+=T(66,y+10,t,7.2,INK,700,"end")+box(72,y,n*1.5,14,f,c,2,1.4)+T(78+n*1.5,y+10.2,str(n),8,c,700,"start")
b+=T(120,94,"score out of 100, average of 14 models",7,GREY,700)
save("mf-three",240,102,b)

# mf-shop：早上说的牛奶，晚上忘了
b=T(120,14,"three asks, three times",8,GREY,700)
for x,t,w,c,f in ((14,"morning","milk",RED,RED2),(92,"noon","eggs",JADE,JADE2),(170,"evening","bread",JADE,JADE2)):
    b+=box(x,26,56,32,f,c,3,1.4)+T(x+28,38,t,6.6,GREY,700)+T(x+28,50,w,8,INK,700)
b+=cross(42,70,RED,1.2)+tick(120,70,JADE,1.2)+tick(198,70,JADE,1.2)+T(120,92,"the first one got lost",7.4,RED,700)
save("mf-shop",240,99,b)

# mf-stay：漏掉的，自己很少补回来
b=T(120,14,"ten missed asks, next round",8,GREY,700)
for i in range(10): b+=box(24+i*19.4,28,16,22,JADE2 if i==0 else RED2,JADE if i==0 else RED,2,1.3)+(tick(32,39,JADE,1) if i==0 else cross(32+i*19.4,39,RED,.9))
b+=T(32,64,"fixed",7,JADE,700)+T(140,64,"still missed",7.4,RED,700)+T(120,82,"most models fix about one in ten",7.2,GREY,700)
save("mf-stay",240,90,b)

# mf-note：三次说的，写在一张纸条上
b=T(120,14,"put it all on one note",8,GREY,700)
for i,t in enumerate(("ask one","ask two","ask three")): b+=box(18,26+i*20,58,15,"#ffffff",GREY,3,1.2)+T(47,36.4+i*20,t,7,INK,700)+line(f"M80 {33.5+i*20} L112 {53.5+(i-1)*6}",GREY,1.4,arrow=True)
b+=box(120,24,96,60,JADE2,JADE,3,1.5)
for i,t in enumerate(("1. ask one","2. ask two","3. ask three")): b+=T(132,41+i*16,t,7.6,INK,700,"start")+tick(204,38+i*16,JADE,.9)
save("mf-note",240,94,b)

# mf-comma：只认得一种逗号的检查机
b=T(120,14,"rule: no commas",8,GREY,700)
b+=box(92,28,56,44,BLUE2,BLUE,4,1.6)+T(120,47,"checker",7.4,BLUE,700)+T(120,59,"looks for  ,",6.8,INK,700)
b+=box(16,26,54,20,"#ffffff",GREY,3,1.2)+T(43,39,"English ,",7,INK,700)+box(16,54,54,20,"#ffffff",GREY,3,1.2)+T(43,67,"Chinese ，",7,INK,700)
b+=line("M72 36 H88",GREY,1.4,arrow=True)+line("M72 64 H88",GREY,1.4,arrow=True)
b+=line("M152 36 H168",GREY,1.4,arrow=True)+line("M152 64 H168",GREY,1.4,arrow=True)+T(174,39,"caught",7.6,JADE,700,"start")+T(174,67,"slips by",7.6,RED,700,"start")
save("mf-comma",240,84,b)

# mf-quote：看门的只认得三种帽子
b=T(120,14,"rule: put it in quotation marks",8,GREY,700)
for x,t,l in ((22,'"  "',"English"),(78,"“  ”","Chinese"),(134,"「  」","Japanese")): b+=box(x,26,46,28,JADE2,JADE,3,1.4)+T(x+23,45,t,10,INK,700)+T(x+23,65,l,6.6,GREY,700)
b+=box(190,26,40,28,RED2,RED,3,1.4)+T(210,45,"«  »",10,INK,700)+T(210,65,"Russian",6.6,RED,700)
b+=T(101,82,"passes",7.6,JADE,700)+T(210,82,"fails",7.6,RED,700)
save("mf-quote",240,90,b)
