import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
# ip-note：桌上的纸条，不知道是谁写的
b=person(40,36,1.1,JADE2)+T(40,82,"sitter",7.6,GREY,700)+box(78,24,86,34,GOLD2,GOLD,3,1.4)+T(121,38,"Give the key",7.8,INK,700)+T(121,50,"to the man outside",7.4,INK,700)
b+=line("M64 70 H176",INK,2)+person(206,36,1.1,RED2)+T(206,82,"stranger",7.6,RED,700)+T(121,82,"who wrote this?",7.6,GREY,700)
save("ip-note",240,92,b)
# ip-tape：三段话接成一条
b=T(120,15,"all one strip to the AI",8,GREY,700)
for x,w,t in ((14,58,"what you said"),(72,62,"the web page"),(134,46,"an email")): b+=box(x,26,w,24,"#ffffff",INK,0,1.2)+T(x+w/2,41,t,7.4,INK,700)
b+=line("M184 38 H198",GREY,1.6,arrow=True)+box(202,24,26,28,JADE2,JADE,6,1.4)+T(215,41.5,"AI",9,INK,700)
b+=line("M104 52 V62",RED,1.6)+T(104,74,"an order hidden here",7.8,RED,700)
save("ip-tape",240,84,b)
# ip-sales：很会聊天的推销员
b=person(40,40,1.1,GOLD2)
for x,t in ((62,"nice dog!"),(120,"your name?"),(178,"a gift...")): b+=box(x,18,52,20,"#ffffff",GOLD,6,1.2)+T(x+26,31,t,7.2,INK,700)
b+=line("M116 28 H118 M174 28 H176",GREY,1.4)+T(140,62,"nobody told it how to ask",8,RED,700)
save("ip-sales",240,84,b)
