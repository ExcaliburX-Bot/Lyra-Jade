import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def tree(x,y,f,c): return circ(x,y,13,f,c,1.6)+line(f"M{x} {y+13} V{y+30}",INK,2.4)+"".join(circ(x+a,y+b,2.2,RED,RED,1) for a,b in ((-6,-3),(5,-5),(1,5)))

# stk-sign：牌子上写了“请随便摘”
b=T(120,14,"three apple trees",8,GREY,700)
for x,t,c,f in ((42,"please pick",JADE,JADE2),(120,"pick, but share",GOLD,GOLD2),(198,"(no sign)",GREY,"#ffffff")):
    b+=tree(x,38,"#ffffff",GREY)+box(x-34,70,68,15,f,c,3,1.4)+T(x,80.3,t,7,INK,700)
b+=T(42,97,"take these",7.2,JADE,700)+T(120,97,"leave",7.2,GOLD,700)+T(198,97,"leave",7.2,GREY,700)
save("stk-sign",240,104,b)

# stk-copies：改了名字的作业
b=T(120,14,"same homework, new name",8,GREY,700)
for i,n in enumerate(("Tom","Ann","Ben")):
    b+=box(18+i*38,28,32,42,"#ffffff",GREY,2,1.4)+T(34+i*38,38,n,7,RED,700)+rows(23+i*38,46,22,4,INK,6,2)
b+=line("M136 49 H158",GREY,1.5,arrow=True)+box(172,28,32,42,JADE2,JADE,2,1.6)+T(188,38,"Tom",7,JADE,700)+rows(177,46,22,4,JADE,6,2)
b+=T(72,86,"three sheets, one answer",7.2,INK,700)+T(188,86,"read it once",7.2,JADE,700)
save("stk-copies",240,94,b)

# stk-small：小而干净，抵得上大而乱
b=T(120,14,"small and tidy = big and messy",8,GREY,700)
b+=box(24,28,82,48,RED2,RED,4,1.6)
for i in range(18): b+=box(29+(i%6)*12.4,33+(i//6)*13.5,9,9,"#ffffff",RED if i%3 else GREY,1,1)
b+=T(65,92,"took everything",7.4,RED,700)+T(130,58,"=",18,INK,700)
b+=box(168,46,30,30,JADE2,JADE,4,1.6)
for i in range(4): b+=box(172+(i%2)*12,50+(i//2)*12,9,9,"#ffffff",JADE,1,1)
b+=T(183,92,"only the allowed, no copies",6.8,JADE,700)
save("stk-small",240,100,b)

# stk-cake：下一个蛋糕不放
b=T(120,14,"please take my egg out",8,GREY,700)
def cake(x,f,c): return box(x,44,52,24,f,c,4,1.6)+line(f"M{x+4} 54 H{x+48}",c,1.3)+line(f"M{x+26} 44 V35",c,2)
b+=cake(36,GOLD2,GOLD)+T(62,82,"already baked: too late",7,GOLD,700)
b+=line("M102 56 H126",GREY,1.5,arrow=True)+cake(150,JADE2,JADE)+tick(212,54,JADE,1.1)+T(176,82,"next cake: no egg",7,JADE,700)
save("stk-cake",240,92,b)

# stk-hand：谁该先开口
b=T(120,14,"who has to speak first?",8,GREY,700)
b+=line("M120 24 V92",GREY,1,)
b+=person(30,48,1.05,RED2)+box(50,34,56,16,RED2,RED,4,1.3)+T(78,44.6,"stop, please!",7,INK,700)+T(60,90,"you find out, you say no",6.8,RED,700)
b+=person(212,48,1.05,JADE2)+box(134,34,60,16,JADE2,JADE,4,1.3)+T(164,44.6,"may I take it?",7,INK,700)+T(180,90,"they ask you first",6.8,JADE,700)
save("stk-hand",240,98,b)

# stk-label：给自己的东西写个牌子
b=T(120,14,"put a note on it",8,GREY,700)
b+=box(28,30,54,44,"#ffffff",INK,3,1.5)+circ(44,46,6,GOLD2,GOLD)+line("M32 70 L48 54 L60 64 L68 56 L78 70",INK,1.5)+T(55,90,"your photo",7.4,INK,700)
b+=line("M92 52 H114",GREY,1.5,arrow=True)+box(124,30,98,44,JADE2,JADE,4,1.6)
for i,t in enumerate(("made by: me","copy it: yes","sell it: ask me")): b+=T(132,43+i*12,t,7.4,INK,700,"start")
b+=T(173,90,"now nobody has to guess",7.2,JADE,700)
save("stk-label",240,98,b)
