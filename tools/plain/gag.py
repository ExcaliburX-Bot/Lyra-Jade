import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# gag-diary：日记、感悟、计划
b=box(14,24,212,24,PAPER,GREY,5,1.3)+T(24,40,"diary: made coffee · met Sam · …",7.5,INK,600,"start")
b+=box(14,62,100,24,PAPER,BLUE,5,1.4)+T(64,77,"what it means",8,BLUE,700)+box(126,62,100,24,PAPER,JADE,5,1.4)+T(176,77,"today's plan",8,JADE,700)
b+=line("M64 49 V60",INK,1.1,arrow=True)+line("M176 49 V60",INK,1.1,arrow=True)
b+=T(120,16,"everything starts from the diary",8,GREY,700)+T(120,104,"both are written back into it",7.5,GREY,700)
save("gag-diary",240,112,b)

# gag-score：三个分数相加
b=T(120,16,"which memory comes to mind?",8,GREY,700)
rows=[("ate toast",[.95,.1,.05]),("Sam runs for mayor",[.4,.7,.95])]
for r,(t,v) in enumerate(rows):
    y=26+r*34; b+=T(14,y+8,t,7.5,INK,700,"start"); x=14
    for k,c in zip(v,(GOLD,RED,BLUE)):
        w=k*62; b+=box(round(x,1),y+12,round(w,1),12,c,c,1,0); x+=w
    b+=T(round(x+6,1),y+22,f"{sum(v):.2f}",8,INK,700,"start")
b+=T(44,108,"recent",7.5,GOLD,700)+T(120,108,"important",7.5,RED,700)+T(196,108,"on topic",7.5,BLUE,700)
save("gag-score",240,116,b)

# gag-tree：从小事到看法
b=box(64,18,112,22,JADE2,JADE,5,1.5)+T(120,32,"Klaus loves his research",7.5,JADE,700)
for i,t in enumerate(["reads papers","asks librarian","writes daily"]):
    x=10+i*76; b+=box(x,64,68,22,PAPER,GREY,5,1.2)+T(x+34,78,t,7.5,INK,600)+line(f"M{x+34} 63 L {96+i*24} 42",INK,1.1,arrow=True)
b+=T(120,104,"small facts → one opinion",7.5,GREY,700)
save("gag-tree",240,112,b)

# gag-lunch：没有计划就吃三顿午饭
b=T(62,16,"no plan",8,RED,700)+T(178,16,"with a plan",8,JADE,700)
for i,(a,c) in enumerate([("12:00 lunch","12:00 lunch"),("12:30 lunch","1:00 library"),("1:00 lunch","3:00 walk")]):
    b+=box(14,24+i*22,96,18,RED2 if i else PAPER,RED if i else GREY,4,1.1)+T(62,36+i*22,a,7.5,INK,700)
    b+=box(130,24+i*22,96,18,JADE2,JADE,4,1.1)+T(178,36+i*22,c,7.5,INK,700)
save("gag-lunch",240,98,b)

# gag-party：派对消息
b=T(120,16,"the party, in numbers",8,GREY,700)
for i,(t,n,c) in enumerate([("in town",25,GREY),("heard of it",13,GOLD),("came",5,JADE)]):
    y=26+i*24; b+=T(66,y+12,t,7.5,INK,700,"end")
    for k in range(n): b+=circ(74+k*5.5,y+9,2.3,c,c,0)
    b+=T(78+n*5.5,y+12,n,8,c,700,"start")
b+=T(120,106,"started from one person's idea",7.5,GREY,700)
save("gag-party",240,114,b)

# gag-rank：可信度排名
b=T(120,14,"which answers feel most human?",8,GREY,700)
for i,(t,v,c) in enumerate([("full version",29.89,JADE),("no reflection",26.88,JADE2),("no plan either",25.64,JADE2),("paid people",22.95,GOLD),("no memory",21.21,RED2)]):
    y=20+i*18; b+=T(84,y+12,t,7.5,INK,700,"end")+box(90,y+3,(v-18)*9,12,c,JADE if c!=RED2 and c!=GOLD else c,2,.8)+T(95+(v-18)*9,y+12,f"{v:.2f}",7.5,INK,700,"start")
b+=T(120,120,"bars start at 18, not 0",7,GREY,600)
save("gag-rank",240,126,b)
