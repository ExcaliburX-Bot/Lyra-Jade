import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# swb-road：场地考 vs 真实上路
b=T(60,14,"practice course",8,GREY,700)+T(180,14,"real road",8,JADE,700)
b+=box(14,24,92,60,PAPER,GREY,6,1.2)+box(34,52,30,20,WARM,GREY,3,1,dash="3 3")+T(60,44,"park in the box",7.5,INK,600)
b+=box(134,24,92,60,PAPER,JADE,6,1.4)
for i,(x1,y1,x2,y2) in enumerate([(140,40,220,40),(140,58,220,58),(150,30,150,80),(200,30,200,80)]):
    b+=line(f"M{x1} {y1} L{x2} {y2}",GREY,1.2)
b+=circ(175,49,4,GOLD2,GOLD,1.2)+circ(150,70,3,BLUE2,BLUE,1)+circ(205,32,3,RED2,RED,1)+T(180,96,"traffic, detours, maps",7.5,INK,600)
b+=line("M120 20 V96",GREY,1,dash="3 3")
save("swb-road",240,102,b)

# swb-ticket：工单加验收单
b=box(10,22,66,58,PAPER,BLUE,6,1.4)+T(43,36,"issue",8,BLUE,700)+T(43,52,"“tap leaks”",7.5,INK,600)
b+=line("M78 50 H96",INK,1.2,arrow=True)+box(98,22,60,58,PAPER,GOLD,6,1.4)+T(128,36,"fix (PR)",8,GOLD,700)+T(128,52,"gold patch",7.5,INK,600)
b+=line("M160 50 H174",INK,1.2,arrow=True)+box(176,22,56,58,PAPER,JADE,6,1.4)+T(204,36,"tests",8,JADE,700)
for i in range(3): b+=T(204,52+i*10,"☑ check",7,JADE,600)
b+=T(120,94,"model sees the issue + codebase only",7.5,GREY,700)
save("swb-ticket",240,100,b)

# swb-f2p：两类测试
b=T(60,14,"fail → pass",8,JADE,700)+T(180,14,"pass → pass",8,BLUE,700)
b+=box(14,24,92,56,PAPER,JADE,6,1.4)+T(60,42,"before: ✗",8,RED,700)+T(60,58,"after: ✓",8,JADE,700)+T(60,74,"bug really fixed",7,INK,600)
b+=box(134,24,92,56,PAPER,BLUE,6,1.4)+T(180,42,"before: ✓",8,JADE,700)+T(180,58,"after: ✓",8,JADE,700)+T(180,74,"nothing broken",7,INK,600)
b+=T(120,94,"both must hold",8,GREY,700)
save("swb-f2p",240,100,b)

# swb-library：按关键词找书
b=box(8,30,70,36,PAPER,BLUE,5,1.3)+T(43,44,"issue words:",7,BLUE,700)+T(43,58,"“blurry edge”",7.5,INK,600)
b+=line("M80 48 H98",INK,1.2,arrow=True)
for i in range(7):
    x=102+i*18; c=JADE if i==5 else GREY
    b+=box(x,26,14,44,PAPER,c,2,1.4 if i==5 else 1)
b+=T(102+5*18+7,82,"the file to fix",7,JADE,700)+T(150,18,"BM25 picks by word overlap",7.5,GREY,700)
b+=T(150,96,"…may not share any words",7,RED,700)
save("swb-library",240,102,b)

# swb-haystack：资料越多越迷糊
b=T(60,14,"1 page",8,JADE,700)+T(180,14,"100 pages",8,RED,700)
b+=box(36,24,48,60,PAPER,INK,3,1.2)+T(60,56,"typo",8,RED,700)
for i in range(6):
    b+=box(140+i*6,24+i*3,48,48,PAPER,GREY,3,1)
b+=T(180,96,"where is it?",7.5,RED,700)+T(60,96,"easy to spot",7.5,JADE,700)
b+=line("M120 20 V100",GREY,1,dash="3 3")
save("swb-haystack",240,104,b)

# swb-patch：批注 vs 重抄
b=T(60,14,"patch",8,JADE,700)+T(180,14,"rewrite whole file",8,RED,700)
b+=box(14,24,92,60,PAPER,JADE,6,1.4)+T(60,42,"line 684:",7.5,INK,700)+T(60,56,"− old",8,RED,700)+T(60,70,"+ new",8,JADE,700)
b+=box(134,24,92,60,PAPER,RED,6,1.4)
for i in range(4): b+=line(f"M142 {34+i*10} H{218-(i%2)*14}",GREY,1)
b+=T(180,80,"new slips creep in",7,RED,700)
b+=line("M120 20 V90",GREY,1,dash="3 3")
save("swb-patch",240,94,b)

# swb-tape：胶带 vs 换零件
b=T(60,14,"model: tape it",8,GOLD,700)+T(180,14,"human: replace the joint",8,JADE,700)
b+=line("M14 50 H106",INK,6)+box(52,42,16,16,GOLD2,GOLD,2,1.2)+T(60,78,"test passes ✓",7.5,INK,600)
b+=line("M134 50 H226",INK,6)+box(170,40,20,20,JADE2,JADE,3,1.4)+T(180,78,"passes + future-proof",7.5,JADE,700)
b+=line("M120 20 V90",GREY,1,dash="3 3")
save("swb-tape",240,94,b)

# swb-outcomes：六种结局（Claude 2 题数）
cells=[("resolved","110",JADE),("fixed, broke other","26",GOLD),("partly fixed","15",BLUE),("half-done","20",GREY),("no effect","471",GREY),("made it worse","436",RED)]
b=T(120,12,"1,078 applied patches (Claude 2)",8,GREY,700)
for i,(t,n,c) in enumerate(cells):
    x=8+(i%3)*76; y=20+(i//3)*38
    b+=box(x,y,72,32,PAPER,c,5,1.3)+T(x+36,y+13,t,7,c,700)+T(x+36,y+26,n,8.5,INK,700)
save("swb-outcomes",240,100,b)
