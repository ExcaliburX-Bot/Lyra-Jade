import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def ell(x,y,rx,ry,fill=PAPER,stroke=INK,sw=1.4):
    return f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
def poly(pts,fill,stroke=INK,sw=1.3):
    return f"<polygon points='{' '.join(f'{round(a,1)},{round(b,1)}' for a,b in pts)}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round'/>"
def path(d,fill,stroke=INK,sw=1.3):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'/>"
def bubble(x,y,w,h,tx,ty,fill,stroke):
    """圆角气泡，尖角指向 (tx,ty)"""
    cx=max(x+8,min(x+w-8,tx))
    return box(x,y,w,h,fill,stroke,6,1.3)+f"<path d='M{cx-4} {y+h-.6} L{tx} {ty} L{cx+4} {y+h-.6}' fill='{fill}' stroke='{stroke}' stroke-width='1.3' stroke-linejoin='round'/>"+f"<path d='M{cx-3.2} {y+h-.7} H{cx+3.2}' stroke='{fill}' stroke-width='1.8' fill='none'/>"
def tub(x,y,s=1.0):
    """白色浴缸放在木地板上"""
    g=f"<g transform='translate({x} {y}) scale({s})'>"
    g+=f"<rect x='-30' y='14' width='60' height='10' fill='{GOLD2}' stroke='{GOLD}' stroke-width='.8'/>"+line("M-14 14 V24 M4 14 V24 M20 14 V24",GOLD,.8)
    g+=path("M-24 -4 H24 Q23 14 12 15 H-12 Q-23 14 -24 -4 Z","#ffffff",INK,1.5)+line("M-27 -4 H27",INK,2)
    g+=line("M15 -4 V-13 Q15 -16 11 -16 H8",INK,1.6)
    return g+"</g>"

# cap-book：图画得清清楚楚，旁边的说明却答非所问
b=T(120,14,"a picture book with useless notes",8,GREY,700)
b+=path("M120 27 Q96 20 24 24 V84 Q96 80 120 87 Z",PAPER,INK,1.5)+path("M120 27 Q144 20 216 24 V84 Q144 80 120 87 Z",PAPER,INK,1.5)
b+=box(38,31,66,46,"#ffffff",GREY,3,1)+tub(71,53,.95)
b+=T(168,45,"now at",9,RED,700)+T(168,57,"OUR SHOP!!",9.5,RED,700)+T(168,71,"is he done? almost!",7.5,GREY,600)
b+=T(71,99,"a white bathtub",7.5,INK,600)+T(168,99,"the note never says so",7.5,RED,700)
save("cap-book",240,106,b)

# cap-helper：先教会一位助教，再由他把整本册子重新写一遍
b=T(120,14,"train a helper who writes proper notes",8,GREY,700)
b+=box(14,28,62,48,"#ffffff",GREY,3,1)+tub(45,52,.88)+T(45,89,"the picture",7.5,INK,600)
b+=person(98,40,1.0,GOLD2)+line("M104 53 L113 47",INK,2)+line("M110 50 L119 43",GOLD,2.6)+T(98,89,"the helper",7.5,INK,600)
b+=box(128,24,98,56,JADE2,JADE,4,1.4)
for i,t in enumerate(("one white bathtub","on a wooden floor","three lamps above","big window, a plant")):
    b+=circ(137,33.5+i*12,1.6,JADE,JADE,.5)+T(142,36.2+i*12,t,7.5,INK,600,"start")
b+=T(177,92,"what, how many, where",7.5,JADE,700)
save("cap-helper",240,100,b)

# cap-exam：课本换了，难题进步最大（Stable Diffusion 3 论文表 4 的三行）
b=T(120,14,"same teacher, same hours, new textbook",8,GREY,700)
for i,(t,o,n) in enumerate((("whose colour is it?",(11.75,"12%"),(24.75,"25%")),("who is where?",(6.5,"6.5%"),(18.0,"18%")),("just one thing",(95.0,"95%"),(93.75,"94%")))):
    y=26+i*25; W=104
    b+=T(92,y+11,t,7.5,INK,600,"end")
    for k,((v,lab),c) in enumerate(((o,GREY),(n,JADE))):
        w=round(v/100*W,1); b+=f"<rect x='98' y='{y+k*9}' width='{w}' height='7.4' rx='1.5' fill='{c}'/>"+T(101+w,y+6.3+k*9,lab,7,c,700,"start")
b+=box(62,101,8,7,GREY,GREY,1.5,.5)+T(73,107,"old notes",7.5,GREY,700,"start")+box(128,101,8,7,JADE,JADE,1.5,.5)+T(139,107,"half rewritten",7.5,JADE,700,"start")
save("cap-exam",240,114,b)

