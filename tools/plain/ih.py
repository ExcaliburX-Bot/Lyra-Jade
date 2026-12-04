import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# ih-score：第 50 个词，候选很多且分散；第 500 个词，候选集中
b=T(64,20,"token 50",11,INK,700)+T(176,20,"token 500",11,JADE,700)
b+=bars(22,86,[5,6,4,7,5,6,5],w=9,gap=3,maxh=40,colors=[GREY]*7)
b+=bars(134,86,[2,3,14,3,2,1,1],w=9,gap=3,maxh=50,colors=[GREY,GREY,JADE,GREY,GREY,GREY,GREY])
b+=T(64,104,"many guesses",9,INK,600)+T(176,104,"few guesses",9,JADE,700)
b+=line("M104 60 H126",INK,1.6,arrow=True)
save("ih-score",240,116,b)

# ih-mech：卡片接龙，正面是词，下面是标签“前面是 X”
words=["Mr","Dursley","was","proud","Mr","?"]
prev=["—","Mr","Dursley","was","proud",""]
b=T(120,14,"copy: Dursley",8,JADE,700)
Y=36
for i,(w,p) in enumerate(zip(words,prev)):
    x=8+i*38; hi = i==1; cur = i==4
    b+=box(x,Y,34,24,JADE2 if hi else (GOLD2 if cur else PAPER),INK,4,1.3)+T(x+17,Y+16,w,8 if len(w)>5 else 9,INK,700)
    if p: b+=box(x,Y+28,34,16,WARM,GREY,3,1)+T(x+17,Y+39,"←"+p,6.5,INK,600)
b+=line("M65 34 C90 18 200 18 215 34",JADE,1.8,arrow=True)
b+=line("M177 84 C160 114 80 114 65 84",RED,1.8,"4 3",arrow=True)
b+=T(120,120,"find card tagged ←Mr",8,RED,700)
save("ih-mech",240,128,b)

# ih-fuzzy：英文一句，法文开头，类比补全
b=box(14,18,212,26,PAPER,INK,5,1.2)+T(40,35,"I",11)+T(90,35,"love",11,BLUE,700)+T(160,35,"cats",11,JADE,700)
b+=box(14,72,212,26,PAPER,INK,5,1.2)+T(70,89,"J’aime",11,BLUE,700)+T(160,89,"les chats",11,JADE,700)
b+=box(124,76,72,18,JADE2,JADE,4,1.2,"3 2")+T(160,89,"les chats",11,JADE,700)
b+=line("M90 48 L74 68",BLUE,1.6,"3 3")+T(64,60,"≈",12,BLUE,700)
b+=line("M160 48 L160 70",JADE,1.8,arrow=True)
b+=T(200,62,"like cats",8,JADE,700)
save("ih-fuzzy",240,110,b)

# ih-bump：训练损失曲线，窗口里多降一截
x0,y0=24,96
pts=[]
for t in range(0,201,4):
    base=60*math.exp(-t/45)+14
    bump=-10/(1+math.exp(-(t-62)/4))+0.0
    pts.append(f"{x0+t},{y0-(base+bump+8)*1.0:.1f}")
b=f"<rect x='{x0+48}' y='12' width='30' height='{y0-12}' fill='{GOLD2}' opacity='.7'/>"
b+=line(f"M{x0} {y0}H{x0+204}",INK,1.2,op=.5)+line(f"M{x0} {y0}V12",INK,1.2,op=.5)
b+="<polyline points='"+" ".join(pts)+f"' fill='none' stroke='{JADE}' stroke-width='2.4' stroke-linejoin='round'/>"
b+=T(x0+63,24,"phase",9,GOLD,700)+T(x0+63,35,"change",9,GOLD,700)
b+=T(x0+150,52,"loss",9,JADE,700)+T(x0+100,108,"training tokens →",8,INK,600)
save("ih-bump",240,116,b)

# ih-smear：这张卡上淡淡印着前一张卡的内容
b=box(26,26,64,50,PAPER,INK,5,1.4)+T(58,56,"k(j−1)",11,INK,700)+T(58,92,"previous card",8,GREY,600)
b+=box(150,26,64,50,PAPER,INK,5,1.4)+T(182,48,"k(j)",12,INK,700)
b+=f"<rect x='152' y='56' width='60' height='16' rx='3' fill='{JADE2}' opacity='.6'/>"+T(182,68,"+ faint k(j−1)",8,JADE,700)
b+=line("M94 51 H144",JADE,1.8,"4 3",arrow=True)+T(119,44,"smear",9,JADE,700)
b+=T(182,92,"this card",8,GREY,600)
save("ih-smear",240,104,b)
