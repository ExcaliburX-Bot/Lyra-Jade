import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math, random; from pic import *
random.seed(3)

# dpm-ink：墨水扩散与倒放
b=T(120,12,"forward: spread   ·   reverse: gather back",8,GREY,700)
for i,(sp,n) in enumerate([(4,14),(12,22),(26,30)]):
    cx=40+i*80; b+=box(cx-34,22,68,62,PAPER,BLUE,8,1.2)
    for k in range(n):
        a=random.random()*6.28; r=random.random()*sp
        b+=circ(cx+r*math.cos(a),53+r*math.sin(a)*0.9,2.2,INK,INK,0.5)
b+=line("M76 92 H124",RED,1.4,arrow=True)+line("M164 92 H200",RED,1.4,arrow=True)
b+=line("M200 100 H76",JADE,1.4,arrow=True)
b+=T(140,108,"learned reverse",7,JADE,700)
save("dpm-ink",240,112,b)

# dpm-copy：复印件的复印件
b=T(120,12,"copy of a copy of a copy…",8,GREY,700)
for i,op in enumerate([1,0.7,0.4,0.15]):
    x=12+i*58
    b+=box(x,22,48,56,PAPER,GREY,3,1)
    b+=f"<circle cx='{x+24}' cy='46' r='12' fill='{BLUE}' fill-opacity='{op}'/>"
    for k in range(int((1-op)*30)):
        b+=circ(x+4+random.random()*40,26+random.random()*48,1,GREY,GREY,0.3)
    b+=T(x+24,90,["t=0","t=50","t=100","t=300"][i],7,INK,600)
save("dpm-copy",240,96,b)

# dpm-stairs：一步登天 vs 下楼梯
b=T(60,12,"one big jump: hard",8,RED,700)+T(180,12,"many small steps: easy",8,JADE,700)
b+=line("M20 26 C 40 26, 70 60, 96 84",RED,1.6,dash="4 3",arrow=True)
for i in range(8):
    x=134+i*12; y=24+i*8
    b+=line(f"M{x} {y} H{x+12} V{y+8}",JADE,1.6,arrow=False)
b+=T(60,100,"noise → image at once",7,INK,600)+T(180,100,"each step ≈ a small Gaussian",7,INK,600)
b+=line("M120 18 V96",GREY,1,dash="3 3")
save("dpm-stairs",240,106,b)

# dpm-drift：风把沙子吹回原处
b=T(120,12,"reverse drift points toward the data",8,GREY,700)
pts=[]
for k in range(60):
    th=0.6+k*0.13; r=4+th*4.2
    pts.append((120+r*math.cos(th),56+r*math.sin(th)*0.8))
for x,y in pts: b+=circ(x,y,1.6,JADE,JADE,0.4)
for gx in range(30,220,26):
    for gy in range(26,96,18):
        d=min(pts,key=lambda p:(p[0]-gx)**2+(p[1]-gy)**2)
        dx,dy=d[0]-gx,d[1]-gy; L=math.hypot(dx,dy) or 1
        if L>6: b+=line(f"M{gx} {gy} L{gx+dx/L*9:.1f} {gy+dy/L*9:.1f}",GOLD,1,arrow=True)
save("dpm-drift",240,104,b)

# dpm-bound：保底分
b=T(120,12,"raise the floor, the true score rises too",8,GREY,700)
for i,(k,l) in enumerate([(30,44),(48,58),(64,70)]):
    x=80+i*55
    b+=box(x,90-l,30,l,PAPER,BLUE,2,1.2,dash="4 2")+box(x,90-k,30,k,JADE2,JADE,2,1.2)
b+=line("M20 90 H230",GREY,1,arrow=False)
b+=box(20,24,8,8,JADE2,JADE,1,1)+T(32,31,"bound K",7,JADE,700,"start")+box(20,38,8,8,PAPER,BLUE,1,1,dash="3 2")+T(32,45,"true L",7,BLUE,700,"start")
save("dpm-bound",240,98,b)

# dpm-erase：每天擦掉原画的五分之一
b=T(120,12,"each step erases 1/5 of the original",8,GREY,700)
for i in range(6):
    x=10+i*38; rem=5-i
    b+=box(x,24,32,50,PAPER,GREY,2,1)
    for j in range(rem): b+=box(x+3,26+j*9.6,26,8,GOLD2,GOLD,1,0.8)
    b+=T(x+16,86,f"{rem}/5",7.5,INK,700)
b+=T(120,100,"β = 1/5, 1/4, 1/3, 1/2, 1",7.5,BLUE,700)
save("dpm-erase",240,106,b)

# dpm-inpaint：按周围补拼图
b=T(60,12,"missing center",8,RED,700)+T(180,12,"filled from context",8,JADE,700)
def bark(x0,fill_center):
    s=""
    for r in range(5):
        for c in range(5):
            cen=1<=r<=3 and 1<=c<=3
            col=GREY if (cen and not fill_center) else [GOLD2,WARM,GOLD2,WARM,GOLD2][(r+c)%5]
            s+=box(x0+c*16,22+r*14,16,14,col,PAPER,0,0.5)
    s+=line(f"M{x0+4} 36 L{x0+30} 52"+(f" L{x0+56} 70" if fill_center else ""),INK,1.6,arrow=False)
    return s
b+=bark(20,False)+bark(140,True)
b+=line("M108 56 H132",INK,1.2,arrow=True)
b+=T(180,100,"crack continues",7,JADE,700)
save("dpm-inpaint",240,106,b)
