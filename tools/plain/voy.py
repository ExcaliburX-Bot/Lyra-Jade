import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# voy-three：三个部件转成一个圈
b=""
for x,t,u,c in [(10,"curriculum","what next?",GOLD),(88,"write code","try, fix",JADE),(166,"skill library","save it",BLUE)]:
    b+=box(x,30,64,40,PAPER,c,6,1.5)+T(x+32,47,t,8,c,700)+T(x+32,61,u,7.5,INK,600)
b+=line("M75 50 H86",INK,1.2,arrow=True)+line("M153 50 H164",INK,1.2,arrow=True)
b+=line("M198 72 C 198 96, 42 96, 42 74",GREY,1.2,dash="3 2",arrow=True)+T(120,102,"next, harder task",7.5,GREY,700)+T(120,18,"GPT-4 stays frozen; the library grows",8,GREY,700)
save("voy-three",240,110,b)

# voy-level：难度刚好
b=T(120,16,"pick a task just above today's skill",8,GREY,700)
for i,(t,c,f) in enumerate([("wood log",JADE,JADE2),("stone pickaxe",JADE,JADE2),("iron pickaxe",GOLD,GOLD2),("diamond",RED,RED2)]):
    b+=box(14+i*54,76-i*14,50,16+i*14,f,c,4,1.3)+T(39+i*54,70-i*14,t,7,c,700)
b+=T(66,106,"done",7.5,JADE,700)+T(147,106,"next",7.5,GOLD,700)+T(201,106,"not yet",7.5,RED,700)
save("voy-level",240,114,b)

# voy-library：键是说明，值是代码
b=box(10,26,82,60,PAPER,BLUE,6,1.4)+T(51,40,"key: description",7.5,BLUE,700)+T(51,56,"craft a stone",7.5,INK,600)+T(51,68,"pickaxe",7.5,INK,600)
b+=line("M94 56 H110",INK,1.2,arrow=True)+box(112,26,118,60,PAPER,JADE,6,1.4)+T(171,40,"value: code",7.5,JADE,700)
for i,t in enumerate(["mineWoodLog(bot)","craftSticks(bot)","craftItem(…)"]): b+=T(120,54+i*11,t,7.5,INK,600,"start")
b+=T(120,16,"one skill in the library",8,GREY,700)+T(120,102,"new skills call old skills",7.5,GREY,700)
save("voy-library",240,110,b)

# voy-feedback：三种反馈
b=box(82,40,76,28,JADE2,JADE,6,1.5)+T(120,58,"code, round n",8,JADE,700)
for x,y,t,u,c,d in [(6,8,"game says","need 2 planks",GOLD,"M58 34 L84 42"),(158,8,"program says","no acacia_axe",RED,"M184 34 L156 42"),(82,86,"critic says","kill 1 more sheep",BLUE,"M120 84 V70")]:
    b+=box(x,y,76,26,PAPER,c,5,1.2)+T(x+38,y+11,t,7.5,c,700)+T(x+38,y+21,u,7,INK,600)+line(d,c,1.2,arrow=True)
save("voy-feedback",240,118,b)

# voy-items：三次试验平均
rows=[("Voyager",62.7,JADE),("AutoGPT",19.3,GOLD),("Reflexion",5.0,GREY),("ReAct",3.3,GREY)]
b=T(120,16,"distinct items after 160 prompts (mean of 3)",8,GREY,700)
for i,(k,v,c) in enumerate(rows):
    y=26+i*20; b+=T(56,y+11,k,8,INK,700,"end")+box(62,y,v*2.2,14,c,c,2,0)+T(66+v*2.2,y+11,f"{v}",8,c,700,"start")
save("voy-items",240,112,b)

# voy-newworld：清空背包，带着技能
b=box(10,28,92,56,PAPER,GOLD,6,1.4)+T(56,44,"world A",8,GOLD,700)+T(56,60,"items + skills",7.5,INK,600)
b+=line("M104 56 H136",INK,1.4,arrow=True)+T(120,46,"skills only",7,JADE,700)
b+=box(138,28,92,56,PAPER,JADE,6,1.4)+T(184,44,"world B",8,JADE,700)+T(184,60,"empty backpack",7.5,INK,600)+T(184,74,"same know-how",7.5,JADE,700)
b+=T(120,16,"zero-shot test",8,GREY,700)+T(120,102,"4 unseen tasks, 3 tries each",7.5,GREY,700)
save("voy-newworld",240,110,b)

# voy-ratio：3.3 倍怎么来的
b=T(120,16,"where does 3.3× come from?",8,GREY,700)
b+=box(12,28,100,50,PAPER,GOLD,6,1.4)+T(62,46,"round first",8,GOLD,700)+T(62,64,"63 / 19 = 3.3",9,INK,700)
b+=box(128,28,100,50,PAPER,JADE,6,1.4)+T(178,46,"divide first",8,JADE,700)+T(178,64,"188 / 58 = 3.2",9,INK,700)
b+=T(120,96,"188 and 58 = totals over 3 trials",7.5,GREY,700)
save("voy-ratio",240,106,b)
