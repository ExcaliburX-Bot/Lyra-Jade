import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# sv-show：说不清楚的，一张图就清楚
b=T(120,14,"some problems you have to see",8,GREY,700)
b+=box(14,28,96,42,"#ffffff",GREY,3,1.2)+T(62,45,"“the button sits",7,INK,700)+T(62,56,"a bit wrong”",7,INK,700)+T(62,84,"in words",7.2,RED,700)
b+=box(130,28,96,42,"#ffffff",JADE,3,1.4)+line("M138 38 H200 M138 45 H190",GREY,1.4)+box(196,54,38,11,GOLD2,GOLD,2,1.4)+T(178,84,"in a picture",7.2,JADE,700)
save("sv-show",240,92,b)

# sv-recipe：照死的步骤，换一个厨房就不会了
b=T(120,14,"a new place, two ways to work",8,GREY,700)
b+=T(66,29,"fixed steps",7.2,RED,700)+T(182,29,"look, try, look again",7.2,JADE,700)+line("M120 24 V86",GREY,1)
for i in range(3): b+=box(16+i*34,40,26,18,RED2 if i==0 else "#ffffff",RED if i==0 else GREY,2,1.3)+T(29+i*34,52,str(i+1),8,RED if i==0 else GREY,700)
b+=cross(29,70,RED,1.2)+T(76,73,"stuck at step one",6.6,RED,700)
b+=circ(154,50,9,JADE2,JADE,1.4)+circ(182,62,9,JADE2,JADE,1.4)+circ(210,50,9,JADE2,JADE,1.4)+line("M163 53 L172 58",JADE,1.4,arrow=True)+line("M191 58 L200 53",JADE,1.4,arrow=True)+tick(210,50,JADE,1)
save("sv-recipe",240,92,b)

# sv-drop：拿走图片，少修好三个
b=T(120,14,"same AI, with and without the picture",8,GREY,700)
for i,(t,n,c,f) in enumerate((("with",16,JADE,JADE2),("without",13,GOLD,GOLD2))):
    y=30+i*22; b+=T(58,y+10,t,7.4,INK,700,"end")
    for j in range(n): b+=box(64+j*9,y,7,14,f,c,1,1.1)
    b+=T(70+n*9,y+10.4,str(n),8.4,c,700,"start")
b+=T(120,86,"fixed, out of about 100",7,GREY,700)
save("sv-drop",240,94,b)

# sv-cam：多给它一部相机，花的钱多了，修好的没有变多
b=T(120,14,"gave it a camera too",8,GREY,700)
b+=box(36,30,34,24,BLUE2,BLUE,3,1.4)+circ(53,42,7,"#ffffff",BLUE,1.4)+box(42,26,10,5,BLUE2,BLUE,1,1.1)
b+=T(94,46,"cost",7.6,INK,700,"start")+T(150,46,"about double",8,RED,700,"start")+T(94,68,"fixed",7.6,INK,700,"start")+T(150,68,"12 → 11",8,GREY,700,"start")
save("sv-cam",240,82,b)

# sv-dots：修好的六十三个，四十一个来自同一个项目
b=T(120,14,"63 fixed, but where?",8,GREY,700)
def dots(x0,n,c,f,per):
    return "".join(circ(x0+(i%per)*7,32+(i//per)*8,2.7,f,c,.9) for i in range(n))
b+=dots(20,41,JADE,JADE2,10)+dots(114,15,GOLD,GOLD2,6)+dots(178,7,RED,RED2,6)
b+=T(52,82,"41 in one project",6.8,JADE,700)+T(132,82,"15 in another",6.8,GOLD,700)+T(200,82,"7 in the other 10",6.8,RED,700)
save("sv-dots",240,90,b)

# sv-pair：现在这样，应该那样
b=T(120,14,"the best way to ask for a fix",8,GREY,700)
for x,t,c,dx in ((22,"now",RED,14),(134,"should be",JADE,0)):
    b+=box(x,26,84,42,"#ffffff",c,3,1.5)+box(x+22+dx*1.4,40,40,14,GOLD2,GOLD,2,1.3)+T(x+42,82,t,7.8,c,700)
b+=line("M110 47 H128",GREY,1.5,arrow=True)
save("sv-pair",240,90,b)
