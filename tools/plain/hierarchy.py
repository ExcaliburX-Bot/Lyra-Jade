import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
# ih-order：四层台阶
b=""
for i,(t,w,f,c) in enumerate((("the maker's rules",150,JADE2,JADE),("you",124,GOLD2,GOLD),("what the AI said",98,"#ffffff",GREY),("a web page",72,RED2,RED))):
    b+=box(20,12+i*19,w,16,f,c,3,1.2)+T(20+w/2,23.5+i*19,t,7.8,INK,700)
b+=line("M196 84 V18",JADE,2,arrow=True)+T(216,24,"first",7.8,JADE,700)+T(216,82,"last",7.8,RED,700)
save("ih-order",240,96,b)
# ih-split：三张便条合起来
b=""
for i,t in enumerate(("a poem","20 lines","in Spanish")): b+=box(18,14+i*23,70,18,GOLD2,GOLD,3,1.2)+T(53,26.5+i*23,t,8,INK,700)+line(f"M92 {23+i*23} L122 46",GREY,1.5)
b+=box(128,28,92,36,JADE2,JADE,5,1.5)+T(174,43,"one job,",8.4,INK,700)+T(174,55,"same answer",8.4,INK,700)
save("ih-split",240,92,b)
# ih-guard：连送便当的也挡住
b=box(104,14,34,60,"#ffffff",INK,3,1.6)+T(121,48,"gate",8,GREY,700)+person(86,36,1,JADE2)+person(190,36,1,GOLD2)+box(200,48,18,11,GOLD2,GOLD,2,1.2)
b+=cross(156,44,RED,1.8)+T(190,84,"just lunch!",7.8,GOLD,700)+T(74,84,"too careful",7.8,RED,700)
save("ih-guard",240,92,b)
