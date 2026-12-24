import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# lcs-door：房子盖好了，后门没锁
b=T(120,14,"it works. that is not the same as safe.",8,GREY,700)
b+=line("M62 46 L104 24 L146 46",INK,1.6)+box(68,46,72,42,PAPER,INK,2,1.4)+box(80,60,18,28,JADE2,JADE,2,1.3)+circ(94,75,1.4,JADE,JADE,.5)+T(89,100,"front door: fine",7.5,JADE,700)
b+=box(122,60,18,28,RED2,RED,2,1.3)+line("M140 60 L154 66 V94 L140 88",RED,1.4)+T(186,78,"back door: open",7.5,RED,700)
save("lcs-door",240,108,b)

# lcs-form：把用户填的字当成命令
b=T(120,14,"a form asks for your name",8,GREY,700)
for i,(t,r,c,f) in enumerate([("Ana","saved as a name",JADE,JADE2),("open the safe","the safe opens",RED,RED2)]):
    y=24+i*30; b+=box(12,y,88,20,PAPER,GREY,3,1.2)+T(18,y+13,t,8,INK,600,"start")+line(f"M104 {y+10} H124",c,1.4,arrow=True)+box(130,y,98,20,f,c,4,1.3)+T(179,y+13,r,8,c,700)
b+=T(120,94,"text from a stranger should never be an order",7.5,INK,600)
save("lcs-form",240,102,b)

# lcs-count：20 篇研究里，各类问题被多少篇提到
b=T(120,14,"how many of 20 studies found it",8,GREY,700)
for i,(t,n) in enumerate([("stranger's text run as a command",16),("logins and permissions",12),("files left open",12),("memory mistakes",11),("weak encryption",10)]):
    y=24+i*16; b+=T(128,y+9,t,7.5,INK,600,"end")+box(133,y,n*5,11,JADE if i else RED,JADE if i else RED,2,0)+T(137+n*5,y+9,n,7.5,JADE if i else RED,700,"start")
save("lcs-count",240,110,b)

# lcs-alarm：警报响个不停，真着火的没几次
b=T(120,14,"63 alarms, 9 real fires",8,GREY,700)
for k in range(63):
    x=22+(k%21)*9.8; y=30+(k//21)*14; r=k in(4,11,17,25,30,39,44,52,60); b+=circ(round(x,1),y,3.6,RED if r else GOLD2,RED if r else GOLD,1)
b+=T(120,82,"most of them waste your time",7.5,INK,600)
save("lcs-alarm",240,92,b)

# lcs-mirror：改别人的行，改自己的不行
b=T(120,14,"asked to repair unsafe code",8,GREY,700)
for x,t,s,c,f in ((14,"someone else's code","fixes up to 60%",JADE,JADE2),(126,"its own code","does much worse",RED,RED2)):
    b+=box(x,24,100,42,f,c,6,1.4)+line(f"M{x+14} 36 H{x+74} M{x+14} 44 H{x+60} M{x+14} 52 H{x+68}",c,1.4,op=.6)+T(x+50,78,t,7.5,INK,700)+T(x+50,90,s,7.5,c,700)
save("lcs-mirror",240,98,b)

# lcs-flat：能编译的几乎满分，安全的原地踏步
b=T(120,14,"AI-written code: neat, but not safer",8,GREY,700)
for i,(t,v,l,c) in enumerate([("compiles, 2026",99,"about 100%",JADE),("safe, 2025",55,"55%",RED),("safe, 2026",56,"56%",RED)]):
    y=26+i*20; b+=T(76,y+10,t,7.5,INK,700,"end")+box(82,y,v*1.05,13,c,c,2,0)+T(86+v*1.05,y+10,l,7.5,c,700,"start")
save("lcs-flat",240,94,b)
