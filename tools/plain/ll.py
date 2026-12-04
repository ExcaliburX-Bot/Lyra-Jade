import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# ll-budget
b=T(120,12,"training cost is paid once, inference cost every query",7.5,GREY,700)
b+=box(14,24,100,46,BLUE2,BLUE,4,1)+T(64,38,"Chinchilla-style",7,BLUE,700)+T(64,50,"10B params × 200B tokens",6.2,INK,700)+T(64,62,"cheaper to train",6.2,BLUE,700)
b+=box(126,24,100,46,JADE2,JADE,4,1)+T(176,38,"LLaMA-style",7,JADE,700)+T(176,50,"7B params × 1T tokens",6.2,INK,700)+T(176,62,"cheaper to run",6.2,JADE,700)
b+=T(64,86,"per answer: bigger model",6.5,BLUE,700)+T(176,86,"per answer: smaller model",6.5,JADE,700)
b+=T(120,100,"serve millions of answers → the small one wins",6.8,INK,700)
save("ll-budget",240,106,b)

# ll-tokens
b=T(120,12,"training tokens per parameter",7.5,GREY,700)
vals=[("7B",149),("13B",77),("33B",43),("65B",21.5)]
for i,(l,v) in enumerate(vals):
    y=24+i*16
    b+=T(30,y+9,l,7,INK,700,"end")+box(36,y,v*1.15,11,JADE2,JADE,2,1)+T(36+v*1.15+4,y+9,str(v),6.5,JADE,700,"start")
b+=line("M59 20 V90",RED,1.2,"3 2")+T(62,98,"≈20: Chinchilla-optimal",6.5,RED,700,"start")
save("ll-tokens",240,104,b)

# ll-data
b=T(120,12,"what LLaMA read (share of 1.4T training tokens)",7.5,GREY,700)
parts=[("CommonCrawl",67,BLUE2,BLUE),("C4",15,JADE2,JADE),("GitHub",4.5,GOLD2,GOLD),("Wikipedia",4.5,RED2,RED),("Books",4.5,"#e4e1d8",GREY),("ArXiv",2.5,GOLD2,GOLD),("StackEx.",2,JADE2,JADE)]
x=14
for n,p,f,s in parts:
    w=p*2.12; b+=f"<rect x='{x}' y='26' width='{w}' height='18' fill='{f}' stroke='{s}' stroke-width='.8'/>"; x+=w
