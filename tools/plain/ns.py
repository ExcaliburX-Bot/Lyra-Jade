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
def wavy(x,y,w,amps,c,sw=1.6):
    """一串高低不同的竖条，当作声音"""
    n=len(amps); g=""
    for i,a in enumerate(amps): g+=line(f"M{x+i*w/(n-1):.1f} {y-a} V{y+a}",c,sw)
    return g

# ns-mimic：学一个人说话，一样一样学
b=T(120,14,"to mimic someone, learn one thing at a time",8,GREY,700)
for i,(t,c,c2) in enumerate((("the voice",BLUE,BLUE2),("the tune",GOLD,GOLD2),("the pace",JADE,JADE2))):
    y=23+i*23; b+=box(12,y,86,18,c2,c,5,1.4)+T(60,y+12,t,8,INK,700)
    if i==0: b+=circ(25,y+6,2.9,"#ffffff",c,1.4)+path(f"M19.4 {y+15} Q19.8 {y+10.2} 25 {y+10.2} Q30.2 {y+10.2} 30.6 {y+15}","none",c,1.5)
    if i==1: b+=line(f"M19 {y+11} q3 -8 6 -2 t6 -3",c,1.8)
    if i==2: b+=line(f"M20 {y+5} v8 M24 {y+5} v8 M31 {y+5} v8",c,1.8)
b+=line("M104 55 H120",GREY,1.7,arrow=True)
b+=person(144,56,1.1,JADE2)+bubble(156,24,72,20,151,50,"#ffffff",JADE)+T(192,37,"sounds like you",7.5,INK,700)
b+=wavy(164,60,56,(3,6,9,5,8,4,7,3,2),JADE)+T(192,82,"put together",7.5,JADE,700)
save("ns-mimic",240,97,b)

# ns-doll：衣服画死在身上的娃娃，和衣服能脱下来的娃娃
def doll(x,y,hat,coat,shoe,dash=False):
    g=circ(x,y,7,WARM,INK,1.5)+line(f"M{x} {y+7} V{y+30} M{x-11} {y+17} L{x} {y+12} L{x+11} {y+17} M{x-6} {y+42} L{x} {y+30} L{x+6} {y+42}",INK,1.6)
    if coat: g+=path(f"M{x-6} {y+10} H{x+6} L{x+8.5} {y+30} H{x-8.5} Z",coat,INK,1.3)
    if hat: g+=path(f"M{x-10} {y-5} H{x+10} M{x-6} {y-5} V{y-12} H{x+6} V{y-5}",hat,INK,1.4)
    if shoe: g+=ell(x-7.5,y+43,4.2,2.4,shoe,INK,1.1)+ell(x+7.5,y+43,4.2,2.4,shoe,INK,1.1)
    return g
b=T(120,14,"painted on, or put on?",8,GREY,700)
b+=doll(42,37,GOLD2,BLUE2,JADE2)+cross(76,56)+T(48,97,"painted on: stuck",7.5,RED,700)
b+=line("M100 24 V90",GREY,1,"3 3")
b+=doll(132,37,None,None,None)
b+=path("M160 33 H180 M164 33 V26 H176 V33",GOLD2,GOLD,1.5)+path("M164 45 H176 L178.5 65 H161.5 Z",BLUE2,BLUE,1.5)+ell(165,80,4.6,2.7,JADE2,JADE,1.4)+ell(176,80,4.6,2.7,JADE2,JADE,1.4)
for y,t,c in((33,"voice",GOLD),(58,"tune",BLUE),(83,"pace",JADE)): b+=T(190,y,t,8,c,700,"start")
b+=line("M156 31 H146",GOLD,1.4,arrow=True)+line("M157 56 H147",BLUE,1.4,arrow=True)+line("M157 80 H147",JADE,1.4,arrow=True)
b+=T(170,97,"put on: swap any piece",7.5,JADE,700)
save("ns-doll",240,105,b)

# ns-smell：一个瓶子一样东西，闻出别的味就重装
def jar(x,y,fill,stroke,t):
    return path(f"M{x-13} {y} H{x+13} V{y+24} Q{x+13} {y+29} {x+8} {y+29} H{x-8} Q{x-13} {y+29} {x-13} {y+24} Z","#ffffff",stroke,1.5)+path(f"M{x-12.2} {y+9} H{x+12.2} V{y+24} Q{x+12.2} {y+28.2} {x+8} {y+28.2} H{x-8} Q{x-12.2} {y+28.2} {x-12.2} {y+24} Z",fill,"none",0)+box(x-10,y-5,20,5.5,WARM,stroke,2,1.2)+T(x,y+40,t,7.5,INK,700)
