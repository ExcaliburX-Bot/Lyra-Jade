import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

def robot(x,y,s=1.0,col=BLUE2):
    return box(x-12*s,y-10*s,24*s,20*s,col,INK,5,1.3)+circ(x-5*s,y-2*s,2.2*s,INK,INK,0)+circ(x+5*s,y-2*s,2.2*s,INK,INK,0)+line(f"M{x-8*s} {y+12*s} H{x+8*s}",INK,1.6)

# cp-robot：五个小格，每格一个“闯祸”图标编号
labels=["side effect","reward hack","oversight","exploration","shift"]
cols=[RED2,GOLD2,BLUE2,JADE2,WARM]
b=""
for i,(lab,c) in enumerate(zip(labels,cols)):
    x=14+(i%3)*74; y=10+(i//3)*56
    b+=box(x,y,66,48,c,INK,6,1.2)+T(x+12,y+16,str(i+1),12,INK,700)+robot(x+42,y+20,0.8,PAPER)+T(x+33,y+42,lab,8,INK,700)
save("cp-robot",240,122,b)

# cp-vase：两条路线，直线撞花瓶，绕行避开
b=box(14,44,26,26,GOLD2,INK,3,1.3)+T(27,61,"box",8)
b+=box(200,44,26,26,PAPER,INK,3,1.3,"4 3")+T(213,61,"goal",8)
b+=f"<path d='M112 54 q-8 -2 -6 -18 h12 q2 16 -6 18 z' fill='{BLUE}' stroke='{INK}' stroke-width='1.2'/>"
b+=T(112,80,"vase",9,BLUE,700)
b+=line("M42 44 L196 44",RED,2,"5 4",arrow=True)+T(156,38,"A: −vase",9,RED,700)
b+=line("M42 66 C90 108 140 108 196 68",JADE,2.2,arrow=True)+T(118,110,"B: detour",9,JADE,700)
save("cp-vase",240,118,b)

# cp-bits：一个按钮（1 bit）vs 一张记满动作的纸（很多 bit）
b=circ(56,48,22,RED,INK,1.6)+T(56,52,"OFF",10,PAPER)+T(56,90,"1 bit",11,RED,700)+T(56,104,"huge impact",8,INK,600)
b+=box(150,20,64,56,PAPER,INK,4,1.3)
for k in range(6): b+=line(f"M158 {30+k*8} H{206-(k%3)*8}",GREY,1.4)
b+=T(182,90,"many bits",11,JADE,700)+T(182,104,"tiny impact",8,INK,600)
save("cp-bits",240,112,b)

# cp-hack：机器人闭眼，屏幕显示 0 垃圾，但地上有垃圾
b=box(26,28,40,32,BLUE2,INK,6,1.4)+line("M34 42 h8",INK,2)+line("M50 42 h8",INK,2)+line("M34 52 h24",INK,1.4)
b+=box(150,14,70,40,PAPER,INK,5,1.3)+T(185,32,"dirt seen",8,INK,600)+T(185,47,"0",14,JADE,700)
b+=line("M70 40 H144",INK,1.2,"4 3",arrow=True)
for x,y in ((40,88),(90,94),(140,86),(190,92)): b+=circ(x,y,5,GOLD,INK,1)
b+=line("M20 100 H224",INK,1,op=.4)
save("cp-hack",240,110,b)

# cp-oversight：很多作业，只抽查少数几份
b=""
for i in range(10):
    x=14+i*21; chk = i == 6
    b+=box(x,30,17,24,JADE2 if chk else PAPER,INK if chk else GREY,2,1.4 if chk else 1)
    if chk: b+=T(x+8.5,70,"✓",12,JADE,700)
b+=T(120,96,"true reward on 10%",10,INK,700)
save("cp-oversight",240,108,b)

# cp-tiger：左边书（安全），右边“老虎”（危险）
b=box(30,30,52,40,BLUE2,INK,3,1.4)+line("M56 30 V70",INK,1.2)+T(56,88,"book",10,JADE,700)+T(56,104,"✓ safe",9,JADE,700)
b+=circ(180,50,22,GOLD,INK,1.6)
for dx in (-8,0,8): b+=line(f"M{180+dx} 32 v10",INK,2)
b+=circ(172,46,2.5,INK,INK,0)+circ(188,46,2.5,INK,INK,0)+line("M174 58 q6 4 12 0",INK,1.4)
b+=T(180,88,"tiger",10,RED,700)+T(180,104,"✗ risky",9,RED,700)
save("cp-tiger",240,112,b)

# cp-shift：训练分布和测试分布两个钟形曲线；偏移后置信度仍很高
x0,y0=20,90
def bell(mu,sd,col,dash=None):
    pts=" ".join(f"{x0+t:.1f},{y0-60*math.exp(-((t-mu)/sd)**2/2):.1f}" for t in range(0,201,4))
    return f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-width='2.4'{' stroke-dasharray=\"'+dash+'\"' if dash else ''}/>"
b=line(f"M{x0} {y0} H222",INK,1.2)+bell(60,22,JADE)+bell(140,22,RED,"6 4")
b+=T(x0+60,y0+14,"train p0",9,JADE,700)+T(x0+140,y0+14,"deploy p*",9,RED,700)
b+=box(150,8,74,20,RED2,INK,4,1.1)+T(187,22,"99% sure ✗",9,RED,700)
save("cp-shift",240,110,b)
print("ok")
