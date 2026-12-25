import os as _os, sys as _sys, random
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill,stroke=INK,sw=1.3):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'/>"
def ell(x,y,rx,ry,fill=PAPER,stroke=INK,sw=1.4):
    return f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
def both(d,color,w):
    return f"<path d='{d}' fill='none' stroke='{color}' stroke-width='{w}' stroke-linecap='round' marker-start='url(#h{color[1:]})' marker-end='url(#h{color[1:]})'/>"
def noise(x,y,s,seed=3):
    r=random.Random(seed); g=box(x,y,s,s,"#ffffff",INK,3,1.4)
    for _ in range(46):
        g+=circ(round(x+3+r.random()*(s-6),1),round(y+3+r.random()*(s-6),1),1.1,r.choice([INK,GREY,JADE,GOLD,RED]),"none",0)
    return g
def house(x,y,s):
    """一张画好的小图：太阳、房子、草地"""
    k=s/36; g=f"<g transform='translate({x} {y}) scale({k})'>"+box(0,0,36,36,"#ffffff",INK,3,1.4)
    g+=path("M1.5 27 H34.5 V33 Q34.5 34.5 33 34.5 H3 Q1.5 34.5 1.5 33 Z",JADE2,JADE,.8)+circ(28,9,3.6,GOLD2,GOLD,1.2)
    g+=path("M9 28 V17 H25 V28 Z",WARM,INK,1.3)+path("M6.5 17.5 L17 9 L27.5 17.5 Z",RED2,RED,1.3)+path("M15 28 V21.5 H19.5 V28 Z",GOLD2,INK,1)
    return g+"</g>"

# sd3-road：从噪点走到图片，弯路要看很多次地图，直路只要看几次
b=T(120,14,"from noise to a picture",8,GREY,700)
b+=noise(12,41,36)+house(192,41,36)
b+="<g transform='translate(0 8)'>"+line("M52 48 C64 20 76 24 82 42 S98 70 108 48 S126 20 138 38 S158 66 168 46 S182 38 187 46",GREY,1.8,arrow=True)
for x,y in ((61,33.5),(77,32.5),(90,56),(107,50),(121,30.5),(141,43.5),(157,56),(171,42)): b+=circ(x,y,2.7,"#ffffff",GREY,1.5)
b+=line("M52 68 H187",JADE,2.4,arrow=True)
for x in (86,120,154): b+=circ(x,68,3.1,JADE2,JADE,1.6)
b+="</g>"+T(120,28,"old road: many looks at the map",7.5,GREY,700)+T(120,92,"straight road: just a few",7.5,JADE,700)
b+=T(30,89,"noise",7.5,INK,600)+T(210,89,"picture",7.5,INK,600)
save("sd3-road",240,101,b)

# sd3-piano：开头结尾容易，难的是中间，就多练中间
b=T(120,14,"practise the hard middle, not the easy ends",8,GREY,700)
b+=box(82,46,76,38,JADE2,"none",4,0)
b+=line("M22 44 C62 44 78 42 92 30 S112 21 120 21 S136 24 148 30 S178 44 218 44",JADE,2)
b+=T(120,41,"practise here",8,JADE,700)
for i in range(5): b+=line(f"M20 {52+i*6.5} H220",INK,.8,op=.55)
def note(x,y,flag=False):
    g=f"<ellipse cx='{x}' cy='{y}' rx='3.3' ry='2.5' fill='{INK}' transform='rotate(-18 {x} {y})'/>"+line(f"M{x+3} {y-1} V{y-15}",INK,1.2)
    return g+(line(f"M{x+3} {y-15} Q{x+8} {y-12} {x+6.5} {y-7}",INK,1.2) if flag else "")
for x,y in ((34,71.5),(58,65)): b+=note(x,y)
for x,y in ((184,65),(208,71.5)): b+=note(x,y)
for i,y in enumerate((75,68,78,65,71.5,61.5,74.5,68)): b+=note(89+i*8.8,y,True)
b+=T(46,97,"start: easy",7.5,GREY,600)+T(120,97,"middle: hard",7.5,RED,700)+T(196,97,"end: easy",7.5,GREY,600)
save("sd3-piano",240,104,b)

# sd3-table：从留一张字条，到坐下来商量
b=T(120,14,"from leaving a note to sitting down together",8,GREY,700)
b+=box(8,24,100,60,PAPER,GREY,5,1.2)+person(26,42,.95,GOLD2)+person(90,42,.95,JADE2)
b+=box(46,38,22,26,"#ffffff",INK,2,1.2)+line("M50 45 H64 M50 50 H64 M50 55 H59",GREY,1.3)
b+=line("M36 72 H80",GREY,1.6,arrow=True)
b+=box(118,24,114,60,PAPER,JADE,5,1.4)
b+=person(136,40,.95,GOLD2)+person(214,40,.95,JADE2)
b+=path("M148 62 H202 L206 67 H144 Z",GOLD2,INK,1.3)+line("M152 67 V79 M198 67 V79",INK,1.6)
b+=house(166,41,19)
b+=both("M150 34 H200",JADE,1.8)
b+=T(58,97,"before: one way",7.5,GREY,700)+T(175,97,"now: both ways, at every step",7.5,JADE,700)
save("sd3-table",240,104,b)

