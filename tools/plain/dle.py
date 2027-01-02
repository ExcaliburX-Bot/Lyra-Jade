import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
import math

def ell(x,y,rx,ry,fill=PAPER,stroke=INK,sw=1.4):
    return f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
def poly(pts,fill,stroke=INK,sw=1.3):
    return f"<polygon points='{' '.join(f'{round(a,1)},{round(b,1)}' for a,b in pts)}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round'/>"

# dle-line：话说完了，接着写的不是字，是画面上的一小块
b=T(120,14,"one long line, always guessing the next piece",8,GREY,700)
x=11
for w,t in ((13,"a"),(42,"hedgehog"),(14,"in"),(13,"a"),(37,"sweater")):
    b+=box(x,28,w,18,BLUE2,BLUE,3,1.2)+T(x+w/2,40,t,7.5,INK,600); x+=w+3
x0=x+1; x=x0
for f in (GOLD2,GOLD2,RED2,JADE2):
    b+=box(x,28,14,18,f,JADE,2,1.2); x+=16
b+=box(x,28,14,18,PAPER,JADE,2,1.4,"3 2")+T(x+7,41,"?",10,JADE,700)
b+=line(f"M11 54 H{x0-5}",BLUE,1.4)+T((11+x0-5)/2,67,"your words",7.5,BLUE,700)+line(f"M{x0} 54 H{x+14}",JADE,1.4)+T((x0+x+14)/2,67,"bits of the picture",7.5,JADE,700)
b+=T(120,86,"look at everything so far, add one bit, repeat",7.5,INK,600)
save("dle-line",240,96,b)

# dle-tiles：用现成的花砖拼一张照片，胡须最先没了
def cat(x,y,s=1.0):
    g=f"<g transform='translate({x} {y}) scale({s})'>"
    g+=poly([(-15,-6),(-14,-22),(-4,-15)],GOLD2)+poly([(15,-6),(14,-22),(4,-15)],GOLD2)+circ(0,0,16,GOLD2,INK,1.4)
    g+=circ(-5.5,-3,1.8,INK,INK,.5)+circ(5.5,-3,1.8,INK,INK,.5)+poly([(-2,3),(2,3),(0,5.5)],RED,RED,.6)+line("M0 5.5 V8 M0 8 Q-3 11 -6 8.5 M0 8 Q3 11 6 8.5",INK,1.1)
    for k in (-1,1): g+=line(f"M{k*8} 4 L{k*24} 0 M{k*8} 6 L{k*25} 6 M{k*8} 8 L{k*23} 12",INK,.9)
    return g+"</g>"
def tri(p,a,b,c):
    f=lambda u,v,w:(u[0]-w[0])*(v[1]-w[1])-(v[0]-w[0])*(u[1]-w[1])
    d=(f(p,a,b),f(p,b,c),f(p,c,a)); return not(min(d)<0<max(d))
def inside(px,py):
    return math.hypot(px,py)<=17 or any(tri((px,py),(k*16,-5),(k*14.5,-23.5),(k*3,-15)) for k in (-1,1))
b=T(120,14,"a photo, rebuilt from ready-made tiles",8,GREY,700)
b+=box(22,24,60,56,PAPER,INK,3,1.4)+cat(52,57)
b+=line("M90 52 H114",JADE,1.8,arrow=True)
X,Y,c=124,24,4.28
b+=box(X,Y,57.6,56,"#fffdf8",INK,3,1.4)
for r in range(13):
    for k in range(13):
        px,py=(k-6)*c,(r-7)*c
        f=GOLD2 if inside(px,py) else "#fffdf8"
        if r==6 and k in (5,7): f=INK
        if r==8 and k==6: f=RED
        b+=f"<rect x='{round(X+1+k*c,2)}' y='{round(Y+.4+r*c,2)}' width='{c-.4:.2f}' height='{c-.4:.2f}' fill='{f}' stroke='{GREY}' stroke-width='.3'/>"
b+=T(52,92,"every whisker is there",7.5,INK,600)+T(153,92,"still a cat, no whiskers",7.5,RED,700)
b+=T(210,46,"8,192",9,JADE,700)+T(210,57,"kinds of tile",7,INK,600)+T(210,66,"to pick from",7,INK,600)
save("dle-tiles",240,102,b)

# dle-pick：连拍很多张，留一张大家都睁眼的
def shot(x,y,l,r,on=False):
    s=box(x,y,40,26,JADE2 if on else PAPER,JADE if on else GREY,3,1.8 if on else 1.1)
    for k,o in ((12,l),(28,r)):
        s+=circ(x+k,y+13,7,GOLD2,INK,1.1)
        for e in (-2.6,2.6): s+=circ(round(x+k+e,1),y+12,1,INK,INK,.3) if o else line(f"M{round(x+k+e-1.5,1)} {y+12} h3",RED,1.2)
        s+=line(f"M{x+k-2.4} {y+16} q2.4 {2 if o else 0} 4.8 0",INK,1)
    return s
