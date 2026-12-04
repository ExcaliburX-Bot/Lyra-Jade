import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# cot-scratch：心算 vs 草稿纸
b=box(10,22,96,62,PAPER,INK,6,1.4)+T(58,16,"in your head",8,GREY,700)
b+=T(58,50,"23 − 20 + 6",10,INK,700)+T(58,72,"= 27 ✗",11,RED,700)
b+=box(134,22,96,62,PAPER,INK,6,1.4)+T(182,16,"on scratch paper",8,JADE,700)
b+=T(182,42,"23 − 20 = 3",9,INK,600)+T(182,58,"3 + 6 = 9",9,INK,600)+T(182,76,"= 9 ✓",11,JADE,700)
save("cot-scratch",240,96,b)

# cot-emerge：规模曲线：标准平，思维链先低后陡升
x0,y0=28,86
b=line(f"M{x0} {y0}H220",INK,1.2,op=.5)+line(f"M{x0} {y0}V12",INK,1.2,op=.5)
xs=[0,40,80,120,160,190]
std=[4,4,5,7,10,14]; cot=[2,1,1,4,30,58]
def pl(v,c,w):
    return "<polyline points='"+" ".join(f"{x0+8+x},{y0-y}" for x,y in zip(xs,v))+f"' fill='none' stroke='{c}' stroke-width='{w}' stroke-linejoin='round'/>"
b+=pl(std,GREY,2)+pl(cot,JADE,2.6)
b+=T(200,22,"chain of thought",8,JADE,700)+T(206,82,"standard",8,GREY,700)
b+=T(120,100,"model size →",8,INK,600)
save("cot-emerge",240,106,b)

# cot-dots：点点点 vs 有内容的草稿
b=box(10,24,96,52,PAPER,INK,6,1.4)+T(58,54,". . . . . . . .",12,GREY,700)+T(58,92,"just stalling ✗",8,RED,700)
b+=box(134,24,96,52,PAPER,INK,6,1.4)+T(182,44,"5 balls + 2 cans",8,INK,600)+T(182,60,"2 × 3 = 6",8,INK,600)+T(182,72,"5 + 6 = 11",8,INK,600)
b+=T(182,92,"real steps ✓",8,JADE,700)
save("cot-dots",240,100,b)

# cot-ood：两枚硬币学会，四枚也行
def coin(x,y,c,lab):
    return f"<circle cx='{x}' cy='{y}' r='11' fill='{c}' stroke='{INK}' stroke-width='1.2'/>"+T(x,y+4,lab,9,PAPER if c!=PAPER else INK,700)
b=T(40,18,"learned",8,GREY,700)
b+=coin(24,40,GOLD,"H")+coin(56,40,GREY,"T")
b+=line("M78 40 H104",INK,1.4,arrow=True)
b+=T(170,18,"generalize",8,JADE,700)
for i,(c,l) in enumerate([(GOLD,"H"),(GREY,"T"),(GOLD,"H"),(GREY,"T")]): b+=coin(122+i*30,40,c,l)
b+=T(120,80,"count the flips: odd → changed",9,INK,700)
save("cot-ood",240,96,b)

# cot-vote：五条思维链投票
ans=[("11",JADE),("11",JADE),("9",GREY),("11",JADE),("13",GREY)]
b=""
for i,(a,c) in enumerate(ans):
    x=16+i*36
    b+=line(f"M{x+12} 16 C{x+12} 34 {x+4} 40 {x+12} 52",c,1.6)+box(x,54,26,20,PAPER,c,4,1.4)+T(x+13,68,a,9,c,700)
b+=line("M196 64 H210",INK,1.4,arrow=True)+box(212,52,24,24,JADE,JADE,5,1)+T(224,68,"11",10,PAPER,700)
b+=T(120,92,"most common answer wins",8,INK,700)
save("cot-vote",240,100,b)
