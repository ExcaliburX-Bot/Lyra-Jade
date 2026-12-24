import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# tau-tri：客人、客服、系统
b=box(10,34,56,36,PAPER,GOLD,6,1.5)+T(38,50,"customer",8,GOLD,700)+T(38,62,"(an AI)",7,INK,600)
b+=box(92,34,56,36,JADE2,JADE,6,1.6)+T(120,50,"agent",8,JADE,700)+T(120,62,"being tested",7,INK,600)
b+=box(174,34,56,36,PAPER,BLUE,6,1.5)+T(202,50,"database",8,BLUE,700)+T(202,62,"orders…",7,INK,600)
b+=line("M68 47 H90",INK,1.1,arrow=True)+line("M90 58 H68",INK,1.1,arrow=True)+line("M150 47 H172",INK,1.1,arrow=True)+line("M172 58 H150",INK,1.1,arrow=True)
b+=T(79,28,"chat",7.5,GREY,700)+T(161,28,"tools",7.5,GREY,700)+T(120,90,"rule book in hand the whole time",7.5,RED,700)
save("tau-tri",240,100,b)

# tau-state：只看最后的账本
b=T(120,16,"different chats, same final record",8,GREY,700)
for y,d in [(28,"M12 38 C 40 20, 70 60, 100 40 S 130 44, 150 46"),(58,"M12 70 C 50 90, 80 50, 110 76 S 136 60, 150 54")]:
    b+=line(d,GOLD if y==28 else BLUE,1.6,arrow=True)
b+=box(154,32,74,34,JADE2,JADE,6,1.5)+T(191,47,"refund $54.04",7.5,JADE,700)+T(191,59,"= pass",7.5,INK,700)
b+=T(120,102,"the path is free, the outcome is not",7.5,GREY,700)
save("tau-state",240,110,b)

# tau-hat：8 次都对
b=T(66,16,"pass@8: once is enough",7.5,BLUE,700)+T(178,16,"pass^8: all must pass",7.5,JADE,700)
seq=[1,1,0,1,1,1,0,1]
for ox in (18,130):
    for i,v in enumerate(seq):
        x=ox+(i%4)*24; y=28+(i//4)*24; b+=box(x,y,20,20,JADE2 if v else RED2,JADE if v else RED,4,1.2)+T(x+10,y+14,"✓" if v else "✗",10,JADE if v else RED,700)
b+=T(66,94,"counts as a pass",8,BLUE,700)+T(178,94,"counts as a fail",8,RED,700)+line("M120 22 V98",GREY,1,dash="3 3")
save("tau-hat",240,104,b)

# tau-mix：为什么不是 2%
b=T(120,16,"why 61% does not become 2%",8,GREY,700)
b+=T(12,38,"easy tasks: right every time",7.5,JADE,700,"start")+box(12,43,60,12,JADE,JADE,2,0)
b+=T(12,70,"shaky tasks: sometimes",7.5,GOLD,700,"start")+box(12,75,96,12,GOLD,GOLD,2,0)
b+=T(12,102,"hard tasks: never",7.5,RED,700,"start")+box(12,107,60,12,RED,RED,2,0)
b+=T(176,53,"stay",8,JADE,700)+T(176,85,"fall away",8,GOLD,700)+T(176,117,"already lost",8,RED,700)
save("tau-mix",240,128,b)

# tau-fail：36 次失败
b=T(120,16,"36 failed chats, by cause",8,GREY,700)
for i,(t,n,c) in enumerate([("wrong detail",12,BLUE),("broke a rule",9,RED),("wrong info",8,GOLD),("half done",7,JADE)]):
    y=26+i*20; b+=T(70,y+12,t,7.5,INK,700,"end")+box(76,y+2,n*11,13,c,c,2,0)+T(80+n*11,y+12,n,8,c,700,"start")
save("tau-fail",240,112,b)

# tau-rules：拿走规则
b=T(120,16,"take the rule book away (GPT-4o)",8,GREY,700)
for i,(t,a,z) in enumerate([("shop",61.2,56.8),("airline",33.2,10.8)]):
    y=30+i*36; b+=T(44,y+16,t,8,INK,700,"end")+box(50,y,a*2,11,JADE,JADE,2,0)+T(54+a*2,y+9,a,7.5,JADE,700,"start")+box(50,y+13,z*2,11,GREY,GREY,2,0)+T(54+z*2,y+22,z,7.5,GREY,700,"start")
b+=T(76,110,"green: with rules",7,JADE,700)+T(172,110,"grey: without",7,GREY,700)
save("tau-rules",240,118,b)

# tau-once：一次机会
b=T(120,16,"only one exchange call per order",8,GREY,700)
b+=box(12,28,100,44,PAPER,RED,6,1.4)+T(62,44,"keyboard now…",8,RED,700)+T(62,60,"thermostat? too late",7.5,INK,600)
b+=box(128,28,100,44,PAPER,JADE,6,1.4)+T(178,44,"“anything else?”",8,JADE,700)+T(178,60,"then swap both",7.5,INK,600)
save("tau-once",240,84,b)