b=T(120,14,"keep shooting, then keep one",8,GREY,700)
seq=[(1,0),(0,1),(0,0),(1,0),(0,0),(0,1),(1,1),(0,1),(1,0),(0,0)]
for i,(l,r) in enumerate(seq):
    b+=shot(12+(i%5)*44,24+(i//5)*32,l,r,i==6)
b+=T(76,95,"everyone's eyes open: this one",7.5,JADE,700)
save("dle-pick",240,104,b)

# dle-blur：摘掉眼镜，只看轮廓
def glasses(x,y,c):
    return circ(x-7,y,5,PAPER,c,1.5)+circ(x+7,y,5,PAPER,c,1.5)+line(f"M{x-2} {y} H{x+2} M{x-12} {y-1} L{x-16} {y-3} M{x+12} {y-1} L{x+16} {y-3}",c,1.4)
def head(fill,stroke,sw,op=1):
    return f"<g opacity='{op}'>"+poly([(-15,-6),(-14,-22),(-4,-15)],fill,stroke,sw)+poly([(15,-6),(14,-22),(4,-15)],fill,stroke,sw)+circ(0,0,16,fill,stroke,sw)+"</g>"
b=T(120,14,"same picture, looked at twice",8,GREY,700)
b+=box(16,24,96,62,PAPER,RED,5,1.4)+glasses(38,38,INK)+f"<g transform='translate(80 62)'>"+head(GOLD2,INK,1.3)
b+=line("M-10 -8 q2 3 0 5 M-6 -11 q3 2 1 5 M3 -11 q-3 3 1 5 M8 -9 q3 3 0 6 M-11 3 q3 2 1 5 M10 3 q-3 3 1 5",RED,1.3)+circ(-5,-1,1.7,INK,INK,.4)+circ(6,0,1.7,INK,INK,.4)+line("M-4 8 q3 -2 5 1 q2 2 4 -1",INK,1.1)+"</g>"
b+=box(128,24,96,62,PAPER,JADE,5,1.4)+f"<g transform='translate(192 62)'>"
for k,o in ((1.22,.22),(1.1,.3),(.98,.45),(.84,.8)): b+=f"<g transform='scale({k})'>"+head(GOLD2,GOLD2,0,o)+"</g>"
b+=f"<circle cx='-5' cy='-1' r='3.4' fill='{INK}' opacity='.28'/><circle cx='5' cy='-1' r='3.4' fill='{INK}' opacity='.28'/></g>"
b+=glasses(151,39,GREY)+line("M141 48 L161 30",RED,1.8)
b+=T(64,99,"glasses on: messy fur",7.5,RED,700)+T(176,99,"glasses off: a fine cat",7.5,JADE,700)
save("dle-blur",240,110,b)

# dle-sweater：毛衣到底是谁的
def hog(x,y,s=1.0):
    pts=[]
    for i in range(17):
        a=math.radians(62+i*13.2); R=19 if i%2 else 13.5
        pts.append((R*math.cos(a)-2,-R*math.sin(a)))
    pts+= [(-2,14),(2,14)]
    g=f"<g transform='translate({x} {y}) scale({s})'>"+poly(pts,GREY,INK,1.1)
    g+=ell(4,1,9.5,13,GOLD2,INK,1.3)+box(-5,1,18.5,12,RED2,RED,4,1.4)+line("M-3 5 H12 M-3 9 H12",RED,1.1)
    g+=circ(7.5,-6,1.3,INK,INK,.4)+circ(13.2,-3.6,1.9,INK,INK,.4)+line("M0 14 V18 M8 14 V18",INK,1.8)
    return g+"</g>"
def dog(x,y,coat=False):
    g=f"<g transform='translate({x} {y})'>"+line("M-12 -2 q-6 -2 -6 -8",INK,1.8)+line("M-9 5 V12 M-4 5 V12 M4 5 V12 M9 5 V12",INK,1.8)
    g+=box(-13,-6,25,12,GOLD2,INK,5,1.3)+circ(15,-10,6.8,GOLD2,INK,1.3)+ell(11,-9,2.4,5,GOLD,INK,1)+circ(17,-11.5,1.1,INK,INK,.3)+circ(21.6,-9,1.6,INK,INK,.3)
    if coat: g+=box(-10,-7,18,14,RED2,RED,4,1.4)+line("M-8 -3 H6 M-8 2 H6",RED,1.1)
    return g+"</g>"
b=T(120,14,"a hedgehog in a sweater, walking a dog",8,GREY,700)
for x,c,t,k in ((12,JADE,"what was asked",False),(126,RED,"what it sometimes drew",True)):
    b+=box(x,24,102,58,PAPER,c,5,1.4)+hog(x+25,56)+dog(x+70,62,k)+line(f"M{x+37} 60 Q{x+58} 74 {x+79} 57",INK,1)+T(x+51,95,t,7.5,c,700)
save("dle-sweater",240,104,b)

# dle-many：要求越多，全对越难
b=T(120,14,"asks in one prompt, and pictures that got them all",8,GREY,700)
for i,v in enumerate((58,58,42,36,18,20,12,4)):
    x=22+i*25.5; h=v*.92; c=JADE if v>40 else GOLD if v>15 else RED
    b+=f"<rect x='{x}' y='{round(82-h,1)}' width='17' height='{round(h,1)}' rx='2' fill='{c}'/>"+T(x+8.5,round(82-h-3,1),f"{v}%",7,c,700)+T(x+8.5,93,i+3,7.5,INK,700)
b+=line("M16 82 H226",INK,1.4,op=.5)+T(120,105,"number of asks",7.5,INK,600)
save("dle-many",240,112,b)
