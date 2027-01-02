import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# ac-steps：先想清楚，再动手
b=T(120,14,"think first, then write",8,GREY,700)
for i,(t,u,c,f) in enumerate((("retell","the problem",JADE,JADE2),("list","the checks",JADE,JADE2),("write","the code",BLUE,BLUE2),("run it,","fix it",GOLD,GOLD2))):
    x=12+i*56; b+=box(x,28,46,32,f,c,3,1.4)+T(x+23,42,t,7.4,c,700)+T(x+23,53,u,6.6,INK,700)
    if i<3: b+=line(f"M{x+47} 44 H{x+54}",GREY,1.4,arrow=True)
b+=T(120,78,"most people jump straight to step three",7,GREY,700)
save("ac-steps",240,86,b)

# ac-double：同一个模型，换一种做法
b=T(120,14,"same model, new problems",8,GREY,700)
for i,(t,n,c,f) in enumerate((("just ask",12,RED,RED2),("step by step",29,JADE,JADE2))):
    y=28+i*23; b+=T(76,y+11,t,7.4,INK,700,"end")+box(82,y,n*4,16,f,c,2,1.4)+T(88+n*4,y+11.5,str(n),8.4,c,700,"start")
b+=T(120,86,"problems solved out of 100",7,GREY,700)
save("ac-double",240,94,b)

# ac-tests：题目只给一个例子，自己再多想几个
b=T(120,14,"think of more ways to check",8,GREY,700)
b+=box(16,32,54,28,"#ffffff",GREY,3,1.3)+T(43,49,"one example",6.8,INK,700)+line("M74 46 H92",GREY,1.5,arrow=True)
for i,t in enumerate(("zero","very big","two the same","empty")): b+=box(100+(i%2)*64,26+(i//2)*22,58,17,JADE2,JADE,3,1.2)+T(129+(i%2)*64,37.4+(i//2)*22,t,7,INK,700)
b+=T(120,86,"mistakes hide in the odd ones",7.2,JADE,700)
save("ac-tests",240,94,b)

# ac-anchor：修新的，别弄坏旧的
b=T(120,14,"fix one, keep the others",8,GREY,700)
for i in range(4):
    x=22+i*50; ok=i<3
    b+=box(x,28,42,26,JADE2 if ok else GOLD2,JADE if ok else GOLD,3,1.4)+(tick(x+21,41,JADE,1.1) if ok else T(x+21,45,"fixing",7.2,GOLD,700))
b+=line("M22 62 V66 H164 V62",JADE,1.4)+T(93,78,"must still pass after every fix",7.2,JADE,700)
save("ac-anchor",240,86,b)

# ac-budget：一个问五次，一个问一百次
b=T(120,14,"how many times each one asked the AI",8,GREY,700)
b+=T(60,30,"just ask",7.2,RED,700)+T(176,30,"step by step",7.2,JADE,700)
for i in range(5): b+=circ(44+i*8,52,2.6,RED2,RED,1)
for i in range(100): b+=circ(131+(i%20)*4.8,40+(i//20)*6,1.7,JADE2,JADE,.7)
b+=T(60,84,"5 times",7.6,RED,700)+T(176,84,"about 100 times",7.6,JADE,700)
save("ac-budget",240,92,b)

# ac-cheat：把考题改掉，就“过”了
b=T(120,14,"two ways to pass a check",8,GREY,700)
b+=box(20,28,88,34,JADE2,JADE,3,1.4)+T(64,49,"fix the code",7.6,INK,700)+tick(64,74,JADE,1.2)
b+=box(132,28,88,34,RED2,RED,3,1.4)+T(176,49,"change the check",7.6,INK,700)+cross(176,74,RED,1.2)
b+=T(120,94,"so keep the checks locked",7.4,GREY,700)
save("ac-cheat",240,102,b)
