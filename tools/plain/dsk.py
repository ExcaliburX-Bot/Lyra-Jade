import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# dsk-dedup：跨越的抓取批次越多，去掉的重复越多
b=T(120,12,"dedup across more Common Crawl dumps",7.5,GREY,700)
data=[(1,22.2),(2,46.7),(6,55.7),(12,69.9),(16,75.7),(22,76.3),(41,81.6),(91,89.8)]
for i,(n,v) in enumerate(data):
    x=22+i*26; h=v*0.62
    c=JADE if n==91 else (GOLD if n==1 else BLUE)
    b+=box(x,82-h,18,h,JADE2 if n==91 else (GOLD2 if n==1 else BLUE2),c,1.5,.8)
    b+=T(x+9,79-h,f"{v}",5,c,700)+T(x+9,92,str(n),5.6,INK,700)
b+=T(120,102,"dumps used  →  % of documents removed",5.8,GREY,700)
save("dsk-dedup",240,108,b)

# dsk-lr：多段式学习率
b=T(120,12,"multi-step learning rate vs cosine",7.5,GREY,700)
x0,x1,y0,y1=24,220,24,84
X=lambda f:x0+(x1-x0)*f; Y=lambda r:y1-(y1-y0)*r
cos="M"+" L".join(f"{X(f):.1f} {Y(0.1+0.9*0.5*(1+math.cos(math.pi*f))):.1f}" for f in [i/40 for i in range(41)])
b+=line(cos,GREY,1.2,"3 2")
b+=line(f"M{X(0)} {Y(0)} L{X(0.02)} {Y(1)} H{X(0.8)} V{Y(0.316)} H{X(0.9)} V{Y(0.1)} H{X(1)}",JADE,1.8)
b+=line(f"M{x0} {y1} H{x1}",INK,1,op=.4)
b+=T(X(0.4),Y(1)-3,"100%",5.4,JADE,700)+T(X(0.85),Y(0.316)-3,"31.6%",5.4,JADE,700)+T(X(0.95),Y(0.1)-3,"10%",5.4,JADE,700)
b+=T(X(0.8),94,"80%",5.2,GREY,700)+T(X(0.9),94,"90%",5.2,GREY,700)+T(X(0),94,"0",5.2,GREY,700)+T(X(1),94,"tokens",5.2,GREY,700)
b+=T(70,60,"cosine",5.4,GREY,700)
b+=T(120,104,"stage 1 can be reused when you train longer",6,INK,700)
save("dsk-lr",240,110,b)

# dsk-hyper：算力越大，批量越大、学习率越小
b=T(120,12,"bigger compute → bigger batch, smaller step",7.5,GREY,700)
Cs=[1e17,1e19,1e21,1e23,1e24]
lx=lambda c:24+(math.log10(c)-17)/7*190
eta=lambda c:0.3118*c**-0.125; B=lambda c:0.2920*c**0.3271
ly_e=lambda v:30+(math.log10(v)-math.log10(eta(1e17)))/(math.log10(eta(1e24))-math.log10(eta(1e17)))*50
ly_b=lambda v:80-(math.log10(v)-math.log10(B(1e17)))/(math.log10(B(1e24))-math.log10(B(1e17)))*50
b+=line("M"+" L".join(f"{lx(c):.1f} {ly_e(eta(c)):.1f}" for c in [10**(17+i/10) for i in range(71)]),RED,1.6)
b+=line("M"+" L".join(f"{lx(c):.1f} {ly_b(B(c)):.1f}" for c in [10**(17+i/10) for i in range(71)]),BLUE,1.6)
b+=T(40,26,"learning rate ↓",5.6,RED,700,"start")+T(40,86,"batch size ↑",5.6,BLUE,700,"start")
for nm,c in [("7B",8.46e22),("67B",9.95e23)]:
    b+=circ(lx(c),ly_b(B(c)),2.4,GOLD2,GOLD,1)+circ(lx(c),ly_e(eta(c)),2.4,GOLD2,GOLD,1)+T(lx(c),ly_b(B(c))-5,nm,5,GOLD,700)
b+=T(24,96,"1e17",5,GREY,700)+T(214,96,"1e24",5,GREY,700)+T(120,96,"compute (log scale)",5,GREY,700)
save("dsk-hyper",240,102,b)

# dsk-mscale：6N 漏掉了注意力的计算
b=T(120,12,"how much 6N undercounts real compute",7.5,GREY,700)
rows=[("d=512",0.43),("768",0.53),("1024",0.60),("2048",0.75),("4096",0.85),("5120",0.88),("8192",0.92)]
for i,(l,v) in enumerate(rows):
    x=22+i*29; h=v*56
    b+=box(x,82-h,20,h,GOLD2,GOLD,1.5,.8)+box(x,82-56,20,56,"none",GREY,1.5,.5,"2 2")
    b+=T(x+10,90-h,f"{v}",5,GOLD,700)+T(x+10,92,l,5.2,INK,700)
b+=T(120,102,"6N₁ ÷ M  (dashed = the true FLOPs per token)",5.8,GREY,700)
save("dsk-mscale",240,108,b)

