import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
def wb(x,y,t,fill=PAPER,w=30,fs=9): return box(x,y,w,20,fill,INK,4,1.2)+T(x+w/2,y+14,t,fs,INK,600)
# s2s-twostage：一个读，一个写
b=""
for i,t in enumerate(["A","B","C"]): b+=wb(10+i*34,24,t,BLUE2)
b+=line("M112 34 h14",INK,1.6,arrow=True)+box(130,22,24,24,GOLD,INK,5,1.6)+T(142,38,"v",11,PAPER)
b+=line("M158 34 h14",INK,1.6,arrow=True)
for i,t in enumerate(["W","X","Y","Z"]): b+=wb(10+i*34,80,t,JADE2)
b+=line("M142 50 C142 70 100 64 60 76",GOLD,1.6,"4 3",arrow=True)
b+=T(56,64,"",9)
save("s2s-twostage",240,114,b)
# s2s-reverse：倒过来读，开头那对挨得近
def row(y,src,lab):
    s=T(12,y+14,lab,10,INK,700,"start")
    x=64
    for t in src: s+=wb(x,y,t,BLUE2,22); x+=24
    s+=wb(x,y,"·",WARM,14); x+=16
    for t in ["α","β","γ"]: s+=wb(x,y,t,JADE2,22); x+=24
    return s
b=row(18,["a","b","c"],"A")+row(70,["c","b","a"],"B")
b+=line("M75 40 C110 56 140 56 154 40",RED,1.6)+T(116,58,"4",10,RED)
b+=line("M123 92 C132 104 146 104 154 92",JADE,2,)+T(140,112,"2",10,JADE)
save("s2s-reverse",240,120,b)
# s2s-beam：贪心 vs 多留一个候选
b=box(14,52,30,20,PAPER,INK,4,1.3)+T(29,66,"·",12)
cands=[("Le",.4,20,"chat",.5),("La",.3,58,"maison",.9),("Un",.2,96,"livre",.6)]
for t,p,y,t2,p2 in cands:
    c=RED if t=="Le" else (JADE if t=="La" else GREY)
    b+=line(f"M46 62 L76 {y+10}",c,1.6,arrow=True)+wb(80,y,t,PAPER,30)+T(128,y+14,f"{p}",9,c,600)
    if t!="Un": b+=line(f"M142 {y+10} h12",c,1.6,arrow=True)+wb(158,y,t2,PAPER,46,8)+T(222,y+14,f"{p*p2:.2f}",9,c,700)
save("s2s-beam",240,126,b)
# rn-skip：主路学改动，旁路原样抄过去
b=box(92,40,70,36,JADE2,INK,6,1.5)+T(127,62,"F(x)",11)
b+=line("M20 58 H88",INK,2,arrow=True)+T(20,50,"x",11,INK,700,"start")
b+=line("M166 58 H190",INK,2,arrow=True)
b+=circ(198,58,9,PAPER,INK,1.6)+T(198,63,"+",13)
b+=line("M54 58 C54 16 198 16 198 46",GOLD,2.2,arrow=True)+T(126,22,"x",11,GOLD)
b+=line("M208 58 H228",INK,2,arrow=True)+T(198,90,"F(x) + x",10,INK,600)
save("rn-skip",240,104,b)
# rn-bottleneck：先压窄，再撑宽
b=""
specs=[(256,"1×1"),(64,"3×3"),(256,"1×1")]
xs=[30,104,178]
for (w,k),x in zip(specs,xs):
    h=w/256*80
    b+=f"<rect x='{x}' y='{60-h/2}' width='34' height='{h}' rx='4' fill='{JADE2}' stroke='{INK}' stroke-width='1.4'/>"+T(x+17,112,k,10,INK,600)
b+=line("M66 60 h34",INK,1.6,arrow=True)+line("M140 60 h34",INK,1.6,arrow=True)
b+=T(47,16,"256",10,INK,600)+T(121,16,"64",10,JADE)+T(195,16,"256",10,INK,600)
save("rn-bottleneck",240,122,b)
# bpe-merge：最常见的一对先粘起来
def chips(y,parts,hl=None):
    s="";x=14
    for i,p in enumerate(parts):
        w=10+len(p)*8; c=GOLD2 if (hl and i in hl) else PAPER
        s+=box(x,y,w,20,c,INK,4,1.2)+T(x+w/2,y+14,p,10,INK,600); x+=w+3
    return s
