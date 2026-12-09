import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

def axes(x0,y0,x1,y1):
    return line(f"M{x0} {y1} H{x1}",INK,.8)+line(f"M{x0} {y1} V{y0}",INK,.8)

# emg-curve：涌现曲线长什么样
b=T(120,12,"what an emergent ability looks like",7.2,GREY,700)
b+=axes(30,22,220,86)
b+=line("M30 78 H220",RED,.8,"3 2")+T(218,75,"random",4.6,RED,700,"end")
pts=[(40,78),(60,77.5),(80,78.3),(100,77.6),(120,77.9),(140,76.5),(160,58),(180,42),(200,34)]
pp=" ".join(f"{x},{y}" for x,y in pts)
b+=f"<polyline points='{pp}' fill='none' stroke='{JADE}' stroke-width='1.4'/>"
for x,y in pts: b+=circ(x,y,2,JADE2,JADE,.8)
b+=line("M150 24 V86",GOLD,.8,"2 2")+T(150,30,"threshold",4.8,GOLD,700)
b+=T(90,70,"flat at chance",5,GREY,700)+T(186,30,"sudden jump",5,JADE,700)
b+=T(125,95,"model scale (training FLOPs, log scale)",4.8,INK,700)
b+=T(18,54,"score",4.6,INK,700)
save("emg-curve",240,100,b)

# emg-scale：各项能力在多大规模出现（表 1 节选）
b=T(120,12,"where abilities first showed up (Table 1, selected)",6.6,GREY,700)
X=lambda e:30+(e-19)*34
b+=line("M30 84 H224",INK,.8)
for e in range(19,25): b+=T(X(e),92,f"1e{e}",4.4,GREY,700)
items=[("8-digit add, scratchpad",8.9e19,BLUE),("3-digit add (GPT-3)",2.3e22,JADE),("chain of thought",1.3e23,GOLD),("MMLU (GPT-3)",3.1e23,JADE),("TruthfulQA (Gopher)",5.0e23,JADE),("WiC (PaLM 540B)",2.5e24,JADE)]
for i,(n,f,c) in enumerate(items):
    x=X(math.log10(f)); y=24+i*10
    b+=line(f"M{x} 81 V84",c,.8)+circ(x,y,2.2,"#fff",c,.9)
    anc="end" if x>150 else "start"
    b+=T(x+(-4 if anc=="end" else 4),y+1.6,n,4.6,c,700,anc)
b+=T(127,99,"training FLOPs at which the ability appears",4.6,INK,700)
save("emg-scale",240,104,b)

# emg-augment：技巧对小模型没用甚至有害
b=T(120,12,"tricks that only help big models",7.2,GREY,700)
b+=axes(30,22,220,84)
xs=[40,90,140,190]
no=[72,70,66,60]; yes=[74,73,62,40]
def pl(v,c,dash=None):
    pp=" ".join(f"{x},{y}" for x,y in zip(xs,v))
    d=f" stroke-dasharray='{dash}'" if dash else ""
    o=f"<polyline points='{pp}' fill='none' stroke='{c}' stroke-width='1.3'{d}/>"
    for x,y in zip(xs,v): o+=circ(x,y,1.8,"#fff",c,.8)
    return o
b+=pl(no,GREY,"3 2")+pl(yes,JADE)
b+=T(196,58,"without",4.8,GREY,700,"start")+T(196,40,"with trick",4.8,JADE,700,"start")
b+=T(65,64,"small: no gain or worse",4.8,RED,700)
b+=T(125,93,"model scale →  (higher = better)",4.8,INK,700)
b+=T(125,100,"chain of thought, instruction tuning, scratchpad, P(True)",4.4,GREY,700)
save("emg-augment",240,104,b)

# emg-loss：准确率不动时，损失其实一直在降
b=T(120,12,"accuracy is flat, but the loss keeps falling",7,GREY,700)
b+=T(64,26,"error rate",5.4,RED,700)+T(176,26,"cross-entropy loss",5.4,BLUE,700)
b+=axes(18,32,110,84)+axes(130,32,222,84)
er=[(24,36),(40,36),(56,36.5),(72,37),(88,50),(104,70)]
ls=[(136,38),(152,46),(168,54),(184,61),(200,70),(216,80)]
for pts,c in ((er,RED),(ls,BLUE)):
    pp=" ".join(f"{x},{y}" for x,y in pts)
    b+=f"<polyline points='{pp}' fill='none' stroke='{c}' stroke-width='1.3'/>"
    for x,y in pts: b+=circ(x,y,1.8,"#fff",c,.8)
