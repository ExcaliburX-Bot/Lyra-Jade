import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# tl-selfteach：自己试按计算器，留下有用的
b=T(120,16,"try a tool, keep what helps",8,GREY,700)
rows=[("400/1400 → 0.29","next words easier",JADE,"keep ✓"),("85/23 → 3.70","no help",RED,"drop ✗"),("QA: Steel City","next words easier",JADE,"keep ✓")]
for i,(c,r,col,v) in enumerate(rows):
    y=26+i*24
    b+=box(8,y,92,18,PAPER,BLUE,5,1.2)+T(54,y+12.5,c,7.5,INK,600)
    b+=line(f"M102 {y+9} H118",INK,1.2,arrow=True)
    b+=T(160,y+12.5,r,7.5,col,600)+T(222,y+12.5,v,8,col,700)
save("tl-selfteach",240,102,b)

# tl-weight：只看接下来 5 个词，越近越重
w=[1,.8,.6,.4,.2,0,0]
b=T(120,14,"weight of the next words",8,GREY,700)
for i,v in enumerate(w):
    x=22+i*30; h=v*52
    b+=box(x,72-h,20,max(h,0.5),JADE2 if v else WARM,JADE,3,1.1)+T(x+10,84,f"+{i}" if i else "call",7,INK,600)
    if v: b+=T(x+10,68-h,f"{v:g}",7,JADE,700)
b+=line("M12 72 H228",GREY,1,arrow=False)+T(196,46,"0 after 5 words",7,RED,700)
save("tl-weight",240,94,b)

# tl-filter：翻书之后空格变好猜了吗
b=T(120,14,"Pittsburgh is also known as ___",8,INK,700)
b+=box(8,26,104,58,PAPER,JADE,6,1.4)+T(60,40,"look up: nickname?",7.5,JADE,700)+T(60,54,"→ Steel City",8,INK,700)
b+=T(60,68,"loss 3.0 → 1.1",7.5,INK,600)+T(60,79,"keep ✓",8,JADE,700)
b+=box(128,26,104,58,PAPER,RED,6,1.4)+T(180,40,"look up: country?",7.5,RED,700)+T(180,54,"→ United States",8,INK,700)
b+=T(180,68,"loss 3.1 → 3.1",7.5,INK,600)+T(180,79,"drop ✗",8,RED,700)
save("tl-filter",240,92,b)

# tl-hand：门槛放低，举手的人多了
b=T(60,14,"only if sure (k=1)",7.5,RED,700)+T(180,14,"if a bit curious (k=10)",7.5,JADE,700)
for i in range(5):
    x=16+i*20
    b+=person(x,58,0.8)
    if i==2: b+=line(f"M{x+5} 46 V30",INK,1.4,arrow=False)
for i in range(5):
    x=136+i*20
    b+=person(x,58,0.8)
    if i!=3: b+=line(f"M{x+5} 46 V30",JADE,1.4,arrow=False)
b+=line("M120 22 V84",GREY,1,dash="3 3",arrow=False)
save("tl-hand",240,90,b)

# tl-grow：会列式子，计算器才有用
b=T(120,14,"tool use appears with size",8,GREY,700)
sizes=[("124M",10,12),("355M",14,16),("775M",18,34),("1.6B",24,44),("6B",30,56)]
for i,(n,a,t) in enumerate(sizes):
    x=20+i*44
    b+=box(x,84-a,14,a,WARM,GREY,2,1)+box(x+16,84-t,14,t,JADE2,JADE,2,1)+T(x+15,96,n,7,INK,600)
b+=box(150,20,10,8,WARM,GREY,2,1)+T(164,27,"no tool",7,INK,600,"start")+box(150,32,10,8,JADE2,JADE,2,1)+T(164,39,"with tool",7,INK,600,"start")
b+=line("M12 84 H230",GREY,1,arrow=False)
save("tl-grow",240,102,b)

# tl-onecall：一次只能打一个电话
b=box(10,34,60,30,PAPER,BLUE,6,1.4)+T(40,47,"writer",8,BLUE,700)+T(40,58,"1 call only",7,INK,600)
b+=box(150,10,80,20,PAPER,JADE,5,1.2)+T(190,24,"Calendar → 2023",7.5,JADE,700)
b+=box(150,68,80,20,PAPER,GREY,5,1.2,dash="3 3")+T(190,82,"QA: team in 2023?",7.5,GREY,700)
b+=line("M72 44 L146 22",JADE,1.4,arrow=True)
b+=line("M190 32 V64",RED,1.3,dash="3 3",arrow=True)+T(184,52,"no chaining ✗",7.5,RED,700,"end")
save("tl-onecall",240,96,b)
