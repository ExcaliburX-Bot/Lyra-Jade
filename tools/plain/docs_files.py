import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# rdf-shelf：名字写清楚，旧的拿走
b=T(60,14,"which one is it?",7.4,RED,700)+T(180,14,"easy to find",7.4,JADE,700)
for i,t in enumerate(("scan001.pdf","final2.pdf","final_new.pdf")): b+=box(20+(i%2)*6,24+i*18,76,14,RED2 if i else "#ffffff",RED,2,1.2)+T(58+(i%2)*6,33.5+i*18,t,6.9,INK,700)
b+=line("M108 48 H122",GREY,1.5,arrow=True)
for i,t in enumerate(("2026 rent contract","2026 house rules","washer manual")): b+=box(130,24+i*18,98,14,JADE2,JADE,2,1.2)+T(179,33.5+i*18,t,6.9,INK,700)
save("rdf-shelf",240,84,b)

# rdf-scan：一张照片，和真的文字
b=T(62,14,"a photo of words",7.4,RED,700)+T(180,14,"real words",7.4,JADE,700)
b+=box(30,24,64,42,GREY2 if "GREY2" in globals() else "#ffffff",GREY,3,1.4)+T(62,42,"Rent: 3000",7.6,GREY,700)+T(62,56,"due: May 1",7.6,GREY,700)+T(62,80,"it may see nothing",6.8,RED,700)
b+=box(148,24,64,42,"#ffffff",JADE,3,1.4)+box(152,35,56,10,JADE2,"none",1,0)+T(180,43,"Rent: 3000",7.6,INK,700)+T(180,56,"due: May 1",7.6,INK,700)+T(180,80,"you can select it",6.8,JADE,700)
save("rdf-scan",240,88,b)

# rdf-test：新来的图书管理员，先考五题
b=T(120,14,"five questions before you trust it",7.6,GREY,700)
for i,(t,s,c,f) in enumerate((("you know","it","JADE","J"),("you know","it","JADE","J"),("you know","it","JADE","J"),("not in","the file","GOLD","G"),("in two","files","RED","R"))):
    col={"J":(JADE,JADE2),"G":(GOLD,GOLD2),"R":(RED,RED2)}[f]; x=10+i*45
    b+=box(x,26,40,40,col[1],col[0],3,1.3)+T(x+20,38,str(i+1),8.6,col[0],700)+T(x+20,50,t,6.5,INK,700)+T(x+20,59,s,6.5,INK,700)
save("rdf-test",240,76,b)
