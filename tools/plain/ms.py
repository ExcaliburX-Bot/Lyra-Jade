import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# ms-swa
b=T(120,12,"sliding window: each layer looks back W tokens",7.5,GREY,700)
N=10; W=3
for k in range(3):
    y=86-k*24
    b+=T(16,y+4,f"L{k}",6,GREY,700,"start")
    for i in range(N):
        hi=(k==2 and i==9)
        b+=circ(32+i*20,y,5,JADE if hi else PAPER,JADE if hi else INK,1)
for (src,dst,k) in [(7,9,2),(8,9,2),(9,9,2),(5,7,1),(6,7,1),(7,7,1)]:
    y1=86-k*24; y0=y1+24
    b+=line(f"M{32+src*20} {y0-5} L{32+dst*20} {y1+5}",JADE,1)
b+=box(124,92,96,8,JADE2,JADE,2,.6)+T(172,98.5,"reach after 2 layers: 5 tokens",5,JADE,700)
b+=T(120,108,"32 layers × 4,096 window → reach ≈ 131K tokens",6.2,INK,700)
save("ms-swa",240,114,b)

# ms-rolling
b=T(120,12,"rolling buffer: slot = position mod W",7.5,GREY,700)
words=["The","cat","sat","on","the","mat"]
for i,w in enumerate(words):
    b+=box(14+i*36,24,32,14,PAPER if i<2 else BLUE2,GREY if i<2 else BLUE,2,1)+T(30+i*36,34,w,6,GREY if i<2 else BLUE,700)
    b+=T(30+i*36,46,f"{i} mod 4 = {i%4}",4.8,GREY,700)
for s in range(4):
    held=[w for i,w in enumerate(words) if i%4==s][-1]
    b+=box(44+s*40,60,36,18,GOLD2,GOLD,3,1)+T(62+s*40,72,held,6.5,GOLD,700)
    b+=T(62+s*40,88,f"slot {s}",5.6,GOLD,700)
b+=T(120,104,"“the”, “mat” overwrite “The”, “cat”: cache never grows past W",6,INK,700)
save("ms-rolling",240,110,b)

# ms-chunk
b=T(120,12,"pre-fill in chunks: past / cache / current",7.5,GREY,700)
cols=["The","cat","sat","on","the","mat","and","saw","the","dog","go","to"]
rows=[[0,0,0,0,0,1,1,1,1,0,0,0],[0,0,0,0,0,0,1,1,1,1,0,0],[0,0,0,0,0,0,0,1,1,1,1,0],[0,0,0,0,0,0,0,0,1,1,1,1]]
for r,row in enumerate(rows):
    for c,v in enumerate(row):
        col = GREY if c<4 else (BLUE if c<8 else JADE)
        b+=box(26+c*16,24+r*14,14,12,({GREY:"#e4e1d8",BLUE:BLUE2,JADE:JADE2}[col]) if v else PAPER,col,1.5,.6)
b+=T(26+2*16,90,"past (unseen)",6,GREY,700)+T(26+6*16,90,"cache",6,BLUE,700)+T(26+10*16,90,"current chunk",6,JADE,700)
b+=T(120,104,"each chunk = window size; memory stays bounded",6.2,INK,700)
save("ms-chunk",240,110,b)

# ms-kv
b=T(120,12,"KV cache per token (16-bit)",7.5,GREY,700)
rows=[("Llama 2 7B (32 KV heads)",512,RED),("Mistral 7B (8 KV heads)",128,JADE)]
for i,(l,v,c) in enumerate(rows):
    y=28+i*22
    b+=T(14,y-3,l,6.2,c,700,"start")+box(14,y,v*0.38,11,RED2 if c==RED else JADE2,c,2,1)+T(18+v*0.38,y+9,f"{v} KB",6.2,c,700,"start")
b+=T(120,84,"and the window caps it at 4,096 tokens ≈ 512 MB per sequence",6,INK,700)
b+=T(120,98,"→ bigger batches, higher throughput",6.3,JADE,700)
save("ms-kv",240,104,b)

# ms-bars
b=T(120,12,"Mistral 7B vs Llama 2 13B (paper's own re-runs)",7.5,GREY,700)
data=[("MMLU",60.1,55.6),("GSM8K",52.2,34.3),("HumanEval",30.5,18.9),("NQ",28.8,29.0)]
for i,(l,m,ll) in enumerate(data):
    x=22+i*54
    b+=f"<rect x='{x}' y='{82-m}' width='16' height='{m}' fill='{JADE}'/>"+f"<rect x='{x+18}' y='{82-ll}' width='16' height='{ll}' fill='{GREY}'/>"
    b+=T(x+17,92,l,6.2,RED if l=="NQ" else INK,700)+T(x+8,79-m,f"{m}",5.4,JADE,700)+T(x+26,79-ll,f"{ll}",5.4,GREY,700)
b+=line("M16 82 H226",INK,1,op=.4)
b+=T(120,104,"green Mistral 7B · grey Llama 2 13B · NQ is the exception",6,INK,700)
save("ms-bars",240,110,b)

# ms-equiv
b=T(120,12,"“equivalent Llama 2 size” of a 7B model",7.5,GREY,700)
rows=[("reasoning / MMLU","> 3×","21B+",JADE,3.0),("knowledge","1.9×","≈ 13B",GOLD,1.9)]
for i,(l,f,s,c,v) in enumerate(rows):
    y=30+i*26
    b+=T(14,y+10,l,6.5,c,700,"start")+box(96,y,v*26,14,JADE2 if c==JADE else GOLD2,c,2,1)+T(100+v*26,y+10,f"{f} ({s})",6.2,c,700,"start")
b+=T(120,96,"few parameters → can't memorize as many facts",6.3,INK,700)
save("ms-equiv",240,104,b)

# ms-guard
b=T(120,12,"a one-paragraph system prompt as guardrail",7.5,GREY,700)
b+=box(14,24,212,20,GOLD2,GOLD,3,1)+T(120,37,"“Always assist with care, respect, and truth …”",6.2,GOLD,700)
b+=T(64,60,"175 unsafe prompts",6.5,INK,700)+T(176,60,"MT-Bench",6.5,INK,700)
b+=T(64,76,"100% declined",7.5,JADE,700)+T(176,76,"6.84 → 6.58",7.5,RED,700)
b+=T(120,98,"safer, at a small cost in helpfulness",6.3,INK,700)
save("ms-guard",240,104,b)

# ms-moderate
b=T(120,12,"self-reflection: the model as content moderator",7.5,GREY,700)
cats=[("acceptable",JADE,JADE2),("illegal",RED,RED2),("hateful / violent",RED,RED2),("unqualified advice",GOLD,GOLD2)]
b+=box(14,40,52,20,BLUE2,BLUE,3,1)+T(40,53,"prompt",6.5,BLUE,700)
for i,(l,s,f) in enumerate(cats):
    y=22+i*16
    b+=line(f"M66 50 L118 {y+6}",GREY,.8,arrow=True)+box(120,y,92,12,f,s,2,1)+T(166,y+9,l,6,s,700)
b+=T(120,98,"precision 99.4%, recall 95.6% (acceptable = positive)",6,INK,700)
save("ms-moderate",240,104,b)
