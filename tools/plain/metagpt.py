import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def say(x,y,w,t,f="#ffffff",c=GREY,tc=INK): return box(x,y,w,13,f,c,4,1.3)+T(x+w/2,y+9.4,t,7,tc,700)

# mtg-line：一人一道工序，交的是单子
b=T(120,14,"each one hands over a written sheet",8,GREY,700)
for i,(t,f) in enumerate((("what",BLUE2),("how",GOLD2),("build",JADE2),("test",RED2))):
    x=26+i*62; b+=person(x,46,1.1,f)+T(x,89,t,7.6,INK,700)
    if i<3: b+=box(x+21,36,18,24,"#ffffff",JADE,2,1.4)+rows(x+25,42,10,3,JADE,5,1)+line(f"M{x+20} 70 H{x+42}",GREY,1.4,arrow=True)
save("mtg-line",240,97,b)

# mtg-whisper：传话越传越走样
b=T(120,14,"pass it on by mouth, and it changes",8,GREY,700)
for i,(t,c,f) in enumerate((("buy a blue hat",BLUE,BLUE2),("buy a blue cat",GOLD,GOLD2),("bring two cats",RED,RED2))):
    x=42+i*78; b+=say(x-35,22,70,t,f,c)+person(x,54,1.1,f)
    if i<2: b+=line(f"M{x+20} 62 H{x+54}",GREY,1.4,arrow=True)
b+=T(120,98,"write it down instead",7.6,JADE,700)
save("mtg-whisper",240,106,b)

# mtg-board：贴在公告板上，各看各的
b=T(120,14,"one board, everyone takes what they need",8,GREY,700)
b+=box(74,24,92,46,WARM,INK,3,1.6)
for x,f,c in ((81,BLUE2,BLUE),(109,GOLD2,GOLD),(137,JADE2,JADE)): b+=box(x,32,22,28,f,c,2,1.3)+rows(x+4,40,14,3,c,6,2)
b+=person(28,48,1.1,BLUE2)+line("M44 48 H72",BLUE,1.5,arrow=True)+T(32,91,"puts one up",7.4,BLUE,700)
b+=person(212,48,1.1,JADE2)+line("M168 48 H194",JADE,1.5,arrow=True)+T(206,91,"takes just one",7.4,JADE,700)
save("mtg-board",240,99,b)

# mtg-run：看着没问题，骑一下才知道
def bike(x,y,c): return circ(x,y,10,"#ffffff",c,1.8)+circ(x+32,y,10,"#ffffff",c,1.8)+line(f"M{x} {y} L{x+10} {y-14} H{x+25} L{x+32} {y} M{x+10} {y-14} L{x+16} {y} L{x+25} {y-14} M{x+25} {y-14} L{x+23} {y-20} H{x+29} M{x+7} {y-17} H{x+13}",c,1.7)
b=T(120,14,"looking is not riding",8,GREY,700)
b+=person(22,48,1.0,GOLD2)+bike(52,66,INK)+T(58,34,"looks fine",7.4,INK,700)+T(56,92,"just looked",7.5,RED,700)
b+=line("M120 24 V94",GREY,1,"3 3")
b+=bike(152,66,INK)+person(170,30,.8,JADE2)+circ(204,72,4,GOLD2,GOLD)+T(210,54,"lost a bolt",7.4,RED,700)+T(178,92,"took a ride",7.5,JADE,700)
save("mtg-run",240,100,b)

# mtg-mixup：要的是画板，写成了量颜色的
b=T(120,14,"wrong on line one, wrong to the end",8,GREY,700)
b+=person(24,44,1.1,BLUE2)+box(44,30,44,34,"#ffffff",BLUE,3,1.5)+path("M50 56 C56 38 62 60 68 44 C72 36 78 52 82 42",stroke=RED,sw=1.7)+T(52,88,"I want to draw",7.4,BLUE,700)
b+=line("M96 48 H126",GREY,1.5,arrow=True)
b+=box(134,30,44,34,"#ffffff",RED,3,1.5)
for i,c in enumerate((RED,GOLD,JADE,BLUE)): b+=box(139+i*9,36,7,12,c,c,1,.8)
b+=T(156,59,"12, 88, 40",7,INK,700)+person(204,44,1.1,RED2)+T(180,88,"a color meter!",7.4,RED,700)
save("mtg-mixup",240,96,b)

# mtg-stamp：没翻开就盖章
b=T(120,14,"a stamp is not a check",8,GREY,700)
b+=person(28,46,1.1,RED2)
for i in range(3): b+=box(56+i*5,64-i*5,40,10,"#ffffff",GREY,1,1.3)
b+=box(66,24,34,14,JADE2,JADE,3,1.5)+T(83,34,"PASS",7.6,JADE,700)+line("M83 39 V48",JADE,1.4,arrow=True)+T(62,91,"never opened it",7.4,RED,700)
b+=line("M120 24 V93",GREY,1,"3 3")
b+=person(146,46,1.1,JADE2)+box(168,30,40,44,"#ffffff",JADE,3,1.6)
for i in range(3): b+=rows(181,38+i*13,21,1,GREY)
b+=tick(174,38)+tick(174,51)+cross(174,64)+T(180,91,"line by line",7.4,JADE,700)
save("mtg-stamp",240,99,b)
