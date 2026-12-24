import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# ife-ruler：能量的和不能量的
b=T(62,16,"hard to judge",8,RED,700)+T(178,16,"easy to check",8,JADE,700)
for i,(p,q) in enumerate([("be funny","under 100 words"),("not too long","3 bullet points"),("sound natural","ends with a P.S.")]):
    b+=box(10,24+i*24,104,19,RED2,RED,4,1.1)+T(62,37+i*24,p,7.5,INK,700)+box(126,24+i*24,104,19,JADE2,JADE,4,1.1)+T(178,37+i*24,q,7.5,INK,700)
b+=T(120,108,"a program can grade the right side",7.5,GREY,700)
save("ife-ruler",240,116,b)

# ife-check：程序打勾
b=box(12,24,92,58,PAPER,GREY,5,1.3)+T(58,40,"the AI's answer",7.5,INK,700)
for i,w in enumerate([68,58,64]): b+=line(f"M24 {50+i*9} H{24+w}",GREY,1.6)
b+=line("M108 53 H124",INK,1.3,arrow=True)
for i,(t,o) in enumerate([("two sections",1),("25+ sentences",1),("no commas",0)]):
    y=24+i*20; c=JADE if o else RED; b+=box(130,y,98,17,JADE2 if o else RED2,c,4,1.1)+T(138,y+12,t,7.5,INK,700,"start")
    b+=line(f"M213 {y+9} L 216 {y+12} L 222 {y+5}" if o else f"M214 {y+5} L 221 {y+12} M221 {y+5} L 214 {y+12}",c,1.6)
b+=T(120,100,"one miss = the whole answer fails",7.5,GREY,700)+T(120,14,"no opinions, just checks",8,GREY,700)
save("ife-check",240,108,b)

# ife-chain：要求越多越难全对
b=T(120,14,"chance of getting every rule right",8,GREY,700)
for i,(k,v) in enumerate([(1,84),(3,58),(5,41),(10,17)]):
    y=20+i*20; b+=T(62,y+12,f"{k} rule"+("s" if k>1 else ""),7.5,INK,700,"end")+box(68,y+2,v*1.5,13,JADE if v>60 else GOLD if v>30 else RED,JADE if v>60 else GOLD if v>30 else RED,2,0)+T(73+v*1.5,y+12,f"{v}%",7.5,INK,700,"start")
b+=T(120,112,"if each rule succeeds 84% of the time",7.5,GREY,700)
save("ife-chain",240,120,b)

# ife-strict：加粗了算不算
b=T(120,16,"rule: end with \"I like cake\"",8,GREY,700)
b+=box(50,26,140,24,PAPER,GREY,5,1.3)+T(120,41,"** I like cake **",9,INK,700)
b+=box(16,62,98,24,RED2,RED,5,1.3)+T(65,77,"strict: wrong",8,RED,700)+box(126,62,98,24,JADE2,JADE,5,1.3)+T(175,77,"loose: right",8,JADE,700)
b+=T(120,104,"the stars only make it bold",7.5,GREY,700)
save("ife-strict",240,112,b)

# ife-junk：全部合格，但是没用
b=box(14,24,136,58,PAPER,GREY,5,1.3)+T(82,42,"\"Good good good good",8,INK,600)+T(82,56,"good good good good",8,INK,600)+T(82,70,"good good. P.S. Hi\"",8,INK,600)
for i,t in enumerate(["10+ words","has a P.S."]): b+=T(162,40+i*16,t,7.5,JADE,700,"start")+line(f"M212 {37+i*16} L 215 {40+i*16} L 221 {33+i*16}",JADE,1.6)
b+=T(162,74,"useful? no",7.5,RED,700,"start")+T(120,14,"passes every check",8,GREY,700)+T(120,100,"following rules is not being helpful",7.5,GREY,700)
save("ife-junk",240,108,b)

# ife-exam：熟题和新题
b=T(120,16,"known rules vs. brand-new rules",8,GREY,700)
for i,(t,v,l,c) in enumerate([("25 known",80,"80%+",JADE),("58 new",50,"under 50%",RED)]):
    y=28+i*28; b+=T(58,y+13,t,7.5,INK,700,"end")+box(64,y,v*1.4,18,c,c,2,0)+T(69+v*1.4,y+13,l,7.5,c,700,"start")
b+=T(120,98,"practice made the old test too easy",7.5,GREY,700)
save("ife-exam",240,106,b)
