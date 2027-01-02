import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
# im-race：画了跑道，每年来比
b=line("M14 66 H226",INK,1.8)+line("M206 20 V66",RED,2)+box(190,12,16,10,RED2,RED,1,1.2)
for i,(x,c) in enumerate(((34,"#ffffff"),(78,GOLD2),(128,GOLD2),(176,JADE2))): b+=person(x,34,.95,c)
b+=T(34,80,"year 1",7.6,GREY,700)+T(176,80,"year 5",7.6,JADE,700)+T(104,16,"same track, every year",7.8,INK,700)
save("im-race",240,88,b)
# im-shop：没说清楚
b=person(36,38,1,GOLD2)+box(54,14,62,20,"#ffffff",INK,6,1.2)+T(85,27,"some greens",7.6,INK,700)+person(204,38,1,JADE2)+T(146,24,"?",13,GOLD,700)
for i in range(5): b+=circ(132+i*13,56-(i%2)*4,6,JADE2 if i%2 else GOLD2,INK,1.1)
b+=T(158,80,"not what I meant",7.8,RED,700)
save("im-shop",240,88,b)
# im-two：各怕各的
b=T(62,14,"person",8,JADE,700)+T(180,14,"machine",8,GOLD,700)+line("M120 20 V82",INK,1,"4 4",op=.25)
b+=person(34,38,1,JADE2)+line("M58 62 L72 48",INK,1.6)+T(92,44,"tiny pin: ok",7.2,JADE,700)+T(86,76,"which bird?",7.4,RED,700)
b+=box(138,28,30,26,GOLD2,GOLD,5,1.5)+circ(147,39,2.4,INK,INK,1)+circ(159,39,2.4,INK,INK,1)+T(200,40,"bird: ok",7.4,JADE,700)+T(192,76,"where's the pin?",7.4,RED,700)
save("im-two",240,88,b)
