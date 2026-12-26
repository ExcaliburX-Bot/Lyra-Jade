import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def dog(x,y,s=1,f=GOLD2,flip=1):
    # a simple dog, side view, feet at y
    k=lambda a:x+a*s*flip
    return (f"<path d='M{k(-13)} {y} V{y-11*s} Q{k(-13)} {y-15*s} {k(-8)} {y-15*s} H{k(5)} V{y-22*s} H{k(14)} V{y-15*s} H{k(9)} V{y} H{k(5)} V{y-7*s} H{k(-9)} V{y} Z' fill='{f}' stroke='{INK}' stroke-width='1.4' stroke-linejoin='round'/>"
            +line(f"M{k(-13)} {y-13*s} L{k(-18)} {y-19*s}",INK,1.6)+circ(k(9.5),y-18.6*s,.9*s,INK,INK,.6))
def vase(x,y,s=1,f=JADE2,n=3):
    o=line(f"M{x} {y-14*s} V{y-24*s}",JADE,1.4)
    for i in range(n):
        dx=(i-(n-1)/2)*8*s; o+=line(f"M{x} {y-13*s} L{x+dx} {y-24*s}",JADE,1.2)+circ(x+dx,y-26*s,3.6*s,RED2,RED,1.2)
    return o+f"<path d='M{x-5*s} {y-14*s} H{x+5*s} Q{x+10*s} {y-6*s} {x+5*s} {y} H{x-5*s} Q{x-10*s} {y-6*s} {x-5*s} {y-14*s} Z' fill='{f}' stroke='{INK}' stroke-width='1.3'/>"

# d2-gist：一句话 → 大意 → 画
b=T(120,14,"words, then the gist, then the picture",8,GREY,700)
b+=box(12,38,60,26,GOLD2,GOLD,3,1.4)+T(42,49,"a dog in",7,INK,700)+T(42,58.5,"a party hat",7,INK,700)
b+=line("M76 51 H92",GREY,1.5,arrow=True)+box(98,32,46,38,JADE2,JADE,3,1.6)+T(121,46,"dog",7,INK,700)+T(121,55,"party",7,INK,700)+T(121,64,"funny",7,INK,700)
b+=line("M148 51 H164",GREY,1.5,arrow=True)+box(170,26,58,50,"#ffffff",BLUE,2,1.5)+dog(196,70,1.15)+f"<path d='M204 45 L208 33 L213 45 Z' fill='{RED2}' stroke='{RED}' stroke-width='1.3'/>"
b+=T(42,90,"what you say",7.2,GOLD,700)+T(121,90,"the gist",7.4,JADE,700)+T(199,90,"the picture",7.2,BLUE,700)
save("d2-gist",240,97,b)

# d2-many：同一个大意，画出好几张
b=T(120,14,"one gist, many pictures",8,GREY,700)
b+=box(14,36,46,34,JADE2,JADE,3,1.6)+T(37,50,"flowers",7,INK,700)+T(37,60,"in a vase",7,INK,700)+line("M64 53 H80",GREY,1.5,arrow=True)
for i,(s,f,n) in enumerate(((1.0,JADE2,3),(1.25,GOLD2,2),(.9,BLUE2,4))): b+=box(88+i*49,28,43,50,"#ffffff",BLUE,2,1.3)+vase(109.5+i*49,73,s*1.05,f,n)
b+=T(37,92,"stays",7.4,JADE,700)+T(158,92,"the rest is free to change",7.4,BLUE,700)
save("d2-many",240,99,b)

# d2-grow：先画小的，再放大两次
b=T(120,14,"small first, then bigger, twice",8,GREY,700)
b+=box(30,62,14,14,"#ffffff",BLUE,1,1.3)+vase(37,74.5,.42,JADE2,3)
b+=line("M50 69 H66",GREY,1.5,arrow=True)+box(76,46,30,30,"#ffffff",BLUE,1.5,1.4)+vase(91,73,.85,JADE2,3)
b+=line("M112 62 H128",GREY,1.5,arrow=True)+box(140,22,60,54,"#ffffff",BLUE,2,1.6)+vase(170,72,1.5,JADE2,3)
b+=T(37,90,"64",7.6,BLUE,700)+T(91,90,"256",7.6,BLUE,700)+T(170,90,"1024",7.6,BLUE,700)
save("d2-grow",240,97,b)

# d2-knob：拧大“听话”，一个变成一模一样，一个还是各式各样
b=T(120,14,"turn up “look right”",8,GREY,700)
b+=circ(120,46,13,"#ffffff",INK,1.6)+line("M120 46 L128 37",RED,2.4)+T(120,72,"max",7.4,RED,700)
for i in range(3): b+=box(12+i*30,30,26,40,"#ffffff",GREY,2,1.2)+vase(25+i*30,66,.85,JADE2,3)
for i,(s,f,n) in enumerate(((.85,JADE2,3),(1.0,GOLD2,2),(.72,BLUE2,4))): b+=box(144+i*30,30,26,40,"#ffffff",BLUE,2,1.2)+vase(157+i*30,66,s,f,n)
b+=T(55,86,"all the same",7.4,RED,700)+T(187,86,"still varied",7.4,JADE,700)
save("d2-knob",240,93,b)

# d2-cubes：大意里有红、有蓝，没有写谁是谁
b=T(120,14,"which one was red?",8,GREY,700)
b+=box(14,44,66,18,GOLD2,GOLD,3,1.4)+T(47,56,"red on blue",7.4,INK,700)+line("M84 53 H98",GREY,1.5,arrow=True)
b+=box(104,34,42,38,JADE2,JADE,3,1.6)+T(125,46,"red",7,RED,700)+T(125,55.5,"blue",7,BLUE,700)+T(125,65,"two boxes",6.4,INK,700)+line("M150 53 H164",GREY,1.5,arrow=True)
b+=box(180,30,22,20,BLUE2,BLUE,1.5,1.6)+box(174,50,34,26,RED2,RED,1.5,1.6)+line("M214 44 L226 56 M226 44 L214 56",RED,2.4)
b+=T(125,88,"the gist forgot",7.2,JADE,700)+T(191,88,"swapped",7.4,RED,700)
save("d2-cubes",240,95,b)

# d2-shop：只记得有字，不记得怎么写
b=T(120,14,"it knows there are letters",8,GREY,700)
b+=box(22,32,76,34,GOLD2,GOLD,3,1.8)+T(60,54,"BAKERY",13,INK,700)+line("M106 49 H130",GREY,1.5,arrow=True)
b+=box(142,32,76,34,GOLD2,GREY,3,1.8)+T(180,54,"BEAKRY",13,RED,700)
b+=T(60,84,"you asked for",7.2,GOLD,700)+T(180,84,"you got",7.2,RED,700)
save("d2-shop",240,92,b)
