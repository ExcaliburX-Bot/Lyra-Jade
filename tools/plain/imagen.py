import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def books(x,y,n):
    o="";c=[(BLUE2,BLUE),(GOLD2,GOLD),(RED2,RED),(JADE2,JADE)]
    for i in range(n): f,s=c[i%4]; o+=box(x+(i%2)*2,y-6*(i+1),30,5.4,f,s,1,1.1)
    return o
def stack(x,y,s=1): # red cube on blue cube
    return box(x-11*s,y-15*s,22*s,15*s,BLUE2,BLUE,1,1.5)+box(x-7*s,y-26*s,14*s,11*s,RED2,RED,1,1.5)

# im-reader：读过一屋子书的人，讲给画画的听
b=T(120,14,"a big reader tells the painter",8,GREY,700)
b+=books(10,78,7)+person(62,52,1.1,JADE2)+line("M82 54 H128",GREY,1.5,arrow=True)+T(105,46,"red on blue",6.8,INK,700)+person(146,52,1.1,GOLD2)
b+=box(174,30,50,46,"#ffffff",BLUE,2,1.5)+stack(199,72,1.1)
b+=T(40,94,"read a library",7.2,JADE,700)+T(146,94,"painter",7.2,GOLD,700)+T(199,94,"right!",7.4,BLUE,700)
save("im-reader",240,101,b)

# im-invest：钱花在读的人身上，还是画的人身上
b=T(120,14,"who should grow?",8,GREY,700)
b+=person(28,56,1.25,JADE2)+person(58,62,.8,GOLD2)+line("M72 58 H82",GREY,1.4,arrow=True)+box(86,40,28,32,"#ffffff",BLUE,1.5,1.3)+stack(100,69,.85)+tick(100,33,JADE,1)
b+=line("M124 26 V84",GREY,1)
b+=person(142,62,.8,JADE2)+person(170,56,1.25,GOLD2)+line("M190 58 H198",GREY,1.4,arrow=True)+box(202,40,28,32,"#ffffff",GREY,1.5,1.3)+box(207,54,18,15,RED2,RED,1,1.4)+box(210,45,12,9,BLUE2,BLUE,1,1.4)
b+=T(60,103,"bigger reader",7.4,JADE,700)+T(184,103,"bigger painter",7.4,GOLD,700)
save("im-invest",240,110,b)

# im-bright：太亮了，整体压回来，细节还在
b=T(120,14,"too bright? pull it all back",8,GREY,700)
def hill(x,c,f,sun=True):
    o=box(x,28,56,42,"#ffffff",c,2,1.5)
    if sun: o+=circ(x+40,39,6,GOLD2,GOLD,1.3)+f"<path d='M{x+3} 68 L{x+20} 44 L{x+32} 58 L{x+40} 50 L{x+53} 68 Z' fill='{f}' stroke='{JADE}' stroke-width='1.3'/>"+line(f"M{x+15} 51 L{x+20} 54 L{x+25} 51",JADE,1.1)
    return o
b+=hill(14,GREY,"#ffffff",False)+f"<path d='M17 68 L34 46 L54 68' fill='none' stroke='{GREY}' stroke-width='.8' stroke-dasharray='2 3'/>"+T(42,60,"all white",6.6,GREY,700)
b+=line("M78 49 H98",GREY,1.5,arrow=True)
for i,h in enumerate((9,16,25,34)): b+=box(104+i*8,70-h,6,h,RED2,RED,.6,1)
b+=line("M102 45 H138",INK,1.2)+T(120,82,"squeeze under",6.6,INK,700)+line("M142 49 H160",GREY,1.5,arrow=True)
b+=hill(168,JADE,JADE2)
b+=T(42,94,"cut off",7.2,RED,700)+T(196,94,"still there",7.2,JADE,700)
save("im-bright",240,101,b)

# im-exam：十一种题，各考各的
b=T(120,14,"eleven kinds of tricky asks",8,GREY,700)
it=["colors","counting","left / right","odd pairs","lettering","long asks","rare words","typos","web asks","old tests","trick asks"]
for i,w in enumerate(it):
    r=i//4;c=i%4; hot=w in("rare words","typos","trick asks")
    b+=box(10+c*56,26+r*22,52,17,RED2 if hot else JADE2,RED if hot else JADE,2,1.2)+T(36+c*56,37.4+r*22,w,6.8,INK,700)
b+=T(206,82,"200 in all",7.2,GREY,700)
save("im-exam",240,98,b)

# im-rare：没见过的词，猜着画
b=T(120,14,"a rare word, a confident guess",8,GREY,700)
b+=box(16,36,74,22,GOLD2,GOLD,3,1.4)+T(53,50.5,"“octothorpe”",7.8,INK,700)+line("M96 47 H112",GREY,1.5,arrow=True)
b+=box(120,28,44,44,"#ffffff",RED,2,1.5)+f"<path d='M130 50 Q130 36 142 36 Q154 36 154 50 V53 H130 Z' fill='{RED2}' stroke='{RED}' stroke-width='1.4'/>"+line("M132 53 Q128 62 133 67 M138 53 V66 M146 53 V66 M152 53 Q156 62 151 67",RED,1.8)+circ(138,46,1.3,INK,INK,1)+circ(146,46,1.3,INK,INK,1)
b+=box(182,28,44,44,"#ffffff",JADE,2,1.5)+line("M198 38 L194 62 M212 38 L208 62 M190 46 H218 M188 55 H216",JADE,3)
b+=T(142,87,"an octopus?",7.2,RED,700)+T(204,87,"it means #",7.4,JADE,700)
save("im-rare",240,95,b)

# im-same：说“医生”，每次都是同一种人
b=T(120,14,"“a doctor”, asked four times",8,GREY,700)
def doc(x,f): return person(x,48,.95,f)+box(x+4,70,11,9,"#ffffff",RED,1.5,1.2)+line(f"M{x+9.5} 72 V77 M{x+7} 74.5 H{x+12}",RED,1.5)
for i in range(4): b+=doc(20+i*23,GOLD2)
b+=line("M120 28 V80",GREY,1)
for i,f in enumerate((GOLD2,BLUE2,JADE2,RED2)): b+=doc(146+i*24,f)
b+=T(55,92,"what it drew",7.4,RED,700)+T(182,92,"who doctors are",7.4,JADE,700)
save("im-same",240,99,b)
