import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
import math, random
# adam-knobs：一个总旋钮 vs 每个参数一个
def slider(x,y,h,pos,c):
    return line(f"M{x} {y}v{h}",INK,2,op=.35)+f"<rect x='{x-7}' y='{y+h*(1-pos)-5}' width='14' height='10' rx='3' fill='{c}' stroke='{INK}' stroke-width='1.4'/>"
b=T(16,22,"A",13,INK,700,"start")
for i in range(4): b+=slider(40+i*20,32,50,.7,GREY)
b+=line("M30 92 h80",INK,1.6)+T(70,108,"α",13,INK)
b+=line("M118 62 h16",INK,2,arrow=True)
b+=T(146,22,"B",13,INK,700,"start")
for i,(p,c) in enumerate([(.85,JADE),(.3,GOLD),(.6,BLUE),(.15,RED)]): b+=slider(162+i*20,32,50,p,c)
b+=T(192,108,"α · m̂ / √v̂",11,INK)
save("adam-knobs",240,124,b)
# adam-signal：方向稳 → 大步；来回摇摆 → 小步
b=T(16,22,"A",13,INK,700,"start")
for i in range(5): b+=line(f"M{30+i*8} {40+i*6} h34",GREY,2,arrow=True,op=.8)
b+=line("M30 92 h80",JADE,4,arrow=True)+T(70,112,"m̂ / √v̂ ≈ 1",11,JADE)
b+=T(130,22,"B",13,INK,700,"start")
for i in range(5):
    d=1 if i%2==0 else -1
    b+=line(f"M{182} {40+i*6} h{34*d}",GREY,2,arrow=True,op=.8)
b+=line("M176 92 h14",RED,4,arrow=True)+T(182,112,"m̂ / √v̂ ≈ 0",11,RED)
save("adam-signal",240,124,b)
# adam-bias：刚开始的平均被 0 拖低
b=""; x0,y0,W,H=26,104,196,76
b+=line(f"M{x0} {y0}h{W+4}",INK,1.4,arrow=True)+line(f"M{x0} {y0}v-{H+12}",INK,1.4,arrow=True)
b+=line(f"M{x0} {y0-H*0.8}h{W}",GOLD,2,"5 4")
pts=[];m=0
for t in range(1,41):
    m=0.9*m+0.1*1.0; pts.append((t,m))
d="M"+" L".join(f"{x0+W*t/40:.1f} {y0-H*0.8*v:.1f}" for t,v in pts)
b+=f"<path d='{d}' fill='none' stroke='{RED}' stroke-width='2.4'/>"
d2="M"+" L".join(f"{x0+W*t/40:.1f} {y0-H*0.8*1:.1f}" for t,v in pts)
b+=f"<path d='{d2}' fill='none' stroke='{JADE}' stroke-width='2.6' opacity='.9' transform='translate(0 3)'/>"
b+=T(x0+W,y0-H*0.8-8,"g = 2",10,GOLD,700,"end")+T(x0+40,y0-18,"m",11,RED)+T(x0+16,y0-H*0.8+16,"m̂",11,JADE)
b+=T(x0+W,y0+16,"t",10,INK,600,"end")
save("adam-bias",240,124,b)
# rope-steps：楼梯上两个人，只看差几级
b=""
for i in range(14):
    b+=f"<rect x='{14+i*15}' y='{140-i*4}' width='15' height='{6+i*4}' fill='{WARM if i%2 else PAPER}' stroke='{INK}' stroke-opacity='.25'/>"
def ptop(i): return (14+i*15+7.5, 140-i*4-2)
for (i,j),c in [((2,5),JADE),((9,12),BLUE)]:
    for k in (i,j):
        x,y=ptop(k); b+=person(x,y-28,.62,fill=(JADE2 if c==JADE else BLUE2))
    x1,_=ptop(i); x2,_=ptop(j); yy=140-j*4-48
    b+=line(f"M{x1} {yy} H{x2}",c,1.6)+line(f"M{x1} {yy-4}v8M{x2} {yy-4}v8",c,1.6)+T((x1+x2)/2,yy-6,"3",11,c)
save("rope-steps",240,156,b)
# rope-turn：两人各转各的，夹角只看差几拍
def dial(cx,cy,r,ang,c,label):
    a=math.radians(ang); x=cx+r*math.cos(a); y=cy-r*math.sin(a)
    lx=cx+(r+16)*math.cos(a); ly=cy-(r+16)*math.sin(a)
    return line(f"M{cx} {cy} L{x:.1f} {y:.1f}",c,3,arrow=True)+T(lx,ly+4,label,10,c)
b=""
for k,(cx,m,n) in enumerate([(66,2,3),(176,10,11)]):
    b+=circ(cx,76,36,PAPER,INK,1.4)
    b+=dial(cx,76,30,m*30,JADE,"q")+dial(cx,76,30,n*30,GOLD,"k")
    b+=T(cx,136,f"m = {m}, n = {n}",10,INK,600)
b+=T(120,22,"30° × (n − m) = 30°",11,INK)
save("rope-turn",240,148,b)
# rope-clocks：同一个位置，快慢不同的指针
b=""
speeds=[1.0,0.3,0.1,0.03]; pos=7
for i,s in enumerate(speeds):
    cx=34+i*58
    b+=circ(cx,56,22,PAPER,INK,1.4)
    a=pos*s; x=cx+19*math.sin(a); y=56-19*math.cos(a)
    b+=line(f"M{cx} 56 L{x:.1f} {y:.1f}",[RED,GOLD,JADE,BLUE][i],3)
    b+=T(cx,96,f"θ{['₁','₂','₃','₄'][i]}",11,INK)
b+=T(120,122,"m = 7",11,INK,600)
save("rope-clocks",240,136,b)
# rope-decay：箭头相加，同向长，散开短
b=T(16,22,"r = 0",11,INK,700,"start")
x,y=20,52
for i in range(6): b+=line(f"M{x+i*14} {y} h13",JADE,2.2,arrow=True)
b+=line(f"M20 76 h84",JADE,4,arrow=True)
b+=T(126,22,"r = 50",11,INK,700,"start")
x,y=146,78; random.seed(11)
cx,cy=x,y
for i in range(6):
    a=random.uniform(0,2*math.pi); nx=cx+17*math.cos(a); ny=cy-17*math.sin(a)
    b+=line(f"M{cx:.1f} {cy:.1f} L{nx:.1f} {ny:.1f}",GREY,2,arrow=True); cx,cy=nx,ny
b+=line(f"M{x} {y} L{cx:.1f} {cy:.1f}",RED,4,arrow=True)
save("rope-decay",240,100,b)
print("ok")
