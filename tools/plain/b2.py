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
# dpo-bt：分差 → 胜率（sigmoid）
x0,y0,W,H=24,112,196,84
b=axes(x0,y0,W,H,"r₁ − r₂","p")
pts=[(x0+W*(i/100),y0-H/(1+math.exp(-(i/100*8-4)))) for i in range(101)]
b+=curve(pts,JADE)
b+=line(f"M{x0+W/2} {y0}v-{H}",INK,1,"3 3",op=.4)+line(f"M{x0} {y0-H/2}h{W}",INK,1,"3 3",op=.4)
b+=circ(x0+W/2,y0-H/2,4,GOLD,INK,1.2)+T(x0+W/2+8,y0-H/2+16,"0 → ½",10,GOLD,700,"start")
xx=x0+W*0.75; yy=y0-H/(1+math.exp(-2)); b+=circ(xx,yy,4,RED,INK,1.2)+T(xx+6,yy+16,"2 → 0.88",10,RED,700,"start")
save("dpo-bt",240,136,b)
# dpo-leash：追奖励，但被参考模型拴着
b=person(52,52,1.1,JADE2)+T(52,104,"π_ref",11)
b+=f"<g transform='translate(150 70)'><ellipse cx='0' cy='0' rx='16' ry='10' fill='{GOLD2}' stroke='{INK}' stroke-width='1.8'/><circle cx='14' cy='-9' r='7' fill='{GOLD2}' stroke='{INK}' stroke-width='1.8'/><path d='M-10 9v10M10 9v10' stroke='{INK}' stroke-width='2'/></g>"
b+=line("M60 60 C90 92 120 84 138 74",RED,1.8,"4 3")+T(98,100,"β · KL",10,RED)
b+=f"<g transform='translate(208 46)'><path d='M0 -12 L3.5 -3.5 L12 -3 L5 3 L7.5 12 L0 7 L-7.5 12 L-5 3 L-12 -3 L-3.5 -3.5Z' fill='{GOLD}' stroke='{INK}' stroke-width='1.2'/></g>"
b+=line("M170 60 L194 50",INK,1.6,arrow=True)+T(208,74,"r",11,GOLD)
save("dpo-leash",240,118,b)
# dpo-reweight：参考模型的概率 × exp(r/β) 再归一化
ref=[0.5,0.3,0.2]; r=[0,1,2]; beta=1.0
new=[p*math.exp(x/beta) for p,x in zip(ref,r)]; Z=sum(new); new=[v/Z for v in new]
def bars3(x,vals,c):
    s=""
    for i,v in enumerate(vals): h=70*v/0.62; s+=f"<rect x='{x+i*20}' y='{100-h}' width='15' height='{h}' rx='2' fill='{c}'/>"
    return s+line(f"M{x-3} 100h64",INK,1.3,op=.5)
