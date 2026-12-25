import os as _os, sys as _sys, math
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill,stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def ell(x,y,rx,ry,fill=PAPER,stroke=INK,sw=1.4):
    return f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
def bubble(x,y,w,h,tx,ty,fill,stroke):
    """圆角气泡，尖角指向 (tx,ty)"""
    cx=max(x+8,min(x+w-8,tx))
    return box(x,y,w,h,fill,stroke,6,1.3)+f"<path d='M{cx-4} {y+h-.6} L{tx} {ty} L{cx+4} {y+h-.6}' fill='{fill}' stroke='{stroke}' stroke-width='1.3' stroke-linejoin='round'/>"+f"<path d='M{cx-3.2} {y+h-.7} H{cx+3.2}' stroke='{fill}' stroke-width='1.8' fill='none'/>"
def hut(x,y,s=1.0):
    """红屋顶小房子，(x,y) 是地面中点"""
    g=f"<g transform='translate({x} {y}) scale({s})'>"+path("M-11 0 V-13 H11 V0 Z",WARM,INK,1.3)+path("M-15 -12 L0 -25 L15 -12 Z",RED2,RED,1.4)+path("M-3 0 V-8 H4 V0 Z",GOLD2,INK,1)
    return g+"</g>"

# cm-road：站在路上哪一点问，答案都是同一座房子
b=T(120,14,"ask anyone on the road: where does it lead?",8,GREY,700)
b+=path("M8 88 C50 80 70 92 110 84 S170 78 206 84 L206 90 C170 84 150 92 110 91 S50 90 8 95 Z",WARM,GREY,1)
for i,(x,y) in enumerate(((28,59),(88,60),(146,57))):
    b+=person(x,y,.95,JADE2)+bubble(x-15,24,34,23,x+1,50,"#ffffff",JADE)+hut(x+2,45,.62)
b+=hut(214,86,1.05)
b+=T(28,105,"far away",7.5,GREY,600)+T(88,105,"half way",7.5,GREY,600)+T(146,105,"close by",7.5,GREY,600)+T(212,105,"the end",7.5,INK,700)
b+=T(212,38,"same",7.5,JADE,700)+T(212,47,"answer",7.5,JADE,700)
save("cm-road",240,112,b)

# cm-relay：看得见牌子的人先说，一个传一个，最远的人也知道了
b=T(120,14,"pass it on, one neighbour at a time",8,GREY,700)
b+=line("M216 82 V44",INK,2)+box(199,30,34,16,GOLD2,GOLD,3,1.3)+T(216,41.4,"OAK",8.5,INK,700)
xs=(184,146,108,70,32)
for i,x in enumerate(xs):
    b+=person(x,54,.95,JADE2 if i<4 else GOLD2)
    if i<4: b+=line(f"M{x-9} 47 Q{x-19} 38 {x-28} 46",JADE,1.7,arrow=True)+T(x-19,36,"OAK",7,JADE,700)
b+=T(188,97,"can see the sign",7.5,JADE,700)+T(56,97,"never saw it, still knows",7.5,GOLD,700)
save("cm-relay",240,104,b)

# cm-teacher：有师傅带着捏，或者把包好的拆开自己再包
def dump(x,y,s=1.0,open_=False):
    g=f"<g transform='translate({x} {y}) scale({s})'>"
    if open_: g+=ell(0,2,15,8.5,PAPER,INK,1.5)+ell(0,1,7,4,RED2,RED,1.1)
    else: g+=path("M-15 6 Q-13 -11 0 -11 Q13 -11 15 6 Q0 11 -15 6 Z","#ffffff",INK,1.5)+line("M-9 -5 L-6.5 1 M-3.5 -8.5 L-2.5 -2 M3.5 -8.5 L2.5 -2 M9 -5 L6.5 1",GREY,1.2)
    return g+"</g>"
b=T(120,14,"with a teacher, or on your own",8,GREY,700)
b+=box(8,23,104,62,PAPER,GOLD,5,1.3)+person(28,42,1.15,GOLD2)+person(92,47,.92,JADE2)+dump(60,48,.95)
b+=line("M42 71 H78",GOLD,1.7,arrow=True)
b+=box(120,23,112,62,PAPER,JADE,5,1.3)+dump(138,47,.72)+line("M152 46 H160",JADE,1.5,arrow=True)+dump(176,45,.76,True)+line("M191 46 H199",JADE,1.5,arrow=True)
b+=dump(214,47,.72)+T(176,72,"open it, wrap it again",7.5,INK,600)
b+=T(60,98,"copy each fold: quicker",7.5,GOLD,700)+T(176,98,"no teacher: slower",7.5,JADE,700)
save("cm-teacher",240,105,b)

