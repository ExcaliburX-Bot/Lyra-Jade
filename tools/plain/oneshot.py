import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
# os-new：新同事，带他看一眼
b=person(40,36,1.05,JADE2)+T(40,82,"10 years' work",7.4,GREY,700)+person(104,36,1.05,GOLD2)+line("M118 38 H146",GOLD,1.8,arrow=True)
b+=box(154,18,64,46,"#ffffff",INK,3,1.4)+line("M154 41 H218",INK,1.1)+T(186,33,"invoices",7.8,INK,700)+circ(186,52,2.4,INK,INK,1)+T(160,82,"one look is enough",7.6,JADE,700)
save("os-new",240,90,b)
# os-coat：只折袖子，和整件拆掉
def coat(x,c,sl): return line(f"M{x-14} 22 L{x} 16 L{x+14} 22 L{x+12} 62 H{x-12} Z",c,2)+line(f"M{x-14} 22 L{x-20} {sl} M{x+14} 22 L{x+20} {sl}",c,2)
b=coat(60,JADE,42)+tick(92,30)+T(60,80,"roll up the sleeves",7.6,JADE,700)+line("M120 12 V70",INK,1,"4 4",op=.25)
b+=line("M152 20 L166 26 L160 44 Z M178 18 L194 24 L186 36 Z M164 52 L186 48 L190 62 L168 64 Z M200 44 L212 52 L202 62 Z",RED,1.8)+T(182,80,"take it all apart",7.6,RED,700)
save("os-coat",240,88,b)
# os-dumpling：讲半天，不如给一个
b=person(34,36,1.05,GOLD2)+box(52,14,70,20,"#ffffff",INK,6,1.2)+T(87,27,"thin skin, not...",7.2,GREY,700)
b+=line("M100 60 q14 -18 28 0 q-14 8 -28 0 z",INK,1.8)+line("M104 58 q3 -6 5 -1 M111 55 q3 -6 5 -1 M118 57 q3 -5 5 -1",INK,1.2)+line("M134 56 H160",GOLD,1.8,arrow=True)+person(190,36,1.05,JADE2)+T(196,82,"oh, like this!",7.8,JADE,700)
save("os-dumpling",240,90,b)
