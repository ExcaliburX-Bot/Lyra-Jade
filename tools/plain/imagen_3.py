import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def apple(x,y,s=1): return circ(x,y,5*s,RED2,RED,1.4)+line(f"M{x} {y-5*s} Q{x+1*s} {y-8*s} {x+3*s} {y-8.5*s}",JADE,1.6)
def scene(x,y,w,h,c=BLUE): return box(x,y,w,h,"#ffffff",c,2,1.4)+f"<path d='M{x+2} {y+h-2} L{x+w*.36} {y+h*.42} L{x+w*.58} {y+h*.7} L{x+w*.72} {y+h*.55} L{x+w-2} {y+h-2} Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.2'/>"+circ(x+w*.76,y+h*.27,min(w,h)*.1,GOLD2,GOLD,1.1)

# i3-five：一次只问一件事
b=T(120,14,"ask one thing at a time",8,GREY,700)
b+=scene(92,28,56,36)
for i,(w,c,f) in enumerate((("like it?",JADE,JADE2),("fits the words?",BLUE,BLUE2),("pretty?",GOLD,GOLD2),("all details?",RED,RED2),("how many?",GREY,"#ffffff"))):
    x=8+i*46; b+=line(f"M{x+21} 78 V70 H120 V64",GREY,.8)+box(x,78,42,16,f,c,3,1.2)+T(x+21,88.4,w,5.6,INK,700)
save("i3-five",240,102,b)

# i3-count：一个会，五个就数错
b=T(120,14,"one is easy. five is not",8,GREY,700)
b+=box(20,32,40,32,"#ffffff",JADE,2,1.5)+apple(40,50,1.3)+tick(72,48,JADE,1.2)+T(40,78,"“one apple”",7,INK,700)
b+=line("M96 28 V80",GREY,1)+box(112,32,82,32,"#ffffff",RED,2,1.5)
for i in range(6): b+=apple(121+i*12.8,50+(3 if i%2 else -1),1.05)
b+=cross(210,48,RED,1.2)+T(153,78,"“five apples”",7,INK,700)
save("i3-count",240,86,b)

# i3-long：话太长，读不下去，就拿照片来比
b=T(120,14,"too long to check? compare with a photo",8,GREY,700)
b+=box(14,28,54,50,"#ffffff",GREY,2,1.3)+"".join(line(f"M19 {34+i*5} H{62-(i%3)*5}",GREY,1.3) for i in range(9))+T(41,90,"136 words",7.2,GREY,700)
b+=line("M74 53 H90",GREY,1.5,arrow=True)+scene(98,34,50,38,JADE)+T(123,90,"the real photo",7.2,JADE,700)+T(159,57,"=?",11,INK,700)+scene(172,34,50,38,BLUE)+T(197,90,"what it drew",7.2,BLUE,700)
save("i3-long",240,97,b)

# i3-ruler：先检查尺子
b=T(120,14,"check the ruler first",8,GREY,700)
def row(y,l,n,c,f):
    o=T(60,y+6,l,6.8,INK,700,"end")
    for i in range(30): o+=circ(70+i*5.1,y+3.5,1.9,f if i<n else "#ffffff",c if i<n else GREY,1)
    return o+T(226,y+6.4,str(n),7.6,c,700,"start")
b+=row(32,"old ruler",13,RED,RED)+row(50,"newer one",24,JADE,JADE)
b+=T(140,78,"agreed with people, out of 30 matches",7,GREY,700)
save("i3-ruler",240,86,b)

# i3-mark：看不见的记号；查不到，不等于是真的
b=T(120,14,"a mark you cannot see",8,GREY,700)
b+=scene(18,30,54,40,BLUE)+circ(56,56,11,"#ffffff",INK,1.8)+line("M64 64 L74 74",INK,3)+T(56,59,"AI",7.4,RED,700)+T(45,90,"mark found: AI made it",6.8,RED,700)
b+=line("M120 28 V80",GREY,1)+scene(146,30,54,40,BLUE)+circ(184,56,11,"#ffffff",INK,1.8)+line("M192 64 L202 74",INK,3)+T(184,60,"?",11,GREY,700)+T(176,90,"nothing found: no idea",6.8,GREY,700)
save("i3-mark",240,97,b)

# i3-top：八月排第一，十二月排第四
b=T(120,14,"first in August, fourth in December",8,GREY,700)
def pod(x,rank,labels):
    o=""
    for i in range(4): 
        me=(i+1==rank); o+=box(x,28+i*13,78,11,JADE2 if me else "#ffffff",JADE if me else GREY,2,1.4 if me else 1)+T(x+9,36.3+i*13,str(i+1),7,INK,700)+T(x+44,36.3+i*13,"the August one" if me else labels[i],6.4,INK if me else GREY,700)
    return o
b+=pod(24,1,["","rival","rival","rival"])+line("M108 54 H130",GREY,1.5,arrow=True)+pod(138,4,["its own update","new rival","new rival",""])
b+=T(63,92,"August",7.4,GREY,700)+T(177,92,"December",7.4,GREY,700)
save("i3-top",240,99,b)
