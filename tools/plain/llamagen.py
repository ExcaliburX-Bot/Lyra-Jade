import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lgn-stamp：一枚一枚印章，从左上角印起
b=T(120,14,"stamp by stamp, like writing",8,GREY,700)
for r in range(3):
    for c in range(5):
        n=r*5+c; b+=box(30+c*20,24+r*18,17,15,JADE2 if n<8 else "#ffffff",JADE if n<8 else GREY,1.5,1.1)
b+=T(30+3*20+8,24+18+11,"?",9,RED,700)+T(80,90,"left to right, top to bottom",7,JADE,700)+T(186,46,"16,384",10,GOLD,700)+T(186,59,"stamps to pick from",7,GOLD,700)
save("lgn-stamp",240,98,b)

# lgn-fog：两种画法
b=T(120,14,"two ways to make a picture",8,GREY,700)
for i,o in enumerate((0.15,0.45,0.9)): b+=f'<rect x="{18+i*32}" y="28" width="26" height="26" rx="2" fill="{JADE}" fill-opacity="{o}" stroke="{GREY}" stroke-width="1"/>'
b+=T(64,72,"clear the fog",7.2,INK,700)+T(64,84,"the whole page at once",6.8,GREY,700)+line("M122 24 V90",GREY,1)
for i in range(3):
    for k in range(4): b+=box(136+i*32+(k%2)*13,28+(k//2)*13,12,12,GOLD2 if k<=i+0 or i==2 else "#ffffff",GOLD if k<=i or i==2 else GREY,1,1)
b+=T(180,72,"write it out",7.2,INK,700)+T(180,84,"one piece at a time",6.8,GREY,700)
save("lgn-fog",240,95,b)

# lgn-drawer：抽屉里的印章，有没有用到
b=T(120,14,"how many stamps get used",8,GREY,700)
for i,(t,v,c,f,s) in enumerate((("long labels",0.29,RED,RED2,"0.29%"),("short labels",97,JADE,JADE2,"97%"))):
    y=26+i*21; b+=T(80,y+11,t,7.2,INK,700,"end")+box(86,y,max(v*1.2,1),14,f,c,1,1.2)+T(91+max(v*1.2,1),y+11,s,7.4,c,700,"start")
save("lgn-drawer",240,74,b)

# lgn-brain：同一个脑子，又说话又画图
b=T(120,14,"one brain for both",8,GREY,700)
b+=box(84,26,72,24,JADE2,JADE,3,1.4)+T(120,41.5,"same model",7.8,INK,700)+line("M84 44 L60 58",GREY,1.4,arrow=True)+line("M156 44 L180 58",GREY,1.4,arrow=True)
b+=box(24,60,70,20,"#ffffff",GREY,3,1.3)+T(59,73,"writes words",7.2,INK,700)+box(146,60,70,20,"#ffffff",GOLD,3,1.3)+T(181,73,"draws pictures",7.2,INK,700)
save("lgn-brain",240,89,b)

# lgn-tug：赢的那一个，大了四倍多
b=T(120,14,"it won, but it is much bigger",8,GREY,700)
for i,(t,v,s,c,f) in enumerate((("DiT",0.675,"0.675B, score 2.27",GREY,"#ffffff"),("LlamaGen, same size",0.775,"0.775B, score 2.62",GOLD,GOLD2),("LlamaGen, biggest",3.1,"3.1B, 2.18",JADE,JADE2))):
    y=24+i*18; b+=T(92,y+10,t,7,INK,700,"end")+box(97,y,v*28,13,f,c,1.5,1.2)+T(102+v*28,y+10,s,6.8,INK,700,"start")
b+=T(120,90,"lower score is better",7,GREY,700)
save("lgn-tug",240,98,b)

# lgn-shrink：先画大，再缩小
b=T(120,14,"draw it big, then shrink it",8,GREY,700)
b+=box(34,24,50,50,JADE2,JADE,2,1.4)+T(59,52,"384",9,INK,700)+line("M90 49 H122",GREY,1.6,arrow=True)+box(130,32,34,34,JADE2,JADE,2,1.4)+T(147,52,"256",8,INK,700)+T(196,46,"sharper than",7,JADE,700)+T(196,57,"drawing small",7,JADE,700)
save("lgn-shrink",240,84,b)
