import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# dq-pipeline
b=T(120,12,"pixels in, one Q-value per joystick action out",7.5,GREY,700)
for i in range(4):
    b+=box(14+i*4,30-i*3,30,30,BLUE2,BLUE,2,0.8)
b+=T(36,74,"4 frames",6.5,BLUE,700)+T(36,84,"84×84",6.5,BLUE,700)
xs=[(70,"conv 32"),(104,"conv 64"),(138,"conv 64"),(172,"fc 512")]
for x,l in xs:
    b+=box(x,32,28,24,JADE2,JADE,3,1)+T(x+14,47,l,5.5,JADE,700)
for x in (60,98,132,166):
    b+=line(f"M{x} 44 H{x+8}",GREY,1,arrow=True)
b+=line("M200 44 H208",GREY,1,arrow=True)
for j,a in enumerate(["left","right","fire"]):
    b+=box(210,24+j*14,24,12,GOLD2,GOLD,2,0.8)+T(222,33+j*14,a,6,GOLD,700)
b+=T(120,98,"one forward pass scores every action at once",7,INK,700)
save("dq-pipeline",240,104,b)

# dq-replay
b=T(120,12,"experience replay: learn from a shuffled pile of the past",7,GREY,700)
for i in range(6):
    b+=box(14+i*13,30+(i%2)*3,12,40,"#e4e1d8" if i<4 else BLUE2,GREY if i<4 else BLUE,2,0.8)
b+=T(54,82,"newest 1M steps",6.5,INK,700)
b+=line("M98 50 H118",GREY,1.2,arrow=True)
for k,(x,y) in enumerate([(124,30),(150,42),(176,28),(202,40)]):
    b+=box(x,y,20,24,GOLD2,GOLD,2,0.8)
b+=T(172,82,"random minibatch of 32",6.5,GOLD,700)
b+=T(120,98,"breaks the frame-to-frame correlation",7,INK,700)
save("dq-replay",240,104,b)

# dq-target
b=T(120,12,"target network: freeze the goalposts for 10,000 updates",7,GREY,700)
b+=box(20,30,80,30,JADE2,JADE,4,1)+T(60,44,"Q (learning)",7,JADE,700)+T(60,54,"updated every step",6,JADE,700)
b+=box(140,30,80,30,BLUE2,BLUE,4,1)+T(180,44,"Q̂ (target)",7,BLUE,700)+T(180,54,"copied every C steps",6,BLUE,700)
b+=line("M100 40 H138",GREY,1,arrow=True)+T(119,36,"copy",6,GREY,700)
b+=line("M138 52 H102",BLUE,1,arrow=True)+T(119,66,"y = r + γ max Q̂",6.5,BLUE,700)
b+=T(120,90,"otherwise each update also moves its own target",6.5,INK,700)
save("dq-target",240,98,b)

# dq-ablation: Breakout
b=T(120,12,"Breakout after 10M steps (Extended Data Table 3)",7.5,GREY,700)
rows=[("replay + target",316.8,JADE),("replay only",240.7,GOLD),("target only",10.2,BLUE),("neither",3.2,RED)]
for i,(l,v,c) in enumerate(rows):
    y=24+i*17
    w=max(v*0.36,2)
    b+=T(14,y+10,l,6.5,c,700,"start")+box(86,y,w,12,{JADE:JADE2,GOLD:GOLD2,BLUE:BLUE2,RED:RED2}[c],c,2,1)+T(86+w+4,y+9,f"{v}",6.5,c,700,"start")
b+=T(120,100,"remove both tricks and the score collapses ~100×",6.5,INK,700)
save("dq-ablation",240,106,b)

# dq-games：49 个游戏的分布
b=T(120,12,"49 games, DQN vs professional human (normalized)",7.5,GREY,700)
segs=[(23,JADE2,JADE,"≥ 100%"),(6,BLUE2,BLUE,"75–100%"),(20,RED2,RED,"below 75%")]
x=14
for n,f,s,l in segs:
    w=n*4.4
    b+=box(x,30,w,22,f,s,2,1)+T(x+w/2,45,str(n),8,s,700)+T(x+w/2,64,l,6.5,s,700)
    x+=w
b+=T(120,84,"29 games at 75% of human or better",7,INK,700)
b+=T(120,98,"Montezuma's Revenge: 0%",7,RED,700)
save("dq-games",240,104,b)

# dq-norm：分母太小
b=T(120,12,"normalized = (DQN − random) / (human − random)",7.5,GREY,700)
b+=T(14,34,"Boxing",7,INK,700,"start")+T(80,34,"(71.8 − 0.1) / (4.3 − 0.1)",6.5,INK,700,"start")+T(226,34,"≈ 1708%",7,RED,700,"end")
b+=T(14,54,"Pong",7,INK,700,"start")+T(80,54,"(18.9 + 20.7) / (9.3 + 20.7)",6.5,INK,700,"start")+T(226,54,"≈ 132%",7,JADE,700,"end")
b+=T(120,78,"a tiny human-minus-random gap inflates the ratio",6.5,INK,700)
b+=T(120,94,"mean over 49 games ≈ 241%, median ≈ 94%",7,GOLD,700)
save("dq-norm",240,100,b)

# dq-horizon：γ=0.99 看多远
b=T(120,12,"γ = 0.99: how far ahead does the agent care?",7.5,GREY,700)
import math
pts=" ".join(f"{20+i*2},{80-50*0.99**(i*4)}" for i in range(101))
b+=f"<polyline points='{pts}' fill='none' stroke='{JADE}' stroke-width='1.6'/>"
b+=line("M20 80 H222",INK,0.8)+line("M20 80 V26",INK,0.8)
x100=20+100/4*2
b+=line(f"M{x100} 28 V80",GOLD,0.8,dash="3 3")+T(x100+3,40,"100 decisions ≈ 6.7 s",6.5,GOLD,700,"start")
b+=T(120,96,"weight of a reward k decisions away: 0.99^k",6.5,INK,700)
save("dq-horizon",240,102,b)

# dq-frames：帧数换算
b=T(120,12,"“50 million frames ≈ 38 days” only works if…",7.5,GREY,700)
b+=box(14,28,100,26,RED2,RED,4,1)+T(64,40,"50M emulator frames",6.5,RED,700)+T(64,50,"÷ 60 Hz ≈ 9.6 days",6.5,RED,700)
b+=box(126,28,100,26,JADE2,JADE,4,1)+T(176,40,"50M agent steps × 4",6.5,JADE,700)+T(176,50,"÷ 60 Hz ≈ 38.6 days",6.5,JADE,700)
b+=T(120,76,"so a “frame” here is one decision (4 emulator frames)",6.5,INK,700)
b+=T(120,92,"the same holds for the 1M replay memory",6.5,GREY,700)
save("dq-frames",240,98,b)
