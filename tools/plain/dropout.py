import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# dro-team：每次随机请几个人休息
b=T(120,14,"each round, some sit out",8,GREY,700)
for r,off in enumerate(((1,4),(0,3),(2,5))):
    x0=20+r*74
    for i in range(6):
        x=x0+(i%3)*18; y=26+(i//3)*18; o=i in off
        b+=box(x,y,14,14,"#ffffff" if o else JADE2,GREY if o else JADE,7,1.3)
        if o: b+=line(f"M{x+4} {y+4} L{x+10} {y+10} M{x+10} {y+4} L{x+4} {y+10}",GREY,1.2)
    b+=T(x0+25,74,"round "+str(r+1),7,INK,700)
save("dro-team",240,82,b)

# dro-cram：背答案，和真的会
b=T(120,14,"it learned the answers, not the subject",7.8,GREY,700)
for i,(t,v,c,f,s) in enumerate((("old questions",100,JADE,JADE2,"all right"),("new questions",55,RED,RED2,"many wrong"))):
    y=26+i*21; b+=T(82,y+11,t,7.2,INK,700,"end")+box(88,y,v,14,f,c,1.5,1.2)+T(93+v,y+11,s,7,c,700,"start")
save("dro-cram",240,74,b)

# dro-plot：十组五个人，和一组五十个人
b=T(120,14,"fifty people, two ways",8,GREY,700)
for i in range(10): b+=box(18+(i%5)*18,28+(i//5)*16,14,11,GOLD2 if i==6 else JADE2,GOLD if i==6 else JADE,2,1.2)
b+=T(61,74,"10 groups of 5",7.2,INK,700)+T(61,85,"one fails, nine go on",6.8,JADE,700)+line("M122 24 V88",GREY,1)
b+=box(142,28,78,27,RED2,RED,3,1.4)+T(181,45,"all 50 needed",7.4,INK,700)+T(181,74,"1 group of 50",7.2,INK,700)+T(181,85,"one fails, all stop",6.8,RED,700)
save("dro-plot",240,93,b)

# dro-sweet：太少没用，刚好最有用
b=T(120,14,"wrong answers out of 100",8,GREY,700)
b+=T(86,30,"without",7,GREY,700,"start")+T(142,30,"with dropout",7,JADE,700,"start")
for i,(t,a,z) in enumerate((("100 photos","about 23","about 27"),("5,000 photos","about 5","about 3"),("50,000 photos","close","close"))):
    y=44+i*14; b+=T(76,y,t,7.2,INK,700,"end")+T(86,y,a,7.2,INK,700,"start")+T(142,y,z,7.2,RED if i==0 else JADE,700,"start")
save("dro-sweet",240,82,b)

# dro-read：看一遍，和看很多遍
b=T(120,14,"when do you need it?",8,GREY,700)
b+=box(20,26,90,30,"#ffffff",GREY,3,1.4)+T(65,39,"a huge library,",7,INK,700)+T(65,50,"read once",7,INK,700)+T(65,70,"no need",7.4,GREY,700)
b+=box(130,26,90,30,JADE2,JADE,3,1.4)+T(175,39,"one thin book,",7,INK,700)+T(175,50,"read many times",7,INK,700)+T(175,70,"it helps",7.4,JADE,700)
save("dro-read",240,79,b)

# dro-knob：同一个字母，相反的意思
b=T(120,14,"same letter, opposite meaning",8,GREY,700)
for x,t,n,c,f in ((22,"in the paper",8,JADE,JADE2),(136,"in PyTorch",2,RED,RED2)):
    b+=T(x+41,30,t,7.2,INK,700)
    for i in range(10): on=i<n; b+=box(x+(i%5)*17,37+(i//5)*15,12,11,f if on else "#ffffff",c if on else GREY,2,1.2)
    b+=T(x+41,80,"p = 0.8 keeps "+str(n),7.2,c,700)
save("dro-knob",240,89,b)
