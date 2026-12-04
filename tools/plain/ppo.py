import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# ppo-pg：动作概率，优势为正的调高、为负的调低
def pbars(x0,vals,cols):
    s=""
    for i,(v,c) in enumerate(zip(vals,cols)):
        x=x0+i*22; h=v*70
        s+=f"<rect x='{x}' y='{84-h:.1f}' width='16' height='{h:.1f}' rx='2' fill='{c}'/>"
    return s+line(f"M{x0-4} 84 H{x0+66}",INK,1.2,op=.5)
b=pbars(20,[.4,.35,.25],[GREY,GREY,GREY])+T(50,104,"before",10,INK,600)
b+=line("M100 52 H128",INK,1.8,arrow=True)
b+=pbars(146,[.6,.15,.25],[JADE,RED,GREY])+T(176,104,"after",10,INK,600)
b+=T(154,36,"A+",11,JADE)+T(176,66,"A−",11,RED)
save("ppo-pg",240,114,b)

# ppo-map：一小块地图（数据覆盖范围），小步留在图内，大步冲出图外
b=f"<ellipse cx='84' cy='62' rx='58' ry='40' fill='{JADE2}' stroke='{JADE}' stroke-width='1.6' stroke-dasharray='5 4'/>"
b+=circ(70,66,6,PAPER,INK,1.6)+T(70,90,"old",10,INK,600)
b+=line("M76 62 L108 50",JADE,2.4,arrow=True)+circ(114,48,5,JADE,INK,1.2)
b+=line("M76 70 C130 90 170 96 206 84",RED,2.4,"6 4",arrow=True)+T(212,72,"?",18,RED)
b+=T(84,16,"data",10,JADE,700)
save("ppo-map",240,114,b)

# ppo-clip：一项 L^CLIP 关于 r 的图像。左：A>0，r>1.2 后变平；右：A<0，r<0.8 后变平
def axis(x0,y0,w,h):
    return line(f"M{x0} {y0} H{x0+w}",INK,1.2,arrow=True)+line(f"M{x0} {y0+h/2} V{y0-h/2}",INK,1.2,arrow=True)
# 左图：坐标 r∈[0,2] → x0..x0+96；L=r·A (A=1) 缩放
x0=16; y0=96; sx=48; sy=34
b=line(f"M{x0} {y0} H{x0+104}",INK,1.2,arrow=True)+line(f"M{x0} {y0+6} V{y0-70}",INK,1.2,arrow=True)+T(x0+104,y0+14,"r",11,INK,700,"end")
pts=f"M{x0} {y0} L{x0+1.2*sx} {y0-1.2*sy} L{x0+2*sx} {y0-1.2*sy}"
b+=line(pts,JADE,2.6)+line(f"M{x0+1.2*sx} {y0-1.2*sy} L{x0+2*sx} {y0-2*sy}",GREY,1.4,"4 3")
b+=line(f"M{x0+1.2*sx} {y0+4} V{y0-1.2*sy}",GOLD,1.2,"3 3")+T(x0+1.2*sx,y0+14,"1.2",9,GOLD,700)
b+=circ(x0+sx,y0-sy,4,RED,INK,1)+T(x0+52,18,"A &gt; 0",11,JADE)
# 右图
x1=132; y1=50
b+=line(f"M{x1} {y1} H{x1+100}",INK,1.2,arrow=True)+line(f"M{x1} {y1+64} V{y1-30}",INK,1.2,arrow=True)
b+=T(x1+100,y1-6,"r",11,INK,700,"end")
sx2=46; sy2=30
pts=f"M{x1} {y1+0.8*sy2} L{x1+0.8*sx2} {y1+0.8*sy2} L{x1+2*sx2} {y1+2*sy2}"
b+=line(pts,RED,2.6)+line(f"M{x1} {y1} L{x1+0.8*sx2} {y1+0.8*sy2}",GREY,1.4,"4 3")
b+=line(f"M{x1+0.8*sx2} {y1-4} V{y1+0.8*sy2}",GOLD,1.2,"3 3")+T(x1+0.8*sx2,y1-8,"0.8",9,GOLD,700)
b+=circ(x1+sx2,y1+sy2,4,RED,INK,1)+T(x1+60,18,"A &lt; 0",11,RED)
save("ppo-clip",240,118,b)

# ppo-gae：一串意外 δ，权重按 (γλ)^k 递减
w=[1,.5,.25,.125,.0625]
b=T(14,22,"Â(t)",11,INK,700,"start")
for k,v in enumerate(w):
    x=28+k*46
    b+=circ(x,54,6+12*v,JADE2 if k else JADE,INK,1.3)+T(x,58,f"δ{k}" if k else "δ0",9,INK if k else PAPER)
    if k: b+=T(x-23,58,"+",12,GREY)
for k,v in enumerate(w):
    x=28+k*46
    b+=f"<rect x='{x-8}' y='{110-30*v:.1f}' width='16' height='{30*v:.1f}' rx='2' fill='{GOLD}'/>"
b+=line("M22 110 H222",INK,1.2,op=.5)+T(220,124,"weight (γλ)ᵏ",9,GOLD,700,"end")
save("ppo-gae",240,130,b)

# ppo-loop：采一批 → 学 K 轮 → 换岗 → 再采
b=box(14,36,60,40,BLUE2,INK,8,1.6)+T(44,60,"collect",10,BLUE)
b+=box(100,30,66,52,JADE2,INK,8,1.6)+T(133,52,"learn",10,JADE)+T(133,68,"× K",12,JADE)
b+=line("M76 56 H96",INK,1.8,arrow=True)
b+=line("M118 28 C118 8 150 8 150 24",JADE,1.8,arrow=True)
b+=box(186,40,42,32,GOLD2,INK,8,1.6)+T(207,60,"θold←θ",8,INK)
b+=line("M168 56 H182",INK,1.8,arrow=True)
b+=line("M207 74 C207 104 44 104 44 80",INK,1.6,"5 4",arrow=True)
save("ppo-loop",240,112,b)
print("ok")
