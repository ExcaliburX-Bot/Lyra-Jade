import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def book(x,y,w,h,f,c,t=""): return box(x,y,w,h,f,c,2,1.5)+line(f"M{x+4} {y+1} V{y+h-1}",c,1.1)+(T(x+w/2+2,y+h/2+2.6,t,6.8,INK,700) if t else "")

# tb-sort：老师先批几本，助手照着挑
b=T(120,14,"teacher marks a few, helper sorts the rest",8,GREY,700)
b+=person(26,46,1.1,JADE2)+book(44,28,18,22,JADE2,JADE)+tick(53,58)+book(66,28,18,22,RED2,RED)+cross(75,58)+T(48,91,"teacher",7.4,JADE,700)
b+=line("M92 42 H110",GREY,1.5,arrow=True)+person(130,46,1.1,BLUE2)+T(132,91,"helper",7.4,BLUE,700)
for i in range(9):
    good=i in(1,5); b+=book(154+(i%5)*15,28+(i//5)*22,12,17,JADE2 if good else "#ffffff",JADE if good else GREY)
b+=T(190,91,"keep the good ones",7.4,INK,700)
save("tb-sort",240,99,b)

# tb-exercise：看完课本，还要做题
b=T(120,14,"read the chapter, then do the exercises",8,GREY,700)
b+=person(28,46,1.1,BLUE2)+book(46,32,34,28,BLUE2,BLUE,"read")+T(54,91,"sort of gets it",7.4,INK,700)
b+=line("M92 48 H112",GREY,1.5,arrow=True)
b+=person(136,46,1.1,JADE2)+box(154,28,40,36,"#ffffff",JADE,3,1.5)
for i in range(3): b+=rows(167,36+i*10,21,1,GREY)+tick(160,36+i*10,JADE,.6)
b+=T(212,50,"aha!",9,JADE,700)+T(170,91,"now it can do it",7.4,JADE,700)
save("tb-exercise",240,99,b)

# tb-dice：每次抽几个词，故事才不一样
b=T(120,14,"draw random words, get a new story",8,GREY,700)
for i,(t,f,c) in enumerate((("frog",JADE2,JADE),("cake",GOLD2,GOLD),("moon",BLUE2,BLUE))): b+=box(20+i*32,30,28,16,f,c,3,1.4)+T(34+i*32,41,t,7.2,INK,700)
b+=line("M118 38 H136",GREY,1.5,arrow=True)+box(144,24,78,28,"#ffffff",JADE,3,1.5)+T(183,35,"a frog baked",7,INK,700)+T(183,45,"a moon cake",7,INK,700)
b+=T(66,70,"no words given",7.2,GREY,700)+line("M118 67 H136",GREY,1.5,arrow=True)+box(144,58,78,18,RED2,RED,3,1.4)+T(183,70,"once upon a time...",6.8,INK,700)+T(120,91,"without a nudge, it's always the same one",7.4,RED,700)
save("tb-dice",240,99,b)

# tb-similar：练过一样的，和没练过的
b=T(120,14,"seen it before, or really know it?",8,GREY,700)
b+=person(28,46,1.1,JADE2)+box(48,28,54,16,GOLD2,GOLD,3,1.4)+T(75,39,"3 + 4 apples",6.8,INK,700)+box(48,50,54,16,GOLD2,GOLD,3,1.4)+T(75,61,"3 + 4 pears",6.8,INK,700)+T(64,91,"looks familiar: easy",7.4,JADE,700)
b+=line("M120 24 V93",GREY,1,"3 3")
b+=person(148,46,1.1,RED2)+box(168,38,56,18,BLUE2,BLUE,3,1.4)+T(196,50,"share 7 by 2",7,INK,700)+T(182,91,"brand new: hmm...",7.4,RED,700)
save("tb-similar",240,99,b)

# tb-new：换一条没跑过的路，差距就没了
b=T(120,14,"on a new road, the lead is gone",8,GREY,700)
for k,(y,a,c,t) in enumerate(((38,150,96,"old road"),(66,152,148,"new road"))):
    b+=line(f"M62 {y+8} H222",GREY,1.2)+T(34,y+6,t,7.4,INK,700)
    b+=circ(62+a*.95,y,6,JADE2,JADE)+circ(62+c*.95,y+(0 if k==0 else 0),6,"none" if k else BLUE2,BLUE)
b+=T(66,91,"small one",7.4,JADE,700)+circ(36,88.5,4,JADE2,JADE)+T(160,91,"big one",7.4,BLUE,700)+circ(134,88.5,4,BLUE2,BLUE)
save("tb-new",240,99,b)

# tb-mix：果汁和水果，搭着吃
b=T(120,14,"juice is fine, but keep the fruit",8,GREY,700)
def cup(x,c,f): return line(f"M{x} 30 L{x+4} 66 H{x+22} L{x+26} 30",c,1.6)+box(x+3,42,20,23,f,c,1,.8)
b+=cup(30,GOLD,GOLD2)+T(43,80,"only juice",7.4,RED,700)+line("M92 24 V90",GREY,1,"3 3")
b+=cup(112,JADE,GOLD2)+T(150,54,"+",13,INK,700)+circ(174,50,11,RED2,RED)+line("M174 39 L178 32",JADE,1.8)+circ(200,54,9,JADE2,JADE)+line("M200 45 L203 39",JADE,1.8)+T(164,80,"juice and real fruit",7.4,JADE,700)
save("tb-mix",240,90,b)
