import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# omoe-arch：一个大 FFN 换成 64 个小专家，每次用 8 个
b=T(120,12,"dense FFN vs. 64 small experts, 8 used per token",6.8,GREY,700)
b+=T(48,28,"dense (OLMo-1B)",5.6,BLUE,700)
b+=box(14,34,68,22,BLUE2,BLUE,3,1)+T(48,47,"one FFN, width 8,192",5,BLUE,700)
b+=T(48,70,"every token uses all of it",4.8,INK,700)
b+=T(164,28,"MoE (OLMoE-1B-7B)",5.6,JADE,700)
b+=box(104,34,26,10,GOLD2,GOLD,2,.8)+T(117,41,"router",4.4,GOLD,700)
on={3,9,14,22,35,41,50,61}
for k in range(64):
    i,j=k%16,k//16
    x=136+i*5.6; y=33+j*6
    b+=box(x,y,4.6,5,JADE2 if k in on else "#e4e1d8",JADE if k in on else GREY,1,.5)
b+=line("M131 39 H134",GREY,.8,arrow=True)
b+=T(182,64,"64 experts, width 1,024 each",4.8,JADE,700)
b+=T(182,72,"8 picked per token (green)",4.8,JADE,700)
b+=T(120,90,"same active compute per token, ~5× more parameters stored",5.4,INK,700)
save("omoe-arch",240,98,b)

# omoe-combo：专家越细，组合越多
b=T(120,12,"how many ways to pick experts (one layer)",7,GREY,700)
rows=[("8 pick 1",8,"8"),("8 pick 2",28,"28"),("16 pick 4",1820,"1,820"),("32 pick 4",35960,"35,960"),("64 pick 8",4426165368,"4.4 billion")]
for i,(n,v,s) in enumerate(rows):
    y=24+i*14
    w=math.log10(v)*14
    hi=n=="64 pick 8"
    b+=T(60,y+7,n,5.4,JADE if hi else INK,700,"end")+box(64,y,w,9,JADE2 if hi else BLUE2,JADE if hi else BLUE,1,.6)+T(68+w,y+7,s,5.2,JADE if hi else BLUE,700,"start")
b+=T(120,100,"log scale; 8→32 experts: ~10% better, 32→64: only 1–2%",5,INK,700)
save("omoe-combo",240,106,b)

# omoe-dense：少用三分之二的 token，但只快一倍
b=T(120,12,"MoE vs. dense at the same active size",7.2,GREY,700)
b+=box(12,24,104,62,JADE2,JADE,4,1)+T(64,36,"tokens to reach dense",5.4,JADE,700)+T(64,54,"~3× fewer",10,JADE,700)+T(64,68,"same FLOPs per token",4.8,JADE,700)
b+=box(124,24,104,62,BLUE2,BLUE,4,1)+T(176,36,"tokens / second / GPU",5.4,BLUE,700)
b+=box(136,46,80*23600/37500,8,"#fff",JADE,1,.6)+T(140,52.5,"MoE 23,600",4.6,JADE,700,"start")
b+=box(136,58,80,8,"#fff",BLUE,1,.6)+T(140,64.5,"dense 37,500",4.6,BLUE,700,"start")
b+=T(176,78,"so wall-clock: ~2× faster",5,BLUE,700)
b+=T(120,98,"storing 7B parameters slows each step",5.4,INK,700)
save("omoe-dense",240,104,b)

# omoe-shared：共享专家让组合少了近九成
b=T(120,12,"a shared expert cuts the menu",7.2,GREY,700)
b+=box(12,24,104,54,JADE2,JADE,4,1)+T(64,36,"32 routed, pick 4",5.6,JADE,700)+T(64,54,"35,960",10,JADE,700)+T(64,68,"combinations",5,JADE,700)
b+=box(124,24,104,54,RED2,RED,4,1)+T(176,36,"1 shared + 31 routed, pick 3",5.2,RED,700)+T(176,54,"4,495",10,RED,700)+T(176,68,"combinations",5,RED,700)
b+=T(120,92,"same compute; the shared version did slightly worse",5.4,INK,700)
save("omoe-shared",240,100,b)

# omoe-upcycle：从头训练 500B token 就追上
b=T(120,12,"upcycling a dense model vs. training from scratch",6.8,GREY,700)
b+=line("M20 70 H220",INK,1)
b+=box(20,58,120,12,BLUE2,BLUE,1,.6)+T(80,66,"dense OLMo-1B: 2T tokens",4.8,BLUE,700)
b+=box(140,58,30,12,GOLD2,GOLD,1,.6)+T(155,66,"+ MoE",4.6,GOLD,700)
b+=box(20,76,30,10,JADE2,JADE,1,.6)+T(35,83,"scratch",4.4,JADE,700)
b+=T(52,83,"catches up after 500B (25% of 2T)",4.8,JADE,700,"start")
b+=T(120,32,"earlier report (Komatsuzaki): advantage lasts to 120%",5,GREY,700)
b+=T(120,42,"here: from-scratch ahead from ~600B tokens",5,JADE,700)
b+=T(120,98,"and upcycling locks in the dense model's settings",5,INK,700)
save("omoe-upcycle",240,104,b)

