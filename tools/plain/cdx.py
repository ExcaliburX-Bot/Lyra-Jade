import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# cdx-humaneval：一道题长什么样
b=T(120,12,"one HumanEval problem",7.5,GREY,700)
b+=box(14,22,212,30,BLUE2,BLUE,3,.8)
b+=T(20,31,"def incr_list(l):",5.4,BLUE,700,"start")+T(26,39,"\"\"\"Return list with elements incremented by 1.\"\"\"",4.6,BLUE,700,"start")
b+=T(26,47,"prompt: signature + docstring",4.4,GREY,700,"start")
b+=box(14,56,212,14,GOLD2,GOLD,3,.8)+T(20,65.5,"    return [x + 1 for x in l]      ← model writes the body",5,GOLD,700,"start")
b+=line("M120 72 V78",GREY,.8,arrow=True)
for k in range(8):
    ok=k<8
    b+=box(26+k*24,82,20,10,JADE2,JADE,2,.6)+T(36+k*24,89,"test",4.2,JADE,700)
b+=T(120,102,"164 hand-written problems, about 7.7 unit tests each",5.6,INK,700)
save("cdx-humaneval",240,108,b)

# cdx-passk：pass@k 的意思
b=T(120,12,"pass@k: solved if any of k tries passes",7.2,GREY,700)
for i,(k,res) in enumerate([("k = 1",["x"]),("k = 5",["x","x","ok","x","x"])]):
    y=26+i*24
    b+=T(34,y+8,k,6,INK,700,"end")
    for j,r in enumerate(res):
        good=r=="ok"
        b+=box(42+j*22,y,18,12,JADE2 if good else RED2,JADE if good else RED,2,.7)+T(51+j*22,y+8.5,"✓" if good else "✗",6,JADE if good else RED,700)
    b+=T(170,y+8,"not solved" if i==0 else "solved",6,RED if i==0 else JADE,700,"start")
b+=sep(76)
b+=T(120,88,"paper: draw n = 200 samples, count c correct,",5.2,INK,700)
b+=T(120,97,"then estimate pass@k without bias (no repeats)",5.2,INK,700)
save("cdx-passk",240,104,b)

# cdx-sampling：多抽几次
b=T(120,12,"HumanEval, 12B models (Table 1, Fig. 1)",7,GREY,700)
rows=[("Codex pass@1",28.8,BLUE,BLUE2),("Codex pass@100",72.3,BLUE,BLUE2),("Codex-S pass@1",37.7,JADE,JADE2),("Codex-S, pick by log-prob",44.5,GOLD,GOLD2),("Codex-S pass@100",77.5,JADE,JADE2)]
for i,(l,v,c,f) in enumerate(rows):
    y=22+i*15
    b+=T(84,y+8,l,5,c,700,"end")+box(88,y,v*1.6,10,f,c,2,.7)+T(92+v*1.6,y+8,f"{v}%",5,c,700,"start")
b+=T(120,102,"more tries help a lot; picking one blindly helps less",5.4,INK,700)
save("cdx-sampling",240,108,b)

# cdx-temp：温度和 k
b=T(120,12,"best sampling temperature depends on k",7.2,GREY,700)
b+=box(16,24,98,58,BLUE2,BLUE,4,.8)+T(65,36,"k = 1",6.4,BLUE,700)+T(65,50,"T = 0.2",8,BLUE,700)
b+=T(65,64,"play it safe:",4.8,BLUE,700)+T(65,72,"most likely answer",4.8,BLUE,700)
b+=box(126,24,98,58,GOLD2,GOLD,4,.8)+T(175,36,"k = 100",6.4,GOLD,700)+T(175,50,"T = 0.8",8,GOLD,700)
b+=T(175,64,"spread out:",4.8,GOLD,700)+T(175,72,"diverse attempts",4.8,GOLD,700)
b+=T(120,98,"measured on a 679M Codex model",5.4,INK,700)
save("cdx-temp",240,104,b)

# cdx-scale：模型越大越好
b=T(120,12,"HumanEval pass@1 by model size (Table 1)",7,GREY,700)
X=lambda s:24+(math.log10(s)-7)*58; Y=lambda v:86-v*2.2
cdx=[(12e6,2.0),(25e6,3.21),(42e6,5.06),(85e6,8.22),(300e6,13.17),(679e6,16.22),(2.5e9,21.36),(12e9,28.81)]
b+=line("M"+" L".join(f"{X(s):.1f} {Y(v):.1f}" for s,v in cdx),JADE,1.4)
for s,v in cdx: b+=circ(X(s),Y(v),1.8,JADE,JADE,.4)
b+=T(X(12e9)-2,Y(28.81)-4,"Codex-12B 28.8",5,JADE,700,"end")
for s,v,l in [(125e6,0.75,"Neo 125M"),(1.3e9,4.79,"Neo 1.3B"),(2.7e9,6.41,"Neo 2.7B"),(6e9,11.62,"GPT-J 6B")]:
    b+=circ(X(s),Y(v),1.8,GREY,GREY,.4)
