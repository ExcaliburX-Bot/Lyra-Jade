import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
# gn-pass：一个字一个字传，和先听完一整句
b=T(62,14,"word by word",7.8,GOLD,700)+T(180,14,"hear it all first",7.8,JADE,700)+line("M120 18 V80",INK,1,"4 4",op=.25)
for i in range(4): b+=person(22+i*26,40,.8,GOLD2)+(line(f"M{29+i*26} 32 H{40+i*26}",GOLD,1.4,arrow=True) if i<3 else "")
b+=T(62,78,"???",10,RED,700)+person(150,38,1,JADE2)+box(166,20,62,30,"#ffffff",JADE,6,1.3)+T(197,33,"the whole",7.4,INK,700)+T(197,44,"sentence",7.4,INK,700)+T(180,78,"then speak",7.6,JADE,700)
save("gn-pass",240,88,b)
# gn-list：收房间打勾
b=person(40,38,1.1,GOLD2)+T(40,84,"all done!",7.6,GREY,700)+box(92,10,118,70,"#ffffff",INK,4,1.4)
for i,(t,ok) in enumerate((("the door",1),("the bed",0),("the desk",0))): b+=T(108,30+i*20,t,8.6,INK if ok else RED,700,"start")+box(180,20+i*20,13,13,"#ffffff",INK,2,1.2)+(tick(186,27+i*20) if ok else "")
save("gn-list",240,92,b)
# gn-chase：追上哥哥，终点还很远
b=line("M16 62 H226",INK,1.8)+person(34,28,.9,GREY and "#ffffff")+person(104,28,.9,JADE2)+person(150,28,.9,GOLD2)+line("M218 24 V62",RED,2)+box(200,16,18,11,RED2,RED,1,1.2)
b+=T(34,78,"old",7.6,GREY,700)+T(104,78,"new",7.6,JADE,700)+T(150,78,"human",7.6,GOLD,700)+T(214,78,"perfect",7.6,RED,700)
save("gn-chase",240,86,b)
