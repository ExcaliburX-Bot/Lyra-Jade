import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# mgp-desk：桌面与柜子
b=T(64,16,"desk = context",8,JADE,700)+T(184,16,"cabinet = storage",8,BLUE,700)
b+=box(12,26,104,56,PAPER,JADE,6,1.5)
for i,t in enumerate(["notes","today"]): b+=box(22+i*46,38,38,32,JADE2,JADE,3,1.1)+T(41+i*46,57,t,7.5,INK,700)
b+=box(148,26,80,56,PAPER,BLUE,6,1.5)
for i in range(3): b+=box(156,33+i*16,64,12,BLUE2,BLUE,2,1)
b+=T(188,42,"2023",7,INK,600)+T(188,58,"2022",7,INK,600)+T(188,74,"…",7,INK,600)
b+=line("M118 46 H146",INK,1.2,arrow=True)+line("M146 64 H118",INK,1.2,arrow=True)
b+=T(120,102,"small and fast ↔ huge, must be fetched",7.5,GREY,700)
save("mgp-desk",240,110,b)

# mgp-layout：上下文分三块
b=T(120,16,"what the model sees each time",8,GREY,700)
for x,w,t,u,c,f in [(10,64,"instructions","read-only",GREY,WARM),(78,64,"notebook","model edits it",JADE,JADE2),(146,84,"message queue","old ones leave",GOLD,GOLD2)]:
    b+=box(x,28,w,44,f,c,5,1.4)+T(x+w/2,47,t,8,INK,700)+T(x+w/2,62,u,7,INK,600)
b+=line("M188 74 V88",GOLD,1.2,arrow=True)+T(120,102,"evicted messages stay searchable outside",7.5,GREY,700)
save("mgp-layout",240,110,b)

# mgp-pressure：70% 警告，100% 清理
b=T(120,16,"context window filling up",8,GREY,700)+box(14,32,212,22,PAPER,INK,5,1.3)
b+=box(15,33,147,20,JADE2,JADE2,4,0)+box(162,33,63,20,GOLD2,GOLD2,2,0)
b+=line("M162 28 V60",GOLD,1.5)+line("M225 28 V60",RED,1.5)
b+=T(162,72,"70%: warning",7.5,GOLD,700)+T(226,86,"100%: flush half, keep a summary",7.5,RED,700,"end")+T(88,46,"save what matters",7.5,JADE,700)
save("mgp-pressure",240,96,b)

# mgp-chain：连续调用
b=T(120,16,"one question, several steps",8,GREY,700)
for i,(t,c) in enumerate([("search p.1",BLUE),("search p.2",BLUE),("answer",JADE)]):
    x=12+i*78; b+=box(x,30,60,26,PAPER,c,6,1.4)+T(x+30,46,t,8,c,700)
    if i<2: b+=line(f"M{x+61} 43 H{x+76}",INK,1.2,arrow=True)
b+=T(81,72,"heartbeat = keep going",7.5,GOLD,700)+T(198,72,"no flag = stop",7.5,GREY,700)
save("mgp-chain",240,84,b)

# mgp-dmr：记不记得
rows=[("GPT-3.5 Turbo",38.7,66.9),("GPT-4",32.1,92.5),("GPT-4 Turbo",35.3,93.4)]
b=T(120,16,"remembering old chats (accuracy %)",8,GREY,700)
for i,(k,x,y) in enumerate(rows):
    Y=26+i*26; b+=T(72,Y+13,k,7.5,INK,700,"end")+box(78,Y,x*1.2,9,GREY,GREY,2,0)+T(82+x*1.2,Y+8,x,7,GREY,700,"start")+box(78,Y+11,y*1.2,9,JADE,JADE,2,0)+T(82+y*1.2,Y+19,y,7,JADE,700,"start")
b+=T(92,112,"grey: summary only",7,GREY,700)+T(184,112,"green: MemGPT",7,JADE,700)
save("mgp-dmr",240,120,b)

# mgp-one：72% 与 70% 差一道题
b=T(120,16,"50 questions: 36 right vs 35 right",8,GREY,700)
for r,(n,c,t) in enumerate([(36,JADE,"MemGPT"),(35,BLUE,"GPT-4 + 10 docs")]):
    y=28+r*38; b+=T(14,y+4,t,7.5,c,700,"start")
    for i in range(50): b+=f"<rect x='{14+(i%25)*8.5}' y='{y+9+(i//25)*9}' width='6.5' height='6.5' rx='1.5' fill='{c if i<n else WARM}'/>"
save("mgp-one",240,104,b)

# mgp-nest：线索套线索
b=T(120,16,"the value is another key",8,GREY,700)
for i,(k,c) in enumerate([("831…",BLUE),("5b8…",BLUE),("f37…",JADE)]):
    x=16+i*78; b+=box(x,32,52,26,PAPER,c,6,1.5)+T(x+26,49,k,9,c,700)
    if i<2: b+=line(f"M{x+53} 45 H{x+76}",INK,1.3,arrow=True)
b+=T(120,78,"look up, then look up again, until it stops",7.5,GREY,700)
save("mgp-nest",240,90,b)
