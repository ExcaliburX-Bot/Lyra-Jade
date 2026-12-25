import os as _os, sys as _sys, math
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def ell(x,y,rx,ry,fill=PAPER,stroke=INK,sw=1.4):
    return f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE): return line(f"M{x-4} {y} L{x-1} {y+3.5} L{x+5} {y-4.5}",c,2.2)
def cross(x,y,c=RED): return line(f"M{x-3.6} {y-3.6} L{x+3.6} {y+3.6} M{x+3.6} {y-3.6} L{x-3.6} {y+3.6}",c,2.2)
def bubble(x,y,w,h,tx,ty,fill,stroke):
    """圆角气泡，尖角指向 (tx,ty)"""
    cx=max(x+8,min(x+w-8,tx))
    return box(x,y,w,h,fill,stroke,6,1.3)+f"<path d='M{cx-4} {y+h-.6} L{tx} {ty} L{cx+4} {y+h-.6}' fill='{fill}' stroke='{stroke}' stroke-width='1.3' stroke-linejoin='round'/>"+f"<path d='M{cx-3.2} {y+h-.7} H{cx+3.2}' stroke='{fill}' stroke-width='1.8' fill='none'/>"
def head(x,y,s=1,fill=WARM,c=INK):
    """半身小人：头和肩"""
    return path(f"M{x-8*s} {y+15*s} Q{x-7*s} {y+6*s} {x} {y+6*s} Q{x+7*s} {y+6*s} {x+8*s} {y+15*s}","none",c,1.4)+circ(x,y,5*s,fill,c,1.4)
def sheet(x,y,w,h,stroke=INK,sw=1.2): return box(x,y,w,h,"#ffffff",stroke,2.5,sw)

# wh-captions：看着带字幕的节目学听写，片尾那句也学进去了
def tv(x,y,cap,hot=False):
    return box(x,y,68,42,"#ffffff",INK,4,1.5)+box(x+4,y+30,60,9,GOLD2 if hot else WARM,GOLD if hot else GREY,2,1)+T(x+34,y+36.7,cap,7.5,"#8a6412" if hot else INK,700)
b=T(120,14,"he learned by watching shows with captions",8,GREY,700)
b+=tv(10,21,"hello, all")+head(44,30.5,.9)
b+=tv(86,21,"two apples!")+head(120,30.5,.9)
b+=line("M95 27 l4 4 l-4 4 l4 4 M145 27 l-4 4 l4 4 l-4 4",RED,1.3)
b+=tv(162,21,"bye, thanks!",True)
for dx,dy,r in((183,31,2.4),(196,27.5,3.2),(209,31.5,2.4)): b+=path("M"+" L".join(f"{dx+(r*2 if k%2==0 else r*.85)*math.sin(k*math.pi/5):.1f} {dy+4-(r*2 if k%2==0 else r*.85)*math.cos(k*math.pi/5):.1f}" for k in range(10))+" Z",GOLD2,GOLD,1)
b+=T(44,73,"clear talk",7.5,GREY,600)+T(120,73,"noisy market",7.5,GREY,600)+T(196,73,"end of the show",7.5,GOLD,700)
b+=person(74,88,.72,JADE2)+line("M84 95 H96",GREY,1.6,arrow=True)
b+=sheet(102,82,76,22,JADE,1.4)+T(140,91,"writes down",7.5,INK,700)+T(140,100,"all of it",7.5,INK,700)
save("wh-captions",240,114,b)

# wh-copy：各人错的地方不一样，对照着看就知道；全班抄同一份，就学错了
def hw(x,y,bad,c=RED):
    g=sheet(x,y,22,24)
    for i in range(4):
        yy=y+5+i*4.8
        g+=line(f"M{x+4} {yy} H{x+18}",c if i==bad else GREY,2.4 if i==bad else 1.3)
    return g
b=T(120,14,"which homework should you learn from?",8,GREY,700)
b+=box(10,21,106,62,PAPER,JADE,6,1.3)+box(124,21,106,62,PAPER,RED,6,1.3)
for i,k in enumerate((0,2,3,1)): b+=hw(16+i*24.4,27,k)
for i in range(4): b+=hw(130+i*24.4,27,2)
b+=T(63,64,"each one errs",7.5,INK,600)+T(63,74,"in its own place",7.5,INK,600)+T(177,64,"all copied",7.5,INK,600)+T(177,74,"from one sheet",7.5,INK,600)
b+=tick(22,95)+T(32,98,"compare, and spot it",7.5,JADE,700,"start")+cross(135,95)+T(145,98,"you learn the slip",7.5,RED,700,"start")
save("wh-copy",240,107,b)

