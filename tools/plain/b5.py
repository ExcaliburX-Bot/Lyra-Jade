import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
import math
def axes(x0,y0,W,H,xl="",yl=""):
    s=line(f"M{x0} {y0}h{W+4}",INK,1.4,arrow=True)+line(f"M{x0} {y0}v-{H+8}",INK,1.4,arrow=True)
    if xl: s+=T(x0+W,y0+15,xl,10,INK,600,"end")
    if yl: s+=T(x0+6,y0-H-4,yl,10,INK,600,"start")
    return s
def curve(pts,c,w=2.6,dash=None): return f"<path d='M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)+f"' fill='none' stroke='{c}' stroke-width='{w}'"+(f" stroke-dasharray='{dash}'" if dash else "")+"/>"
# igpt-rank：排一次名，得到很多对比较
b=""
names=["A","B","C","D"]; cols=[JADE,BLUE,GOLD,GREY]
for i,(n,c) in enumerate(zip(names,cols)):
    b+=box(16,14+i*26,40,20,c,INK,4,1.3)+T(36,28+i*26,n,10,PAPER if i<3 else INK)
    b+=T(10,28+i*26,str(i+1),9,INK,600,"end") if False else ""
b+=line("M64 64 h22",INK,2,arrow=True)
pairs=[("A","B"),("A","C"),("A","D"),("B","C"),("B","D"),("C","D")]
for k,(p,q) in enumerate(pairs):
    x=96+(k%2)*70; y=16+(k//2)*34
    b+=box(x,y,62,24,PAPER,INK,5,1.2)+T(x+31,y+16,f"{p} &gt; {q}",10,INK,600)
save("igpt-rank",240,122,b)
# igpt-terms：奖励 − 跑偏罚 ＋ 不忘老本
b=""
items=[("+","r",JADE,150),("−","β · KL",RED,90),("+","γ · pretrain",BLUE,70)]
for k,(sg,t,c,w) in enumerate(items):
    y=14+k*32
    b+=T(28,y+18,sg,16,c,700)+box(42,y,w,24,c,INK,6,1.3)+T(42+w/2,y+16,t,10,PAPER,700)
save("igpt-terms",240,116,b)
# chin-valley：固定算力，模型太小或太大都不好
x0,y0,W,H=26,110,190,84
b=axes(x0,y0,W,H,"N","L")
xs=[10,20,40,70,140,280]; Ls=[1.947,1.933,1.931,1.938,1.955,1.984]
def X(n): return x0+10+ (math.log(n/10)/math.log(28))*(W-20)
def Y(l): return y0-10-(l-1.925)/0.065*(H-20)
pts=[]
for k in range(101):
    n=10*28**(k/100)
    # interpolate in log space
    import bisect
    lx=math.log(n)
    xs_l=[math.log(v) for v in xs]
    i=min(max(bisect.bisect(xs_l,lx)-1,0),len(xs)-2)
    t=(lx-xs_l[i])/(xs_l[i+1]-xs_l[i]); l=Ls[i]+(Ls[i+1]-Ls[i])*t
    pts.append((X(n),Y(l)))
b+=curve(pts,JADE)
for n,l in zip(xs,Ls): b+=circ(X(n),Y(l),3,GOLD if n in (40,) else PAPER,INK,1.2)
b+=T(X(70),Y(1.938)+18,"70B",10,JADE)+T(X(280)-4,Y(1.984)+18,"280B",10,RED)
save("chin-valley",240,128,b)
# chin-three：损失 = 不可约的底 + 模型不够 + 数据不够
b=""
y=118
for t,c,h in [("E",GREY,40),("A / N^α",JADE,25),("B / D^β",GOLD,49)]:
    b+=f"<rect x='60' y='{y-h}' width='60' height='{h}' fill='{c}' stroke='{INK}' stroke-width='1.2'/>"+T(130,y-h/2+4,t,10,INK,600,"start")
    y-=h
b+=line("M56 98 l8 -4 l8 4 l8 -4 l8 4 l8 -4 l8 4 l8 -4 l8 4",PAPER,3)
save("chin-three",240,128,b)
# chin-ratio：同样的算力，换一种分配
b=T(60,18,"Gopher",11,INK)+T(180,18,"Chinchilla",11,JADE)
b+=box(28,28,64,64,JADE2,INK,6,1.5)+T(60,64,"280B",11)
b+=box(20,100,80,10,GOLD,INK,3,1.2)+T(60,124,"300B tok",10,INK,600)
b+=box(164,44,32,32,JADE2,INK,6,1.5)+T(180,64,"70B",10)
b+=box(124,100,112,10,GOLD,INK,3,1.2)+T(180,124,"1.4T tok",10,INK,600)
save("chin-ratio",240,134,b)
# r1-group：同一道题答 8 次，和组内平均比
b=""
res=[0,1,0,0,0,1,0,0]
for i,r in enumerate(res):
    x=14+i*27
    b+=box(x,12,22,26,JADE if r else PAPER,INK,4,1.3)+T(x+11,30,"✓" if r else "✗",12,PAPER if r else RED)
    adv= (r-0.25)/math.sqrt(0.25*0.75)
    h=adv*16
    b+=f"<rect x='{x+4}' y='{92-max(h,0)}' width='14' height='{abs(h)}' fill='{JADE if h>0 else RED}' opacity='.85'/>"
b+=line("M10 92 h222",INK,1.2,op=.5)+T(120,124,"(r − mean) / std",10,INK,600)
save("r1-group",240,134,b)
# r1-distill：大模型写解题过程，小模型照着学
b=person(46,30,1.2,JADE2)+box(18,76,56,40,PAPER,INK,5,1.4)
for k in range(4): b+=line(f"M24 {86+k*8} h{40-k*6}",INK,1.4,op=.6)
b+=line("M84 96 h40",GOLD,2.2,arrow=True)+T(104,86,"800k",10,GOLD)
for j,s in enumerate((0.7,0.8,0.9)):
    b+=person(150+j*30,52,s,GOLD2)
save("r1-distill",240,128,b)
print("ok")
