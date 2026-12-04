import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# dit-patch：切块排成一队
b=T(120,12,"cut the latent into patches, line them up",8,GREY,700)
cols=[JADE2,GOLD2,BLUE2,PAPER]
for r in range(4):
    for c in range(4):
        b+=box(10+c*14,24+r*14,14,14,cols[(r+c)%4],INK,0,0.5)
b+=T(38,94,"32×32×4 latent",7,INK,700)
b+=line("M72 52 H90",INK,1.2,arrow=True)+T(81,46,"p×p",7,JADE,700)
for i in range(8):
    b+=box(94+i*17,44,15,15,cols[i%4],INK,2,0.6)
b+=T(162,36,"tokens …",7,INK,700)
b+=T(162,76,"T = (32 / p)²",8,JADE,700)
b+=T(162,90,"p = 8 → 16,  p = 4 → 64,  p = 2 → 256",7,GREY,700)
save("dit-patch",240,100,b)

# dit-adaln：条件当旋钮
b=T(120,12,"timestep + class turn the knobs of every layer",8,GREY,700)
b+=box(8,40,52,26,JADE2,JADE,6,1.2)+T(34,51,"t + class",7,JADE,700)+T(34,61,"embedding",7,JADE,700)
b+=line("M60 53 H78",INK,1.2,arrow=True)
b+=box(80,24,150,60,PAPER,GREY,6,1)
for i,(lab,col) in enumerate([("γ scale",BLUE),("β shift",BLUE),("α gate",GOLD)]):
    x=106+i*46
    b+=circ(x,48,12,PAPER,col,1.6)+line(f"M{x} 48 L{x+7} 40",col,2)+T(x,74,lab,7,col,700)
b+=T(120,98,"same knob setting for every token in the image",7.5,JADE,700)
save("dit-adaln",240,104,b)

# dit-zero：先当恒等
b=T(120,12,"adaLN-Zero: every block starts as a pass-through",8,GREY,700)
b+=line("M14 52 H226",INK,1.6,arrow=True)+T(20,46,"x",8,INK,700,"start")
b+=box(70,24,70,22,PAPER,GREY,6,1,dash="3 3")+T(105,38,"attention / MLP",7,GREY,700)
b+=line("M90 52 V46",GREY,1,dash="2 2")+line("M120 46 V52",GREY,1,dash="2 2")
b+=circ(170,52,9,GOLD2,GOLD,1.4)+T(170,55,"α=0",6.5,GOLD,700)
b+=line("M140 35 C 160 35, 170 38, 170 43",GREY,1,dash="2 2")
b+=T(120,80,"at the start: output = input (α starts at 0)",7.5,JADE,700)
b+=T(120,94,"training slowly turns each block on",7,GREY,700)
save("dit-zero",240,100,b)

# dit-scale：Gflops 和 FID
b=T(120,12,"more compute per pass → lower (better) FID",8,GREY,700)
pts=[(0.36,153.6,"S/8"),(1.41,100.4,""),(6.06,68.4,"S/2 ≈ B/4"),(5.56,68.4,""),(23.0,43.5,""),(19.7,45.6,""),(80.7,23.3,"L/2"),(29.05,43.0,""),(118.6,19.5,"XL/2"),(1.42,122.7,""),(5.01,118.9,""),(7.39,106.4,"")]
X=lambda g: 30+ (math.log10(g)+0.5)/2.6*190
Y=lambda f: 24+(160-f)/145*62
b+=line("M28 90 H228",GREY,1)+line("M28 90 V20",GREY,1)
for g,f,l in pts:
    b+=circ(X(g),Y(f),3,JADE2,JADE,1)
    if l: b+=T(X(g)+5,Y(f)-3,l,6.5,INK,700,"start")
b+=T(128,100,"Gflops per forward pass (log)",7,GREY,700)+T(14,56,"FID",7,GREY,700)
save("dit-scale",240,104,b)

# dit-steps：多走几步补不了
b=T(120,12,"more sampling steps can't replace a bigger model",8,GREY,700)
b+=box(14,28,96,48,PAPER,BLUE,6,1.2)+T(62,42,"L/2 × 1000 steps",7.5,BLUE,700)+T(62,56,"80.7 Tflops / image",7,INK,600)+T(62,69,"FID-10K 25.9",7.5,BLUE,700)
b+=box(130,28,96,48,JADE2,JADE,6,1.4)+T(178,42,"XL/2 × 128 steps",7.5,JADE,700)+T(178,56,"15.2 Tflops / image",7,INK,600)+T(178,69,"FID-10K 23.7",7.5,JADE,700)
b+=T(120,94,"bigger model wins with about a fifth of the compute",7.5,JADE,700)
save("dit-steps",240,100,b)

# dit-params：三分之一参数在旋钮上
b=T(120,12,"DiT-XL/2 parameters, by our estimate",8,GREY,700)
segs=[(446,BLUE2,BLUE,"attention + MLP ≈ 446M"),(223,GOLD2,GOLD,"adaLN-Zero knobs ≈ 223M")]
x=14; W=212/675
for n,f,s,l in segs:
    b+=box(x,30,n*W,24,f,s,2,1.2); x+=n*W
b+=box(x,30,6*W+1,24,GREY,GREY,1,0.5)
b+=T(14+446*W/2,46,"446M",8,BLUE,700)+T(14+446*W+223*W/2,46,"223M",8,GOLD,700)
b+=T(70,72,"attention + MLP",7,BLUE,700)+T(180,72,"knob regressors",7,GOLD,700)
b+=T(120,90,"knobs run once per image, so they add params but few flops",7,JADE,700)
save("dit-params",240,98,b)

# dit-guide3：只对前三个通道做引导
b=T(120,12,"guidance was applied to 3 of the 4 latent channels",8,GREY,700)
for i in range(4):
    x=20+i*52
    on=i<3
    b+=box(x,30,40,40,JADE2 if on else PAPER,JADE if on else GREY,4,1.4,dash=None if on else "3 3")
    b+=T(x+20,54,f"ch {i+1}",8,JADE if on else GREY,700)
    b+=T(x+20,84,"guided" if on else "plain",7,JADE if on else GREY,700)
b+=T(120,98,"mentioned only in the appendix",7,GREY,700)
save("dit-guide3",240,104,b)
