import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# sp-paper：用想的，和写在纸上
b=T(120,14,"in your head, or on paper",8,GREY,700)
b+=person(46,42,1,GOLD2)+T(92,42,"29 + 57 = 76",8,INK,700)+cross(92,58,RED,1)+T(66,86,"in one go",7.2,RED,700)
b+=line("M124 24 V90",GREY,1)+box(142,26,76,44,"#ffffff",JADE,2,1.4)+T(180,38,"9 + 7 = 16",7.2,INK,700)+T(180,49,"2 + 5 + 1 = 8",7.2,INK,700)+T(180,63,"86",9,JADE,700)+T(180,86,"step by step",7.2,JADE,700)
save("sp-paper",240,94,b)

# sp-carry：进位写下来，才不会忘
b=T(120,14,"write down the 1 you carry",8,GREY,700)
for x,t in ((104,"2"),(128,"9")): b+=T(x,48,t,13,INK,700)
for x,t in ((104,"5"),(128,"7")): b+=T(x,66,t,13,INK,700)
b+=T(84,66,"+",12,INK,700)+line("M78 71 H140",INK,1.6)+T(104,87,"8",13,JADE,700)+T(128,87,"6",13,JADE,700)
b+=circ(104,28,7,RED2,RED,1.4)+T(104,31,"1",8.4,RED,700)+T(150,31,"do not lose this one",7,RED,700,"start")
save("sp-carry",240,96,b)

# sp-trace：每走一步，写一次现在的样子
b=T(120,14,"after every step, write what you have",8,GREY,700)
for i,(st,v,c,f) in enumerate((("start","P H P",GREY,"#ffffff"),("drop the first P","H P",GOLD,GOLD2),("drop the last P","H",JADE,JADE2))):
    x=14+i*74; b+=box(x,30,64,24,f,c,3,1.4)+T(x+32,46,v,9.6,INK,700)+T(x+32,68,st,6.8,c if i else GREY,700)
    if i<2: b+=line(f"M{x+65} 42 H{x+73}",GREY,1.4,arrow=True)
save("sp-trace",240,77,b)

# sp-more：练得少，打草稿反而差；练得多，才赢
b=T(120,14,"tasks solved, out of 100",8,GREY,700)
for g,(t,a,bb) in enumerate((("few examples",10.3,5.1),("many examples",5.1,17.3))):
    y=24+g*36; b+=T(70,y+15,t,7.2,INK,700,"end")
    b+=box(78,y,a*6,11,GOLD2,GOLD,1.5,1.2)+T(83+a*6,y+9,f"{a}  just the answer",6.8,GOLD,700,"start")
    b+=box(78,y+14,bb*6,11,JADE2,JADE,1.5,1.2)+T(83+bb*6,y+23,f"{bb}  with paper" if bb<10 else str(bb)+"  paper",6.8,JADE,700,"start")
save("sp-more",240,96,b)

# sp-away：学会打草稿以后，把纸拿走
b=T(120,14,"take the paper away",8,GREY,700)
b+=person(40,42,1,GOLD2)+box(60,32,34,26,"#ffffff",JADE,2,1.4)+line("M65 39 H89 M65 45 H84 M65 51 H87",JADE,1.2)+tick(110,45,JADE,1.1)+T(66,86,"with paper",7.2,JADE,700)
b+=line("M124 24 V90",GREY,1)+person(156,42,1,GOLD2)+'<rect x="176" y="32" width="34" height="26" rx="2" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="3 3"/>'%GREY+cross(224,45,RED,1)+T(184,86,"back to guessing",7.2,RED,700)
save("sp-away",240,94,b)

# sp-coach：答对有奖，草稿越短奖越多
b=T(120,14,"an idea they left for later",8,GREY,700)
for i,(t,c,f) in enumerate((("think",GREY,"#ffffff"),("answer",GREY,"#ffffff"),("right? a prize",JADE,JADE2))):
    x=16+i*74; b+=box(x,30,60,22,f,c,3,1.4)+T(x+30,44.5,t,7.4,INK,700)
    if i<2: b+=line(f"M{x+61} 41 H{x+73}",GREY,1.4,arrow=True)
b+=line("M194 54 V64 H46 V54",JADE,1.4,arrow=True)+T(120,76,"try again, keep what worked",7,JADE,700)
save("sp-coach",240,85,b)
