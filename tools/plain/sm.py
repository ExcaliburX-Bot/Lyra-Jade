import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# sm-sae：一桶混色 = 少数几种纯色
b=box(14,30,60,50,PAPER,INK,6,1.5)+f"<rect x='20' y='44' width='48' height='30' rx='4' fill='#8a7a5a'/>"+T(44,22,"activation",8,INK,700)
b+=line("M80 55 H108",INK,1.6,arrow=True)
cols=[(GREY,0),(JADE,1),(GREY,0),(GOLD,1),(GREY,0),(GREY,0),(RED,1),(GREY,0)]
for i,(c,on) in enumerate(cols):
    x=116+(i%4)*28; y=30+(i//4)*28
    b+=f"<rect x='{x}' y='{y}' width='22' height='22' rx='4' fill='{c}' opacity='{1 if on else .25}' stroke='{INK if on else GREY}' stroke-width='{1.5 if on else .8}'/>"
b+=T(170,22,"millions of pure colors",8,INK,700)+T(170,98,"only a few are used",8,JADE,700)
save("sm-sae",240,108,b)

# sm-clamp：旋钮拧到底
b=""
for i,(lab,ang,c) in enumerate([("bridge",125,RED),("cats",-20,GREY),("code",-40,GREY)]):
    cx=46+i*74; cy=52
    b+=f"<circle cx='{cx}' cy='{cy}' r='24' fill='{PAPER}' stroke='{c if i==0 else INK}' stroke-width='{2.4 if i==0 else 1.4}'/>"
    a=math.radians(ang-90+90)
    x2=cx+18*math.cos(math.radians(ang-180)); y2=cy+18*math.sin(math.radians(ang-180))
    x2=cx+18*math.sin(math.radians(ang)); y2=cy-18*math.cos(math.radians(ang))
    b+=line(f"M{cx} {cy} L{x2:.1f} {y2:.1f}",c if i==0 else INK,3)
    b+=T(cx,94,lab,9,c if i==0 else INK,700)
b+=T(46,18,"clamped to MAX",8,RED,700)
save("sm-clamp",240,104,b)

# sm-split：1 → 2 → 11
b=circ(30,54,13,JADE)+T(30,90,"1M",9,INK,700)+T(30,58,"SF",7,PAPER,700)
b+=line("M46 54 L70 40",GREY,1.2)+line("M46 54 L70 68",GREY,1.2)
b+=circ(82,40,9,JADE)+circ(82,68,9,JADE)+T(82,90,"4M",9,INK,700)
import random; random.seed(3)
for k in range(11):
    ang=2*math.pi*k/11; x=170+34*math.cos(ang); y=54+30*math.sin(ang)
    b+=circ(x,y,6,JADE)
b+=line("M94 54 L128 54",GREY,1.2,arrow=True)+T(170,100,"34M: 11 finer",9,INK,700)
save("sm-split",240,108,b)

# sm-freq：字典越厚，收的生僻词越多
b=""
for i,(h,lab) in enumerate([(14,"1M"),(26,"4M"),(44,"34M")]):
    x=24+i*72
    b+=box(x,80-h,54,h,[JADE2,JADE2,JADE][i],INK,3,1.3)+T(x+27,96,lab,9,INK,700)
b+=T(120,18,"thicker dictionary → rarer words",9,INK,700)
b+=T(51,58,"common",7,GREY,600)+T(123,46,"rarer",7,GREY,600)+T(195,30,"rarest",7,GREY,600)
save("sm-freq",240,104,b)

# sm-relay：科比 → 湖人/洛杉矶 → 加州 → 首府 → 萨克拉门托
steps=[("Kobe",GREY),("Lakers/LA",BLUE),("California",GOLD),("capital",JADE)]
b=""
for i,(s,c) in enumerate(steps):
    x=6+i*58
    b+=box(x,34,52,26,PAPER,c,5,1.6)+T(x+26,51,s,7.5 if len(s)>6 else 8.5,c,700)
    if i<3: b+=line(f"M{x+52} 47 H{x+58}",INK,1.4,arrow=True)
b+=line("M206 62 L206 80",JADE,1.8,arrow=True)+T(150,94,"→ Sacramento",10,JADE,700)
save("sm-relay",240,104,b)
