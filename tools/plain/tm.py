import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# tm-locker：5 个人、2 个柜子
b=""
for i in range(2):
    x=70+i*60
    b+=box(x,18,50,70,PAPER,INK,4,1.6)+line(f"M{x} 53 H{x+50}",GREY,1,op=.6)
cols=[JADE,GOLD,BLUE,RED,GREY]
pos=[(84,36),(106,70),(144,36),(166,70),(104,38)]
for (x,y),c in zip(pos,cols): b+=circ(x,y,6,c)
b+=T(120,104,"5 people · 2 lockers",9,INK,700)
b+=T(36,40,"rarely",8,GREY,600)+T(36,52,"come",8,GREY,600)+T(36,64,"together",8,GREY,600)
b+=T(206,40,"share",8,JADE,700)+T(206,52,"the",8,JADE,700)+T(206,64,"space",8,JADE,700)
save("tm-locker",240,112,b)

# tm-antipodal：一根数轴，正向是特征 1，负向是特征 2，ReLU 剪掉负的
b=line("M20 50 H220",INK,1.4,op=.5)+circ(120,50,3,INK)
b+=line("M120 50 H196",JADE,3,arrow=True)+T(196,38,"feature 1",9,JADE,700)
b+=line("M120 50 H44",BLUE,3,arrow=True)+T(44,38,"feature 2",9,BLUE,700)
b+=box(124,64,92,26,JADE2,JADE,4,1.2)+T(170,81,"read ≥ 0 only",8,JADE,700)
b+=box(24,64,92,26,BLUE2,BLUE,4,1.2)+T(70,81,"read ≤ 0 only",8,BLUE,700)
b+=T(120,104,"ReLU cuts the other side",8,INK,600)
save("tm-antipodal",240,112,b)

# tm-thomson：圆上 2、3、5 个点互相推开
def ring(cx,cy,r,k,c):
    s=f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{GREY}' stroke-width='1.2' stroke-dasharray='3 3'/>"
    pts=[(cx+r*math.sin(2*math.pi*j/k),cy-r*math.cos(2*math.pi*j/k)) for j in range(k)]
    for x,y in pts: s+=line(f"M{cx} {cy} L{x:.1f} {y:.1f}",c,1.6)+circ(x,y,4.5,c)
    return s
b=ring(42,48,26,2,JADE)+ring(120,48,26,3,GOLD)+ring(198,48,26,5,BLUE)
b+=T(42,94,"2 → 1/2",9,JADE,700)+T(120,94,"3 → 2/3",9,GOLD,700)+T(198,94,"5 → 2/5",9,BLUE,700)
save("tm-thomson",240,104,b)

# tm-adv：(1, ε, −ε, ε) 的缝
b=""
for i in range(4):
    x=24+i*50
    b+=box(x,24,42,50,PAPER,INK,4,1.5)
b+=T(45,54,"1",14,INK,700)
for i,v in enumerate(["ε","−ε","ε"]):
    x=24+(i+1)*50
    b+=T(x+21,54,v,12,RED,700)
for i in range(3):
    x=66+i*50
    b+=f"<rect x='{x}' y='24' width='8' height='50' fill='{RED2}'/>"
b+=line("M120 100 L120 80",RED,1.6,arrow=True)+T(170,98,"small gaps to push",8,RED,700)
b+=T(45,16,"feature 1",8,INK,600)
save("tm-adv",240,108,b)

# tm-poly：一个神经元连着三个特征
b=box(160,36,58,34,GOLD2,INK,6,1.5)+T(189,57,"neuron",9,INK,700)
fs=[("finance",22,JADE),("hiring",53,BLUE),("front desk",84,RED)]
for name,y,c in fs:
    b+=box(16,y-11,72,22,PAPER,c,4,1.3)+T(52,y+4,name,8,c,700)
    b+=line(f"M88 {y} L158 53",c,1.6)
b+=T(189,88,"one person,",8,GREY,600)+T(189,99,"many jobs",8,GREY,600)
save("tm-poly",240,108,b)
