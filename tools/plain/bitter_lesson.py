import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# bit-maze：告诉他每个弯，和教他怎么找
b=T(120,14,"two ways to teach a maze",8,GREY,700)
b+=box(18,26,86,40,"#ffffff",GOLD,2,1.4)+T(61,43,"left, right, right,",7,INK,700)+T(61,55,"left, straight...",7,INK,700)+T(61,82,"works in one maze",7.2,GOLD,700)
b+=line("M120 24 V88",GREY,1)+box(136,26,86,40,"#ffffff",JADE,2,1.4)+T(179,43,"dead end?",7,INK,700)+T(179,55,"go back, try another",6.8,INK,700)+T(179,82,"works in any maze",7.2,JADE,700)
save("bit-maze",240,92,b)

# bit-cross：先赢后停，和先输后赢
b=T(120,14,"who is ahead?",8,GREY,700)+line("M34 22 V84 H222",GREY,1.2)
b+=line("M36 70 C70 44 100 42 218 41",GOLD,2.2)+line("M36 81 C110 80 150 66 218 27",JADE,2.2)
b+=T(90,36,"taught by hand",7,GOLD,700)+T(150,78,"simple, more computing",7,JADE,700,"start")+T(128,95,"years",7,GREY,700)
save("bit-cross",240,100,b)

# bit-two：两样会跟着长大的本事
b=T(120,14,"two skills that keep growing",8,GREY,700)
for x,t,s,c,f in ((18,"search","try many, keep the best",JADE,JADE2),(128,"learn","remember what worked",GOLD,GOLD2)):
    b+=box(x,28,94,24,f,c,3,1.4)+T(x+47,44,t,9,INK,700)+T(x+47,68,s,7,c,700)
save("bit-two",240,77,b)

# bit-map：手画的地图，和手机上的地图
b=T(120,14,"a whole summer of work",8,GREY,700)
b+=person(34,42,1,GOLD2)+box(56,30,50,32,"#ffffff",GOLD,2,1.4)+line("M61 54 L72 40 L84 50 L100 35",GOLD,1.6)+T(68,84,"drawn by hand",7.2,GOLD,700)
b+=line("M124 24 V88",GREY,1)+box(164,26,28,42,"#ffffff",JADE,4,1.6)+line("M169 58 L176 44 L181 50 L187 34",JADE,1.6)+T(178,84,"the phone does it",7.2,JADE,700)
save("bit-map",240,92,b)

# bit-watt：两种电
b=T(120,14,"power used, in watts",8,GREY,700)
b+=T(82,39,"a brain",7.2,INK,700,"end")+box(88,30,2,12,JADE2,JADE,0.5,1.2)+T(96,39,"20",7.4,JADE,700,"start")
b+=T(82,63,"computers in a car",6.8,INK,700,"end")+box(88,54,116,12,RED2,RED,1.5,1.2)+T(208,63,"2500",7.4,RED,700,"start")
save("bit-watt",240,74,b)

# bit-book：很快的机器，旁边有一本人写的本子
b=T(120,14,"inside the chess machine",8,GREY,700)
b+=box(18,28,90,30,JADE2,JADE,3,1.4)+T(63,46,"very fast search",7.4,INK,700)+T(120,47,"+",12,INK,700)
b+=box(132,28,90,30,GOLD2,GOLD,3,1.4)+T(177,41,"8,000 patterns,",7.2,INK,700)+T(177,52,"mostly set by hand",7,INK,700)+T(120,76,"the essay talks about the left side",7.2,GREY,700)
save("bit-book",240,85,b)
