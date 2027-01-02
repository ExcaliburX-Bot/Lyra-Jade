import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lwh-dog：有规律的猜得到，没规律的只能编
b=T(62,14,"there is a pattern",7.4,JADE,700)+T(180,14,"there is no pattern",7.4,RED,700)
b+=box(14,22,98,46,"#ffffff",JADE,3,1.4)+T(63,38,"2, 4, 6, 8, ...",8.4,INK,700)+T(63,56,"10",9,JADE,700)+tick(80,53,JADE,.8)
b+=box(128,22,98,46,"#ffffff",RED,3,1.4)+T(177,38,"this dog's birthday?",7.4,INK,700)+T(177,56,"Sept 10!",9,RED,700)+T(210,56,"?",9,GREY,700)
save("lwh-dog",240,78,b)

# lwh-test：留空一定零分，猜还有机会
b=T(120,14,"a test that only counts right answers",7.8,GREY,700)
for x0,t,a,s,c,f in ((22,"leave it blank","___","0 points, for sure",GREY,"#ffffff"),(128,"take a guess","B","maybe 1 point!",GOLD,GOLD2)):
    b+=T(x0+45,30,t,7.4,INK,700)+box(x0+25,36,40,20,f,c,3,1.4)+T(x0+45,50,a,9,INK,700)+T(x0+45,70,s,7.2,c,700)
save("lwh-test",240,80,b)

# lwh-ask：再问它一次，不是查证
b=T(60,14,"ask it again",7.4,RED,700)+T(180,14,"go and look",7.4,JADE,700)
b+=box(14,22,92,22,"#ffffff",GREY,8,1.3)+T(60,36,"is it real?",7.6,INK,700)
b+=box(14,50,92,22,RED2,RED,8,1.3)+T(60,64,"yes, it is!",7.6,RED,700)
b+=box(146,24,68,48,"#ffffff",JADE,3,1.5)+line("M180 24 V72",JADE,1.3)
for i in range(4): b+=line(f"M152 {34+i*9} H174",GREY,1.3)
b+=line("M186 34 H208 M186 43 H208",GREY,1.3)+T(197,62,"not here",6.8,RED,700)
save("lwh-ask",240,84,b)
