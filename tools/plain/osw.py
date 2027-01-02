import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# osw-loop：看屏幕、动鼠标、再看
b=T(120,16,"a real computer, not a quiz",8,GREY,700)
for i,(t,c,f) in enumerate([("look at screen",BLUE,PAPER),("move the mouse",GOLD,GOLD2 if "GOLD2" in globals() else PAPER),("screen changes",JADE,JADE2)]):
    b+=box(8+i*78,34,68,28,f,c,5,1.4)+T(42+i*78,51,t,7.5,c,700)
    if i<2: b+=line(f"M{77+i*78} 48 H{84+i*78}",INK,1.1,arrow=True)
b+=line("M198 64 V78 H42 V65",INK,1.1,arrow=True)+T(120,92,"up to 15 rounds",7.5,GREY,700)
save("osw-loop",240,102,b)

# osw-check：检查结果，不管过程
b=T(120,16,"different ways, same result",8,GREY,700)
for i,t in enumerate(["use the menu","press shortcuts","type a command"]):
    b+=box(10,26+i*24,84,18,PAPER,GREY,4,1.1)+T(52,38+i*24,t,7.5,INK,700)+line(f"M96 {35+i*24} L 128 {52+i*4}",INK,1.1,arrow=True)
b+=box(132,40,94,32,JADE2,JADE,5,1.5)+T(179,53,"is the file",7.5,JADE,700)+T(179,65,"right?",7.5,JADE,700)
save("osw-check",240,104,b)

# osw-gap：72 和 12
b=T(120,16,"out of 100 tasks",8,GREY,700)
for y,t,v,c in [(26,"people",72.36,JADE),(54,"best AI, 2024",12.24,RED)]:
    b+=T(70,y+13,t,7.5,INK,700,"end")+box(76,y,round(v*1.6,1),20,c,c,2,0)+T(round(82+v*1.6,1),y+13,f"{v:.0f}",9,c,700,"start")
save("osw-gap",240,86,b)

# osw-click：点偏了
b=T(120,16,"right plan, wrong spot",8,GREY,700)
b+=box(14,26,212,58,PAPER,GREY,5,1.3)+box(70,42,44,18,JADE2,JADE,4,1.4)+T(92,54,"Save",8,JADE,700)
b+=box(126,42,44,18,RED2,RED,4,1.1)+T(148,54,"Delete",8,RED,700)
b+=line("M122 46 L 130 54 M130 46 L 122 54",RED,1.8)+T(126,76,"clicked here",7.5,RED,700)
b+=T(120,100,"it knew it had to press Save",7.5,GREY,700)
save("osw-click",240,108,b)

# osw-window：窗口一变就乱
b=T(120,14,"same 28 tasks, screen changed",8,GREY,700)
for i,(t,v,c) in enumerate([("as before",50.79,JADE),("moved",36.5,GOLD),("messy screen",25.39,GOLD),("tiny window",15.04,RED)]):
    y=22+i*20; b+=T(76,y+11,t,7.5,INK,700,"end")+box(82,y+1,round(v*2.4,1),14,c,c,2,0)+T(round(87+v*2.4,1),y+11,f"{v:g}%",7.5,INK,700,"start")
save("osw-window",240,106,b)

# osw-swap：人和 AI 觉得难的不一样
b=T(62,16,"easy for people",8,JADE,700)+T(178,16,"easy for AI",8,BLUE,700)
for x,c,f,ts in [(10,JADE,JADE2,["center a title","erase highlights"]),(126,BLUE,PAPER,["log CPU use","kill a process"])]:
    for i,t in enumerate(ts): b+=box(x,26+i*26,104,20,f,c,4,1.3)+T(x+52,39+i*26,t,7.5,INK,700)
b+=T(120,94,"mouse work vs. typed commands",7.5,GREY,700)
save("osw-swap",240,102,b)
