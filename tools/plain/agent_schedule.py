import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# agh-new：每天来的都是新的代班
b=T(120,14,"a new helper every day. leave a full note",7.4,GREY,700)
for i,d in enumerate(("Mon","Tue","Wed")):
    x=40+i*80; b+=circ(x-14,40,7,JADE2 if i%2==0 else GOLD2,INK,1.4)+line(f"M{x-14} 47 V60 M{x-22} 53 H{x-6}",INK,1.6)+box(x,34,24,28,"#ffffff",JADE,2,1.3)
    for k in range(3): b+=line(f"M{x+5} {42+k*7} H{x+19}",GREY,1.3)
    b+=T(x,76,d,7.2,INK,700)
save("agh-new",240,84,b)

# agh-bell：守夜人每个钟头敲一下，没有声音才要担心
b=T(120,14,"the watchman rings every hour",7.6,GREY,700)
for i in range(5):
    x=34+i*43; ok=i!=3
    b+=line(f"M{x-8} 50 C{x-8} 32 {x+8} 32 {x+8} 50 Z",GOLD if ok else GREY,1.8)+T(x,66,("1 am","2 am","3 am","4 am","5 am")[i],6.8,INK if ok else RED,700)
    b+=(line(f"M{x-13} 36 L{x-16} 32 M{x+13} 36 L{x+16} 32",GOLD,1.5) if ok else T(x,80,"silence?!",7,RED,700))
save("agh-bell",240,86,b)

# agh-pile：没有人看的信，越堆越高
b=T(62,14,"week 1",7.4,JADE,700)+T(180,14,"week 6",7.4,RED,700)
b+=box(44,60,36,8,JADE2,JADE,1,1.2)+T(62,82,"read it",7.2,JADE,700)
for i in range(6): b+=box(160+(i%2)*4,62-i*7,36,8,"#ffffff",RED,1,1.2)
b+=T(180,82,"nobody reads it: turn it off",6.6,RED,700)
save("agh-pile",240,88,b)
