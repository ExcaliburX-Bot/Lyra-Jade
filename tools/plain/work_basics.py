"""「用 AI 做日常工作」七课的插图。运行：python3 tools/plain/work_basics.py"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def face(x,y,r=9,mood=1,fill=JADE2,c=INK):
    m=f"M{x-4} {y+3} Q{x} {y+3+4*mood} {x+4} {y+3}"
    return circ(x,y,r,fill,c,1.4)+circ(x-3,y-2,.9,c,c,.5)+circ(x+3,y-2,.9,c,c,.5)+line(m,c,1.4)
def arrow(x1,y,x2,c=GREY): return line(f"M{x1} {y} H{x2}",c,1.6,arrow=True)
def rows(x,y,w,n,gap=7,c=GREY): return "".join(line(f"M{x} {y+i*gap} H{x+w-(8 if i==n-1 else 0)}",c,1.3) for i in range(n))

# wk-card：漂亮的卡片，妈妈问是谁写的
b=box(18,22,78,52,GOLD2,GOLD,4,1.5)+T(57,38,"Dear Mom",8.5,INK,700)+rows(28,48,58,3,8,GOLD)
b+=arrow(102,48,130)+face(152,48,13,-.2)+box(172,26,58,22,"#ffffff",INK,6,1.2)+T(201,40,"who wrote it?",7.4,INK,700)+line("M172 42 L165 46",INK,1.2)
save("wk-card",240,94,b)

# wk-sorry：别人替你说，和你自己开口
b=T(62,15,"someone else",7.6,GREY,700)+T(180,15,"you",7.6,JADE,700)
b+=person(26,36,.9)+arrow(38,42,52)+person(64,36,.9,GOLD2)+box(74,24,36,16,"#ffffff",GREY,4,1.1)+T(92,35,"sorry",7.2,GREY,700)+T(62,80,"?",12,GOLD,700)
b+=line("M120 20 V80",INK,1,"4 4",op=.25)+person(150,36,.9,JADE2)+box(162,24,38,16,"#ffffff",JADE,4,1.3)+T(181,35,"sorry",7.2,INK,700)+person(216,36,.9)+tick(181,76)
save("wk-sorry",240,90,b)

# wk-list：讲十分钟，手里只要一张纸
b=box(14,20,92,54,"#ffffff",GREY,5,1.2)+rows(22,29,76,6,7.4)+T(60,86,"ten minutes of talk",7.4,GREY,700)+arrow(112,47,136)
b+=box(146,16,78,60,JADE2,JADE,4,1.5)
for i,t in enumerate(("buy fish","buy onions","back by 6")): b+=tick(157,31+i*17,JADE,.8)+T(167,34+i*17,t,8,INK,700,"start")
b+=T(185,88,"one small note",7.4,JADE,700)
save("wk-list",240,96,b)

# wk-whisper：传话传到最后变了样
xs=(30,88,146,204)
b="".join(person(x,46,.95,GOLD2 if i==3 else PAPER) for i,x in enumerate(xs))+"".join(arrow(xs[i]+13,54,xs[i+1]-13) for i in range(3))
b+=box(8,12,62,18,"#ffffff",JADE,4,1.2)+T(39,24,"bring an umbrella",6.6,INK,700)+box(164,12,68,18,RED2,RED,4,1.2)+T(198,24,"bring three people",6.6,INK,700)
save("wk-whisper",240,88,b)

# wk-movie：只说好看，少了一句
b=box(16,22,86,42,"#ffffff",JADE,8,1.4)+T(59,40,"Is it good?",7.6,GREY,700)+T(59,54,"Great!",10,JADE,700)
b+=arrow(108,43,128)+face(150,43,14,-1,RED2)+line("M143 49 V56 M157 49 V56",BLUE,1.6)
b+=box(174,26,56,34,GOLD2,GOLD,4,1.2,"4 3")+T(202,40,"but one part",7,INK,700)+T(202,51,"is scary",7,INK,700)
save("wk-movie",240,84,b)

# wk-orange：一箱橘子，上中下各挑一个
b=box(24,16,76,62,WARM,INK,4,1.6)
for r in range(4):
    for c in range(5):
        pick=(r,c) in ((0,3),(2,1),(3,4)); b+=circ(34+c*14,25+r*14.5,5.6,GOLD if pick else GOLD2,INK if pick else GOLD,1.8 if pick else 1)
for i,(t,y) in enumerate((("top",25),("middle",47),("bottom",69))): b+=arrow(106,y,132)+circ(146,y,7,GOLD,INK,1.5)+T(160,y+3,t,8.2,INK,700,"start")+tick(214,y)
save("wk-orange",240,94,b)

# wk-sum：只说答案，和算给你看
b=T(60,16,"just an answer",7.6,GREY,700)+T(178,16,"show the work",7.6,JADE,700)
b+=box(26,26,68,46,"#ffffff",GREY,5,1.3)+T(60,56,"43?",17,GOLD,700)+line("M120 18 V80",INK,1,"4 4",op=.25)
b+=box(136,26,86,46,JADE2,JADE,5,1.4)+T(179,44,"17 + 26",10,INK,700)+T(179,61,"= 43",11,JADE,700)
save("wk-sum",240,86,b)

# wk-soup：先尝一勺
b=line("M30 40 H110 L102 76 H38 Z",INK,1.8)+box(26,34,88,8,GREY,INK,3,1.2)+line("M52 26 C48 20 56 16 52 10 M70 26 C66 20 74 16 70 10 M88 26 C84 20 92 16 88 10",GREY,1.4)+T(70,62,"big pot",8,INK,700)
b+=arrow(118,50,140)+line("M146 52 C146 64 166 64 166 52 Z",INK,1.6)+line("M166 52 L190 40",INK,2.2)+T(160,80,"one spoon first",7.6,JADE,700)+tick(206,54,JADE,1.4)
save("wk-soup",240,92,b)

# wk-blank：填得满满的作业，有一格是乱写的
b=box(28,12,102,74,"#ffffff",INK,4,1.5)
for i,(t,c) in enumerate((("6.  Paris",INK),("7.  12 km",INK),("8.  a puppy",RED),("9.  blue",INK))): b+=T(40,29+i*16,t,8.4,c,700,"start")+line(f"M38 {33+i*16} H120",GREY,.8,op=.6)
b+=line("M100 58 H148",RED,1.5,arrow=True)+box(152,42,76,32,RED2,RED,5,1.2)+T(190,55,"How long is",7,INK,700)+T(190,66,"the river?",7,INK,700)
save("wk-blank",240,98,b)

# wk-arrow：箭头是真的，走到底是一面墙
b=box(14,30,56,24,GOLD2,GOLD,4,1.5)+T(42,46,"restroom",8,INK,700)+line("M76 42 H150",JADE,3,arrow=True)+person(112,58,.7)
b+="".join(box(168+(8 if r%2 else 0)+c*18,16+r*13,16,11,RED2,RED,1,1) for r in range(5) for c in range(3))+T(40,76,"the sign is real",7.2,GREY,700)
save("wk-arrow",240,90,b)

# wk-cake：外面是蛋糕，里面是纸箱
b=line("M34 40 C40 28 52 44 58 32 C64 22 78 44 84 32 C90 24 100 36 100 42",GOLD,2)+box(34,40,68,34,GOLD2,GOLD,4,1.6)+T(68,61,"pretty",8.4,INK,700)
b+=arrow(108,56,130)+box(140,34,34,40,GOLD2,GOLD,3,1.5)+box(174,34,38,40,"#ffffff",GREY,2,1.5,"4 3")+T(193,52,"empty",7.6,GREY,700)+T(193,63,"box",7.6,GREY,700)
save("wk-cake",240,90,b)

# wk-lamp：一盏灯照一个花瓶，和一柜子塞满
def vase(x,y,s=1,f=JADE2): return f"<g transform='translate({x} {y}) scale({s})'>"+line("M-5 0 H5 M-4 0 C-4 6 -10 8 -10 16 C-10 24 -6 26 -5 28 H5 C6 26 10 24 10 16 C10 8 4 6 4 0",INK,1.6).replace("fill='none'",f"fill='{f}'")+"</g>"
b=line("M58 10 L32 74 H84 Z",GOLD,1,op=.5).replace("fill='none'",f"fill='{GOLD2}'")+box(50,6,16,7,INK,INK,2,1)+vase(58,40,1.05)+tick(100,60,JADE,1.3)
b+=line("M120 12 V82",INK,1,"4 4",op=.25)+box(134,14,88,62,"#ffffff",GREY,3,1.4)+line("M134 45 H222",GREY,1.3)
for r in range(2):
    for c in range(6): b+=vase(143+c*14,22+r*31,.66,WARM)
b+=cross(178,84,RED,.9)
save("wk-lamp",240,92,b)

# wk-door：两扇门，一扇进，一扇出
def door(x,c,f): return box(x,20,36,54,f,c,3,1.7)+circ(x+29,48,1.8,c,c,1)
b=door(40,GOLD,GOLD2)+door(164,JADE,JADE2)+arrow(12,48,34)+box(92,34,56,26,"#ffffff",INK,6,1.5)+T(120,51,"AI",12,INK,700)+arrow(80,48,90)+arrow(150,48,162)+arrow(204,48,226)
b+=T(58,88,"OK to paste?",7.4,INK,700)+T(182,88,"my name on it?",7.4,INK,700)
save("wk-door",240,98,b)

# wk-empty：漂亮的盒子，里面是空的
b=box(28,36,56,40,JADE2,JADE,3,1.6)+line("M56 36 V76 M28 54 H84",GOLD,3)+line("M56 36 C44 20 36 30 56 36 C76 30 68 20 56 36",GOLD,2)+arrow(92,56,114)
b+=box(124,44,52,32,"#ffffff",GREY,3,1.5)+line("M124 44 L112 34 M176 44 L188 34",GREY,1.6)+T(150,64,"nothing",7.8,GREY,700)+face(212,56,12,-.9)
save("wk-empty",240,92,b)