# dsk-alloc：数据越好，越该把算力花在模型上
b=T(120,12,"share of new compute that goes to model size (a)",7.2,GREY,700)
rows=[("early data",0.450,GREY),("Chinchilla",0.49,BLUE),("current data",0.524,JADE),("OWT2 (ours)",0.578,JADE),("OWT2 (OpenAI)",0.73,RED)]
for i,(l,v,c) in enumerate(rows):
    y=24+i*15
    b+=T(70,y+8,l,5.6,c,700,"end")+box(76,y,(v-0.3)*300,9,PAPER if c==GREY else ("#e4e1d8" if c==GREY else (JADE2 if c==JADE else (BLUE2 if c==BLUE else RED2))),c,1.5,.8)+T(80+(v-0.3)*300,y+7.5,f"{v}",5.4,c,700,"start")
b+=T(120,104,"same OpenWebText2, two answers: method matters too",5.8,INK,700)
save("dsk-alloc",240,110,b)

# dsk-sft：150 万条对齐数据
b=T(120,12,"1.5M alignment examples",7.5,GREY,700)
segs=[("general 31.2%",31.2,BLUE,BLUE2),("math 46.6%",46.6,GOLD,GOLD2),("code 22.2%",22.2,JADE,JADE2)]
x=16
for l,v,s,f in segs:
    w=v*1.6; b+=box(x,30,w,16,f,s,1,.8)+T(x+w/2,58,l,5.4,s,700); x+=w
b+=box(x+4,30,200-(x+4)+16 if x<210 else 20,16,RED2,RED,1,.8)
b+=T(120,24,"helpful 1.2M",5.6,INK,700)+T(206,58,"safety 0.3M",5.4,RED,700)
b+=T(120,78,"math is almost half of the helpful data",6,INK,700)
b+=T(120,92,"→ more math SFT, more endless repetition (7B)",5.8,GOLD,700)
save("dsk-sft",240,100,b)

# dsk-mc：加选择题数据只涨选择题
b=T(120,12,"add 20M multiple-choice questions to SFT (7B Chat)",7,GREY,700)
data=[("MMLU",49.4,60.9),("C-Eval",47.0,71.3),("CMMLU",49.7,73.8),("TriviaQA",57.9,57.9),("ChineseQA",75.0,74.4)]
for i,(l,a,m) in enumerate(data):
    x=22+i*42
    b+=box(x,86-a*0.7,14,a*0.7,"#e4e1d8",GREY,1,.6)+box(x+16,86-m*0.7,14,m*0.7,JADE2 if i<3 else GOLD2,JADE if i<3 else GOLD,1,.6)
    b+=T(x+15,95,l,5,INK,700)+T(x+23,83-m*0.7,f"{m}",4.8,JADE if i<3 else GOLD,700)
b+=T(70,104,"multiple-choice: up",5.4,JADE,700)+T(170,104,"open answers: flat",5.4,GOLD,700)
save("dsk-mc",240,110,b)

# dsk-sysprompt：系统提示对大小模型作用相反
b=T(120,12,"MT-Bench with and without a system prompt",7.5,GREY,700)
rows=[("7B Chat",7.15,7.11),("67B Chat",8.35,8.58)]
for i,(l,a,m) in enumerate(rows):
    y=30+i*32
    b+=T(52,y+12,l,6,INK,700,"end")
    b+=box(58,y,(a-6.5)*55,10,"#e4e1d8",GREY,1,.6)+box(58,y+12,(m-6.5)*55,10,JADE2 if m>a else RED2,JADE if m>a else RED,1,.6)
    b+=T(62+(a-6.5)*55,y+8,f"{a}",5.2,GREY,700,"start")+T(62+(m-6.5)*55,y+20,f"{m} with prompt",5.2,JADE if m>a else RED,700,"start")
b+=T(120,98,"small model slips, big model gains",6.2,INK,700)
save("dsk-sysprompt",240,104,b)

# dsk-split：优势几乎全在数学和代码
b=T(120,12,"67B minus Llama 2 70B, by benchmark",7.5,GREY,700)
rows=[("HumanEval",14.0),("MBPP",11.8),("BBH",5.8),("MATH",5.2),("GSM8K",5.0),("MMLU",2.3),("TriviaQA",-0.6),("DROP",-1.3),("RACE-High",-3.6)]
z=96
for i,(l,v) in enumerate(rows):
    y=20+i*9.2
    c=JADE if v>0 else RED
    b+=T(52,y+6,l,5,INK,700,"end")
    x=z if v>0 else z+v*5
    b+=box(x,y,abs(v)*5,6.5,JADE2 if v>0 else RED2,c,1,.6)
    b+=T(z+v*5+3,y+5.6,f"{v:+.1f}",4.8,c,700,"start") if v>0 else T(z+3,y+5.6,f"{v:+.1f}",4.8,c,700,"start")
b+=line(f"M{z} 18 V104",INK,.8,op=.5)
b+=T(170,96,"other English tasks:",5,GREY,700)+T(170,104,"about even",5,GREY,700)
save("dsk-split",240,110,b)
print("ok")
