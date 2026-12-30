import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# rek-card：拿到成绩单，先问几句
b=T(120,14,"second place! but ...",8,GREY,700)
b+=box(22,26,70,48,"#ffffff",GOLD,3,1.4)+T(57,46,"2nd",13,GOLD,700)+T(57,62,"in the class",7,INK,700)
for i,t in enumerate(("who wrote the test?","who marked it?","against whom?")): b+=T(108,38+i*15,t,7.6,JADE,700,"start")
save("rek-card",240,84,b)

# rek-break：新搬来的机器，一直坏
b=T(120,14,"machines that broke, each week",8,GREY,700)
for i,(t,v,c,f,s) in enumerate((("just moved in",20,RED,RED2,"20+"),("settled down",3,JADE,JADE2,"3"))):
    y=26+i*21; b+=T(84,y+11,t,7.2,INK,700,"end")+box(90,y,v*5.6,14,f,c,1.5,1.2)+T(95+v*5.6,y+11,s,7.6,c,700,"start")
save("rek-break",240,74,b)

# rek-judge：自己当裁判
b=T(120,14,"the marker is also in the race",8,GREY,700)
for i,(t,v,me) in enumerate((("GPT-4V",85.3,0),("Reka Core",83.7,1),("Claude 3 Opus",82.9,0),("Reka Flash",82.6,1))):
    y=24+i*16; b+=T(92,y+9,t,7.2,INK,700,"end")+box(98,y,(v-60)*4,11,GOLD2 if me else "#ffffff",GOLD if me else GREY,1.5,1.2)+T(103+(v-60)*4,y+9,str(v),7,GOLD if me else GREY,700,"start")
b+=T(120,97,"marks given by Reka Core",7,GOLD,700)+T(120,108,"(bars start at 60)",6.4,GREY,400)
save("rek-judge",240,114,b)

# rek-close：差半分，是差几题
b=T(120,14,"image test, 900 questions",8,GREY,700)
for i,(t,v,c,f) in enumerate((("GPT-4",56.8,GREY,"#ffffff"),("Reka Core",56.3,JADE,JADE2))):
    y=26+i*20; b+=T(66,y+10,t,7.2,INK,700,"end")+box(72,y,v*2.2,13,f,c,1.5,1.2)+T(77+v*2.2,y+10,str(v),7.4,c if i else INK,700,"start")
b+=T(120,80,"4 or 5 questions apart",7.4,GOLD,700)
save("rek-close",240,89,b)

# rek-swap：换一份考卷，名次就换了
b=T(120,14,"new questions, new order",8,GREY,700)+T(60,28,"April",7,GREY,700)+T(180,28,"May",7,GREY,700)
A=("Reka Core","Reka Flash","Claude 3 Opus"); B=("Reka Flash","Claude 3 Opus","Reka Core")
for i,t in enumerate(A): b+=box(18,33+i*18,84,14,GOLD2 if t=="Reka Core" else "#ffffff",GOLD if t=="Reka Core" else GREY,2,1.2)+T(60,43+i*18,t,7.2,INK,700)
for i,t in enumerate(B): b+=box(138,33+i*18,84,14,GOLD2 if t=="Reka Core" else "#ffffff",GOLD if t=="Reka Core" else GREY,2,1.2)+T(180,43+i*18,t,7.2,INK,700)
b+=line("M103 40 L136 74",GOLD,1.8,arrow=True)
save("rek-swap",240,94,b)

# rek-words：文字说全赢，表里有一格输了
b=T(120,14,"the words, and the table",8,GREY,700)
b+=box(18,28,92,30,"#ffffff",GREY,3,1.4)+T(64,41,"Core beats Flash",7.2,INK,700)+T(64,52,"on all of them",7.2,INK,700)
b+=box(130,28,92,30,"#ffffff",RED,3,1.4)+T(176,41,"Core 60.4",7.4,INK,700)+T(176,52,"Flash 64.8",7.4,RED,700)
b+=T(64,74,"what it says",7,GREY,700)+T(176,74,"one row in the table",7,RED,700)
save("rek-words",240,83,b)