# cap-barber：旁边懂行的朋友，替你把话说完整
b=T(120,14,"a friend finishes your sentence",8,GREY,700)
b+=bubble(10,26,56,18,38,53,PAPER,GREY)+T(38,38,"shorter?",8,GREY,700)+person(38,60,.95,PAPER)
b+=bubble(76,22,106,30,112,57,JADE2,JADE)+T(129,34,"sides short, 3 cm on top,",7.5,INK,600)+T(129,45,"leave the fringe alone",7.5,INK,600)+person(112,64,.95,GOLD2)
b+=line("M136 72 H158",JADE,1.8,arrow=True)
# 剪刀
b+=line("M176 58 L206 80 M176 82 L206 60",INK,2.4)+circ(210,83,5,PAPER,INK,1.8)+circ(210,57,5,PAPER,INK,1.8)+circ(190,69.8,1.5,INK,INK,.5)
b+=T(38,99,"you",7.5,INK,600)+T(112,99,"the friend who knows",7.5,JADE,700)+T(194,99,"the barber",7.5,INK,600)
save("cap-barber",240,107,b)

# cap-echo：助教说不清左右，学生也跟着画反
def cat(x,y,s=1.0,flip=1):
    g=f"<g transform='translate({x} {y}) scale({s*flip} {s})'>"
    g+=poly([(-15,-6),(-14,-22),(-4,-15)],GOLD2)+poly([(15,-6),(14,-22),(4,-15)],GOLD2)+circ(0,0,16,GOLD2,INK,1.6)
    g+=circ(-5.5,-3,1.8,INK,INK,.5)+circ(5.5,-3,1.8,INK,INK,.5)+poly([(-2,3),(2,3),(0,5.5)],RED,RED,.6)+line("M0 5.5 V8 M0 8 Q-3 11 -6 8.5 M0 8 Q3 11 6 8.5",INK,1.2)
    for k in (-1,1): g+=line(f"M{k*8} 5 L{k*22} 2 M{k*8} 7.5 L{k*22} 9",INK,1)
    return g+"</g>"
def dogface(x,y,s=1.0):
    g=f"<g transform='translate({x} {y}) scale({s})'>"+circ(0,0,15.5,WARM,INK,1.6)
    g+=ell(-14,0,5,12,GOLD,INK,1.4)+ell(14,0,5,12,GOLD,INK,1.4)+ell(0,6,7.5,6,"#ffffff",INK,1.2)
    return g+circ(-5.5,-4,1.8,INK,INK,.5)+circ(5.5,-4,1.8,INK,INK,.5)+ell(0,3,2.8,2,INK,INK,.5)+line("M0 5 V8",INK,1.2)+"</g>"
b=T(120,14,"what the helper can't say, the painter can't draw",8,GREY,700)
b+=bubble(10,25,52,17,34,51,PAPER,RED)+T(36,36.5,"left? right?",7.5,RED,700)+person(34,58,.9,GOLD2)+T(34,96,"the helper",7.5,INK,600)
b+=line("M50 70 H68",GREY,1.6,arrow=True)
b+=bubble(72,25,52,17,96,51,PAPER,RED)+T(98,36.5,"left? right?",7.5,RED,700)+person(96,58,.9,JADE2)+T(96,96,"the painter",7.5,INK,600)
b+=line("M112 70 H130",GREY,1.6,arrow=True)
b+=box(138,32,88,46,"#ffffff",RED,4,1.4)+cat(160,59,.86)+dogface(203,58,.86)
b+=T(182,90,"you asked for the dog",7.5,INK,600)+T(182,100,"on the left",7.5,RED,700)
save("cap-echo",240,106,b)

# cap-scarf：围巾是谁的？它替你定了，没有问你
def otter(x,y,s=1.0,scarf=False):
    g=f"<g transform='translate({x} {y}) scale({s})'>"+circ(-10,-11,4,GOLD,INK,1.3)+circ(10,-11,4,GOLD,INK,1.3)+ell(0,0,16,14,GOLD,INK,1.6)+ell(0,5,9.5,7,GOLD2,INK,1.1)
    g+=circ(-6,-4,1.7,INK,INK,.5)+circ(6,-4,1.7,INK,INK,.5)+ell(0,1.5,3,2.1,INK,INK,.5)+line("M0 3.5 V6",INK,1.1)+line("M-7 5 L-19 3 M-7 7.5 L-18 9 M7 5 L19 3 M7 7.5 L18 9",INK,.9)
    if scarf: g+=box(-13,12,26,7,RED2,RED,3.5,1.5)+box(5,16,7,13,RED2,RED,2,1.4)
    return g+"</g>"
def loose(x,y): return box(x-15,y,30,7,RED2,RED,3.5,1.5)+box(x+5,y+5,7,13,RED2,RED,2,1.4)
b=T(120,14,"a cat hugs an otter, with an orange scarf",8,GREY,700)
b+=box(10,24,100,60,PAPER,GREY,5,1.3)+cat(33,48,.74)+otter(87,46,.74)+loose(58,62)+T(60,53,"?",14,RED,700)
b+=line("M114 54 H126",JADE,1.8,arrow=True)
b+=box(132,24,98,60,PAPER,JADE,5,1.4)+cat(158,50,.8)+otter(204,46,.8,True)
b+=T(60,97,"whose scarf is it?",7.5,INK,600)+T(181,97,"it decided, and didn't ask",7.5,RED,700)
save("cap-scarf",240,104,b)
