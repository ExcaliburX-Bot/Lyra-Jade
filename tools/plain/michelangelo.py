import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# mc-marble：一大块石头里，要紧的只有几小块
b=T(120,14,"chip away what does not matter",8,GREY,700)
for r in range(4):
    for c in range(9):
        on=(r,c) in ((0,2),(1,6),(3,4)); b+=box(24+c*12,24+r*13,10,11,JADE2 if on else "#eeeeee",JADE if on else GREY,1.5,1.4 if on else .8)
b+=line("M140 50 H162",GREY,1.5,arrow=True)
for i in range(3): b+=box(172+i*15,44,12,13,JADE2,JADE,1.5,1.5)
b+=T(78,90,"a very long text",7,GREY,700)+T(193,90,"what counts",7,JADE,700)
save("mc-marble",240,98,b)

# mc-which：两首都是企鹅，要第二首
b=T(120,14,"give me the 2nd penguin poem",8,GREY,700)
for i,(t,c,f) in enumerate((("penguin 1",GOLD,GOLD2),("ducks",GREY,"#ffffff"),("email",GREY,"#ffffff"),("penguin 2",JADE,JADE2),("a play",GREY,"#ffffff"))):
    b+=box(12+i*44,32,40,26,f,c,3,1.5 if f!="#ffffff" else 1)+T(32+i*44,48,t,6.6,INK,700)
b+=cross(32,72,RED,1)+tick(164,72,JADE,1)+T(120,90,"finding it is easy, which one is hard",7,GREY,700)
save("mc-which",240,98,b)

# mc-list：一直在改的清单，最后剩什么
b=T(120,14,"a list that keeps changing",8,GREY,700)
for i,(t,v,c,f) in enumerate((("start","egg, milk, rice",GREY,"#ffffff"),("take out","milk",RED,RED2),("add","tea",GOLD,GOLD2),("now","egg, rice, tea",JADE,JADE2))):
    y=22+i*17; b+=T(70,y+9.5,t,7,c if f!="#ffffff" else INK,700,"end")+box(78,y,110,13,f,c,2,1.2)+T(133,y+9.5,v,7.2,INK,700)
save("mc-list",240,98,b)

# mc-idk：故事没说狗是什么颜色
b=T(120,14,"the story never said",8,GREY,700)
b+=box(18,28,86,40,"#ffffff",GREY,3,1.3)+T(61,42,"Rex, 3 years old,",7,INK,700)+T(61,54,"likes the park",7,INK,700)
b+=T(61,82,"what color is Rex?",7.2,INK,700)
b+=box(124,28,46,18,RED2,RED,3,1.4)+T(147,40,"brown",7.4,INK,700)+cross(184,37,RED,1)
b+=box(124,54,78,18,JADE2,JADE,3,1.4)+T(163,66,"it does not say",7.2,INK,700)+tick(216,63,JADE,1)
save("mc-idk",240,91,b)

# mc-drop：一开始掉得快，后来平了（照论文文字画的形状，不是数字）
b=T(120,14,"longer text, lower score",8,GREY,700)
b+=line("M40 24 V76 H212",GREY,1.4)+line("M44 30 C56 32 62 52 84 57 S150 61 206 62",RED,2.4)
b+=T(70,36,"drops early",7.2,RED,700,"start")+T(166,54,"then levels off",7.2,INK,700)+T(126,88,"how long the text is (shape only)",7,GREY,700)
save("mc-drop",240,96,b)

# mc-always：每题都说不知道，也有七十分
b=T(120,14,"say “I do not know” every time",8,GREY,700)
for i in range(10):
    ok=i<7; b+=box(28+i*19,32,15,18,JADE2 if ok else RED2,JADE if ok else RED,2,1.3)
    b+=(tick if ok else cross)(35.5+i*19,41,JADE if ok else RED,.7)
b+=T(120,70,"7 right out of 10, without reading",7.6,INK,700)
save("mc-always",240,80,b)
