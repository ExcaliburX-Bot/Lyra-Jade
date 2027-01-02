import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cat(x,y,s=1,f=GOLD2):
    # sitting cat, front view; y is the ground, about 40*s tall
    o=f"<path d='M{x-10*s} {y} Q{x-12*s} {y-20*s} {x} {y-21*s} Q{x+12*s} {y-20*s} {x+10*s} {y} Z' fill='{f}' stroke='{INK}' stroke-width='1.4'/>"
    o+=f"<path d='M{x-9*s} {y-30*s} L{x-8*s} {y-40*s} L{x-2.5*s} {y-36*s} H{x+2.5*s} L{x+8*s} {y-40*s} L{x+9*s} {y-30*s} Q{x+8*s} {y-19*s} {x} {y-19*s} Q{x-8*s} {y-19*s} {x-9*s} {y-30*s} Z' fill='{f}' stroke='{INK}' stroke-width='1.4' stroke-linejoin='round'/>"
    return o+circ(x-3.6*s,y-29*s,1.1*s,INK,INK,.6)+circ(x+3.6*s,y-29*s,1.1*s,INK,INK,.6)+line(f"M{x-1.5*s} {y-25*s} L{x} {y-24*s} L{x+1.5*s} {y-25*s}",INK,1)
def scene(x,y,w,h,c=BLUE):
    return box(x,y,w,h,"#ffffff",c,2,1.4)+f"<path d='M{x+2} {y+h-2} L{x+w*.36} {y+h*.42} L{x+w*.58} {y+h*.7} L{x+w*.72} {y+h*.55} L{x+w-2} {y+h-2} Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.2'/>"+circ(x+w*.76,y+h*.27,min(w,h)*.1,GOLD2,GOLD,1.1)

# xl-label：小照片也留下，贴一张条子写它原来多大
b=T(120,14,"keep the small ones, but label them",8,GREY,700)
b+=scene(16,34,48,38)+box(22,76,36,12,GOLD2,GOLD,2,1.1)+T(40,84.6,"big",7,INK,700)
for i in range(3): b+=scene(84+i*26,52,20,16)+box(83+i*26,76,22,12,GOLD2,GOLD,2,1.1)+T(94+i*26,84.6,"tiny",6.6,INK,700)
b+=line("M166 58 H180",GREY,1.5,arrow=True)+scene(188,34,42,34,JADE)+T(209,84.6,"“big, please”",6.8,JADE,700)
save("xl-label",240,96,b)

# xl-crop：剪掉了头，要告诉它
b=T(120,14,"say what was cut off",8,GREY,700)
def cutcat(x,c):
    return f"<clipPath id='k{x}'><rect x='{x}' y='38' width='44' height='34'/></clipPath><g clip-path='url(#k{x})'>"+box(x,38,44,34,"#ffffff",c,0,0)+cat(x+22,92,1.7)+"</g>"+f"<rect x='{x}' y='38' width='44' height='34' rx='2' fill='none' stroke='{c}' stroke-width='1.6'/>"
b+=cutcat(18,RED)+T(40,88,"no note",7.2,RED,700)+T(40,31,"where are the ears?",6.4,GREY,700)
b+=line("M74 26 V82",GREY,1)+cutcat(88,GOLD)+box(84,76,52,12,GOLD2,GOLD,2,1.1)+T(110,84.6,"top cut off",6.8,INK,700)
b+=line("M142 55 H158",GREY,1.5,arrow=True)+box(170,28,50,50,"#ffffff",JADE,2,1.6)+cat(195,74,1.02)+T(195,90,"“nothing cut”",6.8,JADE,700)
save("xl-crop",240,97,b)

# xl-shapes：一样大的纸，剪成不同的形状
b=T(120,14,"same amount of paper, many shapes",8,GREY,700)
for x,w,h,l in ((22,25,64,"tall"),(72,40,40,"square"),(136,82,19.5,"wide")): b+=scene(x,58-h/2,w,h,BLUE)+T(x+w/2,101,l,7.4,BLUE,700)
save("xl-shapes",240,108,b)

# xl-polish：一个画样子，一个修细处
b=T(120,14,"one draws it, one cleans it up",8,GREY,700)
def face(x,y,c,neat):
    o=box(x,y,46,46,"#ffffff",c,2,1.5)+circ(x+23,y+24,14,GOLD2,INK,1.4)
    if neat: return o+circ(x+18,y+21,1.8,INK,INK,1)+circ(x+28,y+21,1.8,INK,INK,1)+line(f"M{x+17} {y+29} Q{x+23} {y+34} {x+29} {y+29}",INK,1.6)+line(f"M{x+15} {y+17} Q{x+18} {y+15} {x+21} {y+17} M{x+25} {y+17} Q{x+28} {y+15} {x+31} {y+17}",INK,1.2)
    return o+circ(x+17,y+22,2.6,GREY,GREY,1)+circ(x+29,y+20,1.4,GREY,GREY,1)+line(f"M{x+17} {y+31} L{x+21} {y+28} L{x+24} {y+32} L{x+30} {y+29}",GREY,1.6)
b+=person(24,50,1,GOLD2)+face(46,28,GREY,False)+line("M98 52 H116",GREY,1.5,arrow=True)+person(134,50,1,JADE2)+line("M154 52 H168",GREY,1.5,arrow=True)+face(176,28,JADE,True)
b+=T(54,92,"first: the whole thing",7,GOLD,700)+T(176,92,"then: the small bits",7,JADE,700)
save("xl-polish",240,99,b)

# xl-judge：机器说最差，人说最好
b=T(120,14,"the machine and the people disagree",8,GREY,700)
b+=scene(96,34,48,40,BLUE)
b+=box(20,34,40,30,"#ffffff",GREY,3,1.6)+circ(32,46,2.4,GREY,GREY,1)+circ(48,46,2.4,GREY,GREY,1)+line("M31 56 H49",GREY,1.6)+line("M40 34 V27",GREY,1.6)+circ(40,25,2,GREY,GREY,1)
b+=line("M64 50 H88",GREY,1.3)+T(44,82,"“worst of three”",7,RED,700)
for i,f in enumerate((JADE2,GOLD2,BLUE2)): b+=person(174+i*22,48,.9,f)
b+=line("M150 50 H162",GREY,1.3)+T(196,90,"“this one!”",7.4,JADE,700)
save("xl-judge",240,97,b)

# xl-open：店关了，家里那份还在
b=T(120,14,"the shop closed. the copies did not",8,GREY,700)
b+=box(20,44,58,34,"#ffffff",GREY,2,1.5)+f"<path d='M16 44 L22 30 H76 L82 44 Z' fill='#ffffff' stroke='{GREY}' stroke-width='1.5'/>"+box(32,54,34,13,RED2,RED,2,1.3)+T(49,63.4,"CLOSED",7,RED,700)
b+=line("M100 28 V82",GREY,1)
for i in range(4):
    x=116+i*29
    b+=f"<path d='M{x} 52 L{x+11} 40 L{x+22} 52 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.3'/>"+box(x+2,52,18,24,"#ffffff",GOLD,1,1.3)+scene(x+5,57,12,10,JADE)
b+=T(49,92,"the company's service",7,GREY,700)+T(170,92,"on people's own machines",7,JADE,700)
save("xl-open",240,99,b)