# sd3-box：箱子多隔几格，东西少磕坏
def cup(x,y,s=1.0,broken=False,fill="#ffffff"):
    g=f"<g transform='translate({x} {y}) scale({s})'>"+line("M9 -5 Q17 -6 15 1 Q13 6 8 5",INK,1.6)
    if broken: g+=path("M-10 -9 L-4 -9 L-1 -3 L3 -7 L6 -9 L10 -9 L8 9 Q0 12 -8 9 Z",fill,INK,1.5)+line("M-1 -3 L-3 2 L1 5",RED,1.3)+path("M12 9 L18 7 L16 12 Z",fill,RED,1.1)
    else: g+=path("M-10 -9 H10 L8 9 Q0 12 -8 9 Z",fill,INK,1.5)+line("M-6 -3 V3",GREY,1.1)
    return g+"</g>"
def crate(x,y,s,n,stroke):
    g=box(x,y,s,s,GOLD2,INK,3,1.6); c=s/n
    for i in range(1,n): g+=line(f"M{round(x+i*c,1)} {y} V{y+s} M{x} {round(y+i*c,1)} H{x+s}",stroke,1.3)
    return g
b=T(120,14,"more slots, less broken on arrival",8,GREY,700)
b+=crate(12,28,48,2,INK)+cup(29,44,.72)+cup(43,58,.72,fill=RED2)+cup(27,62,.6,fill=JADE2)+cup(46,40,.56,fill=BLUE2)
b+=line("M66 52 H80",GREY,1.7,arrow=True)+cup(97,52,1.0,True)
b+=crate(130,28,48,4,INK)
for i,(cx,cy,f) in enumerate(((0,0,"#ffffff"),(2,0,BLUE2),(1,1,RED2),(3,1,"#ffffff"),(0,2,JADE2),(2,2,"#ffffff"),(1,3,"#ffffff"),(3,3,RED2))): b+=cup(130+6+cx*12,28+6+cy*12,.36,fill=f)
b+=line("M184 52 H198",JADE,1.7,arrow=True)+cup(215,52,1.0)
b+=T(57,92,"4 slots: a chip is missing",7.5,RED,700)+T(178,92,"16 slots: comes out whole",7.5,JADE,700)
save("sd3-box",240,100,b)

# sd3-readers：三个读题的人，最重的那个管写字
def cake(x,y,text,color):
    g=path(f"M{x-46} {y+20} V{y} Q{x-46} {y-5} {x-41} {y-5} H{x+41} Q{x+46} {y-5} {x+46} {y} V{y+20} Z","#ffffff",INK,1.3)
    g+=line(f"M{x-46} {y+1} Q{x-40} {y+6} {x-34} {y+1} T{x-22} {y+1} T{x-10} {y+1} T{x+2} {y+1} T{x+14} {y+1} T{x+26} {y+1} T{x+38} {y+1} T{x+46} {y+1}",GOLD,1.4)
    return g+T(x,y+15.5,text,7.5,color,700)
b=T(120,14,"three readers, one of them slow and careful",8,GREY,700)
b+=person(24,46,.95,PAPER)+person(50,46,.95,PAPER)+person(86,36,1.45,GOLD2)
b+=box(97,46,17,13,"#ffffff",INK,2,1.2)+line("M100 50.5 H111 M100 54.5 H108",GREY,1.1)
b+=T(37,89,"two quick ones",7.5,INK,600)+T(90,89,"T5: careful",7.5,GOLD,700)
b+=cake(180,30,"HAPPY BIRTHDAY",JADE)+T(180,60.5,"all three",7.5,JADE,700)
b+=cake(180,70,"HAPY BRITHDAY",RED)+T(180,100.5,"without T5",7.5,RED,700)
save("sd3-readers",240,108,b)

# sd3-car：宣传册上的车，和先开卖的车，不是同一辆
def car(x,y,s,fill,stroke):
    g=f"<g transform='translate({x} {y}) scale({s})'>"
    g+=path("M-34 6 V-3 Q-34 -7 -29 -8 L-19 -9 L-10 -19 Q-8 -21 -5 -21 H10 Q14 -21 16 -18 L23 -9 L30 -7 Q34 -6 34 -2 V6 Z",fill,stroke,1.6)
    g+=path("M-14 -9 L-7 -17 H1 V-9 Z","#ffffff",stroke,1.1)+path("M5 -9 V-17 H11 L17 -9 Z","#ffffff",stroke,1.1)
    for w in (-19,19): g+=circ(w,7,6.4,INK,INK,1)+circ(w,7,2.6,"#ffffff",INK,1)
    return g+"</g>"
b=T(120,14,"same name, not the same car",8,GREY,700)
b+=path("M10 26 L62 30 L114 26 V80 L62 84 L10 80 Z","#ffffff",INK,1.4)+line("M62 30 V84",GREY,1,op=.5)
b+=car(64,65,1.0,RED2,RED)+box(15,31,30,12,GOLD2,GOLD,3,1)+T(30,39.6,"No. 1",7.5,INK,700)
b+=line("M138 76 H228",INK,1.4)+line("M146 76 V46 M220 76 V46",GREY,1.2,"3 3")
b+=car(183,67,.72,JADE2,JADE)
b+=T(62,97,"in the brochure: the 8B",7.5,RED,700)+T(183,97,"on sale first: the 2B",7.5,JADE,700)
save("sd3-car",240,104,b)
