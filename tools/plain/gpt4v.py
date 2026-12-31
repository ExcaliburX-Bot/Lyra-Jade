import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# gvs-menu：菜单上没有的菜
b=T(62,14,"on the menu",7.6,GREY,700)+T(180,14,"what it read out",7.6,GREY,700)
for x0,its in ((22,("noodles","rice","soup")),(140,("noodles","rice","soup","dumplings"))):
    b+=box(x0,20,80,62,"#ffffff",INK,3,1.3)
    for i,t in enumerate(its): b+=T(x0+34,33+i*14,t,7.4,RED if t=="dumplings" else INK,700)
b+=cross(210,72.5)+line("M106 50 H134",GREY,1.6,arrow=True)
save("gvs-menu",240,92,b)

# gvs-merge：挨得近的两行字，被它粘成一句
b=T(62,14,"two labels",7.6,GREY,700)+T(180,14,"read as one",7.6,RED,700)
b+=box(24,24,76,17,JADE2,JADE,3,1.2)+T(62,35.5,"shampoo",7.6,INK,700)+box(24,43,76,17,GOLD2,GOLD,3,1.2)+T(62,54.5,"orange juice",7.6,INK,700)
b+=line("M106 42 H124",GREY,1.6,arrow=True)+box(130,33,100,18,RED2,RED,3,1.2)+T(180,45,"orange juice shampoo",7.4,INK,700)
save("gvs-merge",240,72,b)

# gvs-order：换个顺序，答案就变
b=T(120,14,"same two, other order, other answer",7.8,GREY,700)
for y,a,c in ((24,"A","B"),(52,"B","A")):
    for x,t,on in ((40,a,1),(72,c,0)):
        b+=box(x,y,24,20,(JADE2 if t=="A" else GOLD2),(JADE if t=="A" else GOLD),3,1.4)+T(x+12,y+13.5,t,9,INK,700)
    b+=line(f"M106 {y+10} H130",GREY,1.6,arrow=True)+T(170,y+13,f"picks {a}",8.4,(JADE if a=="A" else GOLD),700)
save("gvs-order",240,82,b)

# gvs-gate：模型自己拒绝多少，加一道门以后多少
b=T(120,14,"says no when asked who is in a photo",7.6,GREY,700)
for i,(t,v,c,f) in enumerate((("the model alone",39,RED,RED2),("with a guard outside",100,JADE,JADE2))):
    y=24+i*20; b+=T(92,y+10,t,7.2,INK,700,"end")+box(97,y,v*1.08,13,f,c,1.5,1.2)+T(102+v*1.08,y+10,"39%" if v==39 else "99%+",7.4,c,700,"start")
save("gvs-gate",240,70,b)

# gvs-reason：答对了，理由却有毛病
b=T(120,14,"of 20 right answers, about 7 had a flawed reason",7.2,GREY,700)
for i in range(20):
    x=33+(i%10)*19.3; y=32+(i//10)*20; bad=i>=13
    b+=circ(round(x,1),y,7,RED2 if bad else JADE2,RED if bad else JADE,1.3)+(T(round(x,1),y+3,"?",8.4,RED,700) if bad else tick(round(x,1)-0.5,y+0.4,JADE,.7))
save("gvs-reason",240,66,b)

# gvs-place：2023 年看得出城市，2025 年能猜到一英里以内
b=T(62,14,"2023: the city",7.6,GREY,700)+T(180,14,"2025: often the street",7.6,RED,700)
b+=circ(62,48,25,GOLD2,GOLD,1.4)+T(62,51,"?",12,GOLD,700)
b+=circ(180,48,25,"#ffffff",GREY,1)+circ(180,48,7,RED2,RED,1.6)+line("M180 37 V43 M180 53 V59 M169 48 H175 M185 48 H191",RED,1.4)
save("gvs-place",240,82,b)
