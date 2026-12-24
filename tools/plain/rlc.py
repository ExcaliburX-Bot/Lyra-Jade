import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# rlc-two：两种办法
b=T(62,16,"read it all",8,BLUE,700)+T(178,16,"search first",8,JADE,700)
for i in range(4): b+=box(18+i*23,26,19,28,PAPER,BLUE,2,1.3)+"".join(line(f"M{21+i*23} {33+k*6} H{34+i*23}",GREY,1.1) for k in range(3))
for i in range(4):
    on=i==2; b+=box(134+i*23,26,19,28,JADE2 if on else PAPER,JADE if on else GREY,2,1.6 if on else .9)
b+=T(62,72,"better answers",7.5,INK,700)+T(178,72,"much cheaper",7.5,INK,700)+T(120,92,"which one should you use?",7.5,GREY,700)
save("rlc-two",240,100,b)

# rlc-same：多数题答案一样
b=T(120,16,"out of 100 questions",8,GREY,700)+box(20,28,126,24,JADE2,JADE,3,1.4)+T(83,43,"63 same answer",8.5,JADE,700)+box(146,28,74,24,RED2,RED,3,1.2)+T(183,43,"37 differ",8.5,RED,700)
b+=T(120,74,"for the 63, the cheap way was enough",7.5,GREY,700)
save("rlc-same",240,84,b)

# rlc-route：先查，答不了再读全文
b=box(6,34,62,28,PAPER,JADE,5,1.5)+T(37,46,"try with",7.5,JADE,700)+T(37,57,"5 snippets",7.5,JADE,700)
b+=line("M70 48 H84",INK,1.1,arrow=True)+box(87,34,58,28,PAPER,GOLD,5,1.5)+T(116,46,"enough to",7.5,GOLD,700)+T(116,57,"answer?",7.5,GOLD,700)
b+=line("M146 42 L 166 28",INK,1.1,arrow=True)+line("M146 54 L 166 70",INK,1.1,arrow=True)
b+=box(169,14,64,24,JADE2,JADE,5,1.4)+T(201,29,"yes: done",7.5,JADE,700)+box(169,60,64,24,PAPER,BLUE,5,1.4)+T(201,75,"no: read all",7.5,BLUE,700)
b+=T(80,98,"most stop at the first step",7.5,GREY,700)
save("rlc-route",240,106,b)

# rlc-cost：花多少
b=T(120,14,"reading needed (read it all = 100)",8,GREY,700)
for i,(t,v,c) in enumerate([("read it all",100,BLUE),("search, then decide",38.6,GOLD),("search only",17,JADE)]):
    y=22+i*22; b+=T(94,y+13,t,7.5,INK,700,"end")+box(100,y+2,round(v*1.08,1),15,c,c,2,0)+T(round(105+v*1.08,1),y+13,f"{v:g}",7.5,INK,700,"start")
save("rlc-cost",240,96,b)

# rlc-steps：要拐弯的问题
b=T(120,16,"\"Where was the singer of song X born?\"",7.5,GREY,700)
b+=box(12,28,64,24,JADE2,JADE,5,1.4)+T(44,43,"song X",7.5,JADE,700)+line("M78 40 H90",INK,1.1,arrow=True)+box(93,28,54,24,PAPER,GOLD,5,1.5)+T(120,43,"singer ?",7.5,GOLD,700)+line("M149 40 H161",INK,1.1,arrow=True)+box(164,28,64,24,RED2,RED,5,1.4)+T(196,43,"birthplace",7.5,RED,700)
b+=T(44,68,"easy to find",7.5,JADE,700)+T(196,68,"never searched",7.5,RED,700)+T(120,88,"one search can't take two steps",7.5,GREY,700)
save("rlc-steps",240,96,b)

# rlc-word：换个问法
b=T(120,14,"same hidden number, two questions",8,GREY,700)
for g,(q,r,l) in enumerate([("\"the passkey\"",80.34,65.25),("\"special token\"",4.58,69.32)]):
    y=22+g*38; b+=T(76,y+19,q,7.5,INK,700,"end")
    b+=box(82,y,round(r*1.4,1),13,JADE,JADE,2,0)+T(round(87+r*1.4,1),y+10,f"{r:.0f}",7.5,JADE,700,"start")
    b+=box(82,y+15,round(l*1.4,1),13,BLUE,BLUE,2,0)+T(round(87+l*1.4,1),y+25,f"{l:.0f}",7.5,BLUE,700,"start")
b+=T(78,108,"green: search",7.5,JADE,700)+T(166,108,"blue: read it all",7.5,BLUE,700)
save("rlc-word",240,116,b)