b=chips(14,["n","e","w","e","s","t"],{3,4})
b+=line("M120 40 v10",INK,1.4,arrow=True)
b+=chips(54,["n","e","w","es","t"],{3,4})
b+=line("M120 80 v10",INK,1.4,arrow=True)
b+=chips(94,["n","e","w","est"])
save("bpe-merge",240,124,b)
# t5-text：所有任务都是文字进、文字出
b=""
ins=["translate: …","summarize: …","cola: …"]
outs=["Das ist gut.","short text","acceptable"]
for i,(a,o) in enumerate(zip(ins,outs)):
    y=14+i*32
    b+=box(10,y,82,22,BLUE2,INK,4,1.2)+T(51,y+15,a,9,INK,600)
    b+=line(f"M94 {y+11} L108 60",GREY,1.2)
    b+=line(f"M146 60 L158 {y+11}",GREY,1.2,arrow=True)
    b+=box(160,y,72,22,JADE2,INK,4,1.2)+T(196,y+15,o,9,INK,600)
b+=box(108,46,38,28,GOLD,INK,6,1.5)+T(127,64,"T5",11,PAPER)
save("t5-text",240,112,b)
# t5-span：挖掉几段，用哨兵标记，只写出被挖的部分
b=T(12,20,"in",10,INK,700,"start")
x=34
for t,c in [("Thank you",PAPER),("&lt;X&gt;",GOLD2),("me to your party",PAPER),("&lt;Y&gt;",GOLD2),("week .",PAPER)]:
    w=10+len(t.replace('&lt;','<').replace('&gt;','>'))*4.5; b+=box(x,8,w,20,c,INK,4,1.2)+T(x+w/2,22,t,8,INK,600); x+=w+2
b+=T(12,64,"out",10,INK,700,"start")
x=34
for t,c in [("&lt;X&gt;",GOLD2),("for inviting",JADE2),("&lt;Y&gt;",GOLD2),("last",JADE2),("&lt;Z&gt;",GOLD2)]:
    w=10+len(t.replace('&lt;','<').replace('&gt;','>'))*4.5; b+=box(x,52,w,20,c,INK,4,1.2)+T(x+w/2,66,t,8,INK,600); x+=w+2
save("t5-span",240,84,b)
# t5-masks：三种“能看哪里”
def mask(x,kind,lab):
    s="";n=5;c=12
    for i in range(n):
        for j in range(n):
            vis = True if kind=="full" else (j<=i if kind=="causal" else (j<=i or j<2))
            s+=f"<rect x='{x+j*c}' y='{20+i*c}' width='{c-1}' height='{c-1}' fill='{JADE if vis else PAPER}' opacity='{.85 if vis else 1}' stroke='{INK}' stroke-opacity='.15'/>"
    return s+T(x+30,100,lab,9,INK,600)
b=mask(16,"full","enc-dec")+mask(92,"causal","LM")+mask(168,"prefix","prefix LM")
save("t5-masks",240,112,b)
# gpt2-tldr：文章后面加一句 TL;DR:
b=box(14,12,140,62,PAPER,INK,5,1.4)
for k in range(5): b+=line(f"M22 {24+k*10} h{120-(k%2)*20}",INK,1.4,op=.5)
b+=box(14,80,52,20,GOLD2,GOLD,4,1.6)+T(40,94,"TL;DR:",9,INK,700)
b+=line("M72 90 h20",INK,1.6,arrow=True)+box(98,80,128,20,JADE2,INK,4,1.3)
b+=line("M106 90 h80",INK,1.4,op=.5)
save("gpt2-tldr",240,112,b)
# gpt3-shots：零样本、单样本、少样本
def card(y,n,lab):
    s=T(12,y+14,lab,10,INK,700,"start")+box(50,y,40,20,BLUE2,INK,4,1.2)+T(70,y+14,"task",8,INK,600)
    x=94
    for k in range(n): s+=box(x,y,26,20,GOLD2,INK,4,1.2)+T(x+13,y+14,"ex",8,INK,600); x+=29
    s+=box(x,y,30,20,PAPER,JADE,4,1.6,"3 2")+T(x+15,y+14,"?",10,JADE)
    return s
b=card(12,0,"0")+card(44,1,"1")+card(76,3,"few")
save("gpt3-shots",240,108,b)
# gpt3-avg：长答案总概率吃亏，按长度平均才公平
b=T(14,22,"A",11,JADE,700,"start")
for k in range(5): b+=box(32+k*30,10,26,18,JADE2,INK,3,1.1)+T(45+k*30,23,"0.8",8,INK,600)
b+=T(14,58,"B",11,RED,700,"start")
for k,p in enumerate(["0.7","0.6"]): b+=box(32+k*30,46,26,18,RED2,INK,3,1.1)+T(45+k*30,59,p,8,INK,600)
b+=T(200,22,"−0.22",10,JADE,700)+T(200,58,"−0.43",10,RED,700)
b+=T(120,92,"avg log p",10,INK,600)
save("gpt3-avg",240,104,b)
print("ok")
