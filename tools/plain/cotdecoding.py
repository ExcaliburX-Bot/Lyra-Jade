import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# cd-first：第一个字不同，后面的路就不同
b=T(120,14,"the first word picks the road",8,GREY,700)
b+=box(18,40,46,22,"#ffffff",GREY,3,1.5)+T(41,54,"3 + (3+2)",7,INK,700)
b+=line("M66 46 L88 34",GREY,1.5,arrow=True)+line("M66 56 L88 69",GREY,1.5,arrow=True)
b+=box(92,24,30,18,RED2,RED,3,1.4)+T(107,36,"“5”",8,INK,700)+line("M126 33 H176",GREY,1.5,arrow=True)+T(188,36,"5",9,RED,700)+cross(208,33,RED,1)
b+=box(92,60,30,18,JADE2,JADE,3,1.4)+T(107,72,"“I”",8,INK,700)+line("M126 69 H134",GREY,1.5)+box(136,61,14,16,"#ffffff",JADE,2,1.2)+box(154,61,14,16,"#ffffff",JADE,2,1.2)+line("M170 69 H178",GREY,1.5,arrow=True)+T(188,72,"8",9,JADE,700)+tick(208,69,JADE,1)
b+=T(152,89,"thinks on the way",7,JADE,700)
save("cd-first",240,97,b)

# cd-sure：想过的那一条，最后那个数字说得最有把握
b=T(120,14,"how sure it is of the last number",8,GREY,700)
for i,(t,v,c,f) in enumerate((("$60",0.029,RED,RED2),("60",0.058,RED,RED2),("... = 64",0.994,JADE,JADE2))):
    y=26+i*20; b+=T(60,y+10,t,7.4,INK,700,"end")+box(66,y,max(3,130*v),14,f,c,1.5,1.3)+T(72+max(3,130*v),y+10.3,str(v),7.4,c,700,"start")
b+=T(120,96,"only the last one worked it out",7,JADE,700)
save("cd-sure",240,104,b)

# cd-steps：步数越多，越找不到对的路
b=T(120,14,"flip a coin, is it still heads?",8,GREY,700)
for i,(n,v,c,f) in enumerate((("2 people",94,JADE,JADE2),("3 people",57,GOLD,GOLD2),("4 people",55,RED,RED2))):
    x=36+i*64; h=v*0.5; b+=box(x,78-h,36,h,f,c,2,1.4)+T(x+18,74-h,str(v),8,c,700)+T(x+18,90,n,7,INK,700)
save("cd-steps",240,98,b)

# cd-cost：讲一句话，一次；不讲，走十次
b=T(120,14,"same questions, same AI",8,GREY,700)
b+=T(62,31,"say “step by step”",7.2,JADE,700)+box(55,40,14,18,JADE2,JADE,2,1.4)+T(62,76,"75 right",8.4,JADE,700)+T(62,88,"1 try",7,GREY,700)
b+=line("M120 24 V90",GREY,1)+T(180,31,"say nothing",7.2,GOLD,700)
for i in range(10): b+=box(139+i*8.4,40,6,18,GOLD2,GOLD,1,1)
b+=T(180,76,"64 right",8.4,GOLD,700)+T(180,88,"10 tries",7,GREY,700)
save("cd-cost",240,96,b)

# cd-late：先说答案，再写过程，过程救不回来
b=T(120,14,"answer first, then think",8,GREY,700)
for i,(t,c,f) in enumerate((("says 16",RED,RED2),("works out 8",GREY,"#ffffff"),("says 16 again",RED,RED2))):
    x=12+i*76; b+=box(x,32,60,24,f,c,3,1.5)+T(x+30,47,t,7.4,INK,700)
    if i<2: b+=line(f"M{x+62} 44 H{x+73}",GREY,1.5,arrow=True)
b+=T(120,74,"right answer: 12",7.4,JADE,700)
save("cd-late",240,82,b)

# cd-wrong：很有把握，也会错
b=T(120,14,"very sure, still wrong",8,GREY,700)
b+=person(56,42,1,GOLD2)+box(84,30,76,24,RED2,RED,3,1.5)+T(122,45.5,"3 + 2 = 5",8.4,INK,700)+T(182,45.5,"0.90",8.6,RED,700)+cross(210,42,RED,1.1)
b+=T(134,72,"the question asked for 3 + 5",7.2,JADE,700)
save("cd-wrong",240,88,b)
