import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# mx-moe
b=T(120,12,"a router sends each token to 2 of 8 experts",7.5,GREY,700)
b+=box(10,46,34,16,BLUE2,BLUE,3,1)+T(27,57,"token",6.5,BLUE,700)
b+=box(54,46,30,16,GOLD2,GOLD,3,1)+T(69,57,"router",6,GOLD,700)+line("M44 54 H54",GREY,1,arrow=True)
for i in range(8):
    y=20+i*10; on=i in (2,5)
    b+=box(112,y,40,8,JADE2 if on else PAPER,JADE if on else GREY,2,.8)+T(132,y+6.4,f"expert {i}",5,JADE if on else GREY,700)
    if on: b+=line(f"M84 54 L112 {y+4}",JADE,1.1,arrow=True)
b+=T(98,40,"0.6",5.6,JADE,700)+T(98,74,"0.4",5.6,JADE,700)
b+=line("M152 44 L176 54",JADE,1)+line("M152 74 L176 56",JADE,1)+circ(180,55,5,PAPER,JADE,1)+T(180,58,"+",7,JADE,700)
b+=line("M185 55 H200",GREY,1,arrow=True)+T(216,58,"out",6.5,INK,700)
b+=T(120,106,"weighted sum of the two experts' outputs",6.3,INK,700)
save("mx-moe",240,112,b)

# mx-gate
b=T(120,12,"G(x) = Softmax(Top2(x·W_g))",7.5,GREY,700)
lg=[0.3,-0.8,2.1,0.1,-0.4,1.6,-1.2,0.5]
for i,v in enumerate(lg):
    x=34+i*25; top=i in (2,5)
    b+=box(x,26,22,14,GOLD2 if top else PAPER,GOLD if top else GREY,2,1)+T(x+11,36,f"{v:+.1f}",5.8,GOLD if top else GREY,700)
    b+=T(x+11,58,"0.62" if i==2 else ("0.38" if i==5 else "0"),6.2,JADE if top else GREY,700)
b+=T(30,36,"logit",5.4,GREY,700,"end")+T(30,58,"gate",5.4,GREY,700,"end")
b+=T(120,80,"keep the top 2, set the rest to −∞, then softmax",6.2,INK,700)
b+=T(120,94,"zero gate → that expert is never computed",6.2,JADE,700)
save("mx-gate",240,100,b)

# mx-params
b=T(120,12,"where Mixtral's 46.7B parameters live",7.5,GREY,700)
segs=[("attention + embeddings",1.6,BLUE,BLUE2),("8 experts × 32 layers",45.1,GOLD,GOLD2)]
x=14
for l,v,s,f in segs:
    w=v*4.6; b+=box(x,26,w,16,f,s,1,1); x+=w
b+=T(20,54,"attention 1.3B + embeddings 0.26B (shared)",6,BLUE,700,"start")+T(226,54,"experts ≈ 45.1B",6,GOLD,700,"end")
b+=T(120,74,"each token uses attention + 2 of 8 experts",6.4,INK,700)
b+=T(120,90,"≈ 12.9B active  vs  46.7B to keep in memory",6.8,JADE,700)
save("mx-params",240,98,b)

# mx-active
b=T(120,12,"compute per token vs memory to hold",7.5,GREY,700)
rows=[("Llama 2 70B",70,70,GREY),("Mixtral 8x7B",12.9,46.7,JADE)]
for i,(l,a,t,c) in enumerate(rows):
    y=28+i*28
    b+=T(66,y+10,l,6.6,c,700,"end")
    b+=box(72,y,t*1.75,8,PAPER,c,1.5,.8)+box(72,y+9,a*1.75,8,JADE2 if c==JADE else "#e4e1d8",c,1.5,.8)
    b+=T(76+t*1.75,y+7,f"{t}B total",5.4,c,700,"start")+T(76+a*1.75,y+16,f"{a}B active",5.4,c,700,"start")
b+=T(120,96,"≈ 5× less compute; memory still ~2/3 of Llama 2 70B",6,INK,700)
save("mx-active",240,102,b)

# mx-lang
b=T(120,12,"MMLU in four languages",7.5,GREY,700)
data=[("French",64.3,70.9),("German",64.2,71.5),("Spanish",66.0,72.5),("Italian",65.1,70.9)]
for i,(l,a,m) in enumerate(data):
    x=24+i*52
    b+=f"<rect x='{x}' y='{86-(a-50)*2.2}' width='16' height='{(a-50)*2.2}' fill='{GREY}'/>"+f"<rect x='{x+18}' y='{86-(m-50)*2.2}' width='16' height='{(m-50)*2.2}' fill='{JADE}'/>"
    b+=T(x+17,96,l,6,INK,700)+T(x+8,83-(a-50)*2.2,f"{a}",5,GREY,700)+T(x+26,83-(m-50)*2.2,f"{m}",5,JADE,700)
b+=line("M18 86 H226",INK,1,op=.4)
b+=T(120,106,"grey Llama 2 70B · green Mixtral (axis from 50)",6,INK,700)
save("mx-lang",240,112,b)

# mx-passkey
b=T(120,12,"passkey retrieval: hide a number, ask for it",7.5,GREY,700)
for r in range(5):
    for c in range(8):
        b+=box(40+c*20,22+r*12,18,10,JADE2,JADE,1,.6)
b+=T(34,30,"start",5.2,GREY,700,"end")+T(34,78,"end",5.2,GREY,700,"end")+T(32,54,"position",5.2,GREY,700,"end")
b+=T(120,92,"context length → up to 32K",6,GREY,700)
b+=T(120,104,"every cell 100% correct",6.6,JADE,700)
save("mx-passkey",240,110,b)

# mx-routing
b=T(120,12,"expert share by topic (layer 15, schematic)",7.5,GREY,700)
import random; random.seed(3)
cols=[BLUE,GOLD,JADE,RED]
for e in range(8):
    for k,c in enumerate(cols):
        h=30+random.uniform(-6,6)
        b+=f"<rect x='{22+e*26+k*5}' y='{80-h}' width='4' height='{h}' fill='{c}' opacity='.8'/>"
    b+=T(32+e*26,90,str(e),6,GREY,700)
b+=line("M18 50 H224",INK,.8,"3 2")+T(226,47,"1/8",5.6,INK,700,"end")
b+=T(120,104,"arXiv, biology, philosophy, code: nearly the same mix",6,INK,700)
save("mx-routing",240,110,b)

# mx-locality
b=T(120,12,"next token picks the same first expert",7.5,GREY,700)
rows=[("random",12.5,GREY),("layer 0",14.0,BLUE),("layer 15",27.9,JADE),("layer 31",22.7,GOLD)]
for i,(l,v,c) in enumerate(rows):
    y=22+i*16
    b+=T(52,y+9,l,6.5,c,700,"end")+box(58,y,v*5,11,{GREY:"#e4e1d8",BLUE:BLUE2,JADE:JADE2,GOLD:GOLD2}[c],c,2,1)+T(62+v*5,y+9,f"{v}%",6.2,c,700,"start")
b+=T(120,100,"ArXiv shown; deeper layers repeat experts ~2× chance",6,INK,700)
save("mx-locality",240,106,b)
