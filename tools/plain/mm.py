import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def ell(x,y,rx,ry,fill=PAPER,stroke=INK,sw=1.4):
    return f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
def bubble(x,y,w,h,tx,ty,fill,stroke):
    """圆角气泡，尖角指向 (tx,ty)"""
    cx=max(x+8,min(x+w-8,tx))
    return box(x,y,w,h,fill,stroke,6,1.3)+f"<path d='M{cx-4} {y+h-.6} L{tx} {ty} L{cx+4} {y+h-.6}' fill='{fill}' stroke='{stroke}' stroke-width='1.3' stroke-linejoin='round'/>"+f"<path d='M{cx-3.2} {y+h-.7} H{cx+3.2}' stroke='{fill}' stroke-width='1.8' fill='none'/>"
def tick(x,y,c=JADE): return line(f"M{x-4} {y} L{x-1} {y+3.5} L{x+5} {y-4.5}",c,2.2)
def cross(x,y,c=RED): return line(f"M{x-3.6} {y-3.6} L{x+3.6} {y+3.6} M{x+3.6} {y-3.6} L{x-3.6} {y+3.6}",c,2.2)

# mm-note：没去看房，手里只有一张便条，沙发靠哪边是现编的
def room(x,y):
    g=box(x,y,72,50,"#ffffff",INK,3,1.4)+line(f"M{x} {y+37} H{x+72}",GREY,1.1)
    g+=box(x+46,y+7,18,17,BLUE2,BLUE,1.5,1.2)+line(f"M{x+55} {y+7} V{y+24} M{x+46} {y+15.5} H{x+64}",BLUE,1)
    g+=path(f"M{x+6} {y+40} V{y+24} Q{x+6} {y+20} {x+10} {y+20} H{x+32} Q{x+36} {y+20} {x+36} {y+24} V{y+40} Z",JADE2,JADE,1.4)
    g+=path(f"M{x+4} {y+42} V{y+30} H{x+10} V{y+34} H{x+32} V{y+30} H{x+38} V{y+42} Z",JADE2,JADE,1.4)
    return g
b=T(120,14,"he never saw the room, only a note",8,GREY,700)
b+=room(8,26)+line("M84 51 H98",GREY,1.7,arrow=True)
b+=path("M106 30 H138 L144 36 V72 H106 Z",GOLD2,GOLD,1.3)+T(125,45,"room",7.5,INK,600)+T(125,55,"sofa",7.5,INK,600)+T(125,65,"window",7.5,INK,600)
b+=line("M150 51 H164",GREY,1.7,arrow=True)
b+=person(192,55,.86,WARM)+bubble(166,24,66,17,192,47.5,"#ffffff",RED)+T(199,35.6,"sofa? right side!",7,RED,700)
b+=T(44,90,"sofa on the left",7.5,JADE,700)+T(125,90,"side not written",7.5,GOLD,700)+T(194,90,"made up",7.5,RED,700)
save("mm-note",240,98,b)

# mm-judges：两个人说法不一的地方，就是该细看的地方
def cat(x,y,s,open_):
    g=f"<g transform='translate({x} {y}) scale({s})'>"
    g+=path("M-12 -3 L-11 -15 L-4 -10 Q0 -11 4 -10 L11 -15 L12 -3 Q13 10 0 11 Q-13 10 -12 -3 Z",WARM,INK,1.4)
    if open_: g+=circ(-5,-1,3,GOLD,INK,1.2)+circ(5,-1,3,GOLD,INK,1.2)+circ(-5,-1,1,INK,"none",0)+circ(5,-1,1,INK,"none",0)
    else: g+=line("M-8.4 -1.6 Q-5 1.8 -1.8 -1.6 M1.8 -1.6 Q5 1.8 8.4 -1.6",GOLD,2)
    g+=path("M-1.6 3.4 H1.6 L0 5.2 Z",RED2,RED,.8)+line("M0 5.2 V7 M-7 5 H-13 M7 5 H13",INK,.9)
    return g+"</g>"
b=T(120,14,"two photos, two opinions",8,GREY,700)
b+=person(30,55,1.05,WARM)+bubble(11,25,38,17,30,47,"#ffffff",GREY)+T(30,36.6,"same",8,GREY,700)
for x,o in ((88,True),(144,False)): b+=box(x-22,26,44,46,"#ffffff",INK,3,1.4)+cat(x,51,1.25,o)
b+=person(208,55,1.0,JADE2)+bubble(181,25,52,17,208,47,"#ffffff",JADE)+T(207,36.6,"different!",8,JADE,700)
b+=T(116,88,"they disagree, so look closer: the eyes",7.5,GOLD,700)
save("mm-judges",240,96,b)

# mm-pair：两张图都答对才得一分；没看出区别，就会给同一个答案
def dog(x,y,s=1.0,right=False):
    g=f"<g transform='translate({x} {y}) scale({-s if right else s} {s})'>"
    g+=path("M-6 4 V13 M-1 5 V13 M8 5 V13 M13 4 V13","none",INK,2)
    g+=path("M-9 -3 Q3 -6 14 -3 Q17 2 13 6 H-7 Q-11 2 -9 -3 Z",GOLD2,INK,1.4)
    g+=line("M14 -2 Q21 -5 20 -11",INK,2)
    g+=path("M-9 -13 Q-3 -13 -3 -7 Q-3 -1 -10 -1 L-19 -2 Q-21 -5 -17 -7 L-13 -9 Q-12 -13 -9 -13 Z",GOLD2,INK,1.4)+path("M-6 -13 Q-1 -11 -3 -4 Q-7 -6 -6 -13 Z",GOLD,INK,1.1)+circ(-12,-7.5,1.1,INK,"none",0)
    return g+"</g>"
