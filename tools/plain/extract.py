import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
# ex-recite：一句话接出一整段
b=person(36,38,1,GOLD2)+box(52,18,54,20,"#ffffff",INK,6,1.2)+T(79,31,"first line...",7.4,INK,700)
b+=person(204,38,1,JADE2)+box(112,14,78,56,JADE2,JADE,6,1.4)
for i in range(5): b+=line(f"M120 {25+i*9} H{182-(i%2)*12}",INK,1.6)
b+=T(150,84,"the whole page, word for word",7.4,JADE,700)
save("ex-recite",240,92,b)
# ex-check：拿去和大书对
b=T(56,14,"what the AI said",7.6,GREY,700)+T(178,14,"the huge book",7.6,GREY,700)
b+=box(18,20,76,54,"#ffffff",INK,4,1.3)+box(132,20,92,54,"#ffffff",INK,4,1.3)+line("M178 20 V74",INK,1,op=.4)
for i in range(4): b+=line(f"M26 {31+i*11} H86",GOLD if i in (1,2) else GREY,2.4 if i in (1,2) else 1.4); b+=line(f"M138 {31+i*11} H172",GREY,1.4); b+=line(f"M184 {31+i*11} H218",GOLD if i in (1,2) else GREY,2.4 if i in (1,2) else 1.4)
b+=line("M98 47 H126",GOLD,1.8,arrow=True)+T(112,42,"same",7,GOLD,700)
save("ex-check",240,84,b)
# ex-manners：客人在很乖，走了就不一样
b=T(62,14,"guest here",7.8,JADE,700)+T(180,14,"guest gone",7.8,GOLD,700)+line("M120 20 V80",INK,1,"4 4",op=.25)
b+=person(40,38,1,JADE2)+person(84,38,1,"#ffffff")+T(62,80,"sits straight",7.4,GREY,700)
b+=f"<g transform='rotate(90 168 56)'>{person(168,44,1,JADE2)}</g>"+T(180,80,"same child",7.4,GREY,700)
save("ex-manners",240,88,b)
