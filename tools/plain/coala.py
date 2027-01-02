import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def lines(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def book(x,y,w,h,f,c): return box(x,y,w,h,f,c,2,1.5)+line(f"M{x+4.5} {y+1} V{y+h-1}",c,1.2)

# coala-parts：拆开看，三样零件
b=T(120,14,"take it apart: three kinds of parts",8,GREY,700)
for i,(t1,t2,c,f) in enumerate((("memory","what it knows",BLUE,BLUE2),("actions","what it can do",JADE,JADE2),("choosing","how it decides",GOLD,GOLD2))):
    x=14+i*73; b+=box(x,26,66,50,"#ffffff",c,4,1.6)+T(x+33,89,t1,8.2,INK,700)+T(x+33,99,t2,7.3,GREY,700)
b+=book(30,36,20,28,BLUE2,BLUE)+book(44,40,20,28,"#ffffff",BLUE)+lines(52,47,9,3,BLUE,5,1)
b+=path("M108 60 L120 48 M116 42 a7.5 7.5 0 1 1 10 10 L120 48 Z",JADE2,JADE,1.7)+line("M108 60 L113 55",JADE,4)
b+=circ(193,36,3.6,GOLD2,GOLD,1.4)+line("M193 40 V47 M193 47 L179 57 M193 47 V57 M193 47 L207 57",GOLD,1.6)+circ(179,61,3.6,"#ffffff",GOLD,1.4)+circ(193,61,3.6,JADE2,JADE,1.6)+circ(207,61,3.6,"#ffffff",GOLD,1.4)
save("coala-parts",240,108,b)

# coala-shop：店员的四种记性
b=T(120,14,"four kinds of memory in one shop assistant",8,GREY,700)
b+=person(120,42,1.3,JADE2)
b+=box(26,24,48,24,"#ffffff",GOLD,3,1.5)+lines(32,31,32,2,GOLD,7,8)+T(50,58,"order in hand",7.3,INK,700)
b+=book(166,22,36,27,BLUE2,BLUE)+T(186,33.5,"diary",7,BLUE,700)+T(186,43,"Mon, Tue",6.4,INK,700)+T(184,58,"what happened",7.3,INK,700)
b+=book(32,68,36,26,JADE2,JADE)+T(52,79,"price",6.8,"#0a5a44",700)+T(52,88,"list",6.8,"#0a5a44",700)+T(50,104,"facts",7.3,INK,700)
b+=box(170,73,30,21,GOLD2,GOLD,2,1.5)+line("M185 73 V94 M170 82 H200",RED,1.6)+path("M185 73 C178 63 171 69 185 73 C192 63 199 69 185 73","none",RED,1.5)+T(184,104,"how to wrap a gift",7.3,INK,700)
b+="".join(line(d,GREY,1.2,"3 3") for d in ("M78 37 L106 46","M162 37 L134 46","M72 78 L106 62","M162 79 L134 62"))
save("coala-shop",240,113,b)

# coala-door：想、查、记在屋里，做在屋外
b=T(120,14,"three things inside, one thing outside",8,GREY,700)
b+=box(14,24,138,64,"#ffffff",INK,4,1.6)
for i,(t,c,f) in enumerate((("think",GOLD,GOLD2),("look up",BLUE,BLUE2),("write down",JADE,JADE2))):
    x=22+i*42.5; b+=box(x,38,38,24,f,c,4,1.4)+T(x+19,53,t,6.5,INK,700)
b+=T(83,79,"in its own head and notes",7.3,GREY,700)
b+=line("M156 50 H176",RED,1.8,arrow=True)+box(182,36,44,28,RED2,RED,4,1.6)+T(204,54,"do it",8.5,INK,700)
b+=T(204,79,"in the world",7.3,RED,700)+T(120,101,"mistakes outside are harder to undo",7.7,RED,700)
save("coala-door",240,109,b)

# coala-thermostat：规则表漏了正好 70 度
b=T(120,14,"rules written by hand",8,GREY,700)
for i,(a,t,c,f) in enumerate((("under 70","turn on",JADE,JADE2),("over 70, under 72","stop",JADE,JADE2),("over 72","turn off",JADE,JADE2))):
    y=24+i*20; b+=box(8,y,64,16,"#ffffff",GREY,3,1.2)+T(40,y+11,a,6.8,INK,700)+line(f"M74 {y+8} H84",GREY,1.3,arrow=True)+box(88,y,44,16,f,c,3,1.3)+T(110,y+11,t,7.3,"#0a5a44",700)
b+=line("M144 24 V84",GREY,1,"3 3")
b+=circ(190,46,20,"#ffffff",RED,1.8)+T(190,50.5,"70",13,RED,700)+T(211,31,"?",13,RED,700)+T(190,80,"exactly 70:",7.5,INK,700)+T(190,90,"no rule at all",7.5,RED,700)
b+=T(74,99,"looks complete",7.5,INK,700)
save("coala-thermostat",240,107,b)

# coala-newhire：新店员可以记笔记，不能改价目表
b=T(120,14,"a new assistant: what may he write in?",8,GREY,700)
b+=person(28,46,1.2,BLUE2)
for i,(t,ok,c,f) in enumerate((("customer notes",True,JADE,JADE2),("price list",False,RED,RED2),("staff rules",False,RED,RED2))):
    x=56+i*60; b+=book(x+8,26,36,36,f,c)+lines(x+17,36,21,3,c,7,4)+T(x+26,75,t,7.2,INK,700)+(tick(x+5,86,JADE,.85) if ok else cross(x+7,86,RED,.75))+T(x+32 if ok else x+31,89,"read, write" if ok else "read only",7,c,700)
save("coala-newhire",240,99,b)

# coala-slip：别人往笔记本里塞了一张纸条
b=T(120,14,"someone slips a note into its notebook",8,GREY,700)
b+=person(28,44,1.15,WARM)+line("M42 48 H60",RED,1.7,arrow=True)
b+=book(68,26,54,46,BLUE2,BLUE)+lines(79,35,36,3,BLUE,6.5,6)
b+=f"<g transform='rotate(-8 98 60)'>"+box(82,53,38,13,RED2,RED,2,1.3)+T(101,62.3,"trust me",7,RED,700)+"</g>"
b+=T(92,86,"it stays there",7.4,INK,700)
b+=line("M128 48 H150",GREY,1.5,arrow=True)
b+=person(168,42,1.15,JADE2)+T(206,42,"“as my notes",7.3,INK,700)+T(206,51.5,"say…”",7.3,INK,700)+T(184,86,"weeks later, it still believes it",6.8,RED,700)
save("coala-slip",240,96,b)
