import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# rgs-three：三个问题
b=box(8,40,56,26,PAPER,GREY,5,1.3)+T(36,56,"question",7.5,INK,700)+box(92,40,56,26,PAPER,GREY,5,1.3)+T(120,56,"passages",7.5,INK,700)+box(176,40,56,26,PAPER,GREY,5,1.3)+T(204,56,"answer",7.5,INK,700)
b+=line("M66 53 H90",GOLD,1.8,arrow=True)+line("M150 53 H174",JADE,1.8,arrow=True)+line("M204 68 V82 H36 V69",BLUE,1.6,arrow=True)
b+=T(78,33,"on topic?",7.5,GOLD,700)+T(162,33,"made up?",7.5,JADE,700)+T(120,94,"did it answer the question?",7.5,BLUE,700)+T(120,14,"three checks, no answer key",8,GREY,700)
save("rgs-three",240,104,b)

# rgs-split：拆成一句句核对
b=T(120,14,"check it one claim at a time",8,GREY,700)
for i,(t,o) in enumerate([("founded in 1998",1),("in Portland",1),("has 40 shops",1),("sold in 2021",0)]):
    y=22+i*20; c=JADE if o else RED; b+=box(14,y,104,17,JADE2 if o else RED2,c,4,1.1)+T(66,y+12,t,7.5,INK,700)+T(128,y+12,"in the source" if o else "nowhere to be found",7.5,c,700,"start")
b+=T(120,114,"3 of 4 hold up: 0.75",8,INK,700)
save("rgs-split",240,122,b)

# rgs-reverse：看答案猜问题
b=T(120,14,"can you guess the question back?",8,GREY,700)
for i,(a,q,c,f) in enumerate([("\"By 5 pm on Friday.\"","When is it due?",JADE,JADE2),("\"Deadlines matter.\"","Why care? ...",RED,RED2)]):
    y=24+i*32; b+=box(8,y,102,22,PAPER,GREY,5,1.2)+T(59,y+14,a,7.5,INK,700)+line(f"M113 {y+11} H127",INK,1.1,arrow=True)+box(131,y,101,22,f,c,5,1.3)+T(181,y+14,q,7.5,c,700)
b+=T(120,100,"real question: when is it due?",7.5,GREY,700)
save("rgs-reverse",240,108,b)

# rgs-noise：十句里两句有用
b=T(120,14,"10 sentences fetched, 2 useful",8,GREY,700)
for i in range(10):
    on=i in(2,6); x=34+(i%5)*36; y=26+(i//5)*26; b+=box(x,y,30,18,JADE2 if on else PAPER,JADE if on else GREY,3,1.6 if on else .9)+line(f"M{x+6} {y+7} H{x+24} M{x+6} {y+12} H{x+18}",JADE if on else GREY,1.1)
b+=T(120,92,"score: 2 out of 10 = 0.2",8,INK,700)
save("rgs-noise",240,100,b)

# rgs-copy：抄得很准，但原文是错的
b=box(12,28,92,32,RED2,RED,5,1.4)+T(58,42,"old price list:",7.5,INK,600)+T(58,54,"$5",9,RED,700)+line("M107 44 H131",INK,1.3,arrow=True)+box(135,28,92,32,PAPER,GREY,5,1.4)+T(181,42,"AI's answer:",7.5,INK,600)+T(181,54,"$5",9,INK,700)
b+=T(120,16,"copied perfectly from a wrong page",8,GREY,700)+T(66,80,"faithful: yes",8,JADE,700)+T(176,80,"correct: no ($8 now)",8,RED,700)
save("rgs-copy",240,92,b)

# rgs-agree：和真人一致的比例
b=T(120,14,"agrees with people on which is better",8,GREY,700)
for i,(t,r,g) in enumerate([("made up?",95,54),("on point?",78,40),("no filler?",70,52)]):
    y=24+i*28; b+=T(62,y+15,t,7.5,INK,700,"end")+box(68,y,r*1.4,11,JADE,JADE,2,0)+T(73+r*1.4,y+9,r,7.5,JADE,700,"start")+box(68,y+12,g*1.4,11,GOLD,GOLD,2,0)+T(max(73+g*1.4,142),y+21,g,7.5,GOLD,700,"start")
b+=line("M138 20 V106",RED,1)+T(138,116,"coin flip",7,RED,700)+T(40,116,"green: Ragas",7,JADE,700)+T(200,116,"gold: just asking",7,GOLD,700)
save("rgs-agree",240,122,b)
