import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
# gd-door：穿得普通的被拦下来
b=box(108,12,30,58,"#ffffff",INK,3,1.6)+T(123,44,"gate",7.8,GREY,700)
b+=person(190,34,1,GOLD2)+line("M176 40 H146",JADE,1.8,arrow=True)+tick(162,28)+T(190,78,"fancy clothes",7.4,GREY,700)
b+=person(50,34,1,"#ffffff")+line("M66 40 H94",GREY,1.8)+cross(99,40,RED,1.2)+T(50,78,"plain clothes",7.4,GREY,700)
save("gd-door",240,88,b)
# gd-guess：下一个字好不好猜
b=box(14,20,112,24,"#ffffff",INK,6,1.3)+T(70,35.5,"I brush my ___",8.6,INK,700)+line("M130 32 H150",GREY,1.6,arrow=True)+box(156,20,68,24,JADE2,JADE,6,1.4)+T(190,35.5,"teeth",9,INK,700)
b+=T(70,62,"easy to guess",8,GOLD,700)+T(190,62,"AI? or a child?",8,RED,700)
save("gd-guess",240,76,b)
