import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# dcd-mix：数据构成
b=T(120,12,"what the 2T training tokens are made of",7.5,GREY,700)
segs=[("source code 87%",87,JADE,JADE2),("English 10%",10,BLUE,BLUE2),("中",3,RED,RED2)]
x=14
for l,v,s,f in segs:
    w=v*2.12; b+=box(x,22,w,14,f,s,1,.8); x+=w
b+=T(106,32,"source code 87%",6,JADE,700)+T(207,32,"10%",5.4,BLUE,700)+T(222,46,"Chinese 3%",5,RED,700,"end")+T(200,54,"English = code-related text",4.8,BLUE,700,"end")
langs=[("Java",18.6),("Python",15.1),("C++",11.4),("TypeScript",7.6),("PHP",7.4),("C#",7.3),("JavaScript",6.8),("80 others",25.8)]
for i,(l,v) in enumerate(langs):
    y=60+i*6.2
    b+=T(66,y+4.6,l,4.8,INK,700,"end")+box(70,y,v*4.6,4.6,JADE2 if i<7 else "#e4e1d8",JADE if i<7 else GREY,1,.5)+T(74+v*4.6,y+4.4,f"{v}%",4.6,JADE if i<7 else GREY,700,"start")
b+=T(200,80,"share of the",5,GREY,700)+T(200,88,"798 GB code",5,GREY,700)
save("dcd-mix",240,112,b)

# dcd-repo：按依赖排好再拼接
b=T(120,12,"files sorted so dependencies come first",7.5,GREY,700)
fs=[("utils.py",40),("model.py",100),("train.py",160)]
for nm,x in fs: b+=box(x-26,26,52,16,BLUE2,BLUE,3,1)+T(x,37,nm,5.8,BLUE,700)
b+=line("M66 34 H74",GREY,1,arrow=True)+line("M126 34 H134",GREY,1,arrow=True)
b+=T(70,52,"imported by",4.6,GREY,700)+T(130,52,"imported by",4.6,GREY,700)
b+=box(14,62,212,26,WARM,INK,3,.8)
for i,(nm,x) in enumerate(fs):
    xx=20+i*69
    b+=box(xx,67,62,16,JADE2,JADE,2,.8)+T(xx+31,77,f"# {nm} ...",5,JADE,700)
b+=T(120,100,"one training sample = the whole repo, in this order",6,INK,700)
save("dcd-repo",240,106,b)

# dcd-fim：填中间
b=T(120,12,"fill-in-the-middle: move the middle to the end",7.2,GREY,700)
b+=box(16,24,60,14,BLUE2,BLUE,2,1)+T(46,34,"prefix",6,BLUE,700)
b+=box(78,24,60,14,GOLD2,GOLD,2,1)+T(108,34,"middle",6,GOLD,700)
b+=box(140,24,60,14,JADE2,JADE,2,1)+T(170,34,"suffix",6,JADE,700)
b+=T(120,52,"↓ reorder (PSM)",6,GREY,700)
b+=box(14,60,40,14,BLUE2,BLUE,2,1)+T(34,70,"prefix",5.4,BLUE,700)
b+=box(56,60,24,14,"#e4e1d8",GREY,2,.8)+T(68,70,"hole",4.8,GREY,700)
b+=box(82,60,40,14,JADE2,JADE,2,1)+T(102,70,"suffix",5.4,JADE,700)
b+=box(124,60,24,14,"#e4e1d8",GREY,2,.8)+T(136,70,"end",4.8,GREY,700)
b+=box(150,60,60,14,GOLD2,GOLD,2,1.2)+T(180,70,"middle",5.8,GOLD,700)
b+=T(180,86,"predicted last",5.4,GOLD,700)
b+=T(120,100,"half of the files are trained this way (FIM rate 0.5)",5.8,INK,700)
save("dcd-fim",240,106,b)

# dcd-fimrate：比例的取舍（示意）
b=T(120,12,"how often to use FIM: a trade-off (illustration)",7,GREY,700)
rows=[("FIM 0%",1.0,0.1),("FIM 50%",0.95,0.85),("FIM 100%",0.6,1.0)]
b+=T(120,26,"normal completion",5.4,BLUE,700)+T(196,26,"infilling",5.4,GOLD,700)
for i,(l,c,f) in enumerate(rows):
    y=34+i*20
    hi=i==1
    b+=T(52,y+9,l,6,JADE if hi else INK,700,"end")
    b+=box(60,y,c*110,7,BLUE2,BLUE,1,.6)+box(60,y+8,f*110,7,GOLD2,GOLD,1,.6)
    if hi: b+=box(56,y-3,122,21,"none",JADE,3,1.2)
b+=T(120,102,"50% keeps most of both → DeepSeek-Coder's choice",5.8,JADE,700)
save("dcd-fimrate",240,108,b)

