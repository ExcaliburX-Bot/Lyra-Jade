import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# az-loop
b=T(120,12,"one network, one loop: play, learn, play again",7.5,GREY,700)
nodes=[(96,24,"network fθ",JADE,JADE2),(176,52,"MCTS self-play",BLUE,BLUE2),(96,80,"(s, π, z) data",GOLD,GOLD2),(16,52,"gradient step",RED,RED2)]
for x,y,l,s,f in nodes:
    b+=box(x,y,52,18,f,s,4,1)+T(x+26,y+12,l,6.2,s,700)
b+=line("M148 34 L176 54",GREY,1,arrow=True)+line("M190 70 L148 86",GREY,1,arrow=True)
b+=line("M96 88 L66 70",GREY,1,arrow=True)+line("M50 52 L96 36",GREY,1,arrow=True)
b+=T(214,44,"800 sims/move",5.8,BLUE,700)
b+=T(120,108,"no best-player gate: always the latest weights",6.5,INK,700)
save("az-loop",240,114,b)

# az-diff
b=T(120,12,"what each generation dropped",8,GREY,700)
rows=[("human games",1,0,0),("hand-made Go features",1,0,0),("rollouts",1,0,0),("8-fold symmetry",1,1,0),("best-player gate",0,1,0),("per-game tuning",0,1,0)]
b+=T(130,26,"AlphaGo",6.2,INK,700)+T(170,26,"AG Zero",6.2,INK,700)+T(210,26,"AlphaZero",6.2,INK,700)
for i,(l,a,z,az) in enumerate(rows):
    y=34+i*11
    b+=T(14,y+7,l,6.2,INK,700,"start")
    for j,v in enumerate((a,z,az)):
        x=130+j*40
        b+=circ(x,y+4,3.2,JADE2 if v else "#e4e1d8",JADE if v else GREY,0.8)
b+=T(120,108,"filled = uses it",6.2,GREY,700)
save("az-diff",240,114,b)

# az-time
b=T(120,12,"hours of training (700k steps)",8,GREY,700)
rows=[("chess",4,9,"beat Stockfish"),("shogi",1.9,12,"beat Elmo"),("Go",8,34,"beat AlphaGo Lee")]
k=4.3
for i,(l,t1,t2,lab) in enumerate(rows):
    y=26+i*22
    b+=T(14,y+10,l,7,INK,700,"start")+box(50,y,t2*k,13,"#e4e1d8",GREY,2,0.8)+box(50,y,t1*k,13,JADE2,JADE,2,1)
    b+=T(50+t2*k+4,y+10,f"{t2} h total",6,GREY,700,"start")
    b+=T(50+t1*k+3,y+21,(f"{lab} in under 2 h" if t1==1.9 else f"{lab} ≈ {t1} h"),5.8,JADE,700,"start")
b+=T(120,104,"green: time to pass the champion program",6.2,INK,700)
save("az-time",240,110,b)

# az-match
b=T(120,12,"100-game matches, from AlphaZero's side",8,GREY,700)
rows=[("chess vs Stockfish",28,72,0),("shogi vs Elmo",90,2,8),("Go vs AG0 3-day",60,0,40)]
for i,(l,w,d,lo) in enumerate(rows):
    y=26+i*22
    b+=T(14,y+10,l,6.5,INK,700,"start")
    x=100
    for v,f,s in ((w,JADE2,JADE),(d,"#e4e1d8",GREY),(lo,RED2,RED)):
        if v:
            b+=box(x,y,v*1.25,13,f,s,1.5,0.8)
            if v>=6: b+=T(x+v*0.625,y+10,str(v),6.2,s,700)
            x+=v*1.25
b+=T(70,100,"win",6.5,JADE,700)+T(120,100,"draw",6.5,GREY,700)+T(170,100,"loss",6.5,RED,700)
save("az-match",240,106,b)

# az-search
b=T(120,12,"positions searched per second (log scale)",7.5,GREY,700)
import math
rows=[("AlphaZero chess",80e3,JADE),("Stockfish",70e6,RED),("AlphaZero shogi",40e3,JADE),("Elmo",35e6,RED)]
for i,(l,v,c) in enumerate(rows):
    y=24+i*17
    w=(math.log10(v)-3)*26
    lab=f"{v/1e3:,.0f}k"
    big=w>100
    b+=T(14,y+10,l,6.5,c,700,"start")+box(90,y,w,12,{JADE:JADE2,RED:RED2}[c],c,2,1)+T(90+w-4 if big else 90+w+4,y+9,lab,6.5,c,700,"end" if big else "start")
b+=T(120,100,"about 875× fewer, chosen more carefully",6.5,INK,700)
save("az-search",240,106,b)

# az-planes
b=T(120,12,"chess input: 8 past positions × 14 planes + 7",7.5,GREY,700)
for t in range(8):
    for j in range(3):
        b+=box(14+t*20+j*2,26+j*2,14,30,BLUE2 if j<2 else GOLD2,BLUE if j<2 else GOLD,1,0.6)
b+=T(90,72,"own pieces 6 · opponent 6 · repetitions 2",6,BLUE,700)
b+=box(186,26,40,30,JADE2,JADE,2,1)+T(206,40,"+7",8,JADE,700)+T(206,50,"rules",5.8,JADE,700)
b+=T(206,72,"colour, castling…",5.8,JADE,700)
b+=T(120,92,"8 × 14 + 7 = 119 planes of 8 × 8",7,INK,700)
save("az-planes",240,100,b)

# az-noise
b=T(120,12,"exploration noise scaled to the number of legal moves",7,GREY,700)
rows=[("chess",0.3,"≈ 35 moves"),("shogi",0.15,"≈ 80 moves"),("Go",0.03,"≈ 250 moves")]
for i,(l,a,m) in enumerate(rows):
    y=30+i*20
    b+=T(14,y+10,l,7,INK,700,"start")+T(60,y+10,f"Dir(α = {a})",7,GOLD,700,"start")+T(150,y+10,m,6.5,GREY,700,"start")
b+=T(120,98,"more legal moves → smaller α → noise spread thinner",6.2,INK,700)
save("az-noise",240,104,b)

# az-openings
b=T(120,12,"12 human openings × 100 games vs Stockfish",7.5,GREY,700)
rows=[("as white",40.3,58.8,0.8),("as black",8.0,88.8,3.2)]
for i,(l,w,d,lo) in enumerate(rows):
    y=30+i*26
    b+=T(14,y+10,l,7,INK,700,"start")
    x=66
    for v,f,s in ((w,JADE2,JADE),(d,"#e4e1d8",GREY),(lo,RED2,RED)):
        b+=box(x,y,v*1.55,13,f,s,1.5,0.8)
        if v>=10: b+=T(x+v*0.775,y+10,f"{v}%",6,s,700)
        x+=v*1.55
b+=T(120,84,"black: 8.0% won, 3.2% lost",6.2,INK,700)+T(120,98,"as black: lost more than won in 3 of 12 openings",6.2,RED,700)
save("az-openings",240,102,b)