b=bars3(20,ref,GREY)+T(48,118,"π_ref",11)
b+=line("M92 64 h30",INK,2,arrow=True)+T(107,52,"× e^(r/β)",10,GOLD)
b+=bars3(150,new,JADE)+T(178,118,"π*",11,JADE)
for i,x in enumerate(r): b+=T(157+i*20,24,f"r={x}",9,GOLD,600)
save("dpo-reweight",240,130,b)
# dpo-pair：不打分，直接比一对
b=box(18,24,78,56,PAPER,JADE,8,2)+T(57,46,"y_w",13,JADE)+line("M44 60 h26",JADE,1.4,op=.5)+line("M44 68 h20",JADE,1.4,op=.5)
b+=box(144,24,78,56,PAPER,RED,8,2)+T(183,46,"y_l",13,RED)+line("M170 60 h26",RED,1.4,op=.5)+line("M170 68 h20",RED,1.4,op=.5)
b+=line("M57 112 v-22",JADE,3,arrow=True)+line("M183 90 v22",RED,3,arrow=True)
b+=T(120,58,"vs",13,INK)+T(57,128,"↑ log π",11,JADE)+T(183,128,"↓ log π",11,RED)
save("dpo-pair",240,140,b)
# dpo-weight：排对的轻推，排错的重推
b=T(60,22,"✓",16,JADE)+T(180,22,"✗",16,RED)
b+=box(26,34,68,30,JADE2,INK,6,1.5)+T(60,54,"w &gt; l",11)
b+=box(146,34,68,30,RED2,INK,6,1.5)+T(180,54,"w &lt; l",11)
b+=line("M60 74 v14",JADE,1.6,arrow=True)+line("M180 74 v34",RED,5,arrow=True)
b+=T(60,104,"σ ≈ 0.1",10,JADE,600)+T(180,128,"σ ≈ 0.9",10,RED,600)
save("dpo-weight",240,140,b)
# sl-loglog：普通坐标是曲线，对数坐标是直线
x0,y0,W,H=18,108,90,80
b=axes(x0,y0,W,H,"N","L")
pts=[(x0+W*t/100, y0-H*(1.0/(1+t/6))**0.6) for t in range(1,101)]
b+=curve(pts,JADE)
x1=136; b+=axes(x1,y0,W,H,"log N","log L")
b+=curve([(x1+4,y0-H+6),(x1+W,y0-14)],JADE)
for k in range(4):
    xx=x1+10+k*24; yy=(y0-H+6)+(xx-x1-4)*((H-20)/(W-4))
    b+=circ(xx,yy,3.2,GOLD,INK,1)
b+=T(120,134,"× 2 → × 0.95",11,GOLD)
save("sl-loglog",240,144,b)
# sl-batch：人手多到一定程度就不再更快
x0,y0,W,H=26,108,190,80
b=axes(x0,y0,W,H,"B","speed")
pts=[(x0+W*t/100, y0-H*(1-math.exp(-t/22))) for t in range(0,101)]
b+=curve(pts,JADE)
xc=x0+W*0.32; b+=line(f"M{xc} {y0}v-{H}",GOLD,1.6,"4 4")+T(xc,y0+15,"B_crit",10,GOLD)
for i in range(3): b+=person(x0+18+i*12,y0-22,.5,JADE2)
for i in range(7): b+=person(x0+120+i*10,y0-90+ (i%2)*4,.45,RED2)
save("sl-batch",240,132,b)
# sl-funnel：两根管子，细的那根说了算
b=box(20,26,26,80,JADE2,INK,4)+T(33,120,"N",12)
b+=box(68,56,26,50,GOLD2,INK,4)+T(81,120,"D",12)
b+=line("M104 66 h26",INK,2,arrow=True)
b+=f"<path d='M140 30 L200 30 L180 70 L180 104 L160 104 L160 70 Z' fill='{PAPER}' stroke='{INK}' stroke-width='2'/>"
b+=f"<rect x='160' y='86' width='20' height='18' fill='{GOLD}'/>"+T(170,120,"L",12)
save("sl-funnel",240,130,b)
# sl-fastlearn：看同样多 token，大模型的损失更低
x0,y0,W,H=26,110,190,84
b=axes(x0,y0,W,H,"tokens","L")
for k,(c,lo) in enumerate([(GREY,.55),(BLUE,.35),(JADE,.15)]):
    pts=[(x0+W*t/100, y0-H*(lo+(1-lo)*math.exp(-t/(18-4*k)))*0.95) for t in range(0,101)]
    pts=[(x,y0-(y0-y)) for x,y in pts]
    b+=curve([(x, y0-H+ (y0-y)*0 + (H-(y0-y))) for x,y in pts],c)
