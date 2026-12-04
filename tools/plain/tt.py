import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

def node(x,y,c,txt="",w=26,h=16,fill=PAPER):
    return box(x-w/2,y-h/2,w,h,fill,c,4,1.3)+(T(x,y+3,txt,7,c,700) if txt else "")

# tt-maze：一条路走到底 vs 看看岔路
b=T(60,14,"chain: one path",8,RED,700)+T(180,14,"tree: peek, pick, back",8,JADE,700)
b+=node(60,28,INK,"start")+line("M60 36 V48",INK,1.2,arrow=True)+node(60,56,INK,"")+line("M60 64 V76",INK,1.2,arrow=True)+node(60,84,RED,"dead end ✗",w=56)
b+=node(180,28,INK,"start")
for x,c,t in [(140,GREY,"✗"),(180,JADE,"✓"),(220,GREY,"?")]:
    b+=line(f"M180 36 L{x} 48",c,1.2,arrow=True)+node(x,56,c,t)
b+=line("M180 64 V76",JADE,1.2,arrow=True)+node(180,84,JADE,"exit ✓",w=44)
b+=line("M120 20 V92",GREY,1,dash="3 3")
save("tt-maze",240,98,b)

# tt-sys：快思考 vs 慢思考
b=box(8,20,104,62,PAPER,BLUE,6,1.4)+T(60,36,"System 1: fast",8,BLUE,700)+T(60,54,"2 + 3 = ?",9,INK,700)+T(60,70,"→ 5, instantly",7.5,INK,600)
b+=box(128,20,104,62,PAPER,JADE,6,1.4)+T(180,36,"System 2: slow",8,JADE,700)+T(180,52,"if I move here…",7.5,INK,600)+T(180,64,"they reply there…",7.5,INK,600)+T(180,76,"try another move",7.5,JADE,700)
b+=T(120,94,"an LM writing word by word ≈ System 1",7.5,GREY,700)
save("tt-sys",240,100,b)

# tt-size：一步太大 / 太小 / 刚好
rows=[("too big","a month in Europe",RED,"can't compare"),("too small","turn left",RED,"can't judge"),("just right","Paris, 3 nights",JADE,"✓")]
b=T(120,14,"how big is one thought?",8,GREY,700)
for i,(k,t,c,v) in enumerate(rows):
    y=24+i*24
    b+=T(46,y+12,k,8,c,700,"end")+box(54,y,104,18,PAPER,c,5,1.2)+T(106,y+12.5,t,7.5,INK,600)+T(166,y+12.5,v,7.5,c,700,"start")
save("tt-size",240,100,b)

# tt-propose：各自想 vs 一起列
b=T(60,14,"5 people, each alone",7.5,RED,700)+T(180,14,"1 list of 5",7.5,JADE,700)
for i,t in enumerate(["hotpot","hotpot","sushi","hotpot","sushi"]):
    y=24+i*14; b+=circ(20,y+6,4,PAPER,INK,1.1)+T(32,y+9,t,7.5,RED if t=="hotpot" else INK,600,"start")
b+=box(140,22,80,72,PAPER,JADE,5,1.2)
for i,t in enumerate(["1. hotpot","2. sushi","3. tacos","4. noodles","5. BBQ"]):
    b+=T(150,36+i*13,t,7.5,INK,600,"start")
b+=line("M120 20 V96",GREY,1,dash="3 3")
save("tt-propose",240,100,b)

# tt-vote：单独打分 vs 放在一起比
b=box(10,26,40,44,PAPER,GREY,5,1.2)+T(30,52,"A",10,INK,700)+T(30,84,"score? 6? 7?",7.5,GREY,700)
b+=T(64,52,"?",14,GREY,700)
b+=box(126,26,40,44,PAPER,JADE,5,1.6)+T(146,52,"A",10,JADE,700)+box(180,26,40,44,PAPER,GREY,5,1.2)+T(200,52,"B",10,INK,700)
b+=T(173,84,"A is better ✓",8,JADE,700)+T(30,16,"rate alone",7.5,GREY,700)+T(173,16,"compare side by side",7.5,JADE,700)
b+=line("M96 20 V90",GREY,1,dash="3 3")
save("tt-vote",240,96,b)

# tt-search：广度优先 vs 深度优先
b=T(60,14,"BFS: glance every room",7.5,BLUE,700)+T(180,14,"DFS: dig deep, back up",7.5,GOLD,700)
b+=node(60,30,INK,"")
for i,x in enumerate([30,60,90]):
    b+=line(f"M60 38 L{x} 52",BLUE,1.2,arrow=True)+node(x,60,BLUE,str(i+1),w=18)
b+=T(60,84,"level by level, keep best b",7,INK,600)
b+=node(180,30,INK,"")
b+=line("M180 38 L156 52",GOLD,1.3,arrow=True)+node(156,60,GOLD,"1",w=18)+line("M156 68 V76",GOLD,1.3,arrow=True)+node(156,84,RED,"✗",w=18)
b+=line("M168 82 C 196 78, 206 66, 204 54",GOLD,1.2,dash="3 2",arrow=True)+node(204,46,GOLD,"2",w=18)
b+=T(218,90,"back",7,GOLD,700)
b+=line("M120 20 V96",GREY,1,dash="3 3")
save("tt-search",240,98,b)

# tt-g24：先试算一步
b=box(80,8,80,18,PAPER,INK,5,1.3)+T(120,20,"4 9 10 13",8.5,INK,700)
items=[(42,"13−9=4","4 4 10","sure",JADE),(120,"4+9=13","10 13 13","maybe",GOLD),(198,"4×9=36","10 13 36","too big",RED)]
for x,e,l,v,c in items:
    b+=line(f"M120 26 L{x} 40",INK,1.1,arrow=True)
    b+=box(x-34,42,68,30,PAPER,c,5,1.3)+T(x,54,e,7.5,INK,700)+T(x,66,"left "+l,7,INK,600)+T(x,84,v,8,c,700)
save("tt-g24",240,92,b)

# tt-first：第一步错，后面全错
b=node(30,48,INK,"4 9 10 13",w=52)+line("M56 48 H74",RED,1.4,arrow=True)
b+=box(76,38,56,20,PAPER,RED,5,1.4)+T(104,51,"4+9=13",8,RED,700)+line("M132 48 H150",GREY,1.2,arrow=True)
b+=box(152,38,40,20,PAPER,GREY,5,1.2,dash="3 3")+T(172,51,"…",9,GREY,700)+line("M192 48 H206",GREY,1.2,arrow=True)+T(222,52,"✗",12,RED,700)
b+=T(120,20,"~60% of CoT samples fail at step 1",8,INK,700)+T(120,82,"no way back once written",7.5,GREY,700)
save("tt-first",240,92,b)

# tt-prune：填字剪枝
b=T(60,14,"T M _ _ _ ?",9,INK,700)
grid=[["T","A","S","K","S"],["M","O","T","O","R"],["","","","",""]]
for r,row in enumerate(grid):
    for c,ch in enumerate(row):
        x=14+c*18; y=24+r*18
        b+=box(x,y,18,18,RED2 if c==0 and r<2 else PAPER,RED if c==0 and r<2 else INK,0,1)+(T(x+9,y+13,ch,9,INK,700) if ch else "")
b+=box(120,30,112,44,PAPER,RED,6,1.4)+T(176,44,"v1 “to heap”: TM___",7.5,INK,700)+T(176,57,"no word fits",7.5,RED,700)+T(176,69,"→ prune, go back",7.5,RED,700)
save("tt-prune",240,86,b)