b+=T(85,39,"CommonCrawl 67%",7,BLUE,700)+T(177,39,"C4 15%",6.5,JADE,700)
leg=[("GitHub 4.5%",GOLD),("Wikipedia 4.5%",RED),("Books 4.5%",GREY),("ArXiv 2.5%",GOLD),("StackExchange 2%",JADE)]
for i,(l,c) in enumerate(leg):
    b+=T(18+(i%3)*76,64+(i//3)*13,l,6.5,c,700,"start")
b+=T(120,98,"all publicly available; no private data",6.8,INK,700)
save("ll-data",240,104,b)

# ll-digits
b=T(120,12,"numbers are split into single digits",7.5,GREY,700)
b+=T(20,38,"“1,015”",9,INK,700,"start")+line("M66 35 H84",GREY,1.2,arrow=True)
for i,ch in enumerate(["1",",","0","1","5"]):
    b+=box(92+i*24,26,20,16,GOLD2,GOLD,3,1)+T(102+i*24,38,ch,8,GOLD,700)
b+=T(20,66,"unknown character",7,INK,700,"start")+line("M92 63 H110",GREY,1.2,arrow=True)
for i,ch in enumerate(["E5","92","9A"]):
    b+=box(118+i*30,54,26,16,BLUE2,BLUE,3,1)+T(131+i*30,66,ch,7,BLUE,700)
b+=T(120,92,"no number gets its own odd token; nothing is ever “unknown”",6.3,INK,700)
save("ll-digits",240,100,b)

# ll-prenorm
b=T(120,12,"where the normalization sits",7.5,GREY,700)
def stack(x,lab,pre):
    m=x+20  # main residual line
    s=T(x+50,28,lab,7,JADE if pre else GREY,700)
    if pre:
        s+=line(f"M{m} 96 V40",INK,1.6,arrow=True)
        s+=line(f"M{m} 86 H{x+44}",GREY,1)+box(x+44,79,54,13,JADE2,JADE,2,1)+T(x+71,88,"RMSNorm",6,JADE,700)
        s+=line(f"M{x+71} 79 V72",GREY,1)+box(x+44,58,54,14,PAPER,INK,2,1)+T(x+71,68,"attn / FFN",6,INK,700)
        s+=line(f"M{x+71} 58 V52 H{m+6}",GREY,1,arrow=True)+circ(m,52,5,PAPER,INK,1)+T(m,55,"+",7,INK,700)
        s+=T(x+50,108,"residual path untouched",6,JADE,700)
    else:
        s+=line(f"M{m} 96 V40",INK,1.6,arrow=True)
        s+=line(f"M{m} 88 H{x+44}",GREY,1)+box(x+44,74,54,14,PAPER,INK,2,1)+T(x+71,84,"attn / FFN",6,INK,700)
        s+=line(f"M{x+71} 74 V68 H{m+6}",GREY,1,arrow=True)+circ(m,68,5,PAPER,INK,1)+T(m,71,"+",7,INK,700)
        s+=box(m-16,46,32,12,"#e4e1d8",GREY,2,1)+T(m,55,"Norm",6,GREY,700)
        s+=T(x+50,108,"every layer's output normalized",6,GREY,700)
    return s
b+=stack(14,"post-norm (2017)",False)+stack(126,"pre-norm (LLaMA)",True)
save("ll-prenorm",240,116,b)

# ll-swiglu
b=T(120,12,"SwiGLU: a gate decides how much passes",7.5,GREY,700)
b+=box(14,26,60,16,BLUE2,BLUE,3,1)+T(44,37,"x·W (gate)",6.5,BLUE,700)
b+=box(14,52,60,16,JADE2,JADE,3,1)+T(44,63,"x·V (value)",6.5,JADE,700)
b+=line("M74 34 H96",GREY,1)+T(116,37,"Swish",6.5,BLUE,700)+line("M136 34 H150 V44",GREY,1)
b+=line("M74 60 H150 V52",GREY,1)+circ(150,48,6,GOLD2,GOLD,1)+T(150,51,"×",8,GOLD,700)
b+=line("M156 48 H178",GREY,1,arrow=True)+T(204,51,"· W₂",7,INK,700)
b+=T(120,86,"3 matrices of width ⅔·4d ≈ same size as 2 matrices of 4d",6.3,INK,700)
save("ll-swiglu",240,94,b)

# ll-crows
b=T(120,12,"two ways to average 9 bias categories",7.5,GREY,700)
rows=[("LLaMA-65B",66.6,70.9,JADE),("GPT-3",67.2,69.8,BLUE),("OPT-175B",69.5,71.3,GOLD)]
b+=T(120,28,"weighted by examples   |   plain mean",6.3,GREY,700)
for i,(l,w,m,c) in enumerate(rows):
    y=36+i*18
    b+=T(58,y+9,l,6.5,c,700,"end")+box(64,y,(w-60)*6,11,PAPER,c,2,1)+T(64+(w-60)*6+3,y+9,str(w),6,c,700,"start")
    b+=box(150,y,(m-60)*6,11,PAPER,c,2,1,dash="2 1")+T(150+(m-60)*6+3,y+9,str(m),6,c,700,"start")
b+=T(120,100,"race has 516 of 1,508 pairs and LLaMA scores lowest there",6.2,INK,700)
save("ll-crows",240,106,b)

# ll-carbon
b=T(120,12,"from GPU-hours to tons of CO₂ (LLaMA-65B)",7.5,GREY,700)
steps=[("1,022,362","GPU-hours"),("× 0.4 kW × 1.1","≈ 450 MWh"),("× 0.385 t/MWh","≈ 173 t CO₂")]
for i,(a,c) in enumerate(steps):
    x=14+i*76
    b+=box(x,28,66,36,[BLUE2,GOLD2,RED2][i],[BLUE,GOLD,RED][i],4,1)+T(x+33,42,a,6.3,INK,700)+T(x+33,56,c,6.8,[BLUE,GOLD,RED][i],700)
    if i<2: b+=line(f"M{x+67} 46 H{x+75}",GREY,1,arrow=True)
b+=T(120,84,"same formula, same data center for every model compared",6.3,INK,700)
save("ll-carbon",240,92,b)