b=T(120,14,"one jar, one thing: sniff for leaks",8,GREY,700)
for x,f,c,t in((30,JADE2,JADE,"words"),(74,GOLD2,GOLD,"tune"),(118,WARM,GREY,"detail"),(214,BLUE2,BLUE,"voice")): b+=jar(x,50,f,c,t)
b+=path("M64 44 q-3 -5 1 -9 M73 43 q-3 -5 1 -10 M82 44 q-3 -5 1 -9","none",RED,1.5)
b+=person(166,52,1.05,JADE2)+bubble(96,20.5,81,16,161,46,RED2,RED)+T(136.5,31.4,"tune smells of words",7.2,"#8c2f1b",700)
b+=T(120,104,"a leak? wash it and fill it again",7.5,RED,700)
save("ns-smell",240,111,b)

# ns-cross：先填有把握的，没把握的擦掉重猜，四轮填满
b=T(120,14,"keep the sure ones, guess the rest again",8,GREY,700)
word="GOODNIGHT"; order=(0,8,3,5,1,6,2,7,4)
for r,k in enumerate((1,3,6,9)):
    y=22+r*18; b+=T(16,y+10.5,f"round {r+1}",7.5,INK,700,"start")
    on=set(order[:k])
    for i,ch in enumerate(word):
        x=56+i*17.4; o=i in on
        b+=box(x,y,15,14.5,JADE2 if o else "#ffffff",JADE if o else GREY,2.5,1.4 if o else 1,None if o else "2.5 2")+(T(x+7.5,y+10.6,ch,8.5,INK,700) if o else T(x+7.5,y+10.4,"?",8,GREY,600))
b+=tick(222,83.5)
save("ns-cross",240,101,b)

# ns-actor：他来演，换成你的嗓子
am=(2,4,9,12,6,3,8,11,5,2)
b=T(120,14,"his acting, your voice",8,GREY,700)
b+=person(28,46,1.05,GOLD2)+wavy(48,46,38,am,GOLD)
b+=line("M94 46 H106",GREY,1.7,arrow=True)+box(112,30,30,32,"#ffffff",INK,5,1.5)+T(127,43,"swap",7.5,INK,700)+T(127,53,"voice",7.5,INK,700)
b+=line("M147 46 H158",GREY,1.7,arrow=True)+wavy(166,46,38,am,BLUE)+person(218,46,1.05,BLUE2)
b+=T(54,86,"laughs, sighs, pauses",7.5,GOLD,700)+T(188,86,"all kept, in your voice",7.5,BLUE,700)
save("ns-actor",240,97,b)

# ns-photo：照着照片画的像，当然更像那张照片
def face(x,y,kind,s=1):
    g=circ(x,y,9,WARM,INK,1.4)+f"<circle cx='{x-3}' cy='{y-1}' r='1' fill='{INK}'/><circle cx='{x+3}' cy='{y-1}' r='1' fill='{INK}'/>"
    if kind=="photo": g+=line(f"M{x-2.6} {y+4.2} H{x+2.6}",INK,1.3)+path(f"M{x-9} {y-2} Q{x-8} {y-11} {x} {y-10.5} Q{x+8} {y-11} {x+9} {y-2} Q{x+4} {y-6.4} {x} {y-6} Q{x-4} {y-6.4} {x-9} {y-2} Z",INK,INK,.8)
    else: g+=path(f"M{x-3.6} {y+3} Q{x} {y+7} {x+3.6} {y+3}","none",INK,1.3)+path(f"M{x-9} {y-1} Q{x-12} {y-12} {x-3} {y-11.5} Q{x+4} {y-15} {x+8} {y-8} Q{x+12} {y-4} {x+9} {y+1} Q{x+6} {y-6} {x} {y-6.5} Q{x-6} {y-6} {x-9} {y-1} Z","#8a6412","#8a6412",.8)
    return g
b=T(120,14,"which one looks more like the photo?",8,GREY,700)
b+=box(12,24,46,50,"#ffffff",INK,3,1.6)+face(35,50,"photo")+T(35,86,"the photo",7.5,INK,700)
b+=line("M70 24 V90",GREY,1,"3 3")
b+=face(112,48,"today")+line("M112 57 V68 M103 72 Q112 62 121 72",INK,1.6)+T(112,86,"you, today",7.5,INK,700)+T(112,97,"this one is you",7.5,JADE,700)
b+=box(166,22,50,54,GOLD2,GOLD,3,1.8)+box(171,27,40,44,PAPER,GOLD,1,1)+face(191,50,"photo")+T(191,86,"drawn from it",7.5,INK,700)+T(191,97,"looks closer",7.5,RED,700)
save("ns-photo",240,105,b)
