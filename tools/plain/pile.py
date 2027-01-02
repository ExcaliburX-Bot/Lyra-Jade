import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def book(x,y,h,f,c,t=""): return box(x,y,14,h,f,c,1.5,1.4)+line(f"M{x+3} {y+5} H{x+11}",c,1.1)

# pile-plate：只吃白米饭，和一盘有菜有饭
b=T(120,14,"don't feed it only plain rice",8,GREY,700)
b+=circ(58,50,26,"#ffffff",GREY)+circ(58,50,15,WARM,GREY,1.2)+T(58,53,"web",7.6,INK,700)+T(58,91,"one food",7.5,RED,700)
b+=line("M120 24 V93",GREY,1,"3 3")
b+=circ(180,50,28,"#ffffff",JADE,1.7)
for x,y,t,f,c in ((169,40,"web",WARM,GREY),(191,40,"books",BLUE2,BLUE),(169,61,"code",JADE2,JADE),(191,61,"law",GOLD2,GOLD)): b+=circ(x,y,10,f,c,1.2)+T(x,y+2.4,t,6.2,INK,700)
b+=T(180,91,"a full plate",7.5,JADE,700)
save("pile-plate",240,99,b)

# pile-again：好书多读几遍
b=T(120,14,"good books get read again",8,GREY,700)
b+=person(30,48,1.2,JADE2)
for i,(n,t,c,f) in enumerate(((3,"encyclopedia",JADE,JADE2),(1,"web pages",GREY,"#ffffff"))):
    y=26+i*30; b+=T(62,y+13,t,7.4,INK,700,"start")
    for k in range(n): b+=box(132+k*24,y,18,20,f,c,2,1.5)+rows(136+k*24,y+7,10,2,c,6,2)
    b+=T(216,y+13,"x"+str(n),9,c,700)
b+=T(30,92,"reader",7.4,JADE,700)
save("pile-again",240,99,b)

# pile-exam：考的是自己读过的那一类
b=T(120,14,"of course you win at your own quiz",8,GREY,700)
b+=person(34,46,1.1,JADE2)+book(54,34,30,BLUE2,BLUE)+book(70,34,30,GOLD2,GOLD)+T(52,90,"read these",7.4,INK,700)
b+=line("M92 50 H112",GREY,1.5,arrow=True)
b+=box(120,28,46,44,"#ffffff",JADE,3,1.6)+T(143,41,"quiz about",7,INK,700)+book(128,46,20,BLUE2,BLUE)+book(144,46,20,GOLD2,GOLD)
b+=T(196,48,"A+",15,JADE,700)+T(180,90,"but what about new ones?",7.4,RED,700)
save("pile-exam",240,98,b)

# pile-sieve：筛子太细，好的也筛掉了
b=T(120,14,"a sieve that is too picky",8,GREY,700)
for i,(t,c,f) in enumerate((("code",JADE,JADE2),("poems",GOLD,GOLD2),("wiki",BLUE,BLUE2),("jokes",RED,RED2))): b+=box(38+i*42,22,36,14,f,c,3,1.3)+T(56+i*42,31.7,t,7,INK,700)
b+=line("M50 44 L78 62 H162 L190 44",INK,1.7)+line("M82 62 V67 M96 62 V67 M110 62 V67 M124 62 V67 M138 62 V67 M152 62 V67",INK,1.2)
b+=box(102,72,36,14,BLUE2,BLUE,3,1.3)+T(120,81.7,"wiki",7,INK,700)+T(188,81,"only one left",7.4,RED,700)+T(50,81,"keep wiki-like",7.4,GREY,700)
save("pile-sieve",240,95,b)

# pile-ask：摆在外面，不等于可以拿
b=T(120,14,"on the table is not the same as yours",8,GREY,700)
b+=box(26,58,58,6,WARM,INK,1,1.4)+line("M34 64 V78 M76 64 V78",INK,1.4)+circ(55,48,9,RED2,RED)+T(55,91,"anyone can reach it",7.3,INK,700)
b+=line("M92 54 H112",GREY,1.5,arrow=True)+person(132,46,1.1,BLUE2)+box(150,28,72,15,BLUE2,BLUE,4,1.4)+T(186,38.6,"may I take one?",7.2,INK,700)+T(182,91,"did you ask?",7.5,RED,700)
save("pile-ask",240,99,b)

# pile-label：贴一张标签，写清楚里面有什么
b=T(120,14,"put a label on the jar",8,GREY,700)
def jar(x,c,f): return box(x,30,36,44,f,c,6,1.6)+box(x+5,24,26,7,"#ffffff",c,2,1.4)
b+=jar(34,GREY,"#ffffff")+T(52,57,"?",15,GREY,700)+T(52,91,"what's inside?",7.4,RED,700)+line("M120 24 V93",GREY,1,"3 3")
b+=jar(140,JADE,JADE2)+box(145,40,26,26,"#ffffff",JADE,2,1.2)+rows(149,46,18,3,JADE,6,3)
for i,t in enumerate(("from where","who agreed","problems")): b+=tick(186,38+i*14,JADE,.7)+T(193,41+i*14,t,6.8,INK,700,"start")
b+=T(180,91,"now you can choose",7.4,JADE,700)
save("pile-label",240,99,b)
