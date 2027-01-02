import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def bubble(x,y,w,h,tx,ty,fill,stroke):
    """圆角气泡，尖角指向 (tx,ty)"""
    cx=max(x+8,min(x+w-8,tx)); up=ty<y; e=y if up else y+h; s=.7 if up else -.7
    return box(x,y,w,h,fill,stroke,6,1.3)+f"<path d='M{cx-4} {e+s} L{tx} {ty} L{cx+4} {e+s}' fill='{fill}' stroke='{stroke}' stroke-width='1.3' stroke-linejoin='round'/>"+f"<path d='M{cx-3.2} {e+s*1.2} H{cx+3.2}' stroke='{fill}' stroke-width='1.8' fill='none'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def lock(x,y,c=GOLD,f=GOLD2,s=1):
    return path(f"M{x-3.4*s} {y} V{y-3.6*s} A{3.4*s} {3.4*s} 0 0 1 {x+3.4*s} {y-3.6*s} V{y}","none",c,1.6)+box(x-5.4*s,y-.4,10.8*s,8.4*s,f,c,1.8,1.4)+f"<circle cx='{x}' cy='{y+3.6*s}' r='{1.1*s}' fill='{c}'/>"

# facts-desk：前台不背规定，会翻柜子；锁着的柜子不给开
b=T(120,14,"she doesn't memorize it, she looks it up",8,GREY,700)
b+=person(22,66,1.1,BLUE2)+bubble(9,25,62,24,24,55,"#ffffff",BLUE)+T(40,35,"can I park",7.3,INK,700)+T(40,44.5,"overnight?",7.3,INK,700)
b+=person(92,58,1.1,JADE2)+path("M72 70 H112 V92 H72 Z",WARM,INK,1.4)+T(92,84,"front desk",7.2,INK,700)
b+=box(128,24,42,68,PAPER,INK,3,1.6)
for i in range(4):
    y=27+i*16; hi=i==1; lk=i==3
    b+=box(131,y,36,13.5,JADE2 if hi else WARM if not lk else GOLD2,JADE if hi else GREY if not lk else GOLD,2,1.3)
    if not lk: b+=line(f"M145 {y+9.5} H153",JADE if hi else GREY,1.6)
    else: b+=lock(149,y+5.4,GOLD,"#ffffff",.72)
b+=line("M106 57 Q118 50 129 50",JADE,1.5,arrow=True)
b+=line("M170 50 H179",JADE,1.5,arrow=True)+box(182,31,48,38,"#ffffff",JADE,3,1.5)+T(206,43,"here it is:",7.4,INK,700)+T(206,53.5,"rules,",7.4,JADE,700)+T(206,62.5,"page 4",7.4,JADE,700)
b+=T(203,82,"locked:",7.3,"#8a6412",700)+T(203,91,"not for you",7.3,"#8a6412",700)
save("facts-desk",240,101,b)

# facts-card：菜谱剪成小卡片，要写上菜名
b=T(120,14,"cut a recipe into cards: name the dish on each",8,GREY,700)
b+=box(14,30,86,42,"#ffffff",RED,4,1.6)+T(57,49,"then add two",8,INK,700)+T(57,60,"spoons of salt",8,INK,700)+T(57,87,"which dish?",8,RED,700)
b+=T(107,57,"?",15,RED,700)
b+=line("M120 26 V92",GREY,1,"3 3")
b+=box(136,26,90,50,"#ffffff",JADE,4,1.6)+path("M136.8 41 V30 Q136.8 26.8 140 26.8 H222 Q225.2 26.8 225.2 30 V41 Z",JADE2,"none",0)+line("M136.5 41 H225.5",JADE,1.2)+T(181,37,"tomato soup, step 3",7.6,"#0a5a44",700)+T(181,55,"then add two",8,INK,700)+T(181,66,"spoons of salt",8,INK,700)+T(176,88,"now it can be found",8,JADE,700)+tick(224,85)
save("facts-card",240,99,b)

# facts-name：按意思找，像的都来了；按名字找，才不认错
def face(x,y,tag,c,c2,ok=None):
    g=person(x,y,1.15,c2)+circ(x-2.7,y-.6,2.1,"#ffffff",INK,1)+circ(x+2.7,y-.6,2.1,"#ffffff",INK,1)+box(x-13,y+34,26,12,c2,c,3,1.3)+T(x,y+42.8,tag,8,INK,700)
    return g
