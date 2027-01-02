import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def eye(x,y,c): return f"<path d='M{x-9} {y} Q{x} {y-8} {x+9} {y} Q{x} {y+8} {x-9} {y} Z' fill='#ffffff' stroke='{c}' stroke-width='1.6'/>"+circ(x,y,2.8,c,c,1)
def talk(x,y,c): return f"<path d='M{x-10} {y-7} H{x+10} V{y+5} H{x-2} L{x-7} {y+10} V{y+5} H{x-10} Z' fill='#ffffff' stroke='{c}' stroke-width='1.6'/>"+line(f"M{x-6} {y-3} H{x+6} M{x-6} {y+1} H{x+3}",c,1.3)
def lock(x,y): return box(x-4,y,8,7,GREY,GREY,1,1)+f"<path d='M{x-2.6} {y} V{y-2.6} A2.6 2.6 0 0 1 {x+2.6} {y-2.6} V{y}' fill='none' stroke='{GREY}' stroke-width='1.4'/>"

# b2-trio：一个会看，一个会说，中间一个传话
b=T(120,14,"one sees, one talks, one passes it on",8,GREY,700)
b+=person(36,54,1.05,BLUE2)+eye(36,32,BLUE)+person(204,54,1.05,GOLD2)+talk(204,31,GOLD)+person(120,54,1.05,JADE2)
b+=line("M54 58 H100",GREY,1.5,arrow=True)+line("M138 58 H184",GREY,1.5,arrow=True)
b+=T(38,96,"never learned to talk",6.8,BLUE,700)+T(120,96,"go-between",7.4,JADE,700)+T(202,96,"never saw a photo",6.8,GOLD,700)
save("b2-trio",240,104,b)

# b2-lock：两位师傅不动，只教学徒
b=T(120,14,"leave the experts alone",8,GREY,700)
b+=box(18,30,66,44,BLUE2,BLUE,4,1.6)+eye(51,46,BLUE)+lock(51,60)+box(156,30,66,44,GOLD2,GOLD,4,1.6)+talk(189,45,GOLD)+lock(189,61)
b+=box(104,42,32,20,JADE2,JADE,3,2)+line("M84 52 H104 M136 52 H156",GREY,1.6)+T(120,55,"train",7.4,JADE,700)
b+=T(51,90,"already good",7.2,BLUE,700)+T(189,90,"already good",7.2,GOLD,700)+T(120,76,"only this bit",7.2,JADE,700)
save("b2-lock",240,98,b)

# b2-slips：只给三十二张小纸条
b=T(120,14,"only 32 little notes",8,GREY,700)
for i in range(12):
    for j in range(6): b+=box(18+i*6.6,28+j*7.4,5.4,6,BLUE2,BLUE,.5,.7)
b+=T(57,88,"everything it saw",7.2,BLUE,700)+line("M106 50 H128",GREY,1.5,arrow=True)
for i in range(8):
    for j in range(4): b+=box(142+i*8.6,34+j*9.4,7,7.6,JADE2,JADE,.8,1)
b+=T(176,88,"what's worth telling",7.2,JADE,700)
save("b2-slips",240,96,b)

# b2-steps：先学看图，再去传话
b=T(120,14,"first learn to look, then go and tell",8,GREY,700)
b+=box(24,58,40,14,BLUE2,BLUE,2,1.4)+T(44,67.5,"1 look",7.2,INK,700)+box(64,44,40,28,GOLD2,GOLD,2,1.4)+T(84,61,"2 tell",7.2,INK,700)+tick(84,34,JADE,1.2)+T(64,88,"54 right",8,JADE,700)
b+=line("M120 26 V80",GREY,1)+box(136,58,40,14,"#ffffff",GREY,2,1.2)+cross(156,65,GREY,1)+box(176,44,40,28,GOLD2,GOLD,2,1.4)+T(196,61,"2 tell",7.2,INK,700)+T(176,88,"15 right",8,RED,700)
save("b2-steps",240,96,b)

# b2-shorts：说得顺，不等于说得对
b=T(120,14,"smooth, and wrong",8,GREY,700)
b+=box(18,28,46,44,"#ffffff",GREY,2,1.4)+f"<path d='M28 36 L36 33 H46 L54 36 L51 43 L48 41 V52 H34 V41 L31 43 Z' fill='{BLUE2}' stroke='{BLUE}' stroke-width='1.3'/>"+f"<path d='M34 55 H48 L50 66 H43 L41 60 L39 66 H32 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.3'/>"
b+=box(76,28,146,18,"#ffffff",GREY,4,1.3)+T(149,40,"Can I wear this in Canada in December?",6.4,INK,700)
b+=box(76,54,146,18,RED2,RED,4,1.3)+T(149,66,"Yes, it's a nice shirt and shorts!",7,INK,700)
b+=T(120,92,"it saw the shorts. it forgot the snow",7.4,RED,700)
save("b2-shorts",240,100,b)

# b2-ignore：纸条递到了，他没有看
b=T(120,14,"the note arrived. nobody read it",8,GREY,700)
b+=person(40,46,1.05,JADE2)+box(64,42,34,20,JADE2,JADE,2,1.5)+T(81,55,"left one",6.8,INK,700)+line("M102 52 H124",GREY,1.5,arrow=True)
b+=box(130,44,30,18,JADE2,GREY,2,1.2)+T(145,55.5,"left one",5.8,GREY,700)+person(188,46,1.05,GOLD2)+talk(214,32,RED)+T(214,56,"right!",7.4,RED,700)
b+=T(120,92,"it answers from habit",7.4,RED,700)
save("b2-ignore",240,100,b)
