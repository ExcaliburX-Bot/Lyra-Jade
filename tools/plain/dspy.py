import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def hat(x,y): return path(f"M{x-6} {y-5} V{y-10} Q{x-10.5} {y-11} {x-8} {y-15.5} Q{x-5.5} {y-19} {x-1.5} {y-17} Q{x+2} {y-20.5} {x+5.5} {y-17} Q{x+10.5} {y-16} {x+8} {y-11.5} Q{x+7.5} {y-10.4} {x+6} {y-10} V{y-5} Z","#ffffff",INK,1.3)

# dspy-order：点菜写清要什么，不用教厨师怎么炒
b=T(120,14,"say what you want, not how to cook it",8,GREY,700)
b+=person(26,46,1.15,BLUE2)
b+=box(50,26,92,52,"#ffffff",JADE,4,1.6)+T(96,38,"order slip",8,JADE,700)+line("M56 42.5 H136",GREY,1)
for i,t in enumerate(("in: eggs, tomatoes","out: a hot dish","good if: not too salty")): b+=T(56,52+i*10,t,7.3,INK,700,"start")
b+=line("M146 54 H162",GREY,1.5,arrow=True)
b+=person(178,54,1.15,JADE2)+hat(178,54)+T(211,50,"I'll try",7.3,INK,700)+T(211,59,"a few ways",7.3,INK,700)
save("dspy-order",240,92,b)

# dspy-keep：做对的留下来，当例题
b=T(120,14,"keep the ones that came out right",8,GREY,700)
for i,ok in enumerate((False,True,False,True)):
    x=14+(i%2)*40; y=24+(i//2)*36
    b+=box(x,y,34,30,"#ffffff",JADE if ok else RED,2,1.4)+"".join(line(f"M{x+5} {y+6+k*5} H{x+29-k*5}",GREY,1.2) for k in range(3))+(tick(x+25,y+23,JADE,.85) if ok else cross(x+25,y+22,RED,.75))
b+=T(51,104,"it tries many problems",7.5,INK,700)
b+=line("M96 58 H118",JADE,1.7,arrow=True)
b+=box(126,24,98,66,JADE2,JADE,4,1.6)+T(175,36,"examples to copy",7.8,"#0a5a44",700)
for k in range(2):
    x=134+k*43; b+=box(x,43,37,38,"#ffffff",JADE,2,1.3)+"".join(line(f"M{x+5} {50+j*5.5} H{x+31-j*5}",GREY,1.2) for j in range(3))+tick(x+28,73,JADE,.85)
b+=T(175,104,"shown before the next one",7.5,JADE,700)
save("dspy-keep",240,113,b)

# dspy-draft：没人教，它自己发现要打草稿
b=T(120,14,"nobody told it to show its work",8,GREY,700)
b+=box(16,28,78,46,"#ffffff",RED,4,1.6)+T(55,40,"Answer:",7.8,GREY,700)+T(55,60,"130",14,RED,700)+cross(82,64,RED,.8)+T(55,87,"straight to the answer",7.4,INK,700)
b+=line("M100 51 H117",GREY,1.5,arrow=True)
b+=box(124,28,100,46,"#ffffff",JADE,4,1.6)+T(174,40,"Answer:",7.8,GREY,700)+T(172,53,"45 + 85 = 130",8,INK,700)+T(172,66,"130 − 13 = 117",8,JADE,700)+tick(212,63)+T(174,87,"writes the steps first",7.4,JADE,700)
save("dspy-draft",240,96,b)

# dspy-vote：七个人举手，准一点，也贵七倍
b=T(120,14,"seven answers, then a vote",8,GREY,700)
for i in range(7):
    x=24+i*22; y=52; ok=i not in (2,5); c=JADE if ok else RED
    b+=person(x,y,.95,JADE2 if ok else RED2)+line(f"M{x+6.4} {y+11.2} L{x+9} {y-5}",INK,1.9)+T(x,34,"117" if ok else "130",7.6,c,700)
b+=line("M172 56 H186",GREY,1.5,arrow=True)+box(192,42,34,24,JADE2,JADE,4,1.6)+T(209,58,"117",11,"#0a5a44",700)
b+=T(90,90,"right more often",7.8,JADE,700)+T(196,90,"seven times the cost",7.6,RED,700)
save("dspy-vote",240,99,b)

# dspy-finish：只看有没有到终点，绕路的也算过关
b=T(120,14,"judged only at the finish line",8,GREY,700)
def flag(x,y): return line(f"M{x} {y} V{y-20}",INK,1.8)+path(f"M{x} {y-20} H{x+15} L{x+11} {y-15.5} L{x+15} {y-11} H{x} Z",GOLD2,GOLD,1.3)
b+=person(20,28,.95,JADE2)+line("M34 38 H176",JADE,1.8,arrow=True)+T(106,32,"a clear path",7.6,JADE,700)
b+=person(20,68,.95,WARM)+line("M34 78 C52 56 62 100 80 78 S108 58 122 78 S150 98 176 78",RED,1.8,arrow=True)+T(100,99,"lost, but got there",7.6,RED,700)
b+=flag(186,48)+tick(216,40)+flag(186,88)+tick(216,80)
save("dspy-finish",240,108,b)

# dspy-review：老办法留做对的，新办法看错在哪
b=T(120,14,"two ways to learn from a test",8,GREY,700)
b+=T(60,30,"keep what worked",8,JADE,700)
b+=box(36,37,48,38,"#ffffff",JADE,3,1.5)+"".join(line(f"M43 {45+j*6} H{77-j*6}",GREY,1.3) for j in range(3))+tick(73,66)
b+=T(60,90,"copy the good answers",7.4,INK,700)
b+=line("M120 24 V94",GREY,1,"3 3")
b+=T(180,30,"ask what went wrong",8,BLUE,700)
b+=box(136,37,42,38,"#ffffff",RED,3,1.5)+"".join(line(f"M143 {45+j*6} H{171-j*6}",GREY,1.3) for j in range(3))+cross(167,67,RED,.9)
b+=line("M181 56 H188",BLUE,1.4,arrow=True)+box(194,40,36,32,BLUE2,BLUE,3,1.4)+T(212,53,"forgot",7.2,INK,700)+T(212,62.5,"the 10%",7.2,INK,700)
b+=T(180,90,"then rewrite the note",7.4,INK,700)
save("dspy-review",240,99,b)
