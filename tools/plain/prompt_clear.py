import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# pcl-fruit：一句“买点水果”，买回来什么都有可能
b=box(14,30,72,24,"#ffffff",INK,5,1.4)+T(50,45,"some fruit, please",6.9,INK,700)
for y,t,ok in ((16,"apples",1),(42,"a durian",0),(68,"ten melons",0)):
    b+=line(f"M90 42 C108 42 112 {y+7} 126 {y+7}",GREY,1.4,arrow=True)+box(130,y-2,72,18,JADE2 if ok else GOLD2,JADE if ok else GOLD,3,1.2)+T(166,y+10,t,7.6,INK,700)+T(214,y+11,"?",10,GOLD if not ok else JADE,700)
save("pcl-fruit",240,92,b)

# pcl-room：“收干净”没有尺寸，三个勾才看得出做完没有
b=T(62,14,"tidy up nicely",7.6,GREY,700)+T(180,14,"done when...",7.6,JADE,700)
b+=box(24,24,76,50,"#ffffff",GREY,4,1.3)+T(62,55,"?",20,GOLD,700)+line("M106 49 H126",GREY,1.6,arrow=True)
b+=box(130,22,100,56,"#ffffff",JADE,4,1.4)
for i,t in enumerate(("no clothes on floor","books on shelf","bed made")): b+=tick(140,34+i*16,JADE,.7)+T(149,36.5+i*16,t,6.9,INK,700,"start")
save("pcl-room",240,86,b)

# pcl-note：把纸条给新来的同学，他看得懂，AI 多半也看得懂
b=box(14,24,56,40,GOLD2,GOLD,3,1.4)+T(42,14,"your note",7.4,GREY,700)
for y in (34,43,52): b+=line(f"M22 {y} H62",GOLD,1.4)
b+=line("M76 44 H98",GREY,1.6,arrow=True)+circ(120,34,9,JADE2,JADE,1.5)+line("M106 64 C106 50 134 50 134 64",JADE,1.6)+T(120,14,"a new classmate",7.4,GREY,700)
b+=line("M142 38 L160 28",GREY,1.4,arrow=True)+line("M142 48 L160 58",GREY,1.4,arrow=True)
b+=box(164,17,66,20,JADE2,JADE,3,1.2)+T(197,30,"gets it: send",7,INK,700)+box(164,49,66,20,RED2,RED,3,1.2)+T(197,62,"lost: fix it",7,INK,700)
save("pcl-note",240,78,b)
