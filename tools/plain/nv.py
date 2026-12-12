import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# nv-formula：纳瓦尔的配方
b=T(120,12,"the recipe, in one line",7,GREY,700)
parts=[("specific","knowledge","what only you can do",JADE,JADE2),("account-","ability","risk under your name",BLUE,BLUE2),("leverage","","capital · people · code · media",GOLD,GOLD2)]
for i,(a,a2,s,c,f) in enumerate(parts):
    x=10+i*62
    b+=box(x,24,52,40,f,c,4,.9)+T(x+26,38,a,5.4,c,700)+(T(x+26,45,a2,5.4,c,700) if a2 else "")+T(x+26,57,s,3.5,INK,700)
    if i<2: b+=T(x+57,47,"×",8,INK,700)
b+=line("M196 44 H206",GREY,.8,arrow=True)
b+=box(208,26,24,36,RED2,RED,4,.9)+T(220,42,"judg-",4.4,RED,700)+T(220,49,"ment",4.4,RED,700)+T(220,57,"× N",4,INK,700)
b+=T(120,80,"leverage multiplies judgment — good or bad",5,INK,700)
b+=T(120,92,"selling your hours has no multiplier — hence “own equity”",4.2,GREY,700)
save("nv-formula",240,100,b)

# nv-lever：四种杠杆
b=T(120,12,"four kinds of leverage",7,GREY,700)
b+=T(66,26,"someone has to say yes",4.6,INK,700)+T(176,26,"no one has to say yes",4.6,INK,700)
b+=box(14,32,104,52,WARM,GREY,4,.6,"2 2")+box(124,32,104,52,JADE2,JADE,4,.8)
b+=T(66,48,"capital",6,BLUE,700)+T(66,56,"investors give it to you",3.8,INK,700)
b+=T(66,70,"labor",6,BLUE,700)+T(66,78,"people follow you",3.8,INK,700)
b+=T(176,48,"code",6,JADE,700)+T(176,56,"runs while you sleep",3.8,INK,700)
b+=T(176,70,"media",6,JADE,700)+T(176,78,"copies cost ~nothing",3.8,INK,700)
b+=line("M30 94 H212",GOLD,.9,arrow=True)+T(120,104,"cost of one more copy: high → near zero",4.4,GOLD,700)
b+=T(120,116,"2026: AI agents turn “code” into something you can ask for in words",4.2,GREY,700)
save("nv-lever",240,124,b)

# nv-equity：最富 1% 拿走的份额
b=T(120,12,"what the top 1% of US households hold (Q2 2026)",6.2,GREY,700)
rows=[("all net worth",32.5,BLUE,BLUE2),("stocks &amp; funds",50.9,JADE,JADE2)]
for i,(lab,v,c,f) in enumerate(rows):
    y=28+i*24
    b+=T(58,y+9,lab,4.8,INK,700,"end")+box(64,y,160,13,"#fff",GREY,2,.5)+box(64,y,160*v/100,13,f,c,2,.8)+T(68+160*v/100,y+9,f"{v}%",5,c,700,"start")
b+=T(120,88,"the richest 1% own a bigger slice of companies than of wealth overall",4.8,INK,700)
b+=T(120,98,"source: Federal Reserve, Distributional Financial Accounts",3.8,GREY,700)
save("nv-equity",240,106,b)
print("ok")