b+=line(f"M{x0+W*0.45} {y0}v-{H}",INK,1,"3 3",op=.4)
save("sl-fastlearn",240,132,b)
# sl-budget：算力 ×10 → 模型 ×5，数据 ×2
b=box(18,40,40,40,GREY,INK,6,1.5)+T(38,64,"C",13,PAPER)+line("M66 60 h22",INK,2,arrow=True)
b+=box(96,30,110,26,JADE2,INK,5,1.5)+f"<rect x='98' y='32' width='{106*0.7}' height='22' rx='4' fill='{JADE}'/>"+T(214,48,"N",12,INK,700,"start")
b+=box(96,66,110,26,GOLD2,INK,5,1.5)+f"<rect x='98' y='68' width='{106*0.3}' height='22' rx='4' fill='{GOLD}'/>"+T(214,84,"D",12,INK,700,"start")
b+=T(38,100,"× 10",12,INK)+T(140,118,"N × 5 · D × 2",11,INK)
save("sl-budget",240,132,b)
# sl-cross：两条规律迟早相交
x0,y0,W,H=24,110,192,86
b=axes(x0,y0,W,H,"C","L")
b+=curve([(x0+4,y0-H+4),(x0+W,y0-12)],JADE)+curve([(x0+4,y0-H+30),(x0+W,y0-H+52)],RED,2.6,"6 4")
xi=x0+W*0.62; b+=circ(xi,y0-H+42,5,GOLD,INK,1.4)+T(xi,y0-H+28,"L*",11,GOLD)
save("sl-cross",240,132,b)
# ln-directions：批归一化竖着算，层归一化横着算
gx,gy,c=40,30,26
b=""
for r in range(3):
    for col in range(4):
        b+=f"<rect x='{gx+col*c}' y='{gy+r*c}' width='{c}' height='{c}' fill='{PAPER}' stroke='{INK}' stroke-opacity='.35'/>"
b+=f"<rect x='{gx+1*c+2}' y='{gy+2}' width='{c-4}' height='{3*c-4}' rx='4' fill='{BLUE}' opacity='.35'/>"
b+=f"<rect x='{gx+2}' y='{gy+2*c+2}' width='{4*c-4}' height='{c-4}' rx='4' fill='{JADE}' opacity='.45'/>"
for r in range(3): b+=T(gx-14,gy+r*c+17,f"x{r+1}",10,INK,600)
for col in range(4): b+=T(gx+col*c+13,gy-6,f"a{col+1}",10,INK,600)
b+=T(gx+1.5*c,gy+3*c+18,"BN",11,BLUE)
b+=line(f"M{gx+4*c+8} {gy+2.5*c} h16",JADE,2,arrow=True)+T(gx+4*c+30,gy+2.5*c+4,"LN",11,JADE,700,"start")
save("ln-directions",240,136,b)
# ln-scale：同一个样本整体放大 10 倍，层归一化之后一模一样
def mini(x,vals,c,mx):
    s=""
    for i,v in enumerate(vals):
        h=40*v/mx; s+=f"<rect x='{x+i*12}' y='{70-h}' width='9' height='{h}' rx='1.5' fill='{c}'/>"
    return s+line(f"M{x-2} 70h50",INK,1.2,op=.5)
b=mini(16,[1,3,2,4],JADE,4)+T(38,88,"x",11)
b+=mini(86,[1,3,2,4],RED,4)+f"<rect x='84' y='22' width='50' height='52' fill='none' stroke='{RED}' stroke-width='1.2' stroke-dasharray='3 3'/>"+T(108,88,"10 x",11,RED)
b+=line("M144 50 h20",INK,2,arrow=True)+T(154,40,"LN",10,INK)
b+=mini(176,[1,3,2,4],JADE,4)+T(198,88,"=",13,JADE)
save("ln-scale",240,104,b)
# ln-preln：归一化放前还是放后
def chain(y,items,cols):
    s="";x=16
    for t,c in zip(items,cols):
        w=12+len(t)*7; s+=box(x,y,w,22,c,INK,5,1.4)+T(x+w/2,y+15,t,10,INK,600)
        if t!=items[-1]: s+=line(f"M{x+w+2} {y+11} h10",INK,1.4,arrow=True)
        x+=w+14
    return s
b=T(16,20,"Post-LN",11,INK,700,"start")+chain(28,["x","Sub","+ x","LN"],[PAPER,BLUE2,PAPER,JADE2])
b+=T(16,78,"Pre-LN",11,INK,700,"start")+chain(86,["x","LN","Sub","+ x"],[PAPER,JADE2,BLUE2,PAPER])
save("ln-preln",240,124,b)
print("ok")
