import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# bnm-volume：把每个人的声音调成差不多大
b=T(120,14,"make every voice about as loud",8,GREY,700)
for x0,hs,c,f in ((24,(6,34,14,40,3),GOLD,GOLD2),(144,(20,24,21,25,19),JADE,JADE2)):
    for i,hh in enumerate(hs): b+=box(x0+i*15,66-hh,11,hh,f,c,1.5,1.2)
b+=line("M106 48 H134",GREY,1.6,arrow=True)+T(60,80,"before",7.2,GOLD,700)+T(180,80,"after",7.2,JADE,700)
save("bnm-volume",240,88,b)

# bnm-tower：下面动一点，上面晃很多
b=T(120,14,"a small move below, a big swing above",7.8,GREY,700)
for k in range(5):
    y=70-k*11; b+=box(40+int(k*k*1.3),y,30,9,JADE2 if k<2 else RED2,JADE if k<2 else RED,1.5,1.2)
b+=T(55,92,"layer on layer",7,INK,700)+line("M122 24 V94",GREY,1)
for k in range(5): b+=box(165,70-k*11,30,9,JADE2,JADE,1.5,1.2)
b+=T(180,92,"straighten each one",7,JADE,700)
save("bnm-tower",240,100,b)

# bnm-steps：要走几步
b=T(120,14,"steps to reach the same score, in millions",7.6,GREY,700)
for i,(t,v,c,f) in enumerate((("before",31.0,GREY,"#ffffff"),("add only this",13.3,JADE,JADE2),("plus 7 more changes",2.1,GOLD,GOLD2))):
    y=24+i*19; b+=T(98,y+10,t,7,INK,700,"end")+box(103,y,v*3.4,13,f,c,1.5,1.2)+T(108+v*3.4,y+10,str(v),7.2,INK,700,"start")
save("bnm-steps",240,87,b)

# bnm-why：药有用，原因写错了
b=T(120,14,"it works, maybe not for that reason",8,GREY,700)
b+=box(18,26,92,34,"#ffffff",RED,3,1.4)+T(64,40,"2015 guess:",7,RED,700)+T(64,52,"steady numbers",7.2,INK,700)
b+=line("M113 43 H127",GREY,1.4,arrow=True)
b+=box(132,26,92,34,JADE2,JADE,3,1.4)+T(178,40,"2018 test:",7,JADE,700)+T(178,52,"a smoother road",7.2,INK,700)
save("bnm-why",240,70,b)

# bnm-class：同样六十分，看你在哪一班
b=T(120,14,"the same 60, in two classes",8,GREY,700)
for x0,vals,t,c in ((24,(52,60,68),"right in the middle",JADE),(136,(60,90,96),"last in the class",RED)):
    b+=line(f"M{x0} 48 H{x0+84}",GREY,1.2)
    for k,v in enumerate(vals):
        x=x0+((14,42,70) if vals[0]==52 else (10,52,74))[k]; me=v==60
        b+=box(round(x-8,1),39,16,17,(JADE2 if c==JADE else RED2) if me else "#ffffff",c if me else GREY,2,1.2)+T(round(x,1),50.5,str(v),7,INK,700)
    b+=T(x0+42,72,t,7.2,c,700)
save("bnm-class",240,82,b)

# bnm-human：比人强，人是几个
b=T(120,14,"wrong out of 100",8,GREY,700)
for i,(t,v,c,f) in enumerate((("this paper, 6 models",4.8,JADE,JADE2),("person 1",5.1,GOLD,GOLD2),("person 2",12.0,GOLD,GOLD2))):
    y=24+i*18; b+=T(102,y+10,t,7,INK,700,"end")+box(107,y,v*7,13,f,c,1.5,1.2)+T(112+v*7,y+10,("about 12" if v==12.0 else str(v)),7.2,INK,700,"start")
save("bnm-human",240,84,b)