b=T(120,14,"both right = 1 point",8,GREY,700)
for x,r in ((98,False),(158,True)): b+=box(x-26,21,52,34,"#ffffff",INK,3,1.3)+dog(x,38,.98,r)
b+=T(14,71,"no difference seen",7.5,RED,700,"start")+T(98,71,"left",8,INK,600)+T(158,71,"left",8,RED,700)+T(210,71,"0",11,RED,700)
b+=line("M12 77 H228",GREY,.8,"2 3")
b+=T(14,89,"really looked",7.5,JADE,700,"start")+T(98,89,"left",8,INK,600)+T(158,89,"right",8,JADE,700)+T(210,90,"1",11,JADE,700)
save("mm-pair",240,98,b)

# mm-library：只背过书名的管理员，封面上的鱼朝哪边，从来没人考过
def fish(x,y,s=1.0):
    g=f"<g transform='translate({x} {y}) scale({s})'>"
    g+=path("M7 0 L15 -6 V6 Z",BLUE,INK,1.2)+path("M-12 0 Q-4 -9 8 0 Q-4 9 -12 0 Z",BLUE2,INK,1.3)+circ(-6,-1.2,1.1,INK,"none",0)
    return g+"</g>"
def book(x,y,w,h,fill,stroke,inner): return box(x,y,w,h,fill,stroke,2,1.4)+line(f"M{x+4} {y} V{y+h}",stroke,1.1)+inner
b=T(120,14,"he only ever learned the titles",8,GREY,700)
b+=box(8,22,108,62,PAPER,JADE,5,1.2)+box(124,22,108,62,PAPER,RED,5,1.2)
b+=person(32,57,.84,WARM)+bubble(13,27,50,15,32,49.5,"#ffffff",GREY)+T(38,37.4,"about fish?",7,INK,600)
b+=book(86,37,21,32,BLUE2,BLUE,T(98,56,"FISH",6.2,INK,700))+tick(66,57)
b+=book(134,36,40,34,"#ffffff",INK,fish(155.5,53,.95))
b+=person(207,57,.84,WARM)+bubble(189,27,36,15,207,49.5,"#ffffff",RED)+T(207,37.4,"er...",7.5,RED,700)
b+=T(62,97,"match a title: easy",7.5,JADE,700)+T(178,97,"which way does it face?",7.5,RED,700)
save("mm-library",240,104,b)

# mm-weave：红绿两种颜料，搅在一起成了灰褐色；织成格子，两种颜色都还在
b=T(120,14,"two ways to use two pairs of eyes",8,GREY,700)
b+=circ(26,38,8,RED2,RED,1.4)+circ(26,62,8,JADE2,JADE,1.4)+line("M37 41 L47 46 M37 59 L47 54",GREY,1.6)
b+=ell(78,50,24,20,"#b9a48f","#8a7763",1.6)+line("M66 50 Q70 41 80 44 Q90 48 84 55 Q77 60 72 54","#8a7763",1.5)
b+=line("M118 26 V78",GREY,1,"3 3")
b+=circ(140,38,8,RED2,RED,1.4)+circ(140,62,8,JADE2,JADE,1.4)+line("M151 41 L161 46 M151 59 L161 54",GREY,1.6)
for r in range(4):
    for k in range(5):
        c=(r+k)%2; b+=box(168+k*11,28+r*11,11,11,JADE2 if c else RED2,JADE if c else RED,1,1)
b+=T(60,90,"stirred: just brown",7.5,GREY,700)+T(178,90,"woven: both still there",7.5,JADE,700)
save("mm-weave",240,98,b)

# mm-flip：把图左右翻过来再问；答案没跟着翻，就是没看清
def mug(x,y,s=1.0,right=False):
    g=f"<g transform='translate({x} {y}) scale({-s if right else s} {s})'>"
    g+=path("M-9 -5 Q-18 -6 -17 2 Q-16 9 -9 7","none",INK,3.4)+path("M-9 -5 Q-18 -6 -17 2 Q-16 9 -9 7","none",JADE2,1.4)
    g+=path("M-9 -11 H11 V8 Q11 12 7 12 H-5 Q-9 12 -9 8 Z",JADE2,INK,1.5)+line("M-3 -16 q3 -3 0 -6 M4 -16 q3 -3 0 -6",GREY,1.2)
    return g+"</g>"
b=T(120,14,"mirror the photo, ask again",8,GREY,700)
for x,r in ((42,False),(128,True)): b+=box(x-30,22,60,46,"#ffffff",INK,3,1.4)+mug(x,49,1.0,r)
b+=line("M76 45 H92",JADE,1.8,arrow=True)
b+=T(42,80,"handle: left",8,INK,600)+T(128,80,"handle: left",8,RED,700)+tick(76,77.5)+cross(162,77)
b+=box(174,30,58,40,RED2,RED,5,1.3)+T(203,42.5,"answer",7.5,INK,600)+T(203,52,"didn't flip?",7.5,RED,700)+T(203,61.5,"it didn't look",7.5,INK,600)
save("mm-flip",240,90,b)
