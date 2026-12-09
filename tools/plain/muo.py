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

# muo-ortho：把动量矩阵的奇异值都拉到 1 附近
b=T(120,12,"what orthogonalising an update does",7.2,GREY,700)
b+=T(64,26,"momentum matrix: singular values",5,BLUE,700)+T(176,26,"after Muon: all about equal",5,JADE,700)
sv=[1.0,0.55,0.3,0.17,0.09,0.05,0.03,0.02]
for k,v in enumerate(sv):
    b+=box(16+k*12,84-v*50,9,v*50+.4,BLUE2,BLUE,.8,.5)
nsv=[0.70,1.11,0.72,1.09,0.70,0.76,0.70,0.47]
for k,v in enumerate(nsv):
    b+=box(128+k*12,84-v*45,9,v*45+.4,JADE2,JADE,.8,.5)
b+=line("M14 84 H112",INK,.8)+line("M126 84 H224",INK,.8)
b+=T(64,93,"a few directions dominate",4.8,BLUE,700)+T(176,93,"every direction gets a push",4.8,JADE,700)
b+=T(120,101,"5 Newton–Schulz steps with the paper's coefficients (our simulation)",4.4,GREY,700)
save("muo-ortho",240,104,b)

# muo-rms：更新幅度随矩阵形状变
b=T(120,12,"Muon's raw update size depends on matrix shape",6.8,GREY,700)
rows=[("[512, 512]",512),("[2048, 2048]",2048),("[4096, 4096]",4096),("[4096, 16384]",16384)]
b+=T(70,26,"shape",4.8,GREY,700,"end")+T(120,26,"raw RMS = √(1/max)",4.8,RED,700)+T(196,26,"× 0.2·√max",4.8,JADE,700)
for i,(n,m) in enumerate(rows):
    y=38+i*12; r=math.sqrt(1/m)
    b+=T(70,y,n,5,INK,700,"end")+box(90,y-5,r*700,6,RED2,RED,.8,.5)+T(92+r*700,y,f"{r:.4f}",4.4,RED,700,"start")
    b+=T(196,y,"0.2",5,JADE,700)
b+=T(120,90,"rescaled, every matrix moves like AdamW (RMS ≈ 0.2–0.4)",5,INK,700)
b+=T(120,99,"so AdamW's learning rate and weight decay can be reused",4.6,JADE,700)
save("muo-rms",240,104,b)

# muo-wd：不加权重衰减，后期会被追上
b=T(120,12,"Muon with and without weight decay (800M, 100B tokens)",6.4,GREY,700)
b+=axes(30,22,220,84)
b+=line("M30 53 H220",INK,.5,"2 2",op=.5)
xs=[40,60,80,100,120,140,160,180,200,215]
d=[0.004,0.02,0.023,0.015,0.006,-0.004,-0.01,-0.014,-0.016,-0.017]
b+=poly([(x,53-v*1100) for x,v in zip(xs,d)],RED)
b+=T(70,24,"no decay ahead early",4.8,RED,700)+T(186,80,"decay ahead later",4.8,JADE,700)
b+=T(125,93,"training steps (24k: no-decay leads by 0.023; 66k: decay leads by 0.017)",4.2,INK,700)
b+=T(18,54,"gap",4.6,INK,700)
save("muo-wd",240,98,b)

# muo-ratio：省多少算力，取决于规模
b=T(120,12,"Muon FLOPs needed to match AdamW (from Table 3 fits)",6.4,GREY,700)
pts=[(0.25,0.44),(1,0.464),(4,0.49),(19,0.52),(100,0.554),(887,0.603)]
X=lambda c:40+(math.log10(c)+1)*45; Y=lambda r:84-(r-0.4)*240
b+=axes(36,22,222,84)
b+=poly([(X(c),Y(r)) for c,r in pts],JADE)
for c,r in pts: b+=circ(X(c),Y(r),2,"#fff",JADE,.8)
b+=T(X(0.25)+4,Y(0.44)+8,"their runs: ~44–49%",4.4,BLUE,700,"start")
b+=T(X(19),Y(0.52)-5,"52% (headline)",4.4,GOLD,700)
b+=T(X(887)-4,Y(0.603)-5,"Moonlight scale: ~60%",4.4,RED,700,"end")
for c in (0.1,1,10,100,1000): b+=T(X(c),92,f"{c:g}",4.2,GREY,700)
b+=T(130,100,"training compute (PFLOP/s-days); lower = bigger Muon advantage",4.4,INK,700)
save("muo-ratio",240,104,b)

