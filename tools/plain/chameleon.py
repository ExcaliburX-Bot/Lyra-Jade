import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def eye(x,y,c): return f"<path d='M{x-9} {y} Q{x} {y-8} {x+9} {y} Q{x} {y+8} {x-9} {y} Z' fill='#ffffff' stroke='{c}' stroke-width='1.6'/>"+circ(x,y,2.8,c,c,1)
def talk(x,y,c): return f"<path d='M{x-10} {y-7} H{x+10} V{y+5} H{x-2} L{x-7} {y+10} V{y+5} H{x-10} Z' fill='#ffffff' stroke='{c}' stroke-width='1.6'/>"+line(f"M{x-6} {y-3} H{x+6} M{x-6} {y+1} H{x+3}",c,1.3)

# cha-one：不用传话，一个人从小就会
b=T(120,14,"one mind, from day one",8,GREY,700)
b+=person(34,54,.95,BLUE2)+person(60,54,.95,JADE2)+person(86,54,.95,GOLD2)+eye(34,33,BLUE)+talk(86,32,GOLD)+T(60,96,"three, passing notes",7,GREY,700)
b+=line("M120 26 V88",GREY,1)+person(180,54,1.15,JADE2)+eye(160,34,BLUE)+talk(203,33,GOLD)+T(180,96,"one, does both",7.4,JADE,700)
save("cha-one",240,104,b)

# cha-tiles：把照片拼成编了号的小方块
b=T(120,14,"a photo, in numbered tiles",8,GREY,700)
b+=box(16,28,48,48,"#ffffff",BLUE,2,1.5)+circ(50,40,5,GOLD2,GOLD,1.2)+f"<path d='M18 74 L34 50 L44 62 L50 56 L62 74 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.3'/>"
b+=line("M70 52 H88",GREY,1.5,arrow=True)
num=["17","902","902","5","17","640","33","5","88","88","71","640","4","88","4","71"]
for i in range(4):
    for j in range(4):
        k=num[j*4+i]; b+=box(96+i*17,24+j*14,15,12,[BLUE2,GOLD2,JADE2,JADE2][j],INK,1,.8)+T(103.5+i*17,32.6+j*14,k,5.6,INK,700)
b+=T(200,40,"tile box",7.2,GREY,700)
for i in range(5):
    for j in range(4): b+=box(181+i*8,46+j*8,6.4,6.4,[BLUE2,GOLD2,JADE2,RED2][(i+j)%4],GREY,.6,.6)
b+=T(40,92,"photo",7.4,BLUE,700)+T(129,92,"a row of numbers",7.4,JADE,700)
save("cha-tiles",240,98,b)

# cha-line：字和图排成一队
b=T(120,14,"words and tiles, in one line",8,GREY,700)
x=14
for w,t in (("Here",26),("is",16),("bread",30)): b+=box(x,40,t,18,GOLD2,GOLD,2,1.2)+T(x+t/2,52,w,7,INK,700); x+=t+4
for i in range(5): b+=box(x,40,13,18,BLUE2,BLUE,1,1.2)+box(x+3,45,7,8,[JADE2,GOLD2,GOLD2,RED2,JADE2][i],BLUE,1,.6); x+=15
x+=2
for w,t in (("Bake",26),): b+=box(x,40,t,18,GOLD2,GOLD,2,1.2)+T(x+t/2,52,w,7,INK,700); x+=t+4
b+=T(x+6,53,"?",12,RED,700)
b+=T(120,82,"always the same game: what comes next?",7.4,JADE,700)
save("cha-line",240,92,b)

# cha-sign：小字拼不出来
b=T(120,14,"tiles are bad at small print",8,GREY,700)
b+=box(24,28,72,46,"#ffffff",BLUE,2,1.5)+T(60,46,"MILK",12,INK,700)+T(60,62,"best before 12 May",6.4,INK,700)+line("M104 51 H130",GREY,1.5,arrow=True)
b+=box(142,28,72,46,"#ffffff",GREY,2,1.5)+T(178,46,"MILK",12,INK,700)
import random; random.seed(3)
for i in range(13): b+=box(150+i*4.3,57+random.choice([0,1,2]),3.2,random.choice([3,4,5]),GREY,GREY,.4,.3)
b+=T(60,90,"the photo",7.2,BLUE,700)+T(178,90,"what it kept",7.2,RED,700)
save("cha-sign",240,97,b)

# cha-loud：两个人越说越大声
b=T(120,14,"each a little louder than the other",8,GREY,700)
b+=person(40,56,1.05,BLUE2)+person(200,56,1.05,GOLD2)
for i,r in enumerate((8,14,20)): b+=line(f"M{54+i*9} {50-r*.6} Q{60+i*9} 50 {54+i*9} {50+r*.6}",BLUE,1.4+i*.5)+line(f"M{186-i*9} {50-r*.6} Q{180-i*9} 50 {186-i*9} {50+r*.6}",GOLD,1.4+i*.5)
b+=box(104,36,32,30,RED2,RED,4,1.6)+T(120,55,"stop",8.4,RED,700)
b+=T(40,94,"pictures",7.2,BLUE,700)+T(200,94,"words",7.2,GOLD,700)+T(120,82,"volume down, both",7.2,JADE,700)
save("cha-loud",240,101,b)

# cha-score：同一场比赛，两个分数
b=T(120,14,"same contest, two scores",8,GREY,700)
def bar(y,v,c,f,l,lab): return T(84,y+9,lab,7,INK,700,"end")+box(92,y,100,12,"#ffffff",GREY,1,1)+box(92,y,v,12,f,c,1,1.2)+T(200,y+9.4,l,8,c,700,"start")
b+=bar(32,52,JADE,JADE2,"52","all questions")+bar(56,47,RED,RED2,"47","with a photo")
b+=line("M142 26 V74",INK,1.2)+T(142,86,"50 = a draw",7,GREY,700)
save("cha-score",240,94,b)
