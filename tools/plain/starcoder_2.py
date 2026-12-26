import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))

# sc2-kitchen：开着门的厨房
b=T(120,14,"two restaurants",8,GREY,700)
b+=box(22,28,84,46,"#ffffff",GREY,4,1.6)+box(52,42,24,32,GREY2 if 'GREY2' in globals() else "#e8e6e0",GREY,2,1.4)+circ(71,59,1.6,INK,INK)+T(64,37,"door shut",6.8,INK,700)+T(64,90,"taste it, just trust us",7.2,GREY,700)
b+=box(132,28,88,46,JADE2,JADE,4,1.6)+box(140,40,30,28,"#ffffff",JADE,2,1.3)+rows(145,47,20,3,JADE,7,4)+T(155,37,"recipe",6.8,INK,700)+box(182,48,28,16,GOLD2,GOLD,3,1.4)+line("M188 44 V38 M196 44 V36 M204 44 V38",GREY,1.4)
b+=T(176,90,"come in and look",7.2,JADE,700)
save("sc2-kitchen",240,98,b)

# sc2-cup：小杯子少倒几样
b=T(120,14,"small cup, fewer things",8,GREY,700)
b+=line("M44 36 L49 72 H75 L80 36",INK,1.8)+"".join(circ(x,y,5,JADE2,JADE) for x,y in ((56,64),(68,64),(62,54)))+T(62,88,"small: 17 languages",7.2,JADE,700)
b+=line("M130 26 L138 74 H208 L216 26",INK,1.8)
for i in range(18): b+=circ(146+(i%6)*11,66-(i//6)*12,4.4,(JADE2,GOLD2,BLUE2)[i%3],(JADE,GOLD,BLUE)[i%3],1.2)
b+=T(173,88,"big: all 619",7.2,BLUE,700)
save("sc2-cup",240,96,b)

# sc2-book：散页，和整本书
b=T(120,14,"loose pages, or the whole book",8,GREY,700)
for x,y,c in ((24,30,RED),(52,40,GOLD),(80,28,BLUE)): b+=box(x,y,20,28,"#ffffff",c,1.5,1.4)+rows(x+4,y+8,12,3,c,6,2)
b+=T(62,86,"pages from many books",7.2,GREY,700)+line("M112 48 H130",GREY,1.5,arrow=True)
b+=box(142,30,34,40,"#ffffff",JADE,2,1.6)+box(176,30,34,40,"#ffffff",JADE,2,1.6)+rows(148,40,22,4,JADE,7,2)+rows(182,40,22,4,JADE,7,2)
b+=T(176,86,"now the story makes sense",7.2,JADE,700)
save("sc2-book",240,94,b)

# sc2-ask：换个问法
b=T(120,14,"same helper, same question",8,GREY,700)
b+=box(18,28,86,18,RED2,RED,5,1.4)+T(61,40,"Fix this. Now.",7.4,INK,700)+T(61,66,"22 in 100",10,RED,700)
b+=box(126,24,96,28,JADE2,JADE,5,1.4)+T(174,35.5,"Hi all, I have a bug",7,INK,700)+T(174,46.5,"here. Any ideas?",7,INK,700)+T(174,68,"38.7 in 100",10,JADE,700)
b+=line("M115 24 V74",GREY,1)+T(120,90,"it grew up reading forum chats",7.2,INK,700)
save("sc2-ask",240,98,b)

# sc2-lock：灯亮了，门没锁
b=T(120,14,"it works. is it safe?",8,GREY,700)
for i in range(5):
    x=22+i*42; bad=i in (1,3)
    b+=line(f"M{x} 46 L{x+15} 32 L{x+30} 46",INK,1.6)+box(x+3,46,24,24,GOLD2,INK,1,1.5)
    b+=(box(x+11,54,9,16,"#ffffff",RED,1,1.5)+T(x+15,82,"open",7,RED,700)) if bad else (box(x+11,54,9,16,JADE,JADE,1,1.5)+T(x+15,82,"locked",7,JADE,700))
b+=T(120,95,"lights on in all five, but two doors are open",7.2,INK,700)
save("sc2-lock",240,102,b)

# sc2-note：把错写在本子上
b=T(120,14,"write the mistake down",8,GREY,700)
b+=person(34,46,1.05,JADE2)+line("M58 52 H76",GREY,1.5,arrow=True)
b+=box(84,26,132,48,"#ffffff",INK,3,1.5)
for i,(t,c) in enumerate((("typed one number wrong",RED),("one drill was broken",RED),("this one: we don't know why",GOLD))): b+=T(92,39+i*13,t,7.4,c,700,"start")
b+=T(120,90,"the next person won't trip here",7.2,JADE,700)
save("sc2-note",240,98,b)
