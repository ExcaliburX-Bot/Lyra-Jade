import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# aiv-guess：看了前面几块，猜下一块，最后猜人会怎么说
b=T(120,14,"guess the next piece, then the words",8,GREY,700)
for i,(f,c,t) in enumerate(((JADE2,JADE,""),(JADE2,JADE,""),("#ffffff",GREY,"?"))):
    x=20+i*32; b+=box(x,28,26,26,f,c,2,1.4)+T(x+13,46,t,11,GREY,700)
b+=line("M116 41 H134",GREY,1.4,arrow=True)+box(138,28,84,26,GOLD2,GOLD,3,1.4)+T(180,44.5,"a tower in ...",7.6,INK,700)
b+=T(67,70,"the picture",7,JADE,700)+T(180,70,"what people say",7,GOLD,700)
save("aiv-guess",240,79,b)

# aiv-match：连连看，和讲出来
b=T(120,14,"match it, or tell it",8,GREY,700)
for i in range(3): b+=box(20,26+i*16,14,11,JADE2,JADE,1.5,1.2)+box(82,26+i*16,20,11,"#ffffff",GOLD,1.5,1.2)
b+=line("M35 32 L81 48 M35 48 L81 64 M35 64 L81 32",GREY,1.2)+T(61,88,"just tell them apart",7,GREY,700)
b+=line("M122 24 V92",GREY,1)+box(134,34,24,24,JADE2,JADE,2,1.4)+line("M160 46 H170",GREY,1.4,arrow=True)+box(174,30,52,32,"#ffffff",GOLD,2,1.4)+T(200,43,"red bus,",7,INK,700)+T(200,54,"number 12",7,INK,700)+T(180,88,"look at every part",7,JADE,700)
save("aiv-match",240,97,b)

# aiv-eyes：眼睛和嘴巴是分开的
b=T(120,14,"a pair of eyes you can plug in",8,GREY,700)
b+=box(28,28,72,26,JADE2,JADE,3,1.4)+T(64,44.5,"the eyes",8,INK,700)+line("M101 41 H135",GREY,1.6,arrow=True)+box(140,28,72,26,GOLD2,GOLD,3,1.4)+T(176,44.5,"the talker",8,INK,700)
b+=T(64,70,"this paper",7,JADE,700)+T(176,70,"any chat model",7,GOLD,700)
save("aiv-eyes",240,79,b)

# aiv-mix：两种练法放在一起
b=T(120,14,"later, people mixed both",8,GREY,700)
b+=box(16,28,58,24,"#ffffff",GREY,3,1.4)+T(45,43,"match",7.8,INK,700)+T(83,44,"+",11,INK,700)+box(92,28,58,24,"#ffffff",JADE,3,1.4)+T(121,43,"tell",7.8,INK,700)+T(160,44,"=",11,INK,700)+box(170,28,56,24,JADE2,JADE,3,1.4)+T(198,43,"SigLIP 2",7.6,INK,700)
save("aiv-mix",240,64,b)

# aiv-crop：一张拍全部，和切开来拍
b=T(120,14,"questions about a page, score",8,GREY,700)
for i,(t,v,c,f) in enumerate((("one small photo",50.2,GOLD,GOLD2),("cut into 4",76.4,JADE,JADE2),("cut into 9",79.2,JADE,JADE2))):
    y=24+i*19; b+=T(90,y+10,t,7.2,INK,700,"end")+box(96,y,v*1.3,13,f,c,1.5,1.2)+T(101+v*1.3,y+10,str(v),7.2,c,700,"start")
save("aiv-crop",240,87,b)

# aiv-share：猜图帮了多少
b=T(120,14,"reading words in photos",8,GREY,700)
for i,(t,v,c,f) in enumerate((("guess pictures only",12.7,GREY,"#ffffff"),("guess words only",36.5,GOLD,GOLD2),("guess both",37.5,JADE,JADE2))):
    y=24+i*19; b+=T(100,y+10,t,7.2,INK,700,"end")+box(106,y,v*2.6,13,f,c,1.5,1.2)+T(111+v*2.6,y+10,str(v),7.2,c,700,"start")
save("aiv-share",240,87,b)