# muo-moonlight：1.2T 时 Muon 对 AdamW
b=T(120,12,"same model, same data, at 1.2T tokens: Muon minus AdamW",6.4,GREY,700)
rows=[("MMLU",0.2),("MMLU-pro",1.3),("BBH",-2.1),("TriviaQA",0.7),("HumanEval",7.9),("MBPP",3.7),("GSM8K",1.2),("MATH",3.7),("CMath",2.4),("C-Eval",2.7),("CMMLU",0.6)]
x0=128
b+=line(f"M{x0} 20 V94",INK,.6)
for i,(n,v) in enumerate(rows):
    y=22+i*6.6
    c,f=(JADE,JADE2) if v>0 else (RED,RED2)
    w=v*12
    b+=T(62,y+4.4,n,4.4,INK,700,"end")
    b+=box(min(x0,x0+w),y,abs(w),5,f,c,.6,.4)+T(x0+w+(3 if v>0 else -3),y+4.4,f"{v:+.1f}",4.2,c,700,"start" if v>0 else "end")
b+=T(120,101,"code and math gain most; BBH goes the other way",4.6,INK,700)
save("muo-moonlight",240,104,b)

# muo-sft：预训练和微调要用同一个优化器
b=T(120,12,"GSM8K after SFT: which optimizer, which stage",6.8,GREY,700)
b+=T(96,28,"SFT: Muon",5,JADE,700)+T(168,28,"SFT: AdamW",5,BLUE,700)
b+=T(56,44,"pretrain: Muon",5,JADE,700,"end")+T(56,64,"pretrain: AdamW",5,BLUE,700,"end")
cells=[(96,40,"68.0",JADE2,JADE),(168,40,"64.9",WARM,GREY),(96,60,"62.1",WARM,GREY),(168,60,"64.6",BLUE2,BLUE)]
for x,y,v,f,c in cells: b+=box(x-26,y-8,52,15,f,c,2,.8)+T(x,y+2.5,v,6.4,c,700)
b+=T(120,84,"best when both stages use Muon; mixing helps little",5,INK,700)
b+=T(120,94,"Moonlight at 1.2T tokens, Table 6",4.6,GREY,700)
save("muo-sft",240,98,b)

# muo-comm：分布式通信量
b=T(120,12,"communication per step (relative units)",7,GREY,700)
b+=T(44,32,"AdamW",5.2,BLUE,700,"end")+box(48,26,40,9,BLUE2,BLUE,1,.6)+T(68,32.5,"4 grad",4.4,BLUE,700)+box(88,26,40,9,BLUE2,BLUE,1,.6)+T(108,32.5,"4 params",4.4,BLUE,700)+T(132,32.5,"= 8",5,BLUE,700,"start")
b+=T(44,52,"Muon",5.2,JADE,700,"end")+box(48,46,40,9,JADE2,JADE,1,.6)+T(68,52.5,"4 grad",4.4,JADE,700)+box(88,46,20,9,GOLD2,GOLD,1,.6)+T(98,52.5,"+2",4.4,GOLD,700)+box(108,46,40,9,JADE2,JADE,1,.6)+T(128,52.5,"4 params",4.4,JADE,700)+T(152,52.5,"= 10 (at most)",5,JADE,700,"start")
b+=T(120,72,"the extra gather is in bf16: at most 1.25× AdamW",5.2,INK,700)
b+=T(120,82,"optimizer step is ~1–3% of a training step",4.8,GREY,700)
save("muo-comm",240,88,b)

# muo-spectrum：Muon 训出的矩阵奇异值更平
b=T(120,12,"singular values of a trained weight matrix (normalised)",6.4,GREY,700)
b+=axes(30,22,220,82)
xs=[30+i*19 for i in range(11)]
ad=[1,0.55,0.38,0.29,0.23,0.19,0.16,0.14,0.12,0.11,0.1]
mu=[1,0.78,0.68,0.61,0.56,0.52,0.48,0.45,0.42,0.40,0.38]
b+=poly([(x,82-v*56) for x,v in zip(xs,ad)],BLUE)+poly([(x,82-v*56) for x,v in zip(xs,mu)],JADE)
b+=T(214,56,"Muon",5,JADE,700,"end")+T(214,72,"AdamW",5,BLUE,700,"end")
b+=T(125,91,"flatter = weights use more directions (higher SVD entropy)",4.6,INK,700)
b+=T(125,99,"sketch of Appendix F; >90% of matrices",4.4,GREY,700)
save("muo-spectrum",240,102,b)
print("ok")
