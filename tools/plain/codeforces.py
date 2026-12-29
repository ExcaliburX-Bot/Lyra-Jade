import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# cf-cliff：老题会，新题不会
b=T(120,14,"easy problems, same AI",8,GREY,700)
for i,(t,n,c,f) in enumerate((("old ones",81,JADE,JADE2),("new ones",12,RED,RED2))):
    y=28+i*23; b+=T(62,y+11,t,7.4,INK,700,"end")+box(68,y,n*1.6,16,f,c,2,1.4)+T(74+n*1.6,y+11.5,str(n),8.4,c,700,"start")
b+=T(120,86,"solved out of 100",7,GREY,700)
save("cf-cliff",240,94,b)

# cf-twin：旧题一个领先很多，新题两个差不多
b=T(120,14,"two AIs, old and new problems",8,GREY,700)
for k,(lab,p,q) in enumerate((("old problems",73,23),("new problems",11.5,12.5))):
    x=30+k*112; b+=line(f"M{x} 76 H{x+76}",INK,1.4)
    for j,(n,c,f) in enumerate(((p,BLUE,BLUE2),(q,GOLD,GOLD2))): h=n*.62; b+=box(x+10+j*32,76-h,24,h,f,c,1.5,1.3)+T(x+22+j*32,72-h,str(round(n)) if n>20 else str(n),7,c,700)
    b+=T(x+38,88,lab,7.2,GREY,700)
save("cf-twin",240,96,b)

# cf-seen：看过很多次、看过一次、没有看过
b=T(120,14,"how often has it seen this one?",8,GREY,700)
for i,(t,k,c,f) in enumerate((("years old",9,JADE,JADE2),("a year old",3,GOLD,GOLD2),("brand new",0,RED,RED2))):
    x=14+i*74; b+=box(x,26,64,36,"#ffffff",GREY,3,1.2)
    for j in range(k): b+=box(x+7+(j%5)*10.4,31+(j//5)*14,8,10,f,c,1,1)
    if k==0: b+=T(x+32,48,"nothing",7,RED,700)
    b+=T(x+32,75,t,7.2,c,700)
b+=T(120,92,"pages about it on the internet",7,GREY,700)
save("cf-seen",240,100,b)

# cf-first：题目里给的例子，自己都没有对过
b=T(120,14,"it missed the example in the question",8,GREY,700)
b+=box(24,26,88,44,"#ffffff",GREY,3,1.3)+T(68,40,"for example:",6.8,GREY,700)+T(68,54,"2 and 3 gives 5",7.4,INK,700)
b+=line("M116 48 H134",GREY,1.5,arrow=True)+box(140,26,76,44,RED2,RED,3,1.4)+T(178,40,"the program:",6.8,GREY,700)+T(178,54,"2 and 3 gives 6",7.4,RED,700)
b+=T(120,86,"a check it could have done itself",7.2,GREY,700)
save("cf-first",240,94,b)

# cf-date：考题的日子，要比它读书的日子晚
b=T(120,14,"check the date first",8,GREY,700)
b+=line("M20 52 H222",INK,1.6,arrow=True)+line("M120 32 V72",RED,1.6,dash="4 3")+T(120,29,"it stopped reading here",6.8,RED,700)
b+=box(42,44,44,16,"#eeeeee",GREY,3,1.2)+T(64,54.8,"old test",7,INK,700)+box(154,44,44,16,JADE2,JADE,3,1.3)+T(176,54.8,"new test",7,INK,700)
b+=T(64,84,"may be memory",7.2,GREY,700)+T(176,84,"shows real skill",7.2,JADE,700)
save("cf-date",240,92,b)

# cf-kid：背过的歌，和没听过的歌
b=T(120,14,"knows the song, or knows the notes?",8,GREY,700)
b+=person(46,42,1,GOLD2)+T(46,83,"learned by heart",7,JADE,700)+tick(82,46,JADE,1.4)
b+=line("M120 26 V84",GREY,1)+person(162,42,1,GOLD2)+T(162,83,"a new song",7,RED,700)+T(200,54,"?",22,RED,700)
save("cf-kid",240,90,b)