b+=T(64,93,"stuck near 100% wrong",4.6,RED,700)+T(176,93,"improves all along",4.6,BLUE,700)
b+=T(120,101,"sketch of Appendix A (LaMDA, six BIG-Bench tasks)",4.4,GREY,700)
save("emg-loss",240,104,b)

# emg-bigbench：210 个 BIG-Bench 任务怎么分
b=T(120,12,"all 210 BIG-Bench tasks, hand-labelled",7,GREY,700)
segs=[("smooth",58,BLUE,BLUE2),("emergent: GPT-3/LaMDA",25,JADE,JADE2),("emergent: only PaLM",42,GOLD,GOLD2),("flat",45,RED,RED2),("other",40,GREY,"#e4e1d8")]
x=14; W=212/210
for i,(n,v,c,f) in enumerate(segs):
    w=v*W
    b+=box(x,30,w,18,f,c,1,.7)+T(x+w/2,42,str(v),5.6,c,700)
    ty=60+ (i%2)*10
    b+=line(f"M{x+w/2} 49 V{ty-5}",c,.5)+T(x+w/2,ty,n,4.4,c,700)
    x+=w
b+=T(120,92,"67 emergent, 58 smooth, 45 still at chance",5.4,INK,700)
save("emg-bigbench",240,98,b)

# emg-palm：更小的 PaLM 62B 反而涌现
b=T(120,12,"smaller model, more emergence: PaLM 62B",7,GREY,700)
rows=[("LaMDA 137B",5.54,GREY,"#e4e1d8","near random"),("GPT-3 175B",3.14,GREY,"#e4e1d8","near random"),("PaLM 62B",2.90,JADE,JADE2,"above random")]
for i,(n,v,c,f,r) in enumerate(rows):
    y=26+i*16
    b+=T(58,y+7,n,5.2,c,700,"end")+box(62,y,v*20,10,f,c,1,.6)+T(66+v*20,y+7.5,f"{v}e23",4.8,c,700,"start")+T(226,y+7.5,r,4.8,c,700,"end")
b+=T(120,86,"on 14 BIG-Bench tasks (Appendix F); training FLOPs shown",5,INK,700)
b+=T(120,96,"data and architecture matter, not only scale",5,JADE,700)
save("emg-palm",240,102,b)

# emg-wic：WiC 上 GPT-3 失败，PaLM 540B 成功
b=T(120,12,"Word in Context: a 'not possible' that became possible",6.6,GREY,700)
b+=box(12,24,104,58,RED2,RED,4,1)+T(64,36,"GPT-3 175B, 2020",5.4,RED,700)+T(64,52,"≈ chance",9,RED,700)+T(64,64,"blamed: architecture,",4.6,RED,700)+T(64,72,"objective",4.6,RED,700)
b+=box(124,24,104,58,JADE2,JADE,4,1)+T(176,36,"PaLM 540B, 2022",5.4,JADE,700)+T(176,52,"above chance",8,JADE,700)+T(176,64,"same decoder-only design,",4.6,JADE,700)+T(176,72,"just ~8× the compute",4.6,JADE,700)
b+=T(120,94,"a failure at one scale is not a proof of impossibility",5.2,INK,700)
save("emg-wic",240,100,b)

# emg-metric：逐词进步平滑，整句全对却像突变
b=T(120,12,"exact match on a 10-token answer",7.2,GREY,700)
b+=axes(30,22,220,84)
ps=[0.5,0.6,0.7,0.8,0.85,0.9,0.95,0.98]
X=lambda i:40+i*25; Y=lambda v:84-v*58
pp1=" ".join(f"{X(i)},{Y(p)}" for i,p in enumerate(ps)); pp2=" ".join(f"{X(i)},{Y(p**10)}" for i,p in enumerate(ps))
b+=f"<polyline points='{pp1}' fill='none' stroke='{BLUE}' stroke-width='1.3'/>"+f"<polyline points='{pp2}' fill='none' stroke='{RED}' stroke-width='1.3'/>"
for i,p in enumerate(ps): b+=circ(X(i),Y(p),1.7,"#fff",BLUE,.7)+circ(X(i),Y(p**10),1.7,"#fff",RED,.7)
b+=T(X(2),Y(.7)-6,"per-token accuracy",4.8,BLUE,700,"middle")+T(150,80,"whole answer right",4.8,RED,700)
for v in (0,.5,1): b+=T(27,Y(v)+1.5,f"{int(v*100)}",4.2,GREY,700,"end")
b+=T(125,93,"larger models →  (illustration, not data from the paper)",4.6,INK,700)
save("emg-metric",240,98,b)
print("ok")
