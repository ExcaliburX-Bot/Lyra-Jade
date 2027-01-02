import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
# sy-mirror：镜子只说好听的，衣服其实穿反了
b=person(56,34,1.25,JADE2)+T(56,82,"shirt inside out",7.4,GREY,700)
b+=box(104,14,44,62,BLUE2,INK,20,1.6)+person(126,34,1,"#ffffff")
b+=box(160,26,66,22,"#ffffff",JADE,6,1.3)+T(193,40,"looks great!",8,JADE,700)
save("sy-mirror",240,92,b)
# sy-clerk：十块？八块！
b=person(36,38,1,GOLD2)+box(54,18,44,20,"#ffffff",INK,6,1.2)+T(76,31,"10?",9.5,INK,700)
b+=person(204,38,1,JADE2)+box(106,18,80,20,"#ffffff",RED,6,1.2)+T(146,31,"sorry... 8!",8.6,RED,700)
b+=box(92,52,56,26,GOLD2,GOLD,3,1.4)+T(120,69,"tag: 10",9,INK,700)
save("sy-clerk",240,92,b)
# sy-apple：隔着玻璃挑
b=box(20,12,200,52,BLUE2,INK,6,1.2)+circ(76,40,16,RED2,RED,2)+line("M76 24 q3 -7 9 -7",INK,1.6)+circ(83,44,2.6,INK,INK,1)
b+=line("M66 32 q3 -5 8 -5","#ffffff",2.4)+circ(164,40,16,JADE2,JADE,2)+line("M164 24 q3 -7 9 -7",INK,1.6)
b+=line("M156 36 l4 3 M168 45 l4 -2 M160 48 l3 2",GREY,1.5)+T(76,78,"shiny, has a worm",7.6,RED,700)+T(164,78,"plain, sweet",7.6,JADE,700)
save("sy-apple",240,88,b)
# sy-side：只听了一边
b=person(50,38,1,JADE2)+box(66,16,58,22,"#ffffff",JADE,6,1.3)+T(95,30,"my side",8.4,INK,700)
b+=person(190,38,1,GOLD2)+box(136,16,38,22,"#ffffff",GREY,6,1.3,"3 3")+T(155,30,"...",10,GREY,700)
b+=T(120,80,"only one has spoken",8,GREY,700)
save("sy-side",240,90,b)
