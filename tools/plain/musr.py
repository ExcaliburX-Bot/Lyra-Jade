import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# mu-back：先定答案，再倒着写故事
b=T(120,14,"write it backwards",8,GREY,700)
for x,t,c,f in ((14,"the answer",JADE,JADE2),(90,"the clues",GOLD,GOLD2),(166,"the story",BLUE,BLUE2)): b+=box(x,30,60,30,f,c,3,1.4)+T(x+30,48.5,t,7.8,c,700)
b+=line("M76 45 H87",GREY,1.5,arrow=True)+line("M152 45 H163",GREY,1.5,arrow=True)
b+=T(120,80,"so the teacher always knows the answer",7.2,GREY,700)
save("mu-back",240,88,b)

# mu-toy：他没有看见，所以他会去旧的地方找
b=T(120,14,"where will he look?",8,GREY,700)
b+=box(24,36,46,30,BLUE2,BLUE,3,1.4)+T(47,80,"old box",7.2,BLUE,700)+box(92,36,46,30,GOLD2,GOLD,3,1.4)+circ(115,51,8,RED2,RED,1.4)+T(115,80,"new box",7.2,GOLD,700)
b+=line("M50 32 C62 20 100 20 112 32",GREY,1.4,dash="3 3",arrow=True)
b+=line("M156 26 V74",GREY,3)+person(190,42,.95,JADE2)+T(190,82,"he was outside",7,JADE,700)
save("mu-toy",240,89,b)

# mu-look：“仔细找”没有用，告诉他找哪里才有用
b=T(120,14,"two ways to help",8,GREY,700)
b+=person(28,48,1,GOLD2)+box(46,30,60,18,"#ffffff",GREY,3,1.2)+T(76,41.8,"think harder!",6.8,INK,700)+T(76,66,"65 → 66",9,RED,700)
b+=line("M120 26 V84",GREY,1)+person(140,48,1,GOLD2)+box(158,30,68,18,"#ffffff",JADE,3,1.2)+T(192,41.8,"check these three",6.8,INK,700)+T(192,66,"65 → 80",9,JADE,700)
b+=T(120,94,"right answers out of 100, mystery stories",7,GREY,700)
save("mu-look",240,101,b)

# mu-first：先认定了，再找理由
b=T(120,14,"decided first, looked later",8,GREY,700)
b+=person(28,50,1.05,GOLD2)+box(46,26,56,20,RED2,RED,3,1.4)+T(74,39,"“it was the cat”",6.6,RED,700)
b+=line("M108 40 H124",GREY,1.5,arrow=True)
b+=box(130,26,44,36,"#ffffff",JADE,3,1.4)+T(152,41,"paw print",6.6,INK,700)+tick(152,52,JADE,1)
b+=box(182,26,46,36,"#ffffff",GREY,3,1.2,)+T(205,41,"crumbs on",6.4,GREY,700)+T(205,50,"brother",6.4,GREY,700)
b+=T(152,78,"told us",7,JADE,700)+T(205,78,"left out",7,RED,700)
save("mu-first",240,87,b)

# mu-count：不读故事，数哪个地方说得最多
b=T(120,14,"no reading, just counting",8,GREY,700)
for i,(t,n,c,f) in enumerate((("desk",7,JADE,JADE2),("piano",4,GREY,"#ffffff"),("booth",3,GREY,"#ffffff"))):
    y=26+i*18; b+=T(16,y+9.5,t,7.4,INK,700,"start")+"".join(box(48+k*12,y,9,12,f,c,1.5,1.2) for k in range(n))
b+=line("M140 32 H156",GREY,1.5,arrow=True)+box(162,22,62,22,JADE2,JADE,3,1.4)+T(193,36,"“the desk!”",7.6,JADE,700)
b+=T(193,62,"beats some models",7,GOLD,700)
save("mu-count",240,86,b)

# mu-chap：一章一章分开写，前后就对不上了
b=T(120,14,"chapters written one at a time",8,GREY,700)
b+=box(18,28,84,36,BLUE2,BLUE,3,1.4)+T(60,43,"chapter one",6.8,BLUE,700)+T(60,55,"“the rink was empty”",6.8,INK,700)
b+=box(138,28,84,36,GOLD2,GOLD,3,1.4)+T(180,43,"chapter two",6.8,GOLD,700)+T(180,55,"“during a game”",6.8,INK,700)
b+=cross(120,46,RED,1.3)+T(120,82,"they do not match",7.4,RED,700)
save("mu-chap",240,90,b)
