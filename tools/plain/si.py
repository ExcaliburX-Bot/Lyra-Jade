import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# si-loop：种子 → 任务池 → GPT-3 出题 → 过滤 → 回到任务池（越滚越大）
b=circ(40,58,22,GOLD2,INK,1.6)+T(40,56,"175",11,INK)+T(40,69,"seeds",8,INK,600)
b+=circ(120,58,30,JADE2,INK,1.6)+T(120,56,"pool",11,JADE)+T(120,70,"52K",9,JADE,700)
b+=line("M62 58 H86",INK,1.6,arrow=True)
b+=box(170,14,56,26,BLUE2,INK,6,1.4)+T(198,31,"GPT-3",10,BLUE)
b+=box(170,76,56,26,PAPER,INK,6,1.4)+T(198,93,"filter",10,INK)
b+=line("M146 40 C156 30 160 27 166 27",INK,1.6,arrow=True)
b+=line("M198 42 V72",INK,1.6,arrow=True)
b+=line("M168 89 C156 89 152 84 146 78",JADE,1.8,arrow=True)
b+=line("M198 104 V112",RED,1.4,arrow=True)+T(212,114,"drop",8,RED,700,"start")
save("si-loop",240,124,b)

# si-outfirst：先输入后输出（标签偏向一边） vs 先输出后输入（标签均衡）
def bars2(x,a,bv,lab):
    s=f"<rect x='{x}' y='{78-a}' width='16' height='{a}' rx='2' fill='{JADE}'/>"+f"<rect x='{x+22}' y='{78-bv}' width='16' height='{bv}' rx='2' fill='{RED}'/>"
    s+=line(f"M{x-4} 78 H{x+42}",INK,1,op=.5)+T(x+19,104,lab,9,INK,700)
    return s
b=bars2(30,52,8,"input → label")+bars2(150,30,30,"label → input")
b+=T(38,90,"✓",9,JADE)+T(60,90,"✗",9,RED)+T(158,90,"✓",9,JADE)+T(180,90,"✗",9,RED)
b+=line("M100 50 H136",INK,1.6,arrow=True)
save("si-outfirst",240,112,b)

# si-quality：四个检查项的通过率
items=[("task",92),("input",79),("output",58),("all",54)]
b=""
for i,(n,v) in enumerate(items):
    y=14+i*24
    b+=T(14,y+13,n,10,INK,700,"start")+f"<rect x='64' y='{y}' width='150' height='16' rx='3' fill='{WARM}'/>"
    b+=f"<rect x='64' y='{y}' width='{150*v/100:.0f}' height='16' rx='3' fill='{JADE if v>70 else GOLD}'/>"+T(64+150*v/100-4,y+12,f"{v}%",9,PAPER,700,"end")
save("si-quality",240,112,b)

# si-scale：数据量（对数轴）→ A 级比例，后段走平；菱形是用更好输出改进后的 54.4%
pts=[(175,31.0),(1000,36.9),(10000,43.7),(52445,44.4)]
x0,y0=28,96
def X(n): return x0+ (math.log10(n)-2)/(4.8-2)*180
def Y(v): return y0-(v-25)*2.6
b=line(f"M{x0} {y0} H218",INK,1.2)
b+=f"<polyline points='{' '.join(f'{X(n):.1f},{Y(v):.1f}' for n,v in pts)}' fill='none' stroke='{BLUE}' stroke-width='2.4'/>"
for i,(n,v) in enumerate(pts): b+=circ(X(n),Y(v),3.5,BLUE,INK,1)+T(X(n),Y(v)+(-8 if i==0 else 14),f"{v}",9,BLUE,700)
xd,yd=X(52445),Y(54.4)
b+=f"<path d='M{xd} {yd-6} l6 6 l-6 6 l-6 -6 z' fill='{GOLD}' stroke='{INK}' stroke-width='1'/>"+T(xd-10,yd+4,"54.4",9,GOLD,700,"end")
b+=T(X(175),y0+13,"175",9,INK,600)+T(X(52445),y0+13,"52K",9,INK,600)
save("si-scale",240,116,b)
print("ok")
