import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

def tick(x,y,ok,c=JADE):
    return circ(x,y,3.2,JADE2 if ok else "#ece9e1",JADE if ok else GREY,.7)+T(x,y+1.8,"✓" if ok else "–",4.6,JADE if ok else GREY,700)

# olm-open：谁放出了什么
b=T(120,12,"what each release shares",7.5,GREY,700)
cols=["weights","report","data","code","ckpts"]
rows=[("Mixtral 8x7B",[1,1,0,0,0]),("Llama 2",[1,1,0,0,0]),("Pythia / BLOOM",[1,1,1,1,1]),("OLMo",[1,1,1,1,1])]
for j,c in enumerate(cols): b+=T(104+j*28,26,c,5,GREY,700)
for i,(n,v) in enumerate(rows):
    y=38+i*14
    hi=n=="OLMo"
    if hi: b+=box(12,y-7,222,13,JADE2,JADE,3,.6)
    b+=T(84,y+1.6,n,5.4,JADE if hi else INK,700,"end")
    for j,ok in enumerate(v): b+=tick(104+j*28,y,ok)
b+=T(120,100,"OLMo adds training logs, eval code and the data order",5.4,INK,700)
save("olm-open",240,106,b)

# olm-arch：在原始 Transformer 上的五处改动
b=T(120,12,"five changes to the original Transformer",7.5,GREY,700)
items=[("no bias terms","stabler training"),("layer norm without gain","fastest option tried"),("SwiGLU","instead of ReLU"),("RoPE","rotary positions"),("vocab 50,280 → 50,304","multiple of 128")]
for i,(a,c) in enumerate(items):
    y=22+i*16
    b+=box(16,y,10,10,JADE2,JADE,2,.8)+T(21,y+7.4,str(i+1),5.4,JADE,700)
    b+=T(32,y+7.4,a,6,INK,700,"start")+T(224,y+7.4,c,5.2,GREY,700,"end")
save("olm-arch",240,104,b)

# olm-dolma：Dolma 的构成
b=T(120,12,"Dolma: 2.67T tokens, by source",7.5,GREY,700)
src=[("Common Crawl",2180,JADE,JADE2),("GitHub code",342,BLUE,BLUE2),("Reddit",80,GOLD,GOLD2),("Semantic Scholar",57,RED,RED2),("Gutenberg + Wikipedia",8.9,GREY,"#e4e1d8")]
x=14
for n,v,s,f in src:
    w=v/2668*212
    b+=box(x,22,max(w,1.2),14,f,s,1,.6); x+=w
for i,(n,v,s,f) in enumerate(src):
    y=50+i*10
    b+=box(40,y-5,6,6,f,s,1,.6)+T(50,y,n,5.4,s,700,"start")+T(200,y,f"{v:g}B",5.4,s,700,"end")
save("olm-dolma",240,104,b)

# olm-batch：文档首尾相接，再切成 2,048 token 一段
b=T(120,12,"documents joined with EOS, cut into 2,048-token pieces",6.8,GREY,700)
docs=[(14,46,BLUE2,BLUE),(62,30,GOLD2,GOLD),(94,70,JADE2,JADE),(166,24,RED2,RED),(192,34,BLUE2,BLUE)]
for x,w,f,s in docs:
    b+=box(x,26,w,12,f,s,1,.8)+box(x+w-3,26,3,12,INK,INK,0,0)
b+=T(120,48,"▮ = end-of-document token",5,INK,700)
for k in range(4):
    x=14+k*53
    b+=box(x,56,51,12,"none",INK,2,.8)+T(x+25.5,65,"2,048",5,INK,700)
b+=T(120,82,"2,048 pieces per step ≈ 4M tokens",5.8,JADE,700)
b+=T(120,94,"same shuffle every run → batches can be rebuilt",5.4,GREY,700)
save("olm-batch",240,100,b)

# olm-hw：两套硬件，结果几乎一样
b=T(120,12,"same code, two kinds of GPUs",7.5,GREY,700)
b+=box(14,24,100,44,RED2,RED,4,1)+T(64,36,"LUMI (AMD)",6.4,RED,700)+T(64,47,"up to 256 nodes",5.2,RED,700)+T(64,56,"4 × MI250X each",5.2,RED,700)
b+=box(126,24,100,44,BLUE2,BLUE,4,1)+T(176,36,"MosaicML (NVIDIA)",6.4,BLUE,700)+T(176,47,"27 nodes",5.2,BLUE,700)+T(176,56,"8 × A100-40GB each",5.2,BLUE,700)
b+=line("M64 70 L112 84",GREY,1,arrow=True)+line("M176 70 L128 84",GREY,1,arrow=True)
b+=box(84,84,72,14,JADE2,JADE,3,1)+T(120,93.5,"≈ same scores at 2T",5.6,JADE,700)
save("olm-hw",240,104,b)

