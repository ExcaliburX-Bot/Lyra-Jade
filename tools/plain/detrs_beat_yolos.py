import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def cat(x,y,s=1,f=GOLD2): return line(f"M{x-7*s} {y-5*s} L{x-6*s} {y-13*s} L{x-1*s} {y-8*s} M{x+7*s} {y-5*s} L{x+6*s} {y-13*s} L{x+1*s} {y-8*s}",INK,1.4)+circ(x,y,8.5*s,f,INK,1.4)+circ(x-3*s,y-1.5*s,1*s,INK,INK,.5)+circ(x+3*s,y-1.5*s,1*s,INK,INK,.5)+line(f"M{x-2.5*s} {y+3*s} Q{x} {y+5*s} {x+2.5*s} {y+3*s}",INK,1.1)
def rect(x,y,w,h,c,sw=1.8): return box(x,y,w,h,"none",c,1.5,sw)
def clock(x,y,r,a,c): return circ(x,y,r,"#ffffff",c,1.8)+line(f"M{x} {y} L{x} {y-r+3}",c,1.6)+line(f"M{x} {y} L{x+a[0]} {y+a[1]}",c,1.6)+line(f"M{x-2.5} {y-r-3} H{x+2.5}",c,2)

# dt-tidy：先弄乱再收拾，还是一开始就不弄乱
b=T(120,14,"tidy up later, or don't make the mess",8,GREY,700)
b+=cat(38,52)+rect(24,33,28,32,RED)+rect(28,36,26,30,GOLD)+rect(21,36,27,28,BLUE)+line("M62 50 H78",GREY,1.5,arrow=True)+line("M96 30 L88 58",INK,2)+f"<path d='M82 58 L95 60 L93 70 L79 68 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.4'/>"
b+=T(62,90,"three boxes, then a broom",7.2,RED,700)+line("M120 26 V82",GREY,1)+cat(180,52)+rect(166,33,28,32,JADE,2.2)+T(180,90,"one box. done",7.2,JADE,700)
save("dt-tidy",240,98,b)

# dt-pairs：一样东西，只配一个人
b=T(120,14,"one thing, one hand up",8,GREY,700)
b+=cat(34,40)+circ(34,72,7,RED2,RED,1.5)+line("M34 65 L36 61",JADE,1.4)
for i in range(6):
    x=98+i*23; on=i in (1,4); b+=person(x,50,.9,JADE2 if on else "#ffffff")+(line(f"M{x+6} 54 L{x+11} 40",INK,2) if on else "")
b+=f"<path d='M46 36 Q86 20 117 37' stroke='{JADE}' stroke-width='1.5' stroke-dasharray='3 3' fill='none'/>"
b+=f"<path d='M44 74 Q120 92 186 76' stroke='{RED}' stroke-width='1.5' stroke-dasharray='3 3' fill='none'/>"
b+=T(156,96,"the rest say: nothing here",7.2,GREY,700)
save("dt-pairs",240,104,b)

# dt-clock：收拾的时间，也要算进去
b=T(120,14,"when do you stop the clock?",8,GREY,700)
b+=box(22,30,92,12,JADE2,JADE,2,1.4)+box(114,30,30,12,RED2,RED,2,1.4)+T(68,38.6,"cooking",7,INK,700)+T(129,38.6,"dishes",7,INK,700)
b+=line("M114 24 V48",GREY,1.6)+T(110,57,"stopped here before",7,GREY,700,"end")+line("M144 24 V66",JADE,2)+T(150,72,"this paper stops here",7,JADE,700)
b+=clock(200,42,15,(8,5),JADE)+T(120,90,"washing up is part of dinner",7.4,INK,700)
save("dt-clock",240,98,b)

# dt-meeting：不用人人开会
b=T(120,14,"not everyone needs the meeting",8,GREY,700)
def dot(x,y,f,c): return circ(x,y,4.6,f,c,1.4)
P=[(28+i*18,30+j*18) for i in range(4) for j in range(3)]
for i,p in enumerate(P):
    for q in P[i+1:]: b+=line(f"M{p[0]} {p[1]} L{q[0]} {q[1]}",RED2,.8)
for p in P: b+=dot(p[0],p[1],"#ffffff",RED)
b+=T(55,88,"all talk to all: slow",7.2,RED,700)+line("M120 26 V80",GREY,1)
Q=[(158+i*18,30) for i in range(4)]
b+=f"<path d='M158 30 Q185 18 212 30 M158 30 Q176 22 194 30 M176 30 Q194 22 212 30' stroke='{JADE}' stroke-width='1.2' fill='none'/>"
for i in range(4):
    b+=line(f"M{158+i*18} 61 V36",GREY,1.2)+dot(158+i*18,30,JADE2,JADE)+dot(158+i*18,48,"#ffffff",GREY)+dot(158+i*18,66,"#ffffff",GREY)
b+=T(185,88,"leads talk, the rest report",7.2,JADE,700)
save("dt-meeting",240,96,b)

# dt-both：认得出，也要指得准
b=T(120,14,"know it, and point to it",8,GREY,700)
for x,dx,ok,t,c in ((22,22,0,"sure, but points wrong",RED),(134,0,1,"sure, and right there",JADE)):
    b+=box(x,24,84,50,"#ffffff",GREY,2,1.3)+cat(x+54,50)+rect(x+40-dx*1.5,31,28,32,c)+(tick(x+13,34,JADE,1.1) if ok else cross(x+76,33,RED,1))+T(x+42,90,t,7.2,c,700)
save("dt-both",240,98,b)

# dt-checks：第六遍，值不值得
b=T(120,14,"checking six times",8,GREY,700)
hs=(24,31,37.5,39.5,41,41.6)
for i,h in enumerate(hs): b+=box(34+i*26,76-h,17,h,JADE2 if i<4 else "#ffffff",JADE if i<4 else GREY,1,1.4)+T(42.5+i*26,86,str(i+1),7,INK,700)
b+=line("M28 76 H190",INK,1.3)+T(214,44,"hardly",7,GREY,700)+T(214,53,"any more",7,GREY,700)
b+=T(120,99,"four checks may be enough",7.4,JADE,700)
save("dt-checks",240,106,b)
