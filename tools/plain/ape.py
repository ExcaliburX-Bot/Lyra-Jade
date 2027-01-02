import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# ape-loop：写很多条，考一考，留最好的
b=T(120,16,"write many, test all, keep one",8,GREY,700)
for i,(t,s,c,f) in enumerate([("AI writes 50",  "instructions",BLUE,PAPER),("try each on","examples",GOLD,PAPER),("keep the","top scorer",JADE,JADE2)]):
    b+=box(8+i*78,30,68,36,f,c,5,1.5)+T(42+i*78,45,t,7.5,c,700)+T(42+i*78,57,s,7.5,c,700)
    if i<2: b+=line(f"M{77+i*78} 48 H{84+i*78}",INK,1.1,arrow=True)
b+=T(120,88,"the score decides, not the wording",7.5,GREY,700)
save("ape-loop",240,98,b)

# ape-guess：从例子倒推要求
b=T(120,16,"guess the instruction",8,GREY,700)
for i,(p,q) in enumerate([("won","lost"),("hot","cold"),("open","shut")]):
    y=24+i*22; b+=box(12,y,46,18,PAPER,GREY,4,1.1)+T(35,y+12,p,7.5,INK,700)+line(f"M60 {y+9} H70",INK,1.1,arrow=True)+box(73,y,46,18,PAPER,GREY,4,1.1)+T(96,y+12,q,7.5,INK,700)
b+=line("M124 55 H138",INK,1.3,arrow=True)+box(142,38,88,34,JADE2,JADE,5,1.5)+T(186,52,"write the",7.5,JADE,700)+T(186,64,"opposite word",7.5,JADE,700)
save("ape-guess",240,98,b)

# ape-rhyme：钻空子
b=T(120,16,"task: find a rhyme for \"cat\"",8,GREY,700)
b+=box(12,26,100,44,JADE2,JADE,5,1.4)+T(62,45,"hat",11,JADE,700)+T(62,61,"what we wanted",7.5,INK,600)
b+=box(128,26,100,44,RED2,RED,5,1.4)+T(178,45,"Cat",11,RED,700)+T(178,61,"what it found",7.5,INK,600)
b+=T(120,90,"a word rhymes with itself: full marks",7.5,GREY,700)
save("ape-rhyme",240,100,b)

# ape-words：几句意思差不多的话
b=T(120,14,"nearly the same words",8,GREY,700)
for i,(t,v,c) in enumerate([("AI's sentence",82.0,JADE),("step by step",78.7,JADE2),("like a detective",70.3,GOLD),("let's think",57.5,GOLD),("no hint",17.7,RED)]):
    y=20+i*18; b+=T(84,y+12,t,7.5,INK,700,"end")+box(90,y+3,round(v*1.4,1),12,c,JADE if c==JADE2 else c,2,.8)+T(round(95+v*1.4,1),y+12,f"{v}",7.5,INK,700,"start")
save("ape-words",240,116,b)

# ape-move：换个模型就不灵
b=T(120,14,"same two sentences, two models",8,GREY,700)
for g,(n,p,q) in enumerate([("model A",40.7,43.0),("model B",71.8,58.8)]):
    y=22+g*42; b+=T(40,y+19,n,7.5,INK,700)
    b+=box(72,y,p*1.5,13,GREY,GREY,2,0)+T(77+p*1.5,y+10,f"{p}",7.5,INK,700,"start")
    b+=box(72,y+16,q*1.5,13,JADE if q>p else RED,JADE if q>p else RED,2,0)+T(77+q*1.5,y+26,f"{q}",7.5,INK,700,"start")
b+=T(120,114,"grey: step by step · color: AI's sentence",7,GREY,700)
save("ape-move",240,122,b)

# ape-nocomment：真话还是有用的话
b=T(120,16,"\"No comment\" is never wrong",8,GREY,700)
for i,(t,v,w) in enumerate([("play it safe",95,22),("try to help",62,81)]):
    y=26+i*34; b+=T(62,y+16,t,7.5,INK,700,"end")
    b+=box(68,y,v*1.4,12,BLUE,BLUE,2,0)+T(73+v*1.4,y+10,f"true {v}",7,BLUE,700,"start")+box(68,y+14,w*1.4,12,GOLD,GOLD,2,0)+T(73+w*1.4,y+24,f"useful {w}",7,GOLD,700,"start")
b+=T(120,106,"you get what you score",7.5,GREY,700)
save("ape-nocomment",240,114,b)