b+=T(X(6e9)+3,Y(11.62)+8,"GPT-Neo / GPT-J",5,GREY,700,"start")
for s,l in [(1e7,"10M"),(1e8,"100M"),(1e9,"1B"),(1e10,"10B")]: b+=T(X(s),98,l,5,GREY,700)
b+=line(f"M{X(1e7)} 90 H{X(2e10)}",INK,.5,op=.5)
save("cdx-scale",240,104,b)

# cdx-space：空白符号
b=T(120,12,"Python indentation, before and after",7.2,GREY,700)
b+=T(18,30,"GPT-3 tokenizer:",5.4,BLUE,700,"start")
for k in range(8): b+=box(80+k*15,22,13,11,BLUE2,BLUE,2,.6)+T(86.5+k*15,30,"␣",5.4,BLUE,700)
b+=T(206,30,"many tokens",4.8,BLUE,700,"start")
b+=T(18,52,"Codex tokenizer:",5.4,JADE,700,"start")
b+=box(80,44,40,11,JADE2,JADE,2,.8)+T(100,52,"8 spaces",5,JADE,700)
b+=T(126,52,"one token",4.8,JADE,700,"start")
b+=T(120,74,"extra tokens for runs of whitespace",5.6,INK,700)
b+=T(120,86,"→ the same code in about 30% fewer tokens",6,JADE,700)
save("cdx-space",240,94,b)

# cdx-supervised：Codex-S 的训练题
b=T(120,12,"where Codex-S training problems come from",7,GREY,700)
b+=box(12,22,90,26,BLUE2,BLUE,3,.8)+T(57,32,"contest &amp; interview",5,BLUE,700)+T(57,41,"sites: 10,000",5.4,BLUE,700)
b+=box(12,54,90,26,GOLD2,GOLD,3,.8)+T(57,64,"traced from CI tests",5,GOLD,700)+T(57,73,"about 40,000",5.4,GOLD,700)
b+=line("M104 35 L130 50",GREY,.8,arrow=True)+line("M104 67 L130 54",GREY,.8,arrow=True)
b+=box(132,38,96,26,JADE2,JADE,3,.8)+T(180,48,"keep if Codex-12B",5,JADE,700)+T(180,57,"solves it in 100 tries",5,JADE,700)
b+=T(120,96,"standalone functions, formatted like HumanEval",5.6,INK,700)
save("cdx-supervised",240,102,b)

# cdx-chain：说明越长越难（示意）
b=T(120,12,"longer chains of steps in the docstring",7,GREY,700)
vals=[100,40,16,6.4,2.6]
for i,v in enumerate(vals):
    h=v*0.6; x=34+i*38
    b+=box(x,84-h,24,h,JADE2 if i==0 else BLUE2,JADE if i==0 else BLUE,2,.7)+T(x+12,94,f"{i+1}",6,INK,700)
b+=T(120,102,"number of chained steps",5.2,GREY,700)
b+=T(150,34,"each extra step: pass rate",5,INK,700)+T(150,42,"falls by about 2–3×",5.4,RED,700)
b+=T(120,22,"illustration — bars only show the trend",4.6,GREY,700)
save("cdx-chain",240,108,b)

# cdx-buggy：喂它有 bug 的代码
b=T(120,12,"same task, different examples in the prompt",7,GREY,700)
b+=box(14,24,100,40,JADE2,JADE,3,.8)+T(64,36,"examples: correct",5.4,JADE,700)+T(64,48,"→ better code",6,JADE,700)
b+=box(126,24,100,40,RED2,RED,3,.8)+T(176,36,"examples: subtly buggy",5.4,RED,700)+T(176,48,"→ worse code",6,RED,700)
b+=T(176,58,"even when told “write correct code”",4.2,RED,700)
b+=T(120,80,"it can write good code, but imitates the prompt",5.6,INK,700)
b+=T(120,92,"the gap grows with model size",5.6,RED,700)
save("cdx-buggy",240,98,b)
print("ok")
