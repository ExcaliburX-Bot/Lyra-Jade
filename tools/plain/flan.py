import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# flan-templates：一道题，多张不同的“问法卡片”指向同一个答案
b=box(14,40,62,40,GOLD2,INK,6,1.6)+T(45,58,"premise",9)+T(45,72,"hypothesis",9)
for i,y in enumerate((12,40,68,96)):
    b+=box(104,y,70,22,BLUE2 if i<3 else PAPER,INK,5,1.2,None if i<3 else "4 3")+T(139,y+15,f"template {i+1}" if i<3 else "…",9,BLUE if i<3 else GREY)
    b+=line(f"M78 60 L100 {y+11}",INK,1,op=.4)
    b+=line(f"M176 {y+11} L196 60",INK,1,op=.4)
b+=box(198,46,34,28,JADE2,INK,6,1.4)+T(215,64,"yes",10,JADE)
save("flan-templates",240,126,b)

# flan-holdout：12 个任务簇，留出一整簇（推理）不训练
names=["NLI","RC","CBQA","CS","Coref","Sent","Para","D2T","Trans","Summ","Misc","RC+CS"]
b=""
for i,n in enumerate(names):
    r,c=divmod(i,4); x=14+c*54; y=12+r*34
    held = n in ("NLI","Para")
    b+=box(x,y,48,26,PAPER if held else JADE2,RED if held else INK,5,1.4,"4 3" if held else None)+T(x+24,y+17,n,9,RED if held else JADE)
b+=T(120,124,"train on green · test on red",9,INK,700)
save("flan-holdout",240,132,b)

# flan-clusters：簇数 1→7，平均成绩 49.9 → 63.5
vals=[49.9,55.0,59.3,59.2,60.8,61.9,63.5]
x0,y0=24,100
b=line(f"M{x0} {y0} H222",INK,1.2)
pts=[]
for i,v in enumerate(vals):
    x=x0+12+i*30; y=y0-(v-45)*4.4
    pts.append(f"{x},{y:.1f}")
    b+=T(x,y0+13,str(i+1),9,INK,600)
b+=f"<polyline points='{' '.join(pts)}' fill='none' stroke='{JADE}' stroke-width='2.4'/>"
for i,v in enumerate(vals):
    x=x0+12+i*30; y=y0-(v-45)*4.4
    b+=circ(x,y,3.5,GOLD if i==3 else JADE,INK,1)
    if i in (0,6): b+=T(x,y-8,str(v),9,JADE,700)
b+=T(x0+12+3*30,y0-(59.2-45)*4.4+16,"+sentiment",8,GOLD,700)
b+=T(222,y0+24,"# task clusters",9,INK,600,"end")
save("flan-clusters",240,128,b)

# flan-scale：未微调（黑）缓慢上升；指令微调（绿）小模型更低、大模型大幅超过
sizes=["0.4B","2B","8B","68B","137B"]
base=[44,46.5,50,53,54]; tuned=[39,41.5,45.5,66.5,68.5]
x0,y0=24,100
def P(i,v): return (x0+14+i*46, y0-(v-35)*2.4)
b=line(f"M{x0} {y0} H226",INK,1.2)
for i,s in enumerate(sizes): b+=T(P(i,0)[0],y0+13,s,9,INK,600)
b+=f"<polyline points='{' '.join(f'{P(i,v)[0]},{P(i,v)[1]:.1f}' for i,v in enumerate(base))}' fill='none' stroke='{GREY}' stroke-width='2.2'/>"
b+=f"<polyline points='{' '.join(f'{P(i,v)[0]},{P(i,v)[1]:.1f}' for i,v in enumerate(tuned))}' fill='none' stroke='{JADE}' stroke-width='2.6'/>"
for i,v in enumerate(base): b+=circ(*P(i,v),3,GREY,INK,1)
for i,v in enumerate(tuned): b+=circ(*P(i,v),3.5,JADE,INK,1)
b+=T(P(4,0)[0],P(4,68.5)[1]-8,"tuned",9,JADE,700,"end")+T(P(4,0)[0],P(4,54)[1]+14,"base",9,GREY,700,"end")
b+=f"<rect x='{P(0,0)[0]-8}' y='16' width='{P(2,0)[0]-P(0,0)[0]+16}' height='{y0-18}' fill='{RED}' opacity='.08' rx='4'/>"
b+=T((P(0,0)[0]+P(2,0)[0])/2,26,"hurts",9,RED,700)
save("flan-scale",240,122,b)
print("ok")
