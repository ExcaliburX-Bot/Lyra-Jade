import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def page(x,y,f,c,n=2): return box(x,y,16,20,f,c,1.5,1.3)+rows(x+3,y+6,10,n,c,5,2)

# fw-peel：橘子要先剥皮
b=T(120,14,"peel it first, then eat",8,GREY,700)
b+=box(18,26,76,46,"#ffffff",GREY,3,1.5)
b+=box(22,30,68,8,RED2,RED,1,1)+T(56,36.4,"menu  ads  login",5.8,INK,700)+box(22,41,16,27,RED2,RED,1,1)+rows(43,46,42,3,JADE,7,4)
b+=T(56,90,"a web page",7.4,INK,700)+line("M102 50 H128",GREY,1.5,arrow=True)
b+=box(138,30,66,40,JADE2,JADE,3,1.5)+rows(146,40,50,4,JADE,7,5)+T(171,90,"just the story",7.4,JADE,700)
save("fw-peel",240,98,b)

# fw-leftover：大家都要的先拿走，剩下的是没人要的
b=T(120,14,"take out every double, keep what's left?",8,GREY,700)
for i in range(4): b+=circ(26+i*20,42,8,RED2,RED)+line(f"M{26+i*20} 34 L{29+i*20} 29",JADE,1.5)
b+=T(56,64,"good apples: many",7,INK,700)+line("M108 44 H130",GREY,1.5,arrow=True)
b+=box(140,28,82,34,"#ffffff",GREY,3,1.5)
b+=box(150,40,12,12,GOLD2,GOLD,1,1.2)+line("M172 38 L184 52 M184 38 L172 52",GREY,1.6)+circ(202,46,6,"none",GREY)+line("M198 42 L206 50",GREY,1.4)
b+=T(181,76,"odd bits: only one each",7,INK,700)+T(120,92,"the good stuff was the stuff with copies",7.4,RED,700)
save("fw-leftover",240,100,b)

# fw-clue：看句号，就知道是不是文章
b=T(120,14,"look for the little dot",8,GREY,700)
b+=box(20,26,82,46,"#ffffff",RED,3,1.5)
for i,t in enumerate(("HOME","CHEAP SHOES","CLICK HERE")): b+=T(28,40+i*12,t,7,INK,700,"start")
b+=T(61,90,"no full stops: ads",7.4,RED,700)
b+=box(136,26,86,46,"#ffffff",JADE,3,1.5)
for i,t in enumerate(("The cat sat down.","It was warm.","She smiled.")): b+=T(143,40+i*12,t,7,INK,700,"start")
b+=T(179,90,"full stops: a story",7.4,JADE,700)
save("fw-clue",240,98,b)

# fw-points：够一条加一分
b=T(120,14,"one point at a time",8,GREY,700)
b+=person(28,46,1.1,JADE2)+T(30,90,"AI teacher",7.4,JADE,700)
for i,(t,ok) in enumerate((("teaches something",1),("is on topic",1),("fits a school book",1),("clear, with exercises",0),("perfect for class",0))):
    b+=T(66,32+i*11.5,t,7,INK,700,"start")+(tick(156,29.5+i*11.5,JADE,.8) if ok else circ(156,29.5+i*11.5,3.2,"none",GREY,1.2))
b+=box(178,32,44,34,JADE2,JADE,4,1.6)+T(200,54,"3",18,JADE,700)+T(200,82,"3 or more: keep",7,JADE,700)
save("fw-points",240,98,b)

# fw-trade：功课好了，家常少了
b=T(120,14,"better at school, weaker at everyday life",8,GREY,700)
def bar(x,h,f,c): return box(x,72-h,18,h,f,c,1,1.3)
b+=bar(40,22,"#ffffff",GREY)+bar(62,40,JADE2,JADE)+T(60,86,"school quiz",7.4,JADE,700)
b+=bar(158,38,"#ffffff",GREY)+bar(180,26,RED2,RED)+T(178,86,"everyday sense",7.4,RED,700)
b+=line("M28 72 H98 M146 72 H212",INK,1.4)+box(106,36,8,8,"#ffffff",GREY,1,1.1)+T(118,43,"all",6.6,INK,700,"start")+box(106,50,8,8,JADE2,JADE,1,1.1)+T(118,57,"school",6.6,INK,700,"start")
save("fw-trade",240,94,b)

# fw-try：不猜，做两碗尝一尝
b=T(120,14,"don't argue, cook both and taste",8,GREY,700)
def pot(x,f,c,t): return box(x,42,40,22,f,c,4,1.6)+line(f"M{x-5} 48 H{x} M{x+40} 48 H{x+45}",c,2)+T(x+20,56,t,7,INK,700)
b+=pot(28,BLUE2,BLUE,"with")+pot(92,GOLD2,GOLD,"without")+T(80,78,"same pot, same fire",7,INK,700)
b+=line("M144 52 H162",GREY,1.5,arrow=True)+person(186,46,1.1,JADE2)+T(212,42,"this one!",7.4,JADE,700)+T(120,94,"more than 70 models trained this way",7.4,INK,700)
save("fw-try",240,102,b)
