import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *
# ag-helper：看见、想、动手
b=circ(40,30,15,BLUE2,INK,1.6)+circ(40,30,5,INK,INK,1)+T(40,64,"see",8.4,INK,700)+T(40,76,"grey sky",7.2,GREY,700)+line("M66 30 H88",GREY,1.6,arrow=True)
b+=box(98,14,44,32,JADE2,JADE,10,1.5)+T(120,33,"?!",11,JADE,700)+T(120,64,"think",8.4,INK,700)+T(120,76,"rain tomorrow",7.2,GREY,700)+line("M150 30 H172",GREY,1.6,arrow=True)
b+=line("M180 32 A20 18 0 0 1 220 32 Z",GOLD,2)+line("M200 32 V46 q0 5 5 4",GOLD,2)+T(200,64,"act",8.4,INK,700)+T(200,76,"hand it over",7.2,GREY,700)
save("ag-helper",240,86,b)
# ag-notebook：抄一次，只留要紧的
b=box(20,12,66,62,"#ffffff",INK,3,1.4)+"".join(line(f"M28 {21+i*7} H{78-(i%3)*8}",GREY,1.2) for i in range(7))+T(53,87,"everything",7.4,GREY,700)
b+=line("M96 42 H124",GOLD,1.8,arrow=True)+T(110,36,"each month",6.8,GOLD,700)+box(136,18,78,50,JADE2,JADE,3,1.5)+T(175,37,"what matters",8.2,INK,700)+line("M148 47 H202 M148 56 H188",INK,1.4)+T(175,87,"easy to find",7.4,JADE,700)
save("ag-notebook",240,94,b)
# ag-soup：每个人都加一匙盐
b="".join(person(32+i*29,28,.8,(GOLD2,JADE2,"#ffffff",GOLD2,JADE2)[i]) for i in range(5))
b+="".join(line(f"M{36+i*29} 52 L{84+(i-2)*6} 62",GREY,1,op=.7) for i in range(5))+line("M58 62 H124 L116 82 H66 Z",INK,2)+T(91,75,"soup",7.6,INK,700)
b+=T(196,34,"+1 salt",8,GOLD,700)+T(196,47,"each",8,GOLD,700)+T(196,74,"too salty!",8.2,RED,700)
save("ag-soup",240,90,b)
