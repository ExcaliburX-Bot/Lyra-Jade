import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
import math
# 1 接力 vs 直连
b=T(16,22,"A",13,INK,700,"start")
xs=[40,82,124,166,208]
for x in xs: b+=person(x,30,.9)
for i in range(4): b+=line(f"M{xs[i]+9} 44 Q{(xs[i]+xs[i+1])/2} 30 {xs[i+1]-9} 44",RED,1.8,arrow=True)
b+=T(124,80,"1 → 2 → 3 → 4 → 5",11,RED)
b+=sep(92)
b+=T(16,112,"B",13,INK,700,"start")
for x in xs: b+=person(x,122,.9)
for x in xs[1:]: b+=line(f"M{xs[0]+6} 118 Q{(xs[0]+x)/2} {104-(x-xs[0])*.18} {x-6} 118",JADE,1.8,arrow=True)
b+=T(124,166,"1 → 2, 3, 4, 5",11,JADE)
save("tf-relay",240,178,b)
# 2 调饮料：按权重混合
cols=[JADE,BLUE,GOLD]; ws=[0.506,0.186,0.307]; names=["v₁","v₂","v₃"]
b=""
for i,(c,w,n) in enumerate(zip(cols,ws,names)):
    x=22+i*40
    b+=box(x,30,26,34,PAPER,INK,4)+f"<rect x='{x+2}' y='{64-30*1}' width='22' height='{30}' rx='2' fill='{c}' opacity='.85'/>"
    b+=T(x+13,22,n,11)+T(x+13,82,f"{w:.2f}".lstrip('0'),11,c)
b+=line("M150 50 h22",INK,2,arrow=True)
# glass with layers
gx,gy,gw,gh=182,22,40,70
b+=f"<path d='M{gx} {gy} L{gx+4} {gy+gh} H{gx+gw-4} L{gx+gw} {gy}' fill='{PAPER}' stroke='{INK}' stroke-width='2'/>"
yb=gy+gh
for c,w in zip(cols,ws):
    hh=60*w; b+=f"<rect x='{gx+5}' y='{yb-hh}' width='{gw-10}' height='{hh}' fill='{c}' opacity='.85'/>"; yb-=hh
b+=T(202,108,"output",10,INK,600)
b+=T(70,120,"softmax ( q · k / √d )",11,INK,600)
save("tf-mix",240,136,b)
# 3 赢家通吃
def group(x,ws,c,label):
    s=""
    for i,w in enumerate(ws):
        h=max(1,70*w); s+=f"<rect x='{x+i*24}' y='{100-h}' width='18' height='{h}' rx='2' fill='{c}'/>"
    s+=line(f"M{x-4} 100h74",INK,1.4,op=.5)+T(x+33,120,label,11)
    return s
b=group(22,[0.665,0.245,0.090],JADE,"[2, 1, 0]")+group(140,[0.9997,0.0003,0.0],RED,"[16, 8, 0]")
b+=line("M104 64 h22",INK,2,arrow=True)+T(115,56,"× 8",11,RED)
save("tf-winner",240,136,b)
# 4 多位评委各看一面
words=["The","animal","didn't","cross","it"]
b=""
wx=[14,56,104,152,196]; ww=[36,42,42,38,30]
for x,w,t in zip(wx,ww,words): b+=box(x,104,w,22,PAPER,INK,4,1.5)+T(x+w/2,119,t,10,INK,600)
judges=[(46,JADE,[(1,0),(4,0)]),(120,GOLD,[(2,0)]),(194,BLUE,[(3,0)])]
for jx,c,links in judges:
    b+=person(jx,26,.9)+f"<rect x='{jx-7}' y='{22}' width='14' height='4' rx='2' fill='{c}'/>"
    for to,_ in links:
        tx=wx[to]+ww[to]/2; b+=line(f"M{jx} 54 Q{(jx+tx)/2} 76 {tx} 100",c,1.8,arrow=True)
save("tf-heads",240,140,b)
# 5 每个词各自过同一台机器
b=""
for i,t in enumerate(["The","cat","sat","on","mat"]):
    x=16+i*44
    b+=box(x,18,36,20,PAPER,INK,4,1.5)+T(x+18,32,t,10,INK,600)
    b+=line(f"M{x+18} 42 v14",INK,1.6,arrow=True)
    b+=box(x,62,36,30,JADE2,INK,6,1.6)+f"<circle cx='{x+18}' cy='77' r='7' fill='none' stroke='{INK}' stroke-width='1.6' stroke-dasharray='3 2'/>"
    b+=line(f"M{x+18} 96 v14",INK,1.6,arrow=True)
    b+=box(x,114,36,20,GOLD2,INK,4,1.5)+T(x+18,128,t+"′",10,INK,600)
save("tf-ffn",240,148,b)
# 6 热身后慢慢收步子
b=""
x0,y0,W,H=30,120,190,90
pts=[]
for s in range(1,401):
    st=s*100; lr=min(st**-0.5, st*4000**-1.5)
    pts.append((st,lr))
mx=max(l for _,l in pts)
d="M"+" L".join(f"{x0+W*st/40000:.1f} {y0-H*l/mx:.1f}" for st,l in pts)
b+=f"<rect x='{x0}' y='{y0-H-6}' width='{W*4000/40000}' height='{H+6}' fill='{GOLD2}'/>"
b+=line(f"M{x0} {y0}h{W+4}",INK,1.4,arrow=True)+line(f"M{x0} {y0}v-{H+14}",INK,1.4,arrow=True)
b+=f"<path d='{d}' fill='none' stroke='{JADE}' stroke-width='2.6'/>"
b+=T(x0+W*4000/40000/2,y0+16,"4000",10,GOLD)+T(x0+W,y0+16,"step",10,INK,600,"end")+T(x0+8,y0-H-4,"lr",10,INK,600,"start")
save("tf-warmup",240,146,b)
print("ok")
