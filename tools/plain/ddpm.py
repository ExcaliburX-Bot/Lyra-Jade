import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math, random; from pic import *
random.seed(5)

def noisy(x,y,w,h,n,col=GREY,r=1.1):
    s=""
    for k in range(n): s+=circ(x+3+random.random()*(w-6),y+3+random.random()*(h-6),r,col,col,0.3)
    return s

# ddpm-guess：猜被撒了什么噪点
b=T(120,12,"the network guesses the added noise",8,GREY,700)
b+=box(8,24,44,44,PAPER,BLUE,4,1.2)+circ(30,46,12,BLUE2,BLUE,1.2)+T(30,80,"clean x₀",7,INK,600)
b+=T(60,50,"+",12,INK,700)
b+=box(68,24,44,44,PAPER,GOLD,4,1.2)+noisy(68,24,44,44,40,GOLD)+T(90,80,"noise ε",7,INK,600)
b+=T(120,50,"=",12,INK,700)
b+=box(128,24,44,44,PAPER,GREY,4,1.2)+circ(150,46,12,BLUE2,BLUE2,0)+noisy(128,24,44,44,40,GOLD)+T(150,80,"noisy x_t",7,INK,600)
b+=line("M174 46 H190",JADE,1.4,arrow=True)
b+=box(192,30,40,32,JADE2,JADE,6,1.2)+T(212,44,"guess",7,JADE,700)+T(212,55,"ε",8,JADE,700)
b+=T(120,98,"loss = how far the guess is from the real ε",7.5,JADE,700)
save("ddpm-guess",240,106,b)

# ddpm-mix：原图和噪声按比例混合
b=T(120,12,"signal share shrinks, noise share grows",8,GREY,700)
b+=box(46,20,8,8,BLUE2,BLUE,1,1)+T(58,27,"signal √ᾱ",7,BLUE,700,"start")
b+=box(132,20,8,8,GOLD2,GOLD,1,1)+T(144,27,"noise √(1−ᾱ)",7,GOLD,700,"start")
rows=[(1,0.9999,0.01),(200,0.81,0.58),(500,0.28,0.96),(1000,0.006,1.0)]
for i,(t,s_,n) in enumerate(rows):
    x=22+i*56
    b+=box(x,96-52*s_,16,52*s_+0.01,BLUE2,BLUE,1,1)+box(x+20,96-52*n,16,52*n,GOLD2,GOLD,1,1)
    b+=T(x+18,108,f"t={t}",7,INK,700)
b+=line("M14 96 H232",GREY,1)
save("ddpm-mix",240,114,b)

# ddpm-jump：不用一级级下楼，直接坐电梯
b=T(120,12,"jump straight to any step t",8,GREY,700)
for i in range(10):
    x=20+i*16; y=24+i*7
    b+=line(f"M{x} {y} H{x+16} V{y+7}",GREY,1.4)
b+=T(26,20,"x₀",8,BLUE,700)
b+=line("M30 26 C 70 40, 100 60, 114 64",JADE,1.8,arrow=True)
b+=circ(116,65,3,JADE,JADE,1)+T(124,60,"x_t",8,JADE,700,"start")
b+=T(90,104,"one formula: x_t = √ᾱ·x₀ + √(1−ᾱ)·ε",7.5,JADE,700)
b+=T(205,50,"no need to",7,GREY,600)+T(205,60,"walk every",7,GREY,600)+T(205,70,"stair",7,GREY,600)
save("ddpm-jump",240,110,b)

# ddpm-train：训练一步
b=T(120,12,"one training step (Algorithm 1)",8,GREY,700)
labs=[("pick an","image x₀"),("pick a","random t"),("add noise","ε to get x_t"),("predict ε,","fix the error")]
for i,(a,c) in enumerate(labs):
    x=6+i*58
    b+=box(x,30,52,38,[PAPER,PAPER,PAPER,JADE2][i],[BLUE,GOLD,GOLD,JADE][i],6,1.2)
    b+=T(x+26,46,a,7,INK,700)+T(x+26,58,c,7,INK,600)
    if i<3: b+=line(f"M{x+52} 49 H{x+58}",INK,1.2,arrow=True)
b+=line("M210 70 V88 H32 V72",JADE,1.2,dash="4 3",arrow=True)
b+=T(120,100,"repeat ~800k times (CIFAR10)",7.5,JADE,700)
save("ddpm-train",240,108,b)

# ddpm-weight：送分题少加分
b=T(120,12,"how much each t counts",8,GREY,700)
ts=[2,10,100,500,1000]; wt=[0.30,0.074,0.010,0.0055,0.0102]
for i,(t,w) in enumerate(zip(ts,wt)):
    x=26+i*42
    h=max(2,62*math.log10(w/0.004)/math.log10(0.30/0.004))
    b+=box(x,86-h,14,h,PAPER,BLUE,1,1.2,dash="3 2")+box(x+16,86-30,14,30,JADE2,JADE,1,1.2)
    b+=T(x+15,98,f"t={t}",7,INK,700)
b+=line("M16 86 H232",GREY,1)
b+=box(132,18,8,8,PAPER,BLUE,1,1,dash="3 2")+T(144,25,"true bound (log scale)",7,BLUE,700,"start")
b+=box(132,30,8,8,JADE2,JADE,1,1)+T(144,37,"L_simple: all equal",7,JADE,700,"start")
save("ddpm-weight",240,104,b)

# ddpm-langevin：雾中下山
b=T(120,12,"step downhill, then jiggle a little",8,GREY,700)
for r in [12,24,36,48,60]:
    b+=f"<ellipse cx='176' cy='62' rx='{r*0.9}' ry='{r*0.45}' fill='none' stroke='{GREY}' stroke-width='0.8' stroke-opacity='.5'/>"
pts=[(24,30),(48,44),(60,40),(86,54),(98,50),(124,60),(136,57),(160,63),(176,62)]
d="M"+" L".join(f"{x} {y}" for x,y in pts)
b+=line(d,JADE,1.6)
for x,y in pts: b+=circ(x,y,2,JADE,JADE,0.5)
b+=circ(176,62,4,GOLD,GOLD,1)+T(176,80,"data",7.5,GOLD,700)
b+=T(24,22,"noise",7.5,INK,700)
b+=T(120,100,"drift = −predicted noise, plus a small random kick",7,JADE,700)
save("ddpm-langevin",240,106,b)

# ddpm-coarse：先轮廓，后细节
b=T(120,12,"big shapes first, details last",8,GREY,700)
for i in range(4):
    x=10+i*58; b+=box(x,22,50,56,PAPER,GREY,4,1)
    cx=x+25
    if i==0: b+=f"<ellipse cx='{cx}' cy='52' rx='16' ry='14' fill='{GREY}' fill-opacity='.35'/>"
    if i>=1:
        b+=f"<path d='M{cx-15} 70 V50 L{cx} 36 L{cx+15} 50 V70 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1'/>"
    if i>=2:
        b+=box(cx-4,58,8,12,BLUE2,BLUE,1,0.8)+box(cx+6,50,6,6,BLUE2,BLUE,1,0.8)
    if i>=3:
        b+=box(cx-11,50,6,6,BLUE2,BLUE,1,0.8)+line(f"M{cx+8} 42 V34",INK,1.4)
        b+=circ(cx-20,72,2,RED,RED,0.4)+circ(cx+19,72,2,RED,RED,0.4)
    b+=T(cx,90,["early","","","late"][i],7,INK,700)
b+=line("M60 98 H180",JADE,1.2,arrow=True)+T(120,106,"reverse process",7,JADE,700)
save("ddpm-coarse",240,110,b)
