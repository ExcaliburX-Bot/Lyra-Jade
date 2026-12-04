import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# ag-tree
b=T(120,12,"search space ≈ b^d",8,GREY,700)
rows=[("chess  b≈35, d≈80","≈ 10^123",123,BLUE2,BLUE),("Go  b≈250, d≈150","≈ 10^360",360,RED2,RED)]
for i,(l,v,w,f,s) in enumerate(rows):
    y=28+i*26
    b+=T(14,y+10,l,7,s,700,"start")+box(110,y,w*0.32,14,f,s,2,1)+T(110+w*0.32+4 if w<200 else 110+w*0.32-4,y+11,v,7,s,700,"start" if w<200 else "end")
b+=T(120,90,"bar length ∝ number of digits",6.5,GREY,700)
b+=T(120,102,"exhaustive search is hopeless; cut breadth and depth",7,INK,700)
save("ag-tree",240,108,b)

# ag-pipeline
b=T(120,12,"four networks, trained in stages",8,GREY,700)
nodes=[(10,"human games",GREY,"#e4e1d8"),(68,"SL policy pσ",BLUE,BLUE2),(126,"RL policy pρ",GOLD,GOLD2),(184,"value vθ",JADE,JADE2)]
for x,l,s,f in nodes:
    b+=box(x,30,48,24,f,s,3,1)+T(x+24,45,l,6.2,s,700)
for x in (58,116,174):
    b+=line(f"M{x} 42 H{x+8}",GREY,1,arrow=True)
b+=T(92,66,"imitate",6,BLUE,700)+T(150,66,"self-play",6,GOLD,700)+T(208,66,"predict winner",6,JADE,700)
b+=box(72,76,50,18,"#e4e1d8",GREY,3,1)+T(97,88,"rollout pπ",6.5,INK,700)
b+=line("M39 54 L80 76",GREY,0.8,arrow=True)
b+=T(170,90,"pπ: 24% accurate, 2 μs",6.5,INK,700)
save("ag-pipeline",240,100,b)

# ag-mcts
b=T(120,12,"one simulation of AlphaGo's tree search",7.5,GREY,700)
steps=[("select","max Q + u",BLUE,BLUE2),("expand","prior P = pσ",GOLD,GOLD2),("evaluate","vθ and rollout",JADE,JADE2),("backup","update Q, N",RED,RED2)]
for i,(a,c,s,f) in enumerate(steps):
    x=14+i*56
    b+=box(x,30,50,36,f,s,4,1)+T(x+25,45,a,7.5,s,700)+T(x+25,58,c,5.8,s,700)
    if i<3: b+=line(f"M{x+50} 48 H{x+56}",GREY,1,arrow=True)
b+=T(120,86,"after thousands of simulations: play the most-visited move",6.5,INK,700)
save("ag-mcts",240,96,b)

# ag-mix
b=T(120,12,"single-machine variants (Extended Data Table 7)",7.5,GREY,700)
rows=[("value + rollouts (λ=0.5)",2890,JADE),("rollouts only (λ=1)",2416,GOLD),("value net only (λ=0)",2177,BLUE),("policy net, no search",1517,GREY)]
for i,(l,v,c) in enumerate(rows):
    y=24+i*17
    w=(v-1000)*0.05
    f={JADE:JADE2,GOLD:GOLD2,BLUE:BLUE2,GREY:"#e4e1d8"}[c]
    b+=T(14,y+10,l,6.5,c,700,"start")+box(118,y,w,12,f,c,2,1)+T(118+w+4,y+9,str(v),6.5,c,700,"start")
b+=T(120,100,"Elo; axis starts at 1000. Crazy Stone: 1929",6.5,INK,700)
save("ag-mix",240,106,b)

# ag-elo
b=T(120,12,"tournament Elo (5 s per move)",8,GREY,700)
rows=[("distributed AlphaGo",3140,JADE),("AlphaGo (1 machine)",2890,JADE),("Fan Hui (pro 2 dan)",2908,BLUE),("Crazy Stone",1929,GREY),("Zen",1888,GREY),("Pachi",1298,GREY),("GnuGo",431,GREY)]
for i,(l,v,c) in enumerate(rows):
    y=22+i*11.5
    w=v*0.035
    f={JADE:JADE2,BLUE:BLUE2,GREY:"#e4e1d8"}[c]
    b+=T(14,y+8,l,6,c,700,"start")+box(96,y,w,9,f,c,1.5,0.8)+T(96+w+3,y+8,str(v),6,c,700,"start")
b+=T(120,114,"230 Elo ≈ 79% win chance",6.5,INK,700)
save("ag-elo",240,120,b)

# ag-scale
b=T(120,12,"more hardware, diminishing returns (Table 8)",7.5,GREY,700)
pts=[(8,2890),(64,2937),(112,3079),(176,3140),(280,3168)]
X0,Y0=30,88
def px(g): return X0+g*0.68
def py(e): return Y0-(e-2850)*0.18
b+=line(f"M{X0} {Y0} H226",INK,0.8)+line(f"M{X0} {Y0} V24",INK,0.8)
poly=" ".join(f"{px(g):.1f},{py(e):.1f}" for g,e in pts)
b+=f"<polyline points='{poly}' fill='none' stroke='{JADE}' stroke-width='1.6'/>"
for g,e in pts:
    b+=circ(px(g),py(e),2.4,JADE2,JADE,1)+T(px(g),py(e)-5,str(e),5.8,JADE,700)
    b+=T(px(g),Y0+9,str(g),5.8,INK,700)
b+=T(128,104,"GPUs (2 s per move; y = Elo)",6.5,GREY,700)
save("ag-scale",240,108,b)

# ag-overfit
b=T(120,12,"value net: whole games vs one position per game",7.5,GREY,700)
rows=[("KGS games",0.19,0.37,RED),("self-play, 1/game",0.226,0.234,JADE)]
for i,(l,tr,te,c) in enumerate(rows):
    y=28+i*30
    b+=T(14,y+12,l,6.5,c,700,"start")
    b+=box(100,y,tr*280,9,"#e4e1d8",GREY,1.5,0.8)+T(100+tr*280+3,y+8,f"train {tr}",6,GREY,700,"start")
    b+=box(100,y+11,te*280,9,{RED:RED2,JADE:JADE2}[c],c,1.5,0.8)+T(100+te*280+3,y+19,f"test {te}",6,c,700,"start")
b+=T(120,98,"MSE; a big train–test gap means memorized games",6.5,INK,700)
save("ag-overfit",240,104,b)

# ag-slrl
b=T(120,12,"stronger alone ≠ better inside the search",7.5,GREY,700)
b+=box(14,28,100,40,GOLD2,GOLD,4,1)+T(64,42,"RL policy pρ",7,GOLD,700)+T(64,54,"beats pσ in >80%",6,GOLD,700)+T(64,63,"of head-to-head games",6,GOLD,700)
b+=box(126,28,100,40,BLUE2,BLUE,4,1)+T(176,42,"SL policy pσ",7,BLUE,700)+T(176,54,"better as search prior:",6,BLUE,700)+T(176,63,"keeps several good moves",6,BLUE,700)
b+=T(120,86,"but the value net learned from pρ's games works better",6.5,INK,700)
save("ag-slrl",240,94,b)
