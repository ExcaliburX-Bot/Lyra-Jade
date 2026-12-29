import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# fm-guess：选择题能猜，这种答案猜不中
b=T(120,14,"can you guess it?",8,GREY,700)
for i,t in enumerate("ABCD"): b+=box(20+(i%2)*32,28+(i//2)*22,26,17,GOLD2 if t=="C" else "#ffffff",GOLD if t=="C" else GREY,3,1.4)+T(33+(i%2)*32,39.8+(i//2)*22,t,8,INK,700)
b+=T(49,84,"1 in 4",7.6,RED,700)+line("M100 26 V84",GREY,1)
b+=box(116,34,104,24,JADE2,JADE,3,1.5)+T(168,50,"367707",11,INK,700)+T(168,84,"no way to guess",7.6,JADE,700)
save("fm-guess",240,92,b)

# fm-lock：没有放上网的题，才知道它是不是真的会
b=T(120,14,"keep the questions off the internet",8,GREY,700)
b+=box(24,28,72,40,RED2,RED,4,1.4)+T(60,45,"old test",7.4,INK,700)+T(60,57,"online for years",6.4,GREY,700)
b+=box(144,28,72,40,JADE2,JADE,4,1.4)+T(180,61,"new test",7.4,INK,700)+box(174,39,12,9,JADE,JADE,1.5,1)+line("M176.5 39 V36 C176.5 31.5 183.5 31.5 183.5 36 V39",JADE,1.6)
b+=T(60,84,"maybe it saw the answers",6.8,RED,700)+T(180,84,"locked away",7.2,JADE,700)
save("fm-lock",240,92,b)

# fm-climb：两年，从几乎零分到九成多
b=T(120,14,"best score, out of 100",8,GREY,700)
for i,(t,n,l,c,f) in enumerate((("Nov 2024",2,"under 2",RED,RED2),("Nov 2026",95,"about 95",JADE,JADE2))):
    y=28+i*24; b+=T(54,y+12,t,7.4,INK,700,"end")+box(60,y,max(3,n*1.25),17,f,c,2,1.4)+T(66+n*1.25,y+12,l,7.6,c,700,"start")
b+=T(120,88,"but the test and the rules changed too",7,GREY,700)
save("fm-climb",240,96,b)

# fm-paper：第一次只给一张草稿纸，后来给一百张
b=T(120,14,"how much scratch paper",8,GREY,700)
b+=box(44,36,28,36,"#ffffff",GREY,2,1.4)+line("M49 45 H67 M49 52 H64 M49 59 H66",GREY,1.2)+T(58,88,"then: 1 sheet",7.2,RED,700)
for i in range(9,-1,-1): b+=box(148+i*2.2,38-i*1.4,28,34,"#ffffff",JADE,2,1)
b+=line("M153 47 H171 M153 54 H168 M153 61 H170",GREY,1.2)+T(172,88,"now: 100 sheets",7.2,JADE,700)
save("fm-paper",240,96,b)

# fm-key：答案本，自己也有错
b=T(120,14,"the test itself had mistakes",8,GREY,700)
bad={1,3,6,8}
for i in range(10): b+=box(24+i*19.4,30,16,24,RED2 if i in bad else JADE2,RED if i in bad else JADE,2,1.3)+(cross(32+i*19.4,42,RED,.9) if i in bad else tick(32+i*19.4,42,JADE,1))
b+=T(120,72,"about 4 in 10 problems needed fixing",7.6,RED,700)
save("fm-key",240,82,b)

# fm-pay：出钱办考试的人，自己也来考
b=T(120,14,"who paid for the test?",8,GREY,700)
b+=person(40,42,1,GOLD2)+T(40,83,"paid for it",7,GOLD,700)
b+=line("M60 46 H92",GREY,1.5,arrow=True)+box(98,28,48,38,"#ffffff",INK,3,1.5)+T(122,44,"questions",6.8,INK,700)+T(122,55,"+ answers",6.8,INK,700)
b+=line("M152 46 H182",GREY,1.5,arrow=True)+person(202,42,1,GOLD2)+T(202,83,"also takes it",7,RED,700)
save("fm-pay",240,90,b)
