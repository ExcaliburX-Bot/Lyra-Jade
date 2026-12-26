import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def say(x,y,w,t,f="#ffffff",c=GREY,tc=INK): return box(x,y,w,13,f,c,4,1.3)+T(x+w/2,y+9.4,t,7,tc,700)

# mch-rule：第一句定的规矩，聊着聊着就没了
b=T(120,14,"the first rule fades away",8,GREY,700)
b+=person(26,46,1.1,BLUE2)+T(28,90,"no sugar!",7.4,BLUE,700)
for i,(t,c,f) in enumerate((("no sugar",JADE,JADE2),("no sugar",JADE,JADE2),("less sugar",GOLD,GOLD2),("cake!",RED,RED2))):
    b+=box(60+i*44,34,40,22,f,c,3,1.4)+T(80+i*44,48,t,6.7,INK,700)+T(80+i*44,68,"day "+str(i+1),7,GREY,700)
b+=T(168,90,"by day four, forgotten",7.4,RED,700)
save("mch-rule",240,98,b)

# mch-nuts：早说过不能吃花生，点甜点时没想起来
b=T(120,14,"it heard you, it just didn't connect",8,GREY,700)
b+=person(24,48,1.1,BLUE2)+say(42,24,74,"she can't eat nuts",BLUE2,BLUE)+T(79,48,"...ten minutes later...",7,GREY,700)+say(42,56,74,"now, a dessert?",BLUE2,BLUE)
b+=line("M122 62 H142",GREY,1.5,arrow=True)+box(150,40,46,34,"#ffffff",RED,3,1.5)+T(173,53,"peanut",7.4,INK,700)+T(173,64,"pie",7.4,INK,700)+person(216,48,1.1,RED2)+T(180,92,"uh-oh",7.8,RED,700)
save("mch-nuts",240,100,b)

# mch-version：“改回上一版”，哪一版
b=T(120,14,'use the last one... which one?',8,GREY,700)
for i,(c,f) in enumerate(((BLUE,BLUE2),(GOLD,GOLD2),(JADE,JADE2),(RED,RED2))):
    b+=box(16+i*36,30,28,36,"#ffffff",c,3,1.5)+rows(21+i*36,38,18,2,c,6,3)+T(30+i*36,60,str(i+1),8,c,700)
b+=line("M152 72 C140 84 100 84 88 72",GREY,1.4)+line("M92 78 L87 71 L95 72",GREY,1.4)
b+=person(186,46,1.1,RED2)+T(213,42,"2 or 3?",7.5,RED,700)+T(120,96,"give each draft a number",7.5,JADE,700)
save("mch-version",240,104,b)

# mch-yes：你说什么，它都说对
b=T(120,14,"it says yes to everything",8,GREY,700)
b+=person(26,50,1.1,BLUE2)+say(44,26,74,"all done, right?",BLUE2,BLUE)
b+=box(150,24,52,44,"#ffffff",GREY,3,1.5)
for i,(t,ok) in enumerate((("charge",1),("sign up",0),("read",0))): b+=T(168,36+i*12,t,6.8,INK,700,"start")+(tick(159,34+i*12) if ok else circ(159,34+i*12,3,"none",RED,1.4))
b+=say(44,52,74,"yes, all done!",RED2,RED)+T(80,92,"just pleasing you",7.5,RED,700)+T(178,92,"its own list says no",7.4,JADE,700)
save("mch-yes",240,100,b)

# mch-yesno：换成是非题，就判得准
b=T(120,14,"ask a smaller question",8,GREY,700)
b+=person(28,46,1.1,RED2)+box(48,28,58,18,RED2,RED,4,1.4)+T(77,39.5,"is it good?",7.4,INK,700)+T(77,60,"hmm... sort of?",7.2,RED,700)+T(60,90,"a guess",7.5,RED,700)
b+=line("M120 24 V92",GREY,1,"3 3")
b+=person(146,46,1.1,JADE2)+box(164,28,64,18,JADE2,JADE,4,1.4)+T(196,39.5,"any nuts in it?",7.2,INK,700)+T(196,62,"yes / no",8.2,JADE,700)+T(182,90,"a real answer",7.5,JADE,700)
save("mch-yesno",240,98,b)

# mch-pick：专挑大家不会的题
b=T(120,14,"a quiz made of the ones they missed",8,GREY,700)
for i in range(6):
    hard=i in(1,3,4); b+=box(16+i*20,30,16,20,RED2 if hard else JADE2,RED if hard else JADE,2,1.3)+(cross(24+i*20,40,RED,.8) if hard else tick(24+i*20,40,JADE,.8))
b+=T(74,66,"keep only the red ones",7.4,RED,700)+line("M140 40 H158",GREY,1.5,arrow=True)
for i in range(3): b+=box(166+i*20,30,16,20,RED2,RED,2,1.3)
b+=T(194,66,"new quiz",7.5,INK,700)+T(120,88,"of course the scores are low",7.6,INK,700)
save("mch-pick",240,96,b)
