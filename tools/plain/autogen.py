import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def say(x,y,w,t,f="#ffffff",c=GREY,tc=INK): return box(x,y,w,13,f,c,4,1.3)+T(x+w/2,y+9.4,t,7,tc,700)

# ag-kitchen：一个写菜谱，一个真去炒
b=T(120,14,"one writes the recipe, one really cooks",8,GREY,700)
b+=person(28,46,1.2,BLUE2)+T(28,90,"writer",7.5,BLUE,700)
b+=person(212,46,1.2,JADE2)+T(212,90,"cook",7.5,JADE,700)
b+=say(62,26,82,"add 3 eggs",BLUE2,BLUE)+line("M148 32 H190",BLUE,1.4,arrow=True)
b+=say(96,46,82,"no eggs left!",RED2,RED)+line("M92 52 H50",RED,1.4,arrow=True)
b+=say(62,66,82,"then buy eggs",BLUE2,BLUE)+line("M148 72 H190",BLUE,1.4,arrow=True)
save("ag-kitchen",240,98,b)

# ag-argue：光吵没用，数一数
b=T(120,14,"arguing is not checking",8,GREY,700)
b+=person(30,50,1.1,RED2)+person(88,50,1.1,RED2)+say(11,21,38,"it's 7!",RED2,RED)+say(69,21,38,"it's 9!",RED2,RED)+T(59,93,"all talk",7.5,RED,700)
b+=line("M120 22 V95",GREY,1,"3 3")
b+=person(148,50,1.1,JADE2)+box(172,34,48,38,"#ffffff",JADE,3,1.6)+T(196,51,"3 + 5",8,INK,700)+T(196,64,"= 8",8.4,JADE,700)+T(182,93,"count it",7.5,JADE,700)
save("ag-argue",240,101,b)

# ag-hint：转圈的时候，有人提醒一句
b=T(120,14,"stuck in a loop? one hint is enough",8,GREY,700)
b+=person(46,48,1.2,RED2)+path("M24 34 A26 22 0 1 1 26 66",stroke=RED,sw=1.7)+line("M31 70 L25 65 L32 61",RED,1.7)+T(50,95,"push, push, push",7.4,RED,700)
b+=say(102,45,62,"try pulling",JADE2,JADE)+line("M99 52 H80",JADE,1.7,arrow=True)+person(192,48,1.2,JADE2)+T(190,95,"a friend nearby",7.4,JADE,700)
save("ag-hint",240,103,b)

# ag-second：自己查自己，看不出错
def paper(x,c): return box(x,30,34,42,"#ffffff",c,3,1.5)+rows(x+6,39,22,2,GREY,7,0)+T(x+17,64,"2+2=5",7.4,RED,700)
b=T(120,14,"a second pair of eyes",8,GREY,700)
b+=person(28,46,1.1,GOLD2)+paper(48,GREY)+T(99,46,"looks",7.4,INK,700)+T(99,56,"fine!",7.4,INK,700)+T(60,91,"checks own work",7.4,RED,700)
b+=line("M121 24 V93",GREY,1,"3 3")
b+=person(146,46,1.1,JADE2)+paper(168,JADE)+cross(214,52,RED,1.3)+T(181,91,"someone else checks",7.4,JADE,700)
save("ag-second",240,99,b)

# ag-bye：谁都不说停
b=T(120,14,"nobody knows how to stop",8,GREY,700)
b+=person(24,50,1.2,BLUE2)+person(216,50,1.2,GOLD2)
for i,(x,t,f,c) in enumerate(((46,"thanks!",BLUE2,BLUE),(110,"no, thank you!",GOLD2,GOLD),(46,"no, thank you!",BLUE2,BLUE),(110,"no, no, thank you!",GOLD2,GOLD))): b+=say(x,22+i*16,82,t,f,c)
b+=T(120,97,"three hours later...",7.4,RED,700)
save("ag-bye",240,105,b)

# ag-split：分头找可以，一起穿一根针不行
b=T(120,14,"some jobs split, some don't",8,GREY,700)
for i in range(3): b+=person(24+i*34,36,.8,JADE2)+box(13+i*34,66,22,12,"#ffffff",JADE,2,1.3)+T(24+i*34,74.7,"ABC"[i],7,JADE,700)
b+=T(58,91,"search 3 shelves",7.5,JADE,700)+line("M120 24 V94",GREY,1,"3 3")
for i in range(3): b+=person(150+i*30,36,.8,RED2)
b+=line("M150 73 H214",INK,1.8)+f"<ellipse cx='147' cy='73' rx='4.5' ry='2.6' fill='#ffffff' stroke='{INK}' stroke-width='1.4'/>"+path("M147 73 C136 66 134 80 128 72",stroke=RED,sw=1.4)+T(181,91,"thread one needle",7.5,RED,700)
save("ag-split",240,99,b)
