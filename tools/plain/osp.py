import os as _os, sys as _sys, math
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

# osp-flip：翻页小人书，前后两页要接得上
def wave(x,y,deg,c=INK):
    """举手的小人，右手抬到 deg 度（0 是垂下，180 是举过头顶）"""
    a=math.radians(deg); hx=x+9*math.sin(a); hy=y+.5+9*math.cos(a)
    return circ(x,y-8,3.6,JADE2,c,1.4)+line(f"M{x} {y-4.4} V{y+5} M{x} {y+5} L{x-4} {y+12} M{x} {y+5} L{x+4} {y+12} M{x} {y-1.5} L{x-5.5} {y+5}",c,1.5)+line(f"M{x} {y-1.5} L{hx:.1f} {hy:.1f}",RED if c!=INK else JADE,2)
b=T(120,14,"a flip book: each page must follow the last",8,GREY,700)
for row,(yy,degs,bad) in enumerate(((22,(35,70,108,140),None),(62,(35,70,10,140),2))):
    for i,d in enumerate(degs):
        x=58+i*38; b+=box(x,yy,32,34,"#ffffff",RED if i==bad else INK,3,1.8 if i==bad else 1.2)+wave(x+15,yy+17,d,"#7a3a2c" if i==bad else INK)
b+=T(31,42,"smooth",8,JADE,700)+T(31,82,"broken",8,RED,700)+tick(221,39)+cross(221,79)
save("osp-flip",240,103,b)

# osp-bag：被子先抽成扁扁一包，搬到了再撑开
def quilt(x,y,c,c2):
    g=path(f"M{x-24} {y+12} Q{x-31} {y} {x-23} {y-11} Q{x-12} {y-19} {x} {y-14} Q{x+13} {y-20} {x+23} {y-11} Q{x+31} {y+1} {x+24} {y+12} Q{x+12} {y+20} {x} {y+15} Q{x-12} {y+20} {x-24} {y+12} Z",c,c2,1.6)
    return g+line(f"M{x-20} {y-3} Q{x-9} {y+2} {x} {y-2} Q{x+10} {y+3} {x+21} {y-2} M{x-9} {y-13} Q{x-5} {y+1} {x-9} {y+14} M{x+10} {y-13} Q{x+6} {y+1} {x+10} {y+14}",c2,1)
b=T(120,14,"squeeze it, work on it, let it puff up again",8,GREY,700)
b+=quilt(40,50,BLUE2,BLUE)+line("M75 50 H91",GREY,1.7,arrow=True)
b+=box(98,42,44,16,GOLD2,GOLD,4,1.5)+line("M103 47 H137 M103 53 H137",GOLD,1)+box(116,37,8,5,PAPER,GOLD,1.5,1.2)
b+=line("M149 50 H165",GREY,1.7,arrow=True)+quilt(201,50,BLUE2,BLUE)
b+=T(40,86,"video: huge",7.5,BLUE,700)+T(120,86,"draw here",7.5,GOLD,700)+T(201,86,"video again",7.5,BLUE,700)
save("osp-bag",240,95,b)

# osp-groups：八个人分两轮坐两种桌，3 号和 4 号没同桌，但 5 号两边都坐过（就是 k=2 的 Skiparse）
def desk(x,y,ids,fill,stroke):
    g=ell(x,y,13,10,fill,stroke,1.4)
    for (dx,dy),n in zip(((-16,-9),(16,-9),(-16,9),(16,9)),ids):
        hot=n in(3,4,5); g+=circ(x+dx,y+dy,6.2,GOLD2 if hot else "#ffffff",GOLD if hot else GREY,1.6 if hot else 1.1)+T(x+dx,y+dy+2.7,str(n),7.5,INK,700)
    return g
b=T(120,14,"two rounds, two ways to split the class",8,GREY,700)
b+=box(8,21,109,56,PAPER,GREY,5,1)+box(123,21,109,56,PAPER,GREY,5,1)
b+=desk(36,54,(0,2,4,6),JADE2,JADE)+desk(89,54,(1,3,5,7),BLUE2,BLUE)
b+=desk(151,54,(0,1,4,5),JADE2,JADE)+desk(204,54,(2,3,6,7),BLUE2,BLUE)
b+=T(62.5,32,"round 1",7.5,INK,700)+T(177.5,32,"round 2",7.5,INK,700)
b+=T(120,91,"3 never sits with 4, but 5 sits with both",7.5,GOLD,700)
save("osp-groups",240,99,b)

