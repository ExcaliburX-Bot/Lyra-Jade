import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# sam-prompt：指哪抠哪
b=T(120,12,"point, box or words in → a mask out",8,GREY,700)
b+=box(10,24,70,60,PAPER,GREY,6,1)
b+=f"<path d='M28 70 Q 30 40 45 38 Q 62 36 64 70 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.2'/>"
b+=circ(45,54,3.5,GOLD,INK,1)
b+=T(45,94,"click a point",7,INK,700)
b+=line("M84 54 H104",INK,1.2,arrow=True)
b+=box(106,36,40,36,BLUE2,BLUE,8,1.4)+T(126,57,"SAM",8.5,BLUE,700)
b+=line("M148 54 H166",INK,1.2,arrow=True)
b+=box(168,24,64,60,PAPER,GREY,6,1)
b+=f"<path d='M184 70 Q 186 40 201 38 Q 218 36 220 70 Z' fill='{JADE}' stroke='{JADE}' stroke-width='1.2'/>"
b+=T(200,94,"the object's mask",7,JADE,700)
save("sam-prompt",240,102,b)

# sam-ambig：一个点，三种答案
b=T(120,12,"one click, three valid answers",8,GREY,700)
labs=["subpart","part","whole"]
for i in range(3):
    x=10+i*78
    b+=box(x,22,70,64,PAPER,GREY,6,1)
    cx=x+35
    # person: head + body
    hl = JADE if i==2 else PAPER
    b+=circ(cx,36,7,JADE2 if i==2 else PAPER,INK,1)
    b+=box(cx-14,44,28,32,JADE2 if i>=1 else PAPER,INK,4,1)
    b+=box(cx-6,52,12,8,JADE if i>=0 else PAPER,INK,1,0.8)
    b+=circ(cx,56,2.2,GOLD,INK,0.8)
    b+=T(cx,96,labs[i],7.5,JADE,700)
b+=T(120,108,"pocket / shirt / person",7,GREY,700)
save("sam-ambig",240,114,b)

# sam-arch：重编码一次，轻解码多次
b=T(120,12,"heavy encoder once, light decoder per click",8,GREY,700)
b+=box(8,30,60,46,BLUE2,BLUE,8,1.4)+T(38,49,"image",7.5,BLUE,700)+T(38,61,"encoder",7.5,BLUE,700)+T(38,88,"once / image",7,BLUE,700)
b+=line("M68 53 H86",INK,1.2,arrow=True)
b+=box(88,40,34,26,PAPER,BLUE,4,1)+T(105,56,"64×64",6.5,BLUE,700)
for i,y in enumerate([28,53,78]):
    b+=line(f"M122 53 L146 {y}",GREY,1,arrow=True)
    b+=box(148,y-9,46,18,GOLD2,GOLD,4,1)+T(171,y+3,"decoder",6.5,GOLD,700)
    b+=line(f"M194 {y} H206",GREY,1,arrow=True)+box(208,y-7,22,14,JADE2,JADE,2,1)
b+=T(171,100,"~50 ms each, in a browser",7,GOLD,700)
save("sam-arch",240,106,b)

# sam-engine：数据引擎三阶段
b=T(120,12,"the data engine: model and data improve each other",8,GREY,700)
st=[("1  assisted","manual","4.3M masks",BLUE),("2  semi-","automatic","+5.9M masks",GOLD),("3  fully","automatic","1.1B masks",JADE)]
for i,(a,c,d,col) in enumerate(st):
    x=8+i*78
    b+=box(x,26,70,46,PAPER,col,8,1.4)+T(x+35,42,a,7.5,col,700)+T(x+35,53,c,7.5,col,700)+T(x+35,66,d,7,INK,600)
    if i<2: b+=line(f"M{x+70} 49 H{x+78}",INK,1.2,arrow=True)
b+=line("M200 74 C 200 96, 40 96, 40 74",GREY,1,dash="3 3",arrow=True)
b+=T(120,102,"retrain SAM on new masks, then annotate again",7,GREY,700)
save("sam-engine",240,108,b)

# sam-grid：网格撒点
b=T(120,12,"fully automatic: sprinkle a grid of points",8,GREY,700)
b+=box(10,22,84,74,PAPER,GREY,4,1)
for r in range(8):
    for c in range(9): b+=circ(16+c*9,28+r*9.3,1.4,GOLD,GOLD,0.4)
b+=T(52,106,"32×32 points (full image)",6.5,INK,700)
for k,(x,n) in enumerate([(110,2),(172,4)]):
    b+=box(x,22,56,56,PAPER,GREY,4,1)
    s=56/n
    for i in range(1,n): b+=line(f"M{x+i*s} 22 V78",GREY,0.6,dash="2 2")+line(f"M{x} {22+i*s} H{x+56}",GREY,0.6,dash="2 2")
    b+=T(x+28,90,f"{n}×{n} zoomed crops",6.5,INK,700)
b+=T(166,104,"keep confident, stable, unique masks",6.5,JADE,700)
save("sam-grid",240,112,b)

# sam-compose：当零件装进大系统
b=T(120,12,"SAM as a part of a bigger system",8,GREY,700)
b+=box(8,34,62,40,PAPER,BLUE,6,1.2)+T(39,51,"object",7.5,BLUE,700)+T(39,62,"detector",7.5,BLUE,700)
b+=line("M70 54 H92",INK,1.2,arrow=True)+box(94,40,30,28,PAPER,GOLD,1,1.4,dash="3 2")+T(109,82,"box",7,GOLD,700)
b+=line("M124 54 H142",INK,1.2,arrow=True)+box(144,36,38,36,BLUE2,BLUE,8,1.4)+T(163,57,"SAM",8,BLUE,700)
b+=line("M182 54 H198",INK,1.2,arrow=True)
b+=f"<path d='M202 70 Q 204 42 216 40 Q 230 40 232 70 Z' fill='{JADE}'/>"
b+=T(120,98,"detector says where, SAM draws the exact outline",7,JADE,700)
save("sam-compose",240,104,b)

# sam-bias：学会了评分习惯
b=T(120,12,"a model trained on COCO also learns COCO's habits",8,GREY,700)
b+=box(10,26,100,56,PAPER,GREY,6,1)+T(60,40,"COCO-style mask",7.5,INK,700)
b+=f"<path d='M30 74 L36 52 L58 46 L84 50 L90 74 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.2'/>"
b+=box(130,26,100,56,PAPER,GREY,6,1)+T(180,40,"careful outline",7.5,INK,700)
b+=f"<path d='M150 74 Q 152 50 170 47 Q 190 44 200 56 Q 212 66 208 74 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.2'/>"
b+=T(60,96,"higher AP vs COCO labels",7,GOLD,700)+T(180,96,"higher human rating",7,JADE,700)
save("sam-bias",240,104,b)
