import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# rfx-loop：做、判、想、再做
b=""
for i,(t,u,c) in enumerate([("try","do the task",JADE),("check","pass or fail",GOLD),("reflect","why? what next?",BLUE)]):
    x=10+i*78; b+=box(x,30,64,38,PAPER,c,6,1.5)+T(x+32,46,t,8.5,c,700)+T(x+32,59,u,7,INK,600)
    if i<2: b+=line(f"M{x+65} 49 H{x+76}",INK,1.2,arrow=True)
b+=line("M198 70 C 198 96, 42 96, 42 72",BLUE,1.3,dash="3 2",arrow=True)+T(120,104,"carry the note into the next try",7.5,BLUE,700)+T(120,18,"the model itself never changes",8,GREY,700)
save("rfx-loop",240,112,b)

# rfx-note：分数与评语
b=T(62,16,"just a score",8,GREY,700)+T(178,16,"a written note",8,JADE,700)
b+=box(14,26,96,54,PAPER,GREY,6,1.3)+T(62,60,"✗",22,RED,700)
b+=box(130,26,96,54,PAPER,JADE,6,1.5)
for i,t in enumerate(["lamp is on desk 1.","get the mug,","then use the lamp."]): b+=T(138,42+i*13,t,7.5,INK,600,"start")
b+=T(120,98,"both say “wrong”, only one says what to do",7.5,GREY,700)
save("rfx-note",240,106,b)

# rfx-alf：家务任务曲线
b=T(120,14,"household tasks solved (%)",8,GREY,700)
X=lambda i:30+i*17; Y=lambda v:92-(v-60)*1.8
r=[62.7,77,83,84,87,88,92,94,95.5,96.3,97]; a=[62.7,70,72.5,73,74,74.6,75.4,75.4]
b+=line("M"+" L".join(f"{X(i)} {Y(v):.1f}" for i,v in enumerate(r)),JADE,2)+line("M"+" L".join(f"{X(i)} {Y(v):.1f}" for i,v in enumerate(a)),GREY,1.6,dash="4 3")
b+=line("M26 94 H214",INK,1,op=.5)+T(205,22,"97",8,JADE,700,"start")+T(154,68,"75",8,GREY,700,"start")+T(66,40,"with notes",7.5,JADE,700)+T(120,84,"just retrying",7.5,GREY,700)+T(120,106,"number of retries →",7,GREY,600)
save("rfx-alf",240,112,b)

# rfx-tests：拆掉一半
b=T(120,14,"50 hard Rust problems: solved",8,GREY,700)
for i,(t,n,c) in enumerate([("nothing added",30,GREY),("notes, no tests",26,RED),("tests, no notes",30,GOLD),("both",34,JADE)]):
    y=22+i*20; b+=T(84,y+12,t,7.5,INK,700,"end")+box(90,y+2,n*3.6,13,c,c,2,0)+T(94+n*3.6,y+12,n,8,c,700,"start")
save("rfx-tests",240,108,b)

# rfx-false：测试放过了错的
b=T(120,16,"when its own tests say “pass”",8,GREY,700)
for x,t,n,c in [(14,"HumanEval",1,JADE),(128,"MBPP",16,RED)]:
    b+=T(x+49,32,t,8,INK,700)
    for i in range(100): b+=f"<rect x='{x+(i%20)*4.9:.1f}' y='{38+(i//20)*8}' width='3.8' height='6' rx='1' fill='{RED if i<n else JADE2}'/>"
    b+=T(x+49,92,f"{n} in 100 is wrong",7.5,c,700)
save("rfx-false",240,100,b)

# rfx-hint：有人告诉你错了
b=box(12,28,100,50,PAPER,GOLD,6,1.4)+T(62,44,"told: “wrong”",8,GOLD,700)+T(62,60,"→ think again",7.5,INK,600)+T(62,72,"often helps",7.5,JADE,700)
b+=box(128,28,100,50,PAPER,GREY,6,1.4)+T(178,44,"told nothing",8,GREY,700)+T(178,60,"→ is it even wrong?",7.5,INK,600)+T(178,72,"may change a right one",7,RED,700)
b+=T(120,16,"who says it was wrong?",8,GREY,700)
save("rfx-hint",240,90,b)