# osp-blanks：同一道填空题，给的格子不同
def panel(x,y,k,given):
    if not given: return box(x,y,27,20,PAPER,GREY,2.5,1.1,"2.5 2")+T(x+13.5,y+13.6,"?",9,GREY,700)
    sy=y+16-k*3.6
    return box(x,y,27,20,BLUE2,INK,2.5,1.2)+circ(x+13.5,sy,3.4,GOLD,"#a87718",.9)+path(f"M{x+.8} {y+15} H{x+26.2} V{y+17.6} Q{x+26.2} {y+19.2} {x+24.6} {y+19.2} H{x+2.4} Q{x+.8} {y+19.2} {x+.8} {y+17.6} Z",JADE2,JADE,.9)
b=T(120,14,"one puzzle, different blanks",8,GREY,700)
for r,(g,lab,c) in enumerate((((1,0,0,0),"bring it to life",JADE),((1,0,0,1),"fill the middle",GOLD),((1,1,0,0),"carry on",BLUE))):
    y=22+r*25
    for i in range(4): b+=panel(14+i*31,y,i,g[i])
    b+=line(f"M142 {y+10} H154",c,1.7,arrow=True)+T(162,y+12.8,lab,7.5,c,700,"start")
save("osp-blanks",240,101,b)

# osp-diet：从小只看访谈节目，让他演走路，只会坐着晃
def screen(x,y,talk):
    g=box(x,y,24,17,"#ffffff",INK if talk else GREY,2,1.1)
    if talk: g+=circ(x+7.5,y+7,2.6,WARM,INK,1)+circ(x+16.5,y+7,2.6,WARM,INK,1)+path(f"M{x+3.4} {y+15.8} Q{x+7.5} {y+8.6} {x+11.4} {y+15.8} M{x+12.6} {y+15.8} Q{x+16.5} {y+8.6} {x+20.6} {y+15.8}","none",INK,1.1)
    else: g+=path(f"M{x+2} {y+14} L{x+9} {y+7} L{x+14} {y+12} L{x+18} {y+9} L{x+22} {y+14}","none",GREY,1.1)
    return g
b=T(120,14,"he grew up on talk shows",8,GREY,700)
for i in range(10): b+=screen(10+(i%5)*27,24+(i//5)*21,i not in(4,9))
b+=line("M147 44 H160",GREY,1.7,arrow=True)
b+=line("M186 78 V60 M186 62 H202 V78 M186 62 V42",GREY,2)
b+=circ(195,37,5.6,JADE2,INK,1.6)+line("M195 42.6 V60 H207 V76",INK,2)+line("M195 48 L205 54",INK,1.8)
b+=line("M184 31 q-4 4 0 8 M206 31 q4 4 0 8",RED,1.4)
b+=T(76,79,"8 in 10: people talking",7.5,INK,600)+T(196,90,"told to walk,",7.5,RED,700)+T(196,99.5,"he just wiggles",7.5,RED,700)
save("osp-diet",240,107,b)

# osp-order：只说“来碗面”，不如把单子写全
def bowl(x,y,full):
    g=path(f"M{x-19} {y} H{x+19} Q{x+16} {y+17} {x+7} {y+18} H{x-7} Q{x-16} {y+17} {x-19} {y} Z",WARM,INK,1.5)
    if full: g=ell(x,y-1,18,6.5,GOLD2,INK,1.3)+line(f"M{x-12} {y-2} q4 -4 8 0 t8 0",GOLD,1.4)+circ(x+8,y-3,4.4,"#ffffff",INK,1.1)+circ(x+8,y-3,1.9,GOLD,"none",0)+line(f"M{x-9} {y-5} l5 -1.6 M{x-4} {y+1} l5 -1",JADE,1.7)+line(f"M{x-7} {y-11} q3 -3 0 -6 M{x+1} {y-11} q3 -3 0 -6",GREY,1.2)+g
    return g
b=T(120,14,"a short wish, a full order",8,GREY,700)
b+=person(32,56,.92,JADE2)+bubble(11,24,46,16,32,48,"#ffffff",GREY)+T(34,34.8,"noodles",7.5,INK,600)
b+=line("M52 58 H65",GREY,1.7,arrow=True)
b+=path("M74 25 H124 V80 L119 77 L114 80 L109 77 L104 80 L99 77 L94 80 L89 77 L84 80 L79 77 L74 80 Z","#ffffff",GOLD,1.4)
for i,t in enumerate(("in soup","spicy","one egg","greens")): b+=tick(83,34.5+i*11.2,JADE)+T(92,37+i*11.2,t,7.5,INK,600,"start")
b+=line("M134 58 H148",GREY,1.7,arrow=True)+bowl(192,52,True)
b+=T(34,92,"what you say",7.5,GREY,700)+T(99,92,"written out in full",7.5,GOLD,700)+T(192,92,"what you meant",7.5,JADE,700)
save("osp-order",240,100,b)
