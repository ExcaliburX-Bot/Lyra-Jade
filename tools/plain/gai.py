import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# gai-flip：对人难 / 对 AI 难
b=T(120,16,"hard for whom?",8,GREY,700)
for x,t,h,a in [(12,"law exam",18,44),(126,"look it up online",48,10)]:
    b+=box(x,24,102,72,PAPER,GREY,6,1.1)+T(x+51,38,t,8,INK,700)
    b+=box(x+20,90-h*.9,22,h*.9,GOLD,GOLD,2,0)+box(x+60,90-a*.9,22,a*.9,BLUE,BLUE,2,0)
b+=T(74,108,"gold: people",7.5,GOLD,700)+T(166,108,"blue: AI in 2023",7.5,BLUE,700)
save("gai-flip",240,116,b)

# gai-proof：难做好验
b=box(10,30,96,44,PAPER,RED,6,1.4)+T(58,48,"many small steps",8,RED,700)+T(58,62,"search, read, count",7.5,INK,600)
b+=line("M108 52 H134",INK,1.3,arrow=True)+box(136,30,94,44,PAPER,JADE,6,1.4)+T(183,48,"one short answer",8,JADE,700)+T(183,62,"90",10,INK,700)
b+=T(120,16,"hard to do, easy to check",8,GREY,700)+T(120,94,"wrong anywhere = wrong at the end",7.5,GREY,700)
save("gai-proof",240,102,b)

# gai-levels：三级
b=T(120,16,"three levels",8,GREY,700)
for i,(t,n,u,c) in enumerate([("Level 1","146","≤ 5 steps",JADE),("Level 2","245","5–10 steps",GOLD),("Level 3","75","as long as needed",RED)]):
    y=26+i*24; b+=T(14,y+13,t,8,c,700,"start")+box(58,y+2,int(n)*.34,15,c,c,2,0)+T(62+int(n)*.34,y+13,n,8,c,700,"start")+T(232,y+13,u,7.5,INK,600,"end")
b+=T(120,106,"number of questions",7,GREY,700)
save("gai-levels",240,112,b)

# gai-validate：两个新人重做
b=box(10,34,58,34,PAPER,BLUE,6,1.4)+T(39,48,"author",8,BLUE,700)+T(39,60,"answer: 90",7.5,INK,600)
for y,t in [(18,"checker A"),(58,"checker B")]:
    b+=box(96,y,62,28,PAPER,GOLD,6,1.3)+T(127,y+12,t,8,GOLD,700)+T(127,y+23,"answer: 90",7.5,INK,600)+line(f"M69 51 L94 {y+14}",INK,1.1,arrow=True)+line(f"M159 {y+14} L182 51",INK,1.1,arrow=True)
b+=box(184,36,46,30,JADE2,JADE,6,1.4)+T(207,55,"keep ✓",8,JADE,700)+T(120,104,"disagree → fix the question or drop it",7.5,GREY,700)
save("gai-validate",240,112,b)

# gai-score：2023 年的成绩
b=T(120,16,"score by level, 2023 (%)",8,GREY,700)
for i,(t,h,g) in enumerate([("Level 1",93.9,30.3),("Level 2",91.8,9.7),("Level 3",87.3,0)]):
    x=24+i*72; b+=box(x,88-h*.6,22,h*.6,GOLD,GOLD,2,0)+T(x+11,84-h*.6,h,7.5,GOLD,700)+box(x+28,88-max(g,1)*.6,22,max(g,1)*.6,BLUE,BLUE,2,0)+T(x+39,84-g*.6,g,7.5,BLUE,700)+T(x+25,99,t,7.5,INK,700)
b+=T(72,112,"gold: people",7,GOLD,700)+T(166,112,"blue: GPT-4 + plugins",7,BLUE,700)
save("gai-score",240,120,b)

# gai-chain：一步错全错
b=T(120,16,"90% right at each step",8,GREY,700)
for i,(n,p,c) in enumerate([("1 step","90%",JADE),("5 steps","59%",GOLD),("10 steps","35%",RED)]):
    x=14+i*74; v=int(p[:-1]); b+=box(x,28,62,44,PAPER,c,6,1.4)+T(x+31,45,n,8,INK,700)+T(x+31,62,p,11,c,700)
b+=T(120,90,"0.9 × 0.9 × 0.9 …",8,GREY,700)
save("gai-chain",240,100,b)
