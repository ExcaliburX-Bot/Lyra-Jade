import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# hp-critic：两盘菜，评论家指出更好的一盘
def plate(x,y,col):
    return f"<ellipse cx='{x}' cy='{y}' rx='34' ry='12' fill='{PAPER}' stroke='{INK}' stroke-width='1.6'/>"+f"<ellipse cx='{x}' cy='{y-4}' rx='18' ry='8' fill='{col}'/>"
b=plate(56,84,GOLD)+plate(184,84,RED2)
b+=T(56,112,"A",12)+T(184,112,"B",12)
b+=person(120,30,1.0)+line("M110 52 L72 70",JADE,2,arrow=True)
b+=circ(50,56,9,JADE,INK,1.2)+T(50,60,"✓",11,PAPER)
save("hp-critic",240,122,b)

# hp-loop：智能体 → 片段对 → 人 → 奖励模型 → 智能体
b=box(14,20,64,30,BLUE2,INK,8,1.6)+T(46,40,"agent",10,BLUE)
b+=box(162,20,64,30,GOLD2,INK,8,1.6)+T(194,40,"clips",10,INK)
b+=box(162,78,64,30,PAPER,INK,8,1.6)+person(180,93,0.55)+T(204,97,"A≻B",9,INK)
b+=box(14,78,64,30,JADE2,INK,8,1.6)+T(46,98,"r̂",13,JADE)
b+=line("M80 35 H158",INK,1.6,arrow=True)+line("M194 52 V74",INK,1.6,arrow=True)
b+=line("M160 93 H82",INK,1.6,arrow=True)+line("M46 76 V54",JADE,1.8,arrow=True)
save("hp-loop",240,118,b)

# hp-elo：选片段 1 的概率随总分差变化；虚线是加了 10% 乱选的版本（0.05–0.95）
x0,y0,W,H=24,96,196,72
def px(d): return x0+W*(d+6)/12
def py(p): return y0-H*p
pts=" ".join(f"{px(d/10):.1f},{py(1/(1+math.exp(-d/10))):.1f}" for d in range(-60,61,2))
pts2=" ".join(f"{px(d/10):.1f},{py(0.9/(1+math.exp(-d/10))+0.05):.1f}" for d in range(-60,61,2))
b=line(f"M{x0} {y0} H{x0+W+4}",INK,1.2,arrow=True)+line(f"M{px(0)} {y0+4} V{y0-H-8}",INK,1,op=.4)
b+=f"<polyline points='{pts}' fill='none' stroke='{JADE}' stroke-width='2.4'/>"
b+=f"<polyline points='{pts2}' fill='none' stroke='{GOLD}' stroke-width='2' stroke-dasharray='5 3'/>"
b+=line(f"M{x0} {py(1)} H{x0+W}",GREY,1,"2 3")+line(f"M{x0} {py(.95)} H{x0+W}",GOLD,1,"2 3",op=.6)
b+=T(x0+W,y0+14,"Δ reward",10,INK,700,"end")+T(px(0),y0+14,"0",10,INK,600)
b+=T(x0+2,py(1)-4,"1",9,GREY,600,"start")+T(x0+W-2,py(.95)+12,"0.95",9,GOLD,700,"end")
b+=T(x0+2,py(0.5)-6,"P(pick 1)",9,JADE,700,"start")
save("hp-elo",240,118,b)

# hp-ensemble：三位评委对两对片段的判断；意见一致的跳过，分歧大的去问人
def pair(y,votes,ask):
    s=box(14,y,26,20,GOLD2,INK,3,1.2)+T(27,y+14,"A",10)+box(46,y,26,20,BLUE2,INK,3,1.2)+T(59,y+14,"B",10)
    for i,v in enumerate(votes):
        s+=circ(98+i*24,y+10,9,JADE2 if v=="A" else BLUE2,INK,1.2)+T(98+i*24,y+14,v,9)
    if ask: s+=line(f"M168 {y+10} H182",RED,1.8,arrow=True)+person(200,y+2,0.5)
    else: s+=T(196,y+14,"skip",10,GREY,700)
    return s
b=pair(18,["A","A","A"],False)+sep(52)+pair(62,["A","B","B"],True)
save("hp-ensemble",240,96,b)

# hp-pong：两块板之间来回无限反弹，没有得分
b=f"<rect x='22' y='30' width='8' height='44' rx='2' fill='{INK}'/>"+f"<rect x='210' y='30' width='8' height='44' rx='2' fill='{INK}'/>"
b+=line("M34 52 L120 26 L206 52 L120 78 Z",JADE,1.6,"5 4")+circ(120,26,5,GOLD,INK,1)
b+=T(120,104,"0 : 0   ∞",13,RED)
save("hp-pong",240,114,b)
print("ok")
