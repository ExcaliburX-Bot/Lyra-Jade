import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# pt-front：大的不动，前面加一小段
b=T(120,14,"leave the big part alone",8,GREY,700)
b+=box(22,32,30,40,RED2,RED,3,1.6)+T(37,55,"new",7.4,RED,700)+line("M56 52 H72",GREY,1.5,arrow=True)+box(78,26,140,52,"#eeeeee",GREY,4,1.5)+T(148,50,"the AI, locked",8.4,INK,700)+T(148,63,"nothing inside changes",6.8,GREY,700)
save("pt-front",240,88,b)

# pt-copies：十件事，十本厚书，还是一本厚书加十张纸条
b=T(120,14,"ten jobs to save",8,GREY,700)
b+=T(62,29,"train it all",7.2,RED,700)+T(182,29,"add a note each",7.2,JADE,700)+line("M120 24 V88",GREY,1)
for i in range(10): b+=box(18+(i%5)*18,36+(i//5)*22,14,18,RED2,RED,1.5,1.2)
b+=box(140,44,22,28,"#eeeeee",GREY,2,1.4)
for i in range(10): b+=box(172+(i%5)*10,46+(i//5)*13,7,8,JADE2,JADE,1,1)
b+=T(62,92,"ten full copies",7,RED,700)+T(182,92,"one copy, ten small notes",7,JADE,700)
save("pt-copies",240,99,b)

# pt-place：放前面，比放中间好
b=T(120,14,"where to put the note",8,GREY,700)
for i,(t,n,c,f) in enumerate((("at the front",69.7,JADE,JADE2),("in the middle",67.9,GOLD,GOLD2))):
    y=28+i*24; k=0 if i==0 else 40
    for j in range(5): 
        note=(j==0 and i==0) or (j==2 and i==1)
        b+=box(84+j*20,y,17,14,f if note else "#ffffff",c if note else GREY,2,1.4 if note else 1)
    b+=T(78,y+10,t,7.2,INK,700,"end")+T(194,y+10.4,str(n),8.2,c,700,"start")
b+=T(120,88,"score, higher is better",7,GREY,700)
save("pt-place",240,96,b)

# pt-words：从真的词开始，比乱写开始好
b=T(120,14,"what to start from",8,GREY,700)
b+=box(24,28,80,24,RED2,RED,3,1.4)+T(64,43,"x7 q# zz 0k",8,INK,700)+T(64,66,"random: poor",7.2,RED,700)
b+=box(136,28,80,24,JADE2,JADE,3,1.4)+T(176,43,"“elephant”",8,INK,700)+T(176,66,"a real word: better",7.2,JADE,700)
b+=T(120,84,"even if the word has nothing to do with it",7,GREY,700)
save("pt-words",240,92,b)

# pt-scaffold：盖的时候搭很大的架子，盖好拆掉
b=T(120,14,"small to keep, big to build",8,GREY,700)
b+="".join(line(f"M{26+i*16} 26 V78",GOLD,1.4) for i in range(6))+"".join(line(f"M26 {28+i*16} H106",GOLD,1.4) for i in range(4))+box(58,52,16,24,JADE2,JADE,2,1.6)
b+=line("M114 54 H134",GREY,1.5,arrow=True)+box(170,52,16,24,JADE2,JADE,2,1.6)
b+=T(66,92,"while training",7.2,GOLD,700)+T(178,92,"what you save",7.2,JADE,700)
save("pt-scaffold",240,99,b)

# pt-limit：叫得出它会的，教不会它不会的
b=T(120,14,"a note can remind, not teach",8,GREY,700)
b+=person(54,42,1,GOLD2)+T(92,46,"can cook",7.4,INK,700)+tick(92,60,JADE,1.2)+T(66,84,"“make it less salty”",6.8,JADE,700)
b+=line("M124 24 V88",GREY,1)+person(154,42,1,GOLD2)+T(198,46,"can not swim",7.4,INK,700)+cross(198,60,RED,1.2)+T(180,84,"“swim well”",6.8,RED,700)
save("pt-limit",240,92,b)
