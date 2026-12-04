import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# sum-rm：两份摘要上擂台，裁判打分，σ(分差)
b=box(14,22,70,40,GOLD2,INK,6,1.6)+T(49,40,"summary A",9,INK)+T(49,55,"r = 1.2",10,JADE)
b+=box(156,22,70,40,BLUE2,INK,6,1.6)+T(191,40,"summary B",9,INK)+T(191,55,"r = 0.4",10,BLUE)
b+=T(120,46,"vs",13,GREY)
b+=line("M49 66 C49 86 110 86 112 92",INK,1.4,arrow=True)+line("M191 66 C191 86 130 86 128 92",INK,1.4,arrow=True)
b+=box(78,94,84,26,JADE2,INK,8,1.4)+T(120,111,"σ(1.2 − 0.4)",10,JADE)
b+=person(214,98,0.5)+T(196,124,"A≻B",9,INK,700,"end")
save("sum-rm",240,130,b)

# sum-kite：风筝（RL 策略）用线拴在 SFT 上，风（奖励）往右上吹
b=box(14,86,50,26,JADE2,INK,6,1.4)+T(39,103,"SFT",10,JADE)
b+=f"<path d='M174 18 l18 14 l-12 22 l-18 -12 z' fill='{GOLD}' stroke='{INK}' stroke-width='1.4'/>"
b+=T(186,72,"RL",10,INK)
b+=line("M64 96 C110 90 140 70 166 46",RED,1.6,"4 3")+T(116,100,"β·KL",10,RED,700)
for y in (24,40,56): b+=line(f"M92 {y} H130",BLUE,1.4,arrow=True)
b+=T(110,16,"reward",9,BLUE,700)
save("sum-kite",240,122,b)

# sum-fig1：横线 50%，监督模型在下，人类反馈模型在上（示意）
x0,y0,W,H=26,100,190,84
def py(p): return y0-H*(p-0.15)/0.6
xs=[x0+10,x0+70,x0+130,x0+180]
b=line(f"M{x0} {y0} H{x0+W}",INK,1.2)+line(f"M{x0} {py(0.5)} H{x0+W}",INK,1.4,"5 4")+T(x0+W,py(0.5)-4,"50% = human TL;DR",9,INK,700,"end")
sl=[0.39,0.40,0.42,0.43]
b+=f"<polyline points='{' '.join(f'{x},{py(v):.1f}' for x,v in zip(xs,sl))}' fill='none' stroke='{BLUE}' stroke-width='2.4'/>"
hf=[(xs[0],0.61),(xs[2],0.70)]
b+=f"<polyline points='{' '.join(f'{x},{py(v):.1f}' for x,v in hf)}' fill='none' stroke='{JADE}' stroke-width='2.6'/>"
for x,v in hf: b+=circ(x,py(v),3.5,JADE,INK,1)
for x,v in zip(xs,sl): b+=circ(x,py(v),3,BLUE,INK,1)
b+=T(xs[0],y0+13,"1.3B",9,INK,600)+T(xs[1],y0+13,"2.7B",9,INK,600)+T(xs[2],y0+13,"6.7B",9,INK,600)+T(xs[3],y0+13,"12.9B",9,INK,600)
b+=T(xs[1]+6,py(0.66)-6,"RLHF",10,JADE,700)+T(xs[1]+4,py(0.40)+16,"SFT",10,BLUE,700)
save("sum-fig1",240,118,b)

# sum-goodhart：奖励模型预测一路上升，真实偏好先升后降
x0,y0,W,H=24,96,196,76
b=line(f"M{x0} {y0} H{x0+W+4}",INK,1.2,arrow=True)+line(f"M{x0} {y0} V{y0-H-6}",INK,1.2,arrow=True)
rm=" ".join(f"{x0+W*t/40:.1f},{y0-H*(0.3+0.7*(1-math.exp(-t/14))):.1f}" for t in range(41))
real=" ".join(f"{x0+W*t/40:.1f},{y0-H*max(0.04,0.25+0.25*math.sin(math.pi*min(t,28)/28*0.9)-0.02*max(0,t-22)):.1f}" for t in range(41))
b+=f"<polyline points='{rm}' fill='none' stroke='{GOLD}' stroke-width='2.2' stroke-dasharray='6 4'/>"
b+=f"<polyline points='{real}' fill='none' stroke='{JADE}' stroke-width='2.6'/>"
b+=T(x0+W,y0-H*0.62,"RM score",10,GOLD,700,"end")+T(x0+W-70,y0-H*0.55,"human",10,JADE,700,"end")
b+=T(x0+W,y0+14,"optimization →",10,INK,600,"end")
save("sum-goodhart",240,116,b)
print("ok")