# olm-lr：学习率怎么走
b=T(120,12,"learning rate over training (7B)",7.5,GREY,700)
X=lambda t:20+t*80; Y=lambda v:84-v*56
pts=[(0,0),(0.0085,1),(2.46,0.1)]
b+=line("M"+" L".join(f"{X(t):.1f} {Y(v):.1f}" for t,v in pts),BLUE,1.4)
b+=line(f"M{X(2.46):.1f} {Y(0.1):.1f} L{X(2.465)+6:.1f} {Y(0):.1f}",RED,1.4)
b+=T(X(0.02)+6,Y(1)-3,"warm-up: 5,000 steps",5,BLUE,700,"start")+T(X(0.8),Y(0.63)+16,"linear decay to 1/10 of peak",5.2,BLUE,700)
b+=T(X(2.46)+4,Y(0.1)-16,"last 1,000 steps",4.8,RED,700,"end")+T(X(2.46)+4,Y(0.1)-9,"→ down to 0",4.8,RED,700,"end")
b+=line(f"M{X(0)} {Y(0)} H{X(2.5)+6}",INK,.6,op=.4)
for t in [0,1,2]: b+=T(X(t),94,f"{t}T",5,GREY,700)
b+=T(X(2.46),94,"2.46T",5,GREY,700)
save("olm-lr",240,100,b)

# olm-core：8 项平均
b=T(120,12,"average of 8 core tasks, zero-shot (7B class)",7.2,GREY,700)
data=[("Llama 2 7B",70.5),("Falcon-7B",70.3),("MPT-7B",69.8),("LLaMA 7B",69.6),("OLMo-7B",69.3),("RPJ-INCITE",66.6),("Pythia 6.9B",63.0)]
for i,(n,v) in enumerate(data):
    y=22+i*11
    hi=n=="OLMo-7B"
    w=(v-60)*14
    b+=T(66,y+6.4,n,5.2,JADE if hi else INK,700,"end")+box(70,y,w,8,JADE2 if hi else "#e4e1d8",JADE if hi else GREY,1,.6)+T(74+w,y+6.4,f"{v}",5,JADE if hi else GREY,700,"start")
b+=T(120,104,"axis starts at 60 · OLMo is 1.2 points behind the top",5.2,INK,700)
save("olm-core",240,108,b)

# olm-adapt：微调前后
b=T(120,12,"OLMo-7B before and after adaptation",7.5,GREY,700)
mets=[("MMLU ↑",[28.3,47.3,46.2]),("AlpacaEval ↑",[0,57.0,69.3]),("ToxiGen ↓",[81.4,14.4,1.7]),("TruthfulQA ↑",[31.6,41.2,52.0])]
cs=[("#e4e1d8",GREY),(BLUE2,BLUE),(JADE2,JADE)]
for i,(n,vs) in enumerate(mets):
    x=18+i*54
    for k,v in enumerate(vs):
        f,s=cs[k]
        if v==0 and i==1 and k==0:
            b+=T(x+k*14+6,82,"–",5,GREY,700); continue
        b+=box(x+k*14,84-v*0.62,12,v*0.62,f,s,1,.6)+T(x+k*14+6,82-v*0.62,f"{v:g}",4.2,s,700)
    b+=T(x+20,94,n,5.2,INK,700)
b+=box(40,99,6,5,"#e4e1d8",GREY,1,.5)+T(49,103.5,"base",4.8,GREY,700,"start")+box(100,99,6,5,BLUE2,BLUE,1,.5)+T(109,103.5,"+SFT",4.8,BLUE,700,"start")+box(150,99,6,5,JADE2,JADE,1,.5)+T(159,103.5,"+SFT+DPO",4.8,JADE,700,"start")
save("olm-adapt",240,108,b)

# olm-co2：两次训练的耗电和排放
b=T(120,12,"two 7B pretraining runs: energy and CO2",7.2,GREY,700)
b+=box(14,24,100,58,RED2,RED,4,1)+T(64,36,"MI250X · Finland",6,RED,700)+T(64,50,"135 MWh",8,RED,700)+T(64,62,"hydro power",5.2,RED,700)+T(64,73,"≈ 0 (or 3.5) t CO2",5.4,RED,700)
b+=box(126,24,100,58,BLUE2,BLUE,4,1)+T(176,36,"A100 · Australia",6,BLUE,700)+T(176,50,"104 MWh",8,BLUE,700)+T(176,62,"grid 0.610 kg/kWh",5.2,BLUE,700)+T(176,73,"≈ 70 t CO2",5.4,BLUE,700)
b+=T(120,96,"same model size, very different footprint",5.8,INK,700)
save("olm-co2",240,102,b)
print("ok")
