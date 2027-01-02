import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# agt-ride：问路、坐火车、坐出租车
b=""
for x0,t,c in ((6,"ask the way",GREY),(84,"take the train",GOLD),(162,"take a taxi",JADE)): b+=T(x0+36,14,t,7.3,c,700)
b+=box(14,26,56,18,"#ffffff",GREY,6,1.3)+T(42,38,"turn left",7,INK,700)+T(42,60,"you walk",7,GREY,700)
b+=line("M88 52 H152",INK,1.6)+line("M88 57 H152",INK,1.6)
for i in range(6): b+=line(f"M{93+i*11} 50 V59",INK,1.2)
b+=box(100,32,40,17,GOLD2,GOLD,3,1.4)+T(120,72,"same track",7,GOLD,700)
b+=line("M170 62 C178 40 190 66 200 44 C206 32 214 40 222 28",JADE,1.8,arrow=True)+box(163,50,22,12,JADE2,JADE,3,1.3)+T(198,76,"it picks the road",6.6,JADE,700)
save("agt-ride",240,84,b)

# agt-steps：每一步都差一点点，二十步以后
b=T(120,14,"each step 95% right. after 20 steps: 36%",7.5,GREY,700)
for i in range(20):
    h=46*(.95**(i+1)); c,f=(JADE,JADE2) if i<7 else (GOLD,GOLD2) if i<14 else (RED,RED2); b+=box(24+i*9.8,72-h,7.4,h,f,c,1,1)
b+=line("M20 73 H222",INK,1.6)+T(28,84,"step 1",6.8,GREY,700)+T(212,84,"step 20",6.8,GREY,700)
save("agt-steps",240,90,b)

# agt-keys：只给一把，不要给整串
b=T(62,14,"only the key it needs",7.1,JADE,700)+T(180,14,"the whole key ring",7.1,RED,700)
def key(x,y,c): return circ(x,y,5.5,"#ffffff",c,1.8)+line(f"M{x} {y+5.5} V{y+24} M{x} {y+18} H{x+5} M{x} {y+23} H{x+5}",c,1.8)
b+=key(62,30,JADE)+T(62,68,"garden shed",7,INK,700)
b+=circ(180,26,7,"none",RED,1.6)
for i,x in enumerate((152,166,180,194,208)): b+=key(x,34,RED)
b+=T(180,74,"house, car, safe, ...",7,INK,700)
save("agt-keys",240,82,b)