b=T(120,14,"“find Li, the one with glasses”",8,GREY,700)
b+=T(62,29,"by looks",8,BLUE,700)+face(30,44,"Wang",GREY,WARM)+face(62,44,"Li",GREY,WARM)+face(94,44,"Lin",GREY,WARM)+T(62,105,"three people came",7.5,RED,700)
b+=line("M122 24 V108",GREY,1,"3 3")
b+=T(180,29,"by name, too",8,JADE,700)+face(180,44,"Li",JADE,JADE2)+T(176,105,"the right one",7.5,JADE,700)+tick(210,102)
b+=path("M150 58 a7 7 0 1 0 .1 0","none",JADE,1.6)+line("M155 70 l5 5",JADE,2)
save("facts-name",240,115,b)

# facts-notes：三件事写成三张纸条，回来逐张对
def note(x,y,t1,t2,ok):
    c,f=(JADE,"#ffffff") if ok else (RED,RED2)
    return box(x,y,58,40,f,c,3,1.5)+T(x+29,y+14,t1,7.8,INK,700)+T(x+29,y+24,t2,7.8,INK,700)+(tick(x+29,y+33) if ok else cross(x+29,y+33,RED,.8))
b=T(120,14,"three errands, three notes: check each one",8,GREY,700)
b+=note(16,26,"buy","vegetables",True)+note(91,26,"post the","parcel",True)+note(166,26,"pick up","medicine",False)
b+=T(82,82,"done",8,JADE,700)+T(195,82,"forgotten!",8,RED,700)+T(120,95,"without notes, nobody notices",7.5,GREY,700)
save("facts-notes",240,103,b)

# facts-cook：奖杯多的，不一定做得好你家的菜
def cook(x,y,c2):
    return person(x,y,1.15,c2)+path(f"M{x-6} {y-5} V{y-10} Q{x-10.5} {y-11} {x-8} {y-15.5} Q{x-5.5} {y-19} {x-1.5} {y-17} Q{x+2} {y-20.5} {x+5.5} {y-17} Q{x+10.5} {y-16} {x+8} {y-11.5} Q{x+7.5} {y-10.4} {x+6} {y-10} V{y-5} Z","#ffffff",INK,1.3)
def cup(x,y): return path(f"M{x-4} {y-6} H{x+4} Q{x+4} {y+1} {x} {y+2} Q{x-4} {y+1} {x-4} {y-6} Z M{x} {y+2} V{y+5} M{x-3} {y+5.4} H{x+3} M{x-4} {y-5} Q{x-7.4} {y-4.6} {x-4} {y-.6} M{x+4} {y-5} Q{x+7.4} {y-4.6} {x+4} {y-.6}",GOLD2,GOLD,1.3)
b=T(120,14,"have them cook your own menu",8,GREY,700)
b+=cook(28,52,WARM)+cup(52,38)+cup(68,38)+cup(60,53)+T(45,96,"many prizes",7.5,"#8a6412",700)
b+=cook(212,52,JADE2)+T(203,96,"no prizes",7.5,INK,700)
b+=box(90,25,60,54,"#ffffff",INK,4,1.5)+T(120,36,"your menu",7.8,INK,700)+line("M95 41 H145",GREY,1)
for i in range(3):
    y=50+i*11; b+=line(f"M112 {y-1} H128",GREY,1.5)+(tick(101,y-1,JADE,.8) if i==0 else cross(101,y-1,RED,.7))+tick(138,y-1,JADE,.8)
b+=line("M78 52 H87",GREY,1.4,arrow=True)+line("M196 52 H153",JADE,1.4,arrow=True)+T(118,96,"this one fits",7.5,JADE,700)+line("M148 93.5 H180",JADE,1.2,arrow=True)
save("facts-cook",240,104,b)

# facts-lock：贴张纸，和装把锁
def door(x,y): return box(x,y,40,56,WARM,INK,2,1.7)
b=T(120,14,"a sign asks, a lock stops",8,GREY,700)
b+=door(52,24)+box(54.5,33,35,19,"#ffffff",RED,2,1.3)+T(72,41,"please",7,INK,700)+T(72,48.6,"keep out",7,INK,700)+circ(87,60,1.6,INK,INK,1)
b+=person(26,50,1.1,RED2)+line("M37 58 H49",RED,1.7,arrow=True)+T(60,92,"some walk in anyway",7.5,RED,700)
b+=line("M120 24 V94",GREY,1,"3 3")
b+=door(174,24)+lock(194,48,JADE,JADE2,1.35)
b+=person(144,50,1.1,WARM)+line("M154 58 H164",GREY,1.7)+line("M168 52 V64",JADE,2.4)+T(180,92,"checked every time",7.5,JADE,700)
save("facts-lock",240,101,b)
