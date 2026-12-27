import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# mt-box：答案写在框里，一对就知道
b=T(120,14,"put the answer in the box",8,GREY,700)
b+=box(18,28,78,56,"#ffffff",GREY,2,1.3)+"".join(line(f"M25 {36+i*7} H{88-(i%3)*9}",GREY,1.2) for i in range(4))+box(56,64,32,14,JADE2,JADE,2,1.8)+T(72,74.4,"24",9,INK,700)
b+=line("M102 71 H122",GREY,1.5,arrow=True)+box(130,62,36,18,"#ffffff",JADE,2,1.4)+T(148,74.6,"24",9,JADE,700)+tick(180,71,JADE,1.2)
b+=T(148,56,"answer key",7,GREY,700)+T(208,74,"done",8,JADE,700)
save("mt-box",240,94,b)

# mt-why：框里对了，过程是错的
b=T(120,14,"right box, wrong reasons",8,GREY,700)
for x,ok in ((20,True),(130,False)):
    c=JADE if ok else RED
    b+=box(x,26,90,56,"#ffffff",GREY,2,1.3)
    for i in range(3): b+=line(f"M{x+20} {36+i*9} H{x+80-(i%2)*12}",GREY,1.3)+(tick(x+11,36+i*9,JADE,.7) if ok or i==0 else cross(x+11,36+i*9,RED,.7))
    b+=box(x+52,63,30,14,GOLD2,GOLD,2,1.6)+T(x+67,73.4,"8",9,INK,700)
b+=T(65,95,"full marks",7.4,JADE,700)+T(175,95,"full marks too",7.4,RED,700)
save("mt-why",240,102,b)

# mt-snow：第一步错，后面越滚越大
b=T(120,14,"one slip, then a snowball",8,GREY,700)
b+=line("M20 34 L216 84",GREY,1.6)
for x,y,r,f,c in ((36,33,4,RED2,RED),(80,40,8,"#ffffff",GREY),(130,49,13,"#ffffff",GREY),(188,58,18.5,"#ffffff",GREY)): b+=circ(x,y,r,f,c,1.6)
b+=T(36,24,"slip",7,RED,700)+T(188,61,"wrong",8,RED,700)+T(70,82,"step 1, 2, 3 ...",7.2,GREY,700)
save("mt-snow",240,92,b)

# mt-line：照着线画，要大得不可能；后来换了走法
b=T(120,14,"follow the line, or find another road",8,GREY,700)
b+=line("M24 82 H222",INK,1.4)+line("M24 82 V24",INK,1.4)+line("M24 34 H222",GOLD,1,)+T(214,30,"40%",7,GOLD,700,"end")
b+=circ(32,75,2.4,GREY,GREY,1)+circ(44,73,2.4,GREY,GREY,1)+line("M32 75 L216 36",GREY,1.6)
b+=line("M44 73 Q56 70 62 33",JADE,2.4,arrow=True)+T(92,43,"a new way",7.4,JADE,700)+T(176,64,"just make it bigger",7,GREY,700)
b+=T(123,94,"size of the model",7,INK,700)
save("mt-line",240,101,b)

# mt-change：题目改了一点，还照旧法子做
b=T(120,14,"the question changed. the habit did not",8,GREY,700)
def shape(x,y,cut):
    return (f"<path d='M{x} {y} H{x+40} V{y-24} H{x} Z' fill='{BLUE2}' stroke='{BLUE}' stroke-width='1.5'/>" if not cut else f"<path d='M{x} {y} H{x+40} V{y-24} H{x+16} V{y-12} H{x} Z' fill='{BLUE2}' stroke='{BLUE}' stroke-width='1.5'/>")
b+=shape(20,58,False)+T(82,49,"5 x 3",8.6,INK,700)+tick(106,46,JADE,1.1)+line("M120 28 V82",GREY,1)+shape(136,58,True)+T(196,49,"5 x 3",8.6,INK,700)+cross(222,46,RED,1.1)
b+=T(62,78,"seen before",7.4,JADE,700)+T(180,78,"a corner is missing!",7.4,RED,700)
save("mt-change",240,90,b)

# mt-six：和谁比？六个人，四个是作者
b=T(120,14,"“people get 40% to 90%”",8,GREY,700)
for i in range(6): b+=person(38+i*33,46,1.0,GOLD2 if i<4 else BLUE2)
b+=T(87,88,"four wrote the paper",7.2,GOLD,700)+T(186,88,"two friends",7.2,BLUE,700)
save("mt-six",240,96,b)
