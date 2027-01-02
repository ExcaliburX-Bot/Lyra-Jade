import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
# ts-shadow：隔着窗帘看影子
b=box(70,10,100,64,GOLD2,INK,3,1.6)+line("M120 10 V74",INK,1,op=.3)
b+=f"<g opacity='.75'>{person(108,26,1.25,INK)}</g>"+line("M122 48 L140 40",INK,4)+line("M146 30 V52",RED,2,arrow=True)+line("M152 52 V30",RED,2,arrow=True)
b+=line("M96 66 H152",INK,2)+T(120,88,"up, down, up: chopping!",8,JADE,700)
save("ts-shadow",240,96,b)
# ts-clock：两张照片，还是直接说走了五格
def clk(x,y,a): 
    import math
    return circ(x,y,17,"#ffffff",INK,1.6)+line(f"M{x} {y} V{y-9}",INK,2)+line(f"M{x} {y} L{x+13*math.sin(a):.1f} {y-13*math.cos(a):.1f}",GOLD,2)
b=clk(34,36,0)+clk(78,36,0.52)+T(56,74,"how long?",7.8,GREY,700)+line("M110 12 V78",INK,1,"4 4",op=.25)
b+=clk(150,36,0.52)+line("M153 17 A19 19 0 0 1 166 23",RED,2.4,arrow=True)+box(176,26,52,20,JADE2,JADE,6,1.3)+T(202,39.5,"+5 min",8.2,INK,700)+T(176,74,"someone did the sum",7.6,JADE,700)
save("ts-clock",240,86,b)
# ts-piano：一起练，最后各弹各的
b=person(36,30,.95,JADE2)+person(72,30,.95,GOLD2)+box(20,62,70,14,"#ffffff",INK,2,1.4)+"".join(line(f"M{28+i*9} 62 V76",INK,1) for i in range(7))+T(55,90,"practise together",7.4,GREY,700)
b+=line("M100 56 L132 34",GREY,1.6,arrow=True)+line("M100 62 L132 74",GREY,1.6,arrow=True)+box(140,20,84,22,JADE2,JADE,6,1.3)+T(182,34.5,"big piece",8,INK,700)+box(140,64,84,22,GOLD2,GOLD,6,1.3)+T(182,78.5,"small piece",8,INK,700)
save("ts-piano",240,98,b)