# cm-redo：先一口气画完，蒙上一层，再描一遍
def apple(x,y,s,rough):
    g=f"<g transform='translate({x} {y}) scale({s})'>"
    if rough: g+=path("M0 -10 L-7 -13 L-15 -9 L-17 1 L-14 8 L-9 16 L-2 14 L4 17 L10 13 L15 8 L16 -2 L13 -10 L6 -13 Z",RED2,RED,1.6)+line("M0 -10 L2 -15 L-1 -19",INK,1.6)+line("M-11 -4 L-8 3 M4 -6 L8 1",RED,1.2)
    else: g+=path("M0 -10 C-6 -16 -18 -13 -17 1 C-16 11 -8 18 0 14.5 C8 18 16 11 17 1 C18 -13 6 -16 0 -10 Z",RED2,RED,1.8)+line("M0 -10 Q0 -16 3 -19",INK,1.7)+path("M3 -15 Q10 -21 15 -16 Q9 -11 3 -15 Z",JADE2,JADE,1.2)+line("M-10 -5 Q-12 0 -10 5","#ffffff",2.2)
    return g+"</g>"
b=T(120,14,"one quick go, then once more on top",8,GREY,700)
b+=apple(40,54,1.05,True)+line("M66 54 H82",GREY,1.7,arrow=True)
b+=apple(114,54,1.05,True)+box(90,30,48,46,"#ffffff",GREY,4,1.1).replace("/>"," fill-opacity='.68'/>")
for i in range(26):
    a=i*2.399; r=3.9*math.sqrt(i); b+=circ(round(114+r*math.cos(a),1),round(53+r*math.sin(a),1),1,GREY,"none",0)
b+=line("M144 54 H160",JADE,1.7,arrow=True)+apple(196,54,1.05,False)
b+=T(40,92,"step 1: rough",7.5,RED,700)+T(114,92,"cover it lightly",7.5,GREY,600)+T(196,92,"step 2: cleaner",7.5,JADE,700)
save("cm-redo",240,99,b)

# cm-puzzle：缺的那块是猜出来的，颜色对不对没人保证
def jig(x,y,c,fills):
    g=""
    for r in range(3):
        for k in range(3):
            f=fills.get((r,k),"#ffffff")
            g+=box(x+k*c,y+r*c,c,c,f or PAPER,INK if f else GREY,1.5,1.2,None if f else "2.5 2")
    return g
base={(0,0):BLUE2,(0,1):BLUE2,(0,2):GOLD2,(1,0):WARM,(1,2):WARM,(2,0):JADE2,(2,1):JADE2,(2,2):JADE2}
b=T(120,14,"it fills the gap with a guess",8,GREY,700)
b+=jig(14,26,17,{**base,(1,1):None})+T(39.5,54.5,"?",12,GREY,700)
b+=line("M72 51 H88",JADE,1.7,arrow=True)
b+=jig(96,26,17,{**base,(1,1):BLUE})
b+=line("M160 28 V76",GREY,1,"3 3")
b+=box(184,39,24,24,RED,INK,2,1.4)
b+=T(39.5,92,"one piece lost",7.5,INK,600)+T(121.5,92,"its guess: blue",7.5,JADE,700)+T(196,92,"the real one: red",7.5,RED,700)
save("cm-puzzle",240,99,b)

# cm-ruler：教练和考官是同一个学校出来的
def badge(x,y): return circ(x,y,5.2,GOLD2,GOLD,1.3)+T(x,y+2.6,"A",7,INK,700)
b=T(120,14,"your coach and your examiner share a school",8,GREY,700)
b+=person(40,48,1.2,GOLD2)+badge(56,44)+person(120,52,1.0,JADE2)+person(200,48,1.2,BLUE2)+badge(184,44)
b+=line("M56 34 Q120 12 184 34",GOLD,1.7,"4 3")+T(120,31.5,"same school",7.5,GOLD,700)
b+=line("M66 64 H100",GREY,1.6,arrow=True)+T(83,59,"trains",7.5,GREY,600)
b+=line("M176 64 H140",GREY,1.6,arrow=True)+T(158,59,"98!",9,RED,700)
b+=T(40,97,"coach",7.5,INK,600)+T(120,97,"skill, or taste?",7.5,RED,700)+T(200,97,"examiner",7.5,INK,600)
save("cm-ruler",240,104,b)
