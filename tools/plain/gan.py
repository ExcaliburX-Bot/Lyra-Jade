import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# gan-police：造假者 vs 警察
b=person(40,62,1.0)+T(40,102,"counterfeiter (G)",7.5,GOLD,700)
b+=box(66,40,34,20,GOLD2,GOLD,3,1.2)+T(83,54,"¥?",8,INK,700)
b+=line("M104 50 H140",INK,1.3,arrow=True)
b+=person(184,62,1.0)+T(184,102,"police (D)",7.5,BLUE,700)
b+=T(150,30,"real or fake?",7.5,BLUE,700)
b+=T(120,14,"both get better over time",8,GREY,700)
save("gan-police",240,108,b)

# gan-noise：随机数变图片
b=box(10,30,60,40,PAPER,GREY,6,1.2)+T(40,46,"z = random",7.5,INK,700)+T(40,60,"0.3, −1.2, …",7,GREY,600)
b+=line("M72 50 H94",INK,1.2,arrow=True)+box(96,32,48,36,PAPER,GOLD,6,1.4)+T(120,54,"G",10,GOLD,700)
b+=line("M146 50 H168",INK,1.2,arrow=True)+box(170,26,52,48,PAPER,JADE,3,1.4)
for r in range(4):
    for c in range(4): b+=box(174+c*11,30+r*10,9,8,JADE2 if (r*c)%3 else WARM,JADE,1,0.6)
b+=T(120,92,"new seed → new image",7.5,GREY,700)
save("gan-noise",240,98,b)

# gan-minimax：拔河
b=line("M20 50 H220",INK,3)+box(112,42,16,16,RED2,RED,2,1.4)
b+=person(30,58,0.8)+person(210,58,0.8)
b+=T(56,30,"D pulls: V ↑",8,BLUE,700)+T(184,30,"G pulls: V ↓",8,GOLD,700)
b+=line("M100 50 L80 50",BLUE,1.5,arrow=True)+line("M140 50 L160 50",GOLD,1.5,arrow=True)
b+=T(120,98,"balance point = equilibrium",7.5,GREY,700)
save("gan-minimax",240,104,b)

# gan-dstar：从混在一起的球里猜来源
b=T(120,14,"at this x: 3 real, 1 fake",8,GREY,700)
for i in range(3): b+=circ(40+i*22,48,8,BLUE2,BLUE,1.2)
b+=circ(110,48,8,GOLD2,GOLD,1.2)
b+=T(64,72,"real",7.5,BLUE,700)+T(110,72,"fake",7.5,GOLD,700)
b+=T(186,44,"D*(x) = 3/(3+1)",8,INK,700)+T(186,60,"= 0.75",8,JADE,700)
save("gan-dstar",240,88,b)

# gan-jsd：两座山重合
b=T(60,14,"far apart",8,RED,700)+T(180,14,"overlap: JSD = 0",8,JADE,700)
b+=line("M10 80 H110",GREY,1)+line("M130 80 H230",GREY,1)
b+=f"<path d='M14 80 Q 36 20 58 80' fill='{BLUE2}' fill-opacity='0.6' stroke='{BLUE}' stroke-width='1.5'/>"
b+=f"<path d='M62 80 Q 84 30 106 80' fill='{GOLD2}' fill-opacity='0.6' stroke='{GOLD}' stroke-width='1.5'/>"
b+=f"<path d='M140 80 Q 180 20 220 80' fill='{BLUE2}' fill-opacity='0.5' stroke='{BLUE}' stroke-width='1.5'/>"
b+=f"<path d='M140 80 Q 180 20 220 80' fill='{GOLD2}' fill-opacity='0.4' stroke='{GOLD}' stroke-width='1.5' stroke-dasharray='4 3'/>"
b+=T(36,94,"real",7,BLUE,700)+T(84,94,"generated",7,GOLD,700)
b+=line("M120 20 V92",GREY,1,dash="3 3")
save("gan-jsd",240,100,b)

# gan-alt：交替更新
b=T(120,14,"each round",8,GREY,700)
for i,(t,c) in enumerate([("D: k steps",BLUE),("G: 1 step",GOLD),("D: k steps",BLUE),("G: 1 step",GOLD)]):
    x=8+i*58
    b+=box(x,32,52,26,PAPER,c,6,1.4)+T(x+26,49,t,7.5,c,700)
    if i<3: b+=line(f"M{x+52} 45 H{x+58}",INK,1.2,arrow=True)
b+=T(120,80,"paper uses k = 1",7.5,INK,700)
save("gan-alt",240,90,b)

# gan-sat：两种反馈
b=T(60,14,"“not like it at all”",8,RED,700)+T(180,14,"“this part is close”",8,JADE,700)
b+=box(14,26,92,52,PAPER,RED,6,1.3)+T(60,46,"gradient ≈ 1",8,INK,700)+T(60,62,"barely moves",7.5,RED,600)
b+=box(134,26,92,52,PAPER,JADE,6,1.4)+T(180,46,"gradient ≈ 100",8,INK,700)+T(180,62,"clear direction",7.5,JADE,600)
b+=T(120,92,"early training, D(G(z)) ≈ 0.01",7.5,GREY,700)
b+=line("M120 20 V82",GREY,1,dash="3 3")
save("gan-sat",240,98,b)

# gan-collapse：只印一种面额
b=T(60,14,"real data: many kinds",8,BLUE,700)+T(180,14,"collapsed G: one kind",8,RED,700)
for i,c in enumerate([BLUE,JADE,GOLD,RED,GREY,BLUE]):
    x=18+(i%3)*30; y=28+(i//3)*28
    b+=box(x,y,24,20,PAPER,c,3,1.3)
for i in range(6):
    x=138+(i%3)*30; y=28+(i//3)*28
    b+=box(x,y,24,20,PAPER,GOLD,3,1.3)+T(x+12,y+14,"100",6.5,GOLD,700)
b+=line("M120 20 V88",GREY,1,dash="3 3")
save("gan-collapse",240,92,b)