# omoe-lbl：没有负载均衡，大部分专家闲置
b=T(120,12,"first MoE layer, share of tokens per expert",6.8,GREY,700)
b+=T(64,26,"no load balancing",5.6,RED,700)+T(176,26,"with load balancing",5.6,JADE,700)
nol=[2,40,1,1,1,55,0,0]; yes=[12,13,12,13,12,13,12,13]
for k in range(8):
    b+=box(18+k*11,84-nol[k]*0.9,9,nol[k]*0.9+0.4,RED2,RED,1,.5)
    b+=box(130+k*11,84-yes[k]*0.9,9,yes[k]*0.9+0.4,JADE2,JADE,1,.5)
b+=line("M16 84 H108",INK,.8)+line("M128 84 H220",INK,.8)
b+=T(64,92,"2 experts take almost all tokens",4.8,RED,700)+T(176,92,"8 experts share evenly",4.8,JADE,700)
b+=T(120,102,"sketch of the paper's Figure 10 (8-expert test model)",4.6,GREY,700)
save("omoe-lbl",240,106,b)

# omoe-mmlu：MMLU 与激活参数
b=T(120,12,"MMLU after pre-training vs. active parameters",6.8,GREY,700)
pts=[("OLMoE-1B-7B",1.3,54.1,JADE),("DCLM-1B",1.4,48.5,BLUE),("Llama3.2-1B",1.2,38.2,BLUE),("OLMo-1B",1.3,32.1,BLUE),("Qwen1.5-3B-14B",2.7,62.4,GOLD),("JetMoE-2B-9B",2.2,49.1,GOLD),("Llama2-7B",6.7,46.2,GREY),("OLMo-7B",6.9,54.9,GREY),("Llama3.1-8B",8.0,66.9,GREY)]
X=lambda a:30+a*24; Y=lambda m:92-(m-30)*1.8
b+=line("M28 92 H230",INK,.8)+line("M28 92 V22",INK,.8)
for a in (1,2,4,6,8): b+=T(X(a),99,f"{a}B",4.4,GREY,700)
for m in (30,40,50,60): b+=T(25,Y(m)+1.5,str(m),4.2,GREY,700,"end")
for n,a,m,c in pts:
    b+=circ(X(a),Y(m),2.2,"#fff",c,.9)
    left=a>5 or n=="DCLM-1B"
    b+=T(X(a)+(-4 if left else 4),Y(m)+1.6,n,4.2,c,700,"end" if left else "start")
b+=T(130,105,"active parameters (cost per token)",4.6,INK,700)
save("omoe-mmlu",240,108,b)

# omoe-sat：路由很早就定型
b=T(120,12,"router saturation: share of top-8 picks already final",6.4,GREY,700)
b+=line("M30 86 H220",INK,.8)+line("M30 86 V22",INK,.8)
for v in (20,40,60,80):
    y=86-v*0.75; b+=T(27,y+1.5,f"{v}",4.2,GREY,700,"end")+line(f"M30 {y} H220",INK,.4,"2 3",op=.3)
xs=[("1",40),("10",95),("20",150),("40",205)]
ys=[60,70,75,80]
pp=""
for (l,x),v in zip(xs,ys):
    b+=T(x,94,l+"%",4.6,GREY,700); pp+=f"{x},{86-v*0.75} "
b+=f"<polyline points='{pp}' fill='none' stroke='{JADE}' stroke-width='1.4'/>"
for (l,x),v in zip(xs,ys): b+=circ(x,86-v*0.75,2,JADE2,JADE,.8)
b+=line(f"M30 {86-12.5*0.75} H220",RED,.8,"3 2")+T(218,86-12.5*0.75-2,"random: 12.5",4.4,RED,700,"end")
b+=T(125,103,"progress through pre-training (best layers, approx.)",4.6,INK,700)
save("omoe-sat",240,106,b)

# omoe-domain：OLMoE 专家分工明显，Mixtral 接近平均
b=T(120,12,"layer 0: share of arXiv tokens sent to each expert",6.4,GREY,700)
b+=T(64,26,"OLMoE (64 experts, pick 8)",5,JADE,700)+T(176,26,"Mixtral (8 experts, pick 2)",5,BLUE,700)
olm=[98,40,5,30,8,2,22,3,15,1,6,26,4,2,9,3]
for k,v in enumerate(olm):
    b+=box(14+k*6,84-v*0.55,4.6,v*0.55+0.4,JADE2,JADE,.6,.4)
mix=[27,24,26,23,25,28,22,25]
for k,v in enumerate(mix):
    b+=box(134+k*11,84-v*0.55,9,v*0.55+0.4,BLUE2,BLUE,1,.5)
b+=line(f"M12 {84-12.5*0.55} H112",RED,.7,"3 2")+line(f"M132 {84-25*0.55} H222",RED,.7,"3 2")
b+=line("M12 84 H112",INK,.8)+line("M132 84 H222",INK,.8)
b+=T(64,93,"one expert ≈ all arXiv; most far below",4.6,JADE,700)+T(176,93,"every expert near uniform",4.6,BLUE,700)
b+=T(120,103,"sketch of Figure 22; dashed = random routing; first 16 of 64 shown",4.4,GREY,700)
save("omoe-domain",240,106,b)
print("ok")
