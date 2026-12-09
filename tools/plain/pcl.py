import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

def axes(x0,y0,x1,y1):
    return line(f"M{x0} {y1} H{x1}",INK,.8)+line(f"M{x0} {y1} V{y0}",INK,.8)
def poly(pts,c,w=1.3,dash=None):
    pp=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    d=f" stroke-dasharray='{dash}'" if dash else ""
    return f"<polyline points='{pp}' fill='none' stroke='{c}' stroke-width='{w}'{d}/>"

# pcl-tradeoff：训练 + 推理的总账
b=T(120,12,"same quality, lifetime compute = training + inference",6.6,GREY,700)
S=1.05e-21*1.0  # px per FLOP scale
rows=[("13B, Chinchilla-style",4.49e22,5.20e22,BLUE,BLUE2),("7B, trained longer",5.24e22,2.79e22,JADE,JADE2)]
for i,(n,t,inf,c,f) in enumerate(rows):
    y=28+i*24
    wt=t*1.4e-21; wi=inf*1.4e-21
    b+=T(14,y-2,n,5,c,700,"start")
    b+=box(14,y,wt,10,f,c,1,.6)+T(14+wt/2,y+7,"train",4.4,c,700)
    b+=box(14+wt,y,wi,10,"#e4e1d8",GREY,1,.6)+T(14+wt+wi/2,y+7,"inference",4.4,GREY,700)
b+=T(120,78,"grey = serving 2T tokens of inference",4.6,GREY,700)+T(120,88,"7B costs more to train, much less to serve: about 17% less in total",5,INK,700)
b+=T(120,96,"recomputed from the paper's Figure 1 setting",4.4,GREY,700)
save("pcl-tradeoff",240,100,b)

# pcl-ratio：每个参数见过多少 token
b=T(120,12,"tokens per parameter (log scale)",7.2,GREY,700)
X=lambda v:70+math.log10(v)*36
rows=[("Chinchilla 70B",20,BLUE),("Llama 2 7B",286,GOLD),("Llama 3 8B",1875,GOLD),("this paper, 150M",10000,JADE)]
for i,(n,v,c) in enumerate(rows):
    y=26+i*14
    b+=T(66,y+6,n,5,c,700,"end")+box(70,y,X(v)-70,8,"#fff",c,1,.8)+T(X(v)+3,y+6,f"{v:,}",4.8,c,700,"start")
for v in (1,10,100,1000,10000): b+=T(X(v),90,f"{v:,}",4.2,GREY,700)
b+=line("M70 84 H230",INK,.6)
save("pcl-ratio",240,96,b)

# pcl-shrink：推理需求越大，最优模型越小（表 2）
b=T(120,12,"compute-optimal size vs. the Chinchilla-style model (Table 2)",6.2,GREY,700)
rows=[("1B, 50B inf.",1.0,0.633),("7B, 200B",7,5.4),("13B, 1T",13,8.32),("30B, 5T",30,16.4),("70B, 10T",70,41.6)]
for i,(n,a,o) in enumerate(rows):
    y=24+i*13
    wa=math.log10(a*1e9/1e8)*45; wo=math.log10(o*1e9/1e8)*45
    b+=T(56,y+8,n,4.8,INK,700,"end")
    b+=box(60,y,wa,5,BLUE2,BLUE,1,.5)+box(60,y+5.5,wo,5,JADE2,JADE,1,.5)
    b+=T(63+wo,y+10,f"{o:g}B",4.4,JADE,700,"start")
b+=box(60,92,6,4,BLUE2,BLUE,1,.5)+T(69,95.6,"Chinchilla-style",4.6,BLUE,700,"start")+box(140,92,6,4,JADE2,JADE,1,.5)+T(149,95.6,"inference-aware",4.6,JADE,700,"start")
save("pcl-shrink",240,100,b)

# pcl-runs：47 次训练的分布
b=T(120,12,"the 47 training runs (model size × tokens per parameter)",6.4,GREY,700)
ratios=[10,15,20,30,50,75,100,250,500,1000,5000,10000]
runs={"150M":ratios,"370M":ratios[:10],"750M":ratios[:9],"1.3B":ratios[:8],"2.5B":[10,15,20,50,100,250,500],"6B":[20]}
X=lambda r:52+math.log10(r/10)*58
for j,(m,rs) in enumerate(runs.items()):
    y=26+j*11
    b+=T(46,y+1.6,m,4.8,INK,700,"end")+line(f"M50 {y} H228",INK,.3,"1 2",op=.4)
    for r in rs: b+=circ(X(r),y,2.2,JADE2,JADE,.7)
for r in (10,20,100,1000,10000): b+=T(X(r),98,f"{r:,}",4.2,GREY,700)
b+=line(f"M{X(20)} 20 V92",RED,.6,"2 2")+T(X(20)+2,22,"Chinchilla ≈ 20",4.2,RED,700,"start")
save("pcl-runs",240,102,b)

# pcl-plateau：没有看到饱和点
b=T(120,12,"loss keeps falling with more tokens per parameter",6.8,GREY,700)
b+=axes(30,22,220,84)
pts=[(40,30),(62,40),(84,48),(106,55),(128,61),(150,66),(172,70),(194,73.5),(214,76)]
b+=poly(pts,JADE)
for x,y in pts: b+=circ(x,y,1.6,"#fff",JADE,.7)
b+=line("M150 66 H214",RED,.7,"3 2")+T(214,58,"a plateau (not seen)",4.4,RED,700,"end")
b+=T(125,93,"tokens per parameter, log scale (sketch of Figure 3a, 150M model)",4.4,INK,700)
b+=T(18,54,"loss",4.6,INK,700)
save("pcl-plateau",240,98,b)

# pcl-fit：拟合数据越极端，曲线越平
b=T(120,12,"refitting the Chinchilla formula on longer runs (Table 1)",6.4,GREY,700)
cols=["data used","α","β","E"]
rows=[("≤100 tok/param","0.08","0.13","0.17"),("≤250","0.13","0.16","0.98"),("≤500","0.13","0.16","0.95"),("all runs","0.18","0.24","1.45"),("Chinchilla paper","0.34","0.28","1.69")]
xs=[60,120,160,200]
for k,c in enumerate(cols): b+=T(xs[k],26,c,5,GREY,700)
for i,r in enumerate(rows):
    y=38+i*11; c=BLUE if i==4 else INK
    for k,v in enumerate(r): b+=T(xs[k],y,v,5,c,700)
b+=T(120,96,"fits on typical ratios overstate what extra data buys",5,RED,700)
save("pcl-fit",240,100,b)

# pcl-mfu：生成阶段的利用率太低
b=T(120,12,"hardware utilisation assumed in the cost model",6.8,GREY,700)
rows=[("training",50,JADE,JADE2),("reading the prompt",50,BLUE,BLUE2),("generating output",1,RED,RED2)]
for i,(n,v,c,f) in enumerate(rows):
    y=26+i*16
    b+=T(70,y+7,n,5,c,700,"end")+box(74,y,v*2.4+1,10,f,c,1,.6)+T(78+v*2.4,y+7.5,f"{v}% MFU",5,c,700,"start")
b+=T(120,82,"each generated token costs ~50× more per FLOP",5.2,INK,700)
b+=T(120,92,"so serving dominates the bill: smaller models win sooner",4.8,RED,700)
save("pcl-mfu",240,98,b)
print("ok")
