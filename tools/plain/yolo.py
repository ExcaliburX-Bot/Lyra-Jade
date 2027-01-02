import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def dog(x,y,s=1,f=GOLD2): 
    return (f"<ellipse cx='{x}' cy='{y}' rx='{13*s}' ry='{7*s}' fill='{f}' stroke='{INK}' stroke-width='1.4'/>"+circ(x+14*s,y-7*s,5.5*s,f,INK,1.4)
      +line(f"M{x-8*s} {y+6*s} V{y+14*s} M{x+7*s} {y+6*s} V{y+14*s} M{x-12*s} {y-3*s} L{x-18*s} {y-10*s} M{x+11*s} {y-11*s} L{x+9*s} {y-16*s}",INK,1.6))
def rect(x,y,w,h,c,sw=1.8): return box(x,y,w,h,"none",c,1.5,sw)

# yl-glance：拿放大镜一块一块看，还是看一眼
b=T(120,14,"piece by piece, or one look",8,GREY,700)
b+=box(16,26,88,48,"#ffffff",GREY,2,1.4)+dog(66,54,.9)
for i,(x,y) in enumerate(((20,30),(38,30),(20,46))): b+=rect(x,y,16,14,RED,1.2)
b+=circ(83,38,9,"none",RED,1.8)+line("M90 44 L98 52",RED,2.4)+T(60,90,"thousands of small looks",7.2,RED,700)
b+=box(136,26,88,48,"#ffffff",GREY,2,1.4)+dog(182,54,.9)+rect(163,34,40,36,JADE)+T(180,90,"one look: a dog, right there",7.2,JADE,700)
save("yl-glance",240,98,b)

# yl-grid：中心落在谁的格子，谁负责
b=T(120,14,"whose square is the middle in?",8,GREY,700)
X,Y,S=24,24,13
for r in range(5):
    for c in range(7): b+=box(X+c*S,Y+r*S,S,S,JADE2 if (r,c)==(2,3) else "#ffffff",GREY,0,.8)
b+=dog(X+3.5*S,Y+2.5*S+1,1.15)+circ(X+3.5*S,Y+2.5*S,2.6,RED,RED,1)
b+=person(152,46,1.05,JADE2)+box(168,30,56,18,JADE2,JADE,4,1.3)+T(196,42,"that one is mine",6.6,INK,700)
b+=T(196,66,"the others rest",7.2,GREY,700)+T(70,102,"one square, one job",7.2,JADE,700)
save("yl-grid",240,110,b)

# yl-dup：同一只狗，框了三次
b=T(120,14,"three boxes, one dog",8,GREY,700)
b+=box(18,24,84,50,"#ffffff",GREY,2,1.3)+dog(58,54,.95)+rect(36,32,48,38,RED)+rect(41,36,40,32,GOLD)+rect(33,37,44,34,BLUE)
b+=line("M110 50 H130",GREY,1.5,arrow=True)+box(138,24,84,50,"#ffffff",GREY,2,1.3)+dog(178,54,.95)+rect(158,33,43,37,JADE,2.2)
b+=T(60,90,"counted three times",7.2,RED,700)+T(180,90,"keep the surest one",7.2,JADE,700)
save("yl-dup",240,98,b)

# yl-near：看对了，框歪了；框得准，认错了
b=T(120,14,"two ways to be wrong",8,GREY,700)
b+=box(18,24,90,50,"#ffffff",GREY,2,1.3)+dog(62,53,.95)+rect(26,28,40,34,GOLD)+T(63,90,"right thing, sloppy box",7.2,GOLD,700)
b+=box(132,24,90,50,"#ffffff",GREY,2,1.3)+line("M140 70 Q150 56 158 70 Q168 52 178 70 Q190 58 200 70",JADE,1.6)+rect(154,36,40,30,RED)+T(174,32.5,"dog!",7,RED,700)+T(177,90,"neat box, nothing there",7.2,RED,700)
save("yl-near",240,98,b)

# yl-pair：两个人错的地方不一样
b=T(120,14,"pick a partner who slips elsewhere",8,GREY,700)
def sheet(x,m,c):
    o=box(x,28,34,42,"#ffffff",c,2,1.4)
    for i,k in enumerate(m): o+=(tick(x+17,37+i*12,JADE,.8) if k else cross(x+17,37+i*12,RED,.8))
    return o
b+=sheet(18,(1,0,1),BLUE)+T(60,53,"+",13,INK,700)+sheet(68,(1,0,1),BLUE)+T(60,86,"same slip: no help",7.2,RED,700)
b+=line("M120 26 V80",GREY,1)+sheet(138,(1,0,1),BLUE)+T(180,53,"+",13,INK,700)+sheet(188,(1,1,0),GOLD)+T(180,86,"different slips: all caught",7.2,JADE,700)
save("yl-pair",240,94,b)

# yl-eye：同一双眼睛，看谁拿着
b=T(120,14,"the same eye, different hands",8,GREY,700)
def eye(x,y,c): return f"<path d='M{x-16} {y} Q{x} {y-14} {x+16} {y} Q{x} {y+14} {x-16} {y} Z' fill='#ffffff' stroke='{c}' stroke-width='1.8'/>"+circ(x,y,4.6,c,c,1)
b+=eye(48,38,JADE)+line("M48 54 V62",GREY,1.4)+line("M34 82 H62 M40 82 V68 L48 62 L56 68 V82",JADE,1.6)+T(48,95,"finds a lost child",7.2,JADE,700)
b+=line("M120 26 V88",GREY,1)+eye(186,38,RED)+person(168,64,.6,"#ffffff")+person(186,64,.6,"#ffffff")+person(204,64,.6,"#ffffff")+T(186,95,"follows everyone",7.2,RED,700)
save("yl-eye",240,102,b)
