import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# dpr-two：海量段落 → 检索器挑 100 → 阅读器找答案
b=""
for i in range(18):
    x=8+(i%6)*12; y=24+(i//6)*16
    b+=f"<rect x='{x}' y='{y}' width='9' height='12' rx='1.5' fill='{GREY}' opacity='.5'/>"
b+=T(44,16,"21M passages",8,GREY,700)
b+=line("M84 48 H100",INK,1.4,arrow=True)+box(102,30,50,36,PAPER,JADE,5,1.5)+T(127,46,"retriever",7.5,JADE,700)+T(127,58,"top 100",7.5,JADE,600)
b+=line("M154 48 H170",INK,1.4,arrow=True)+box(172,30,60,36,PAPER,GOLD,5,1.5)+T(202,46,"reader",8,GOLD,700)+T(202,58,"answer",7.5,GOLD,600)
b+=T(120,90,"pick well first, then read carefully",8,INK,600)
save("dpr-two",240,100,b)

# dpr-sparse：按字找 vs 按意思找
b=box(10,22,104,56,PAPER,GREY,6,1.3)+T(62,16,"keyword index",8,GREY,700)
b+=T(62,42,"“bad guy” → ?",9,RED,700)+T(62,62,"no page found",8,GREY,600)
b+=box(126,22,104,56,PAPER,JADE,6,1.3)+T(178,16,"by meaning",8,JADE,700)
b+=T(178,42,"“bad guy” ≈ “villain”",8.5,JADE,700)+T(178,62,"→ Sauron page",8,INK,600)
save("dpr-sparse",240,90,b)

# dpr-two-tower：两个编码器，汇到同一张地图
b=box(8,20,70,26,PAPER,BLUE,5,1.5)+T(43,37,"question BERT",7.5,BLUE,700)
b+=box(8,60,70,26,PAPER,GOLD,5,1.5)+T(43,77,"passage BERT",7.5,GOLD,700)
b+=line("M80 33 L140 48",BLUE,1.4,arrow=True)+line("M80 73 L140 58",GOLD,1.4,arrow=True)
b+=f"<circle cx='186' cy='53' r='40' fill='{JADE2}' opacity='.5' stroke='{JADE}' stroke-width='1.2'/>"
b+=circ(176,46,5,BLUE)+circ(188,52,5,GOLD)+circ(208,72,4,GREY)+circ(160,70,4,GREY)
b+=T(186,104,"one meaning map",8,JADE,700)
save("dpr-two-tower",240,110,b)

# dpr-inbatch：3×3 矩阵，对角线是正例
b=T(120,14,"one batch: diagonal = match, rest = negatives",8,INK,700)
for i in range(3):
    for j in range(3):
        x=78+j*30; y=22+i*24
        c=JADE if i==j else PAPER
        b+=box(x,y,26,20,c,INK if i==j else GREY,3,1.2)+T(x+13,y+14,"✓" if i==j else "✗",10,PAPER if i==j else RED,700)
for i in range(3): b+=T(66,36+i*24,f"q{i+1}",8,INK,700)+T(91+i*30,104,f"p{i+1}",8,INK,700)
save("dpr-inbatch",240,110,b)

# dpr-hard：像但不是
opts=[("Irish Sea",JADE,"✓ answer"),("British Cycling",RED,"many same words ✗"),("random page",GREY,"easy ✗")]
b=T(120,14,"England? Ireland? body of water?",8,INK,700)
for i,(t,c,n) in enumerate(opts):
    y=24+i*24
    b+=box(16,y,100,20,PAPER,c,4,1.4)+T(66,y+14,t,8,c,700)+T(176,y+14,n,8,c,600)
save("dpr-hard",240,100,b)