# dcd-ctx：把位置“压缩”4 倍
b=T(120,12,"stretch RoPE positions 4× to reach longer code",7.2,GREY,700)
for k in range(17): b+=line(f"M{20+k*12} 30 V36",BLUE,1)
b+=T(120,46,"trained positions 0 … 16K",5.6,BLUE,700)
b+=line("M120 52 V60",GREY,1,arrow=True)
for k in range(17): b+=line(f"M{20+k*12} 66 V72",GOLD,1)
for k in range(64): b+=line(f"M{20+k*3} 76 V80",GOLD,.6,op=.7)
b+=T(120,90,"positions ÷ 4 → 64K fits in the same range (theory)",5.6,GOLD,700)
b+=T(120,102,"in practice: reliable up to 16K",6,INK,700)
save("dcd-ctx",240,108,b)

# dcd-scale：同等规模比 CodeLlama
b=T(120,12,"multilingual HumanEval average, by size",7.5,GREY,700)
X=lambda s:30+math.log10(s)*120; Y=lambda v:90-v*1.4
ds=[(1.3,28.3),(6.7,44.7),(33,50.3)]; cl=[(7,29.2),(13,35.4),(34,41.0)]
for ser,c in [(cl,GREY),(ds,JADE)]:
    b+=line("M"+" L".join(f"{X(s):.1f} {Y(v):.1f}" for s,v in ser),c,1.6)
    for s,v in ser: b+=circ(X(s),Y(v),2,c,c,.5)+T(X(s),Y(v)-4,f"{v}",5,c,700)
b+=T(60,66,"DeepSeek-Coder",5.6,JADE,700)+T(150,80,"CodeLlama",5.6,GREY,700)
for s in [1,3,10,30]: b+=T(X(s),100,f"{s}B",5,GREY,700)
save("dcd-scale",240,106,b)

# dcd-leet：LeetCode 难度分档
b=T(120,12,"new LeetCode contest problems, pass@1",7.5,GREY,700)
grp=[("Easy (45)",[57.8,46.7,73.3]),("Medium (91)",[22.0,15.4,31.9]),("Hard (44)",[9.1,15.9,25.0])]
cols=[(JADE,JADE2),(GREY,"#e4e1d8"),(BLUE,BLUE2)]
for i,(l,vs) in enumerate(grp):
    x=26+i*68
    for k,v in enumerate(vs):
        s,f=cols[k]; b+=box(x+k*16,84-v*0.8,14,v*0.8,f,s,1,.6)+T(x+k*16+7,82-v*0.8,f"{v:g}",4.6,s,700)
    b+=T(x+23,94,l,5.4,INK,700)
b+=box(40,100,6,5,JADE2,JADE,1,.5)+T(49,104.5,"DS-Coder-Instruct 33B",4.8,JADE,700,"start")+box(130,100,6,5,"#e4e1d8",GREY,1,.5)+T(139,104.5,"GPT-3.5",4.8,GREY,700,"start")+box(175,100,6,5,BLUE2,BLUE,1,.5)+T(184,104.5,"GPT-4-Turbo",4.8,BLUE,700,"start")
save("dcd-leet",240,110,b)

# dcd-cross：仓库级预训练的作用
b=T(120,12,"cross-file completion, exact match with retrieval",7,GREY,700)
data=[("Python",16.14,16.02),("Java",17.72,16.64),("TypeScript",14.03,13.23),("C#",16.23,14.48)]
for i,(l,a,m) in enumerate(data):
    x=22+i*52
    b+=box(x,84-a*3.2,16,a*3.2,JADE2,JADE,1,.6)+box(x+18,84-m*3.2,16,m*3.2,"#e4e1d8",GREY,1,.6)
    b+=T(x+8,82-a*3.2,f"{a}",4.6,JADE,700)+T(x+26,82-m*3.2,f"{m}",4.6,GREY,700)+T(x+17,94,l,5.4,INK,700)
b+=box(46,100,6,5,JADE2,JADE,1,.5)+T(55,104.5,"repo-level pre-training",4.8,JADE,700,"start")+box(150,100,6,5,"#e4e1d8",GREY,1,.5)+T(159,104.5,"file-level only",4.8,GREY,700,"start")
save("dcd-cross",240,110,b)

# dcd-v15：从通用模型接着训
b=T(120,12,"v1.5: continue from the general 7B model",7.5,GREY,700)
data=[("HumanEval",44.7,43.2),("MBPP",60.6,60.4),("GSM8K",43.2,62.4),("MATH",19.2,24.7),("MMLU",36.6,49.1),("ARC-C",32.5,47.2)]
for i,(l,a,m) in enumerate(data):
    x=16+i*36
    up=m-a>2
    b+=box(x,84-a*0.9,13,a*0.9,"#e4e1d8",GREY,1,.6)+box(x+15,84-m*0.9,13,m*0.9,JADE2 if up else BLUE2,JADE if up else BLUE,1,.6)
    b+=T(x+14,94,l,4.8,INK,700)+T(x+21,82-m*0.9,f"{m}",4.4,JADE if up else BLUE,700)
b+=T(60,104,"code: about the same",5.4,BLUE,700)+T(176,104,"math and language: up",5.4,JADE,700)
save("dcd-v15",240,110,b)
print("ok")
