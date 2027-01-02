import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
# ps-lift：电梯坏了，楼梯忽然很高
b=box(28,16,44,58,"#ffffff",INK,3,1.5)+line("M50 16 V74",INK,1.2)+cross(50,45,RED,2.6)+T(50,86,"lift broken",7.4,RED,700)
b+=person(100,46,1,JADE2)+line("M124 76 H140 V64 H156 V52 H172 V40 H188 V28 H204 V16 H222",INK,2)+T(178,86,"so many steps...",7.6,GREY,700)
save("ps-lift",240,96,b)
# ps-check：先走两步看看
b=T(62,14,"who is hurt?",7.8,GREY,700)+T(180,14,"walk first, then race",7.8,JADE,700)
for i in range(3): b+=person(30+i*32,38,.9,GOLD2 if i==1 else "#ffffff")
b+=line("M116 48 H132",GREY,1.6,arrow=True)
for i in range(3): b+=person(152+i*30,38,.9,JADE2)
b+=T(62,80,"looks the same",7.4,GOLD,700)+T(182,80,"fair start",7.4,JADE,700)
save("ps-check",240,88,b)
# ps-ruler：借尺还是借手
b=box(24,20,70,13,GOLD2,GOLD,2,1.3)+"".join(line(f"M{32+i*9} 20 V{27 if i%2 else 25}",INK,1) for i in range(7))+T(59,48,"lend a ruler",8,INK,700)+T(59,62,"tomorrow: can do it",7.2,JADE,700)
b+=line("M120 12 V74",INK,1,"4 4",op=.25)+line("M150 28 H214",INK,2.4)+line("M206 20 L214 28 L204 32",GOLD,2.2)+T(182,48,"draw it for him",8,INK,700)+T(182,62,"tomorrow: asks again",7.2,RED,700)
save("ps-ruler",240,82,b)
