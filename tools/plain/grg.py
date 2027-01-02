import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# grg-forest：一棵树还是整片森林
b=T(62,16,"one tree",8,JADE,700)+T(178,16,"the whole forest",8,BLUE,700)
def tree(x,y,s,c): return line(f"M{x} {y} V{y+7*s}",GREY,1.4)+circ(x,y-3*s,5*s,c,c,0)
b+=tree(62,46,1.9,JADE)
for i in range(7): b+=tree(136+i*14,44+(i%2)*8,1,BLUE)
b+=T(62,78,"\"when was it signed?\"",7,INK,600)+T(178,78,"\"what are the themes?\"",7,INK,600)+T(120,98,"search finds trees, not forests",7.5,GREY,700)
save("grg-forest",240,106,b)

# grg-cards：人名卡片和连线
b=box(10,24,82,54,PAPER,GREY,5,1.3)+T(51,40,"NeoChip was",7,INK,600)+T(51,52,"bought by",7,INK,600)+T(51,64,"Quantum in 2016",7,INK,600)
b+=line("M96 51 H110",INK,1.2,arrow=True)+box(114,40,48,22,JADE2,JADE,10,1.5)+T(138,54,"NeoChip",7.5,JADE,700)+box(184,40,50,22,PAPER,BLUE,10,1.5)+T(209,54,"Quantum",7.5,BLUE,700)+line("M163 51 H183",GOLD,1.8)+T(173,34,"owned",7,GOLD,700)
b+=T(120,96,"text becomes names and links",7.5,GREY,700)+T(120,14,"step 1: draw who is linked to whom",8,GREY,700)
save("grg-cards",240,104,b)

# grg-group：分成几堆，每堆写摘要
b=T(120,14,"step 2: find groups, sum up each",8,GREY,700)
for cx,c,f,n in [(46,JADE,JADE2,"health"),(120,GOLD,PAPER,"sports"),(194,BLUE,PAPER,"tech")]:
    pts=[(cx-16,34),(cx+14,30),(cx,48),(cx-18,56),(cx+18,54)]
    for a,d in [(0,1),(0,2),(1,2),(2,3),(2,4),(1,4)]: b+=line(f"M{pts[a][0]} {pts[a][1]} L {pts[d][0]} {pts[d][1]}",c,1)
    for x,y in pts: b+=circ(x,y,3.4,c,c,0)
    b+=box(cx-32,70,64,18,f,c,4,1.2)+T(cx,82,n+" note",7.5,c,700)
b+=line("M66 44 L 100 46",GREY,.8)+line("M140 46 L 174 44",GREY,.8)
save("grg-group",240,98,b)

# grg-reduce：先各自答，再合并
b=T(120,14,"step 3: each group answers, then merge",8,GREY,700)
for i,(t,s,c) in enumerate([("health note","score 90",JADE),("sports note","score 0",RED),("tech note","score 60",BLUE)]):
    y=24+i*24; b+=box(8,y,104,19,PAPER,c,4,1.2)+T(16,y+13,t,7.5,INK,700,"start")+T(106,y+13,s,7,c,700,"end")
    b+=line(f"M114 {y+10} L 146 {48+i*5-1}",c if i!=1 else GREY,1.1,arrow=(i!=1)) if i!=1 else line("M116 53 L 124 61 M124 53 L 116 61",RED,1.6)
b+=box(150,36,82,34,JADE2,JADE,5,1.5)+T(191,57,"final answer",8,JADE,700)
save("grg-reduce",240,102,b)

# grg-cost：回答一个问题要读多少
b=T(120,14,"batches to read for one question",8,GREY,700)
for i,(t,v,c) in enumerate([("all source text",127,RED),("top-level notes",4,JADE),("plain search",1,GREY)]):
    y=22+i*22; b+=T(82,y+13,t,7.5,INK,700,"end")+box(88,y+2,round(max(v,1)*1,1),15,c,c,1,0)+T(93+max(v,1),y+13,v,7.5,INK,700,"start")
b+=T(120,102,"but making the notes took hours first",7.5,GREY,700)
save("grg-cost",240,110,b)

# grg-judge：评委偏爱先出场的
b=T(120,14,"same two answers, order swapped",8,GREY,700)
for r,(a,d) in enumerate([("A","B"),("B","A")]):
    y=24+r*32; b+=box(20,y,44,22,JADE2,JADE,5,1.6)+T(42,y+15,a,10,JADE,700)+box(74,y,44,22,PAPER,GREY,5,1.1)+T(96,y+15,d,10,INK,700)+line(f"M124 {y+11} H140",INK,1.1,arrow=True)+T(146,y+15,f"judge likes {a}",8,INK,700,"start")
b+=T(120,102,"it may just like whoever goes first",7.5,GREY,700)
save("grg-judge",240,110,b)
