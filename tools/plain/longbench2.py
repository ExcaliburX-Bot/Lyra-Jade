import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# lb-swallow：吃得下，不等于读懂
b=T(120,14,"it fits is not it understands",8,GREY,700)
b+="".join(box(24,66-i*9,44,8,GOLD2,GOLD,1,1.2) for i in range(5))+line("M76 50 H100",GREY,1.5,arrow=True)
b+=box(108,28,48,46,"#eeeeee",GREY,5,1.6)+T(132,54,"AI",9,INK,700)+line("M160 50 H178",GREY,1.5,arrow=True)
b+=T(200,48,"half",8.6,RED,700)+T(200,60,"right",8.6,RED,700)+T(46,88,"a whole pile",7,GOLD,700)
save("lb-swallow",240,96,b)

# lb-rush：人只有十五分钟，这本书要读三个多小时
b=T(120,14,"was the race fair?",8,GREY,700)
b+=T(66,36,"to read it all",7.2,INK,700,"end")+box(72,26,130,15,GOLD2,GOLD,2,1.4)+T(207,37,"3.6 h",7.4,GOLD,700,"start")
b+=T(66,62,"time people had",7.2,INK,700,"end")+box(72,52,9,15,RED2,RED,1,1.4)+T(87,63,"15 min",7.4,RED,700,"start")
save("lb-rush",240,78,b)

# lb-blank：给它读，和不给它读，一样
b=T(120,14,"a small AI, one-document questions",8,GREY,700)
b+=box(48,28,24,30,JADE2,JADE,2,1.5)+line("M53 36 H67 M53 43 H67 M53 50 H67",JADE,1.2)+T(60,72,"30.9",9,JADE,700)+T(60,84,"with the document",6.8,INK,700)
b+=T(120,48,"=",13,GREY,700)
b+='<rect x="168" y="28" width="24" height="30" rx="2" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="3 3"/>'%RED+T(180,72,"30.9",9,RED,700)+T(180,84,"without it",6.8,INK,700)
save("lb-blank",240,92,b)

# lb-cut：太长的，中间被剪掉
b=T(120,14,"too long? the middle is cut out",8,GREY,700)
for i in range(11):
    cut=4<=i<=6
    if cut: b+='<rect x="%d" y="32" width="14" height="24" rx="2" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="2.5 2.5"/>'%(22+i*18,RED)
    else: b+=box(22+i*18,32,14,24,JADE2,JADE,2,1.3)
b+=T(56,72,"read",7.2,JADE,700)+T(119,72,"never seen",7.2,RED,700)+T(182,72,"read",7.2,JADE,700)
save("lb-cut",240,81,b)

# lb-part：整份给，不如挑几段给
b=T(120,14,"same AI, same questions",8,GREY,700)
b+="".join(box(38+i*8,30+i*3,22,26,GOLD2,GOLD,1.5,1.2) for i in range(5))+T(66,82,"everything: 39.4",7.4,GOLD,700)
b+=line("M120 26 V84",GREY,1)+"".join(box(158+i*20,34,16,24,JADE2,JADE,1.5,1.4) for i in range(2))+T(176,82,"best parts: 43.5",7.4,JADE,700)
save("lb-part",240,91,b)

# lb-think：想一想再答
b=T(120,14,"answer now, or think first",8,GREY,700)
for i,(t,v,c,f) in enumerate((("right away",50.1,GOLD,GOLD2),("thinks first",57.7,JADE,JADE2))):
    y=28+i*24; b+=T(74,y+10.5,t,7.4,INK,700,"end")+box(80,y,v*2,15,f,c,2,1.4)+T(86+v*2,y+11,str(v),8,c,700,"start")
save("lb-think",240,76,b)
