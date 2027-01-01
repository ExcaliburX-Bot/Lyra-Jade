import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lrd-pet：要猜最后一个字，回头看看谁要紧
ws=(("Mei",20),("has",18),("cat",18),("Ming",24),("has",18),("dog",18),("Ming",24),("walks",26),("his",16),("?",16))
b=T(120,12,"to guess the last word, look back",7.4,GREY,700); x=7; C=[]
for i,(t,w) in enumerate(ws):
    hot=i in (5,6,9); b+=box(x,56,w,16,JADE2 if hot else "#ffffff",JADE if hot else GREY,3,1.3)+T(x+w/2,67,t,6.8,INK,700); C.append(x+w/2); x+=w+3.2
def arc(a,z,h,c,w): return line(f"M{a} 56 C{a} {h} {z} {h} {z} 54",c,w,arrow=True)
b+=arc(C[9],C[2],14,GREY,0.9)+arc(C[9],C[5],26,JADE,2.6)+arc(C[9]-3,C[6],38,JADE,1.8)
b+=T(C[5]-6,38,"a lot",6.8,JADE,700,"end")+T(C[2]-4,40,"a little",6.6,GREY,700,"end")+T(C[9],84,"dog",7.6,JADE,700)
save("lrd-pet",240,90,b)

# lrd-chain：以前一个传一个；现在大家一起看
b=T(62,13,"before: pass it on",7.4,RED,700)+T(180,13,"now: look at everyone",7.4,JADE,700)
for i in range(5):
    x=16+i*23; b+=circ(x,48,8,RED2 if i else "#ffffff",RED,1.4)+T(x,50.6,str(i+1),7,INK,700)
    if i<4: b+=line(f"M{x+9} 48 H{x+13}",RED,1.5,arrow=True)
b+=T(62,76,"four hand-offs, and it gets blurry",6.5,RED,700)
for i in range(4):
    x=136+i*20; b+=circ(x,58,8,"#ffffff",JADE,1.4)+T(x,60.6,str(i+1),7,INK,700)+line(f"M224 50 C{218} {30-(3-i)*3} {x+6} {30-(3-i)*3} {x+1} 48",JADE,1.3,arrow=True)
b+=circ(224,58,8,JADE2,JADE,1.6)+T(224,60.6,"5",7,INK,700)+T(180,78,"one step",6.8,JADE,700)
save("lrd-chain",240,86,b)

# lrd-floors：看一眼，想一想，一层一层上去
b=T(120,13,"look around, think, go up, do it again",7.4,GREY,700)
for i in range(3):
    y=66-i*19; b+=box(58,y,62,16,JADE2,JADE,2,1.3)+T(89,y+11,"look around",7,INK,700)+box(122,y,62,16,GOLD2,GOLD,2,1.3)+T(153,y+11,"think",7,INK,700)+T(50,y+11,f"floor {i+1}",6.8,GREY,700,"end")
b+=line("M196 80 V30",GREY,1.6,arrow=True)+T(202,50,"guess",6.8,JADE,700,"start")+T(202,59,"the next",6.8,JADE,700,"start")+T(202,68,"word",6.8,JADE,700,"start")
save("lrd-floors",240,90,b)
