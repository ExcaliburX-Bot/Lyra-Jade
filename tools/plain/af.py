import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
import math

# af-gap
b=T(120,12,"known sequences vs experimentally solved structures",7.5,GREY,700)
b+=T(14,40,"structures",7,JADE,700,"start")+box(80,30,(5-3)*30,14,JADE2,JADE,2,1)+T(80+60+4,41,"≈ 100,000",7,JADE,700,"start")
b+=T(14,66,"sequences",7,RED,700,"start")+box(80,56,(9.3-3)*22,14,RED2,RED,2,1)+T(80+(9.3-3)*22-4,67,"billions",7,RED,700,"end")
b+=T(120,90,"log scale; each structure: months to years of lab work",6.5,INK,700)
save("af-gap",240,98,b)

# af-pipeline
b=T(120,12,"AlphaFold 2 in one line",8,GREY,700)
nodes=[(8,"sequence",GREY,"#e4e1d8",36),(50,"MSA + templates",BLUE,BLUE2,48),(104,"Evoformer ×48",JADE,JADE2,50),(160,"structure ×8",GOLD,GOLD2,42),(208,"3D",RED,RED2,24)]
for x,l,s,f,w in nodes:
    b+=box(x,32,w,22,f,s,3,1)+T(x+w/2,46,l,5.8,s,700)
for x in (44,98,154,202):
    b+=line(f"M{x} 43 H{x+5}",GREY,1,arrow=True)
b+=line("M220 56 C220 82 130 82 129 58",GREY,1,dash="3 2",arrow=True)+T(175,88,"recycle ×3",6.2,GREY,700)
b+=T(120,102,"one network, trained end to end on PDB structures",6.2,INK,700)
save("af-pipeline",240,108,b)

# af-msa
b=T(120,12,"co-evolution: columns that mutate together touch",7.5,GREY,700)
seqs=["MKVLAGTRE","MRVLSGTKE","MKILAGSRD","MRVLTGTKE"]
for r,sq in enumerate(seqs):
    for c,ch in enumerate(sq):
        hi=c in (1,7)
        b+=box(20+c*18,24+r*14,16,12,GOLD2 if hi else PAPER,GOLD if hi else GREY,1.5,0.6)+T(28+c*18,33+r*14,ch,6.5,GOLD if hi else INK,700)
b+=T(120,92,"K↔R at column 2 pairs with R↔K at column 8",6.2,GOLD,700)
b+=T(120,104,"→ these two residues are probably neighbours in 3D",6.2,INK,700)
save("af-msa",240,110,b)

# af-triangle
b=T(120,12,"triangle update: edge ij learns from ik and jk",7.5,GREY,700)
pts={"i":(60,74),"j":(180,74),"k":(120,28)}
b+=line("M60 74 L120 28",BLUE,1.4)+line("M180 74 L120 28",BLUE,1.4)+line("M60 74 L180 74",RED,2)
for n,(x,y) in pts.items():
    b+=circ(x,y,9,PAPER,INK,1.2)+T(x,y+3,n,8,INK,700)
b+=T(120,96,"distances must obey the triangle inequality",6.5,INK,700)
save("af-triangle",240,104,b)

# af-gas
b=T(120,12,"residue gas: every residue is a free-floating frame",7.5,GREY,700)
import random; random.seed(5)
for i in range(7):
    x=24+i*30; y=48+random.uniform(-14,14)
    b+=f"<polygon points='{x},{y-8} {x+9},{y+6} {x-9},{y+6}' fill='{BLUE2}' stroke='{BLUE}' stroke-width='1'/>"
    if i<6: b+=line(f"M{x+9} {y} L{x+21} {48}",GREY,0.6,dash="2 2")
b+=T(120,84,"chain bonds may break during refinement",6.5,INK,700)
b+=T(120,98,"fixed at the end by a violation loss + Amber relaxation",6.2,GREY,700)
save("af-gas",240,104,b)

# af-accuracy
b=T(120,12,"CASP14 median backbone error (Cα r.m.s.d.95)",7.5,GREY,700)
rows=[("AlphaFold",0.96,JADE),("carbon atom (paper's figure)",1.4,GREY),("next best method",2.8,RED)]
for i,(l,v,c) in enumerate(rows):
    y=26+i*20
    b+=T(14,y+10,l,6.5,c,700,"start")+box(130,y,v*30,13,{JADE:JADE2,GREY:"#e4e1d8",RED:RED2}[c],c,2,1)+T(130+v*30+4,y+10,f"{v} Å",6.5,c,700,"start")
b+=T(120,96,"lower is better",6.5,INK,700)
save("af-accuracy",240,102,b)

# af-plddt
b=T(120,12,"does the model know when it is right?",8,GREY,700)
X0,Y0,W,H=34,90,170,66
def px(v): return X0+v/100*W
def py(v): return Y0-v/100*H
b+=line(f"M{X0} {Y0} H{X0+W}",INK,0.8)+line(f"M{X0} {Y0} V{Y0-H}",INK,0.8)
b+=line(f"M{px(0)} {py(0)} L{px(100)} {py(100)}",GREY,0.8,dash="3 2")
b+=line(f"M{px(10)} {py(0.997*10-1.17)} L{px(100)} {py(0.997*100-1.17)}",JADE,1.8)
b+=T(px(100)+2,py(98),"fit",6,JADE,700,"start")
b+=T(120,102,"x: predicted pLDDT · y: true lDDT-Cα",6.2,INK,700)
b+=T(90,34,"0.997 × pLDDT − 1.17 ≈ the diagonal",6.2,JADE,700)
save("af-plddt",240,108,b)

# af-trajectory（示意）
b=T(120,12,"accuracy across 192 Evoformer blocks (schematic)",7.5,GREY,700)
X0,Y0=24,86
b+=line(f"M{X0} {Y0} H226",INK,0.8)+line(f"M{X0} {Y0} V22",INK,0.8)
easy=" ".join(f"{X0+i*1.04:.1f},{Y0-55*(1-math.exp(-i/6)):.1f}" for i in range(0,193,4))
hard=" ".join(f"{X0+i*1.04:.1f},{Y0-(12+8*math.sin(i/9)+ (28 if i>150 else 21*max(0,(i-110)/40)) ):.1f}" for i in range(0,193,4))
b+=f"<polyline points='{easy}' fill='none' stroke='{JADE}' stroke-width='1.6'/>"
b+=f"<polyline points='{hard}' fill='none' stroke='{RED}' stroke-width='1.6'/>"
b+=T(120,28,"LmrP: right within a few blocks",6.2,JADE,700)+T(150,74,"ORF8: keeps rearranging",6.2,RED,700)
b+=T(124,98,"blocks (48 per recycle × 4)",6.2,INK,700)
save("af-trajectory",240,104,b)