# wh-boxes：同一台机器，单子上勾什么就做什么
b=T(120,14,"one machine: tick what you want",8,GREY,700)
b+=sheet(12,23,72,58,GOLD,1.5)
for i,(t,on) in enumerate((("Chinese",1),("write it",1),("translate",0),("add times",1))):
    y=32+i*13; b+=box(18,y-4.5,8,8,"#ffffff",JADE if on else GREY,1.5,1.2)+(line(f"M19.8 {y-.6} l2 2.2 l3.6 -4.8",JADE,1.8) if on else "")+T(31,y+2.4,t,7.5,INK if on else GREY,700 if on else 600,"start")
b+=line("M89 52 H100",GREY,1.7,arrow=True)
b+=box(107,30,40,44,BLUE2,BLUE,6,1.6)+circ(127,45,8,"#ffffff",BLUE,1.4)+line("M121 45 q1.5 -5 3 0 t3 0 t3 0 t3 0",BLUE,1.3)+box(114,60,26,7,"#ffffff",BLUE,2,1.1)
b+=line("M152 52 H163",GREY,1.7,arrow=True)
b+=sheet(170,23,58,58,JADE,1.5)
for i,(t,w) in enumerate((("0:00",24),("0:04",18),("0:09",22),("0:15",14))): b+=T(175,34.5+i*13,t,7.5,GOLD,700,"start")+line(f"M197 {32+i*13} h{w}",INK,1.6)
b+=T(48,94,"your order",7.5,GOLD,700)+T(127,94,"the same one",7.5,BLUE,700)+T(199,94,"what you get",7.5,JADE,700)
save("wh-boxes",240,102,b)

# wh-onebook：只刷一本题库，换一本就露馅
def book(x,y,c,c2): return path(f"M{x} {y} L{x+34} {y} L{x+34} {y+9} L{x} {y+9} Z",c,c2,1.3)+line(f"M{x+4} {y+3} H{x+30} M{x+4} {y+6} H{x+24}",c2,.8)
def exam(x,y,marks,c):
    g=sheet(x,y,40,46,c,1.5)
    for i,m in enumerate(marks): g+=line(f"M{x+6} {y+9+i*10} h16",GREY,1.4)+(line(f"M{x+27} {y+9+i*10} l2.4 2.8 l5 -6.4",JADE,2) if m else line(f"M{x+27.4} {y+6+i*10} l6 6 M{x+33.4} {y+6+i*10} l-6 6",RED,2))
    return g
b=T(120,14,"he drilled one book a hundred times",8,GREY,700)
b+=person(28,38,1,JADE2)+"".join(book(46,62-i*10,JADE2,JADE) for i in range(4))
b+=line("M88 48 H100",GREY,1.7,arrow=True)+exam(108,24,(1,1,1,1),JADE)+exam(174,24,(0,1,0,0),RED)
b+=T(48,85,"the same book",7.5,INK,600)+T(128,85,"that book",7.5,JADE,700)+T(194,85,"a new book",7.5,RED,700)
save("wh-onebook",240,95,b)

# wh-over：老师念五个词，他写了六个，一个都不对
def word(x,y,w,fill,stroke): return box(x,y,w,13,fill,stroke,3,1.3)
b=T(120,14,"five words said, six written",8,GREY,700)
b+=T(14,37,"said",7.5,INK,700,"start")+T(14,63,"written",7.5,INK,700,"start")
for i in range(5): b+=word(50+i*30,27,26,JADE2,JADE)+T(63+i*30,36.5,("one","dog","ran","to","me")[i],7.5,INK,700)
for i in range(6): b+=word(50+i*30,53,26,RED2,RED)+T(63+i*30,62.5,("sun","log","can","two","be","oh")[i],7.5,"#8c2f1b",700)
b+=box(50,74,176,15,"#ffffff",RED,4,1.3)+T(138,84.5,"6 mistakes for 5 words: 120% wrong",7.8,RED,700)
save("wh-over",240,98,b)

# wh-blank：没听清，也得交卷，于是写一句平时写得最多的
b=T(120,14,"heard nothing, but must hand in something",8,GREY,700)
b+=person(30,50,1.05,WARM)+bubble(36,22,38,16,37,46,GOLD2,GOLD)+T(55,33,"ahem!",7.5,"#8a6412",700)
b+=line("M50 62 H92",GREY,1.4,"3 3")+T(71,73,"no words",7.5,GREY,600)
b+=person(112,50,.95,JADE2)+line("M126 58 H138",GREY,1.6,arrow=True)
b+=sheet(145,31,84,40,JADE,1.5)+line("M152 45 H222 M152 58 H222",GREY,.8)+T(187,43,"Thank you",8.5,INK,700)+T(187,56,"for watching!",8.5,INK,700)
b+=T(30,88,"teacher",7.5,INK,600)+T(112,88,"student",7.5,INK,600)+T(187,84,"neat, and made up",7.5,RED,700)
save("wh-blank",240,97,b)
