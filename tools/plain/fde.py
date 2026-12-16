import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# fde-gap：部署鸿沟上的桥
b=T(120,14,"the deployment gap",7,GREY,700)
b+=f"<path d='M8 70 H70 V100 H8 Z' fill='{BLUE2}' stroke='{BLUE}' stroke-width='1.4'/>"+f"<path d='M170 70 H232 V100 H170 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.4'/>"
b+=T(39,85,"what models",5,BLUE,700)+T(39,93,"seem able to do",5,BLUE,700)
b+=T(201,85,"what teams",5,JADE,700)+T(201,93,"rely on daily",5,JADE,700)
for i,x in enumerate(range(72,170,14)):
    done=i<4
    b+=box(x,62,12,6,GOLD2 if done else PAPER,GOLD if done else GREY,1.5,1.2,None if done else "2 2")
b+=line("M70 62 Q120 30 170 62",INK,1,"3 3",op=.35)
b+=person(140,40,.8,GOLD2,GOLD)+T(140,22,"FDE",6,GOLD,700)
b+=T(120,114,"build the bridge plank by plank: workflow, data, evals, adoption",4.6,INK,700)
save("fde-gap",240,122,b)

# fde-dev-delta
b=T(120,14,"Dev vs Delta",7,GREY,700)
b+=box(14,24,98,70,BLUE2,BLUE,6,1.2)+T(63,36,"Dev: one capability",5.2,BLUE,700)
for i in range(4): b+=person(30+i*20,60,.6)
b+=box(48,78,30,10,PAPER,BLUE,3,1)+T(63,85.5,"feature",4.4,BLUE,700)
for i in range(4): b+=line(f"M63 78 L{30+i*20} 76",BLUE,.8,op=.6)
b+=box(128,24,98,70,GOLD2,GOLD,6,1.2)+T(177,36,"Delta: one customer",5.2,GOLD,700)
b+=person(177,56,.7)
for i,(dx,dy) in enumerate([(-30,8),(-18,26),(18,26),(30,8)]): b+=box(177+dx-9,56+dy-4,18,8,PAPER,GOLD,2,1)+line(f"M177 60 L{177+dx} {56+dy}",GOLD,.8,op=.6)
b+=T(120,108,"many customers, one feature  |  one customer, many features",4.6,INK,700)
save("fde-dev-delta",240,116,b)

# fde-obsolete：做成 → 底座 → 第二个团队一天
b=T(120,14,"making yourself obsolete",7,GREY,700)
b+=box(12,28,62,34,GOLD2,GOLD,5,1.2)+T(43,42,"team 1",5.4,GOLD,700)+T(43,52,"two months",4.6,INK,700)
b+=line("M76 45 H96",INK,1.4,arrow=True)
b+=box(98,24,44,42,JADE2,JADE,5,1.2)+T(120,40,"shared",5,JADE,700)+T(120,49,"base",5,JADE,700)+T(120,58,"−90% code",4.4,INK,700)
b+=line("M144 45 H164",INK,1.4,arrow=True)
b+=box(166,28,62,34,BLUE2,BLUE,5,1.2)+T(197,42,"team 2",5.4,BLUE,700)+T(197,52,"one day",4.6,INK,700)
b+=sep(74)
b+=box(40,82,160,22,PAPER,RED,5,1.2,"3 2")+T(120,92,"model can't do it yet? define the gap",4.8,RED,700)+T(120,100,"→ research improves the next model",4.6,INK,700)
save("fde-obsolete",240,112,b)

# fde-jagged：锯齿边界
b=T(120,14,"a jagged frontier",7,GREY,700)
pts="20,96 20,40 40,58 58,30 76,64 96,36 114,72 136,34 156,60 176,28 196,66 220,44 220,96"
b+=f"<polygon points='{pts}' fill='{JADE2}' stroke='{JADE}' stroke-width='1.6' stroke-linejoin='round'/>"
b+=T(80,86,"inside: AI helps",5.4,JADE,700)
b+=circ(58,44,4,PAPER,JADE)+T(58,47,"✓",5,JADE,700)+circ(76,50,4,PAPER,RED)+T(76,52.5,"!",5,RED,700)
b+=line("M58 44 L76 50",GREY,1,"2 2")+T(98,26,"same difficulty, opposite result",4.6,RED,700)
b+=T(120,108,"outside the wall, AI still sounds confident",4.8,INK,700)
save("fde-jagged",240,116,b)

# fde-workflow-agent：菜谱 vs 厨师
b=T(120,14,"workflow vs agent",7,GREY,700)
b+=box(12,24,100,74,BLUE2,BLUE,6,1.2)+T(62,36,"workflow = recipe",5.4,BLUE,700)
for i,s in enumerate(["classify","look up","draft"]):
    b+=box(24,44+i*16,76,11,PAPER,BLUE,3,1)+T(62,51.5+i*16,f"{i+1}. {s}",4.6,INK,700)
b+=box(128,24,100,74,GOLD2,GOLD,6,1.2)+T(178,36,"agent = chef",5.4,GOLD,700)
b+=person(178,54,.7)
for dx,dy,t in [(-32,30,"tool"),(0,36,"tool"),(32,30,"tool")]:
    b+=line(f"M178 62 L{178+dx} {54+dy-6}",GOLD,.8,"2 2")+box(178+dx-11,54+dy-6,22,9,PAPER,GOLD,2,1)+T(178+dx,54+dy,t,4,INK,700)
b+=T(120,110,"fixed path, predictable  |  decides its own steps, check in at gates",4.4,INK,700)
save("fde-workflow-agent",240,118,b)

# fde-shadow：跟岗看到的隐形动作
b=T(120,14,"what you see when you sit beside them",6.2,GREY,700)
b+=person(30,46,.9)+T(30,80,"said: 2 min",4.8,BLUE,700)
b+=box(58,26,170,62,PAPER,INK,5,1)
for i,(t,c) in enumerate([("open 4 systems",BLUE),("copy-paste ×12",GOLD),("ask a senior",RED),("wait for reply",GREY),("redo once",RED)]):
    b+=box(66,32+i*11,92,9,PAPER,c,2,1)+T(112,38.5+i*11,t,4.4,c,700)
b+=T(193,58,"seen:",5,INK,700)+T(193,68,"11 min",6.4,RED,700)
b+=T(120,102,"meetings tell you how it should go; shadowing shows how it goes",4.2,INK,700)
save("fde-shadow",240,110,b)

# fde-chain：链路工序条
b=T(120,14,"a chain, step by step",7,GREY,700)
steps=[("receive",3,BLUE),("classify",2,BLUE),("look up",6,GOLD),("judge",5,RED),("draft",6,GOLD),("approve",14,GREY),("reply",2,BLUE),("archive",2,BLUE)]
x=12
for i,(n,t,c) in enumerate(steps):
    w=26
    b+=box(x,30,w,16,PAPER,c,3,1.2)+T(x+13,40.5,n,4,c,700)
    b+=f"<rect x='{x+3}' y='{80-t*2.4}' width='{w-6}' height='{t*2.4}' rx='1.5' fill='{c}' opacity='.75'/>"
    if i<7: b+=line(f"M{x+w} 38 H{x+w+2}",INK,1)
    x+=w+2
b+=line("M10 80 H230",INK,1,op=.4)+T(120,92,"bar = minutes per case; 'approve' is mostly waiting",4.6,INK,700)
b+=T(120,102,"who · input→output · system · time · frequency · rule · cost of error",4,GREY,700)
save("fde-chain",240,110,b)

# fde-value-map：寻宝图
b=T(120,14,"value map = treasure map",7,GREY,700)
b+=line("M14 70 C50 40 80 92 120 62 S190 40 226 64",INK,1.6,"4 3",op=.5)
for x,y,v,f,lab in [(30,56,2,4,"recv"),(62,66,4,4,"class"),(96,72,4,5,"look up"),(128,58,5,2,"judge"),(160,50,4,4,"draft"),(196,54,3,2,"approve")]:
    c=JADE if f>=4 and v>=4 else (GOLD if v>=4 else GREY)
    b+=circ(x,y,3+v*1.6,c if c!=GREY else WARM,c)+T(x,y+2,str(v),4.6,INK if c==GREY else PAPER,700)+T(x,y+18,lab,4.2,INK,700)
b+=T(120,100,"size = value · green = valuable and doable now",4.8,INK,700)
save("fde-value-map",240,108,b)

# fde-quadrant：影响 × 投入
b=T(120,14,"impact × effort",7,GREY,700)
b+=line("M40 98 V24",INK,1.4,arrow=True)+line("M40 98 H226",INK,1.4,arrow=True)
b+=T(26,62,"impact",4.6,INK,700,"middle")+T(214,108,"effort",4.6,INK,700)
b+=box(44,26,88,34,JADE2,JADE,3,1)+T(88,40,"do first",5.4,JADE,700)+T(88,50,"look up · classify · draft",3.8,INK,700)
b+=box(136,26,88,34,GOLD2,GOLD,3,1)+T(180,40,"transform later",5.2,GOLD,700)+T(180,50,"judge liability",3.8,INK,700)
b+=box(44,62,88,34,BLUE2,BLUE,3,1)+T(88,78,"self-serve",5.2,BLUE,700)+T(88,88,"suggest tags",3.8,INK,700)
b+=box(136,62,88,34,WARM,GREY,3,1)+T(180,78,"park it",5.2,GREY,700)+T(180,88,"re-score each quarter",3.8,INK,700)
save("fde-quadrant",240,114,b)

# fde-three-gates
b=T(120,14,"three gates",7,GREY,700)
for i,(n,sub,c) in enumerate([("owner","the key",JADE),("data + samples","the material",GOLD),("success metric","the ruler",BLUE)]):
    x=16+i*72
    b+=box(x,30,62,52,PAPER,c,4,1.4)+f"<path d='M{x+20} 82 V54 A11 11 0 0 1 {x+42} 54 V82' fill='{WARM}' stroke='{c}' stroke-width='1.2'/>"
    b+=T(x+31,42,n,4.8,c,700)+T(x+31,94,sub,4.6,INK,700)
b+=T(120,108,"miss one gate, don't start",4.8,RED,700)
save("fde-three-gates",240,116,b)

# fde-redline
b=T(120,14,"red, amber, green",7,GREY,700)
b+=box(14,24,40,78,INK,INK,8,1)
for i,c in enumerate([RED,GOLD,JADE]): b+=circ(34,40+i*24,9,c,c)
for i,(t1,t2,c) in enumerate([("never","sensitive data to unapproved AI",RED),("ask first","external output, new tools",GOLD),("go","approved tools, drafts reviewed",JADE)]):
    b+=T(64,38+i*24,t1,5.6,c,700,"start")+T(64,46+i*24,t2,4.4,INK,700,"start")
save("fde-redline",240,110,b)

# fde-swimlane
b=T(120,14,"swimlanes and handoffs",7,GREY,700)
lanes=[("customer",BLUE2),("AI",GOLD2),("agent",JADE2),("lead",WARM)]
for i,(n,c) in enumerate(lanes):
    y=22+i*20
    b+=f"<rect x='12' y='{y}' width='216' height='18' fill='{c}' opacity='.6'/>"+T(30,y+12,n,4.8,INK,700)
nodes=[(64,0),(96,1),(128,1),(160,2),(192,3),(210,2)]
for j,(x,l) in enumerate(nodes):
    y=22+l*20+3
    b+=box(x-10,y,20,12,PAPER,INK,2,1)
    if j<len(nodes)-1:
        nx,nl=nodes[j+1]; ny=22+nl*20+9
        c=RED if nl!=l else INK
        b+=line(f"M{x+10} {y+6} L{nx-10} {ny}",c,1.2,arrow=True)
b+=T(120,110,"red arrows cross lanes: handoffs, where things get dropped",4.6,RED,700)
save("fde-swimlane",240,118,b)

# fde-autonomy
b=T(120,14,"four levels of autonomy",7,GREY,700)
labs=[("1 suggest",BLUE),("2 draft, human approves",JADE),("3 auto, spot-check",GOLD),("4 auto, escalate",RED)]
for i,(t,c) in enumerate(labs):
    x=14+i*54
    b+=box(x,40,50,30,PAPER,c,4,1.4 if i!=1 else 2.4)+T(x+25,58,t.split(" ",1)[0],8,c,700)
    b+=T(x+25,82,t.split(" ",1)[1],3.9,INK,700)
b+=line("M20 32 H220",GREY,1.2,arrow=True)+T(120,28,"more trust, earned by evals",4.6,GREY,700)
b+=T(120,100,"lighthouse projects usually start at 2",4.8,JADE,700)
save("fde-autonomy",240,108,b)

# fde-handoff
b=T(120,14,"a handoff card",7,GREY,700)
b+=box(46,24,148,76,PAPER,INK,5,1.4)+line("M46 38 H194",INK,1,op=.3)+T(120,34,"SHIP: AI → agent",5.4,INK,700)
for i,t in enumerate(["what: fields","evidence: sources + doubts","to: on-duty agent","within: 10 min","fallback: back to manual"]):
    b+=T(56,48+i*10.5,t,4.8,RED if i==4 else INK,700,"start")
save("fde-handoff",240,108,b)

# fde-demo-house
b=T(120,14,"show flat vs handover",7,GREY,700)
b+=f"<path d='M20 56 L60 30 L100 56 V96 H20 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.4'/>"+T(60,72,"demo",6,GOLD,700)+T(60,82,"walls may be fake",4.2,INK,700)
b+=f"<path d='M140 56 L180 30 L220 56 V96 H140 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.4'/>"+T(180,62,"production",6,JADE,700)
for i,t in enumerate(["evals","systems","access","monitoring"]): b+=T(180,70+i*6.5,t,4,INK,700)
b+=line("M104 70 H136",INK,1.4,arrow=True)
save("fde-demo-house",240,106,b)

# fde-lane-to-demo
b=T(120,14,"from swimlane to demo",7,GREY,700)
pairs=[("AI box","one model call"),("handoff","fixed fields"),("checkpoint","confirm column"),("system","exported file"),("fallback","mark: manual")]
for i,(a,c) in enumerate(pairs):
    y=26+i*15
    b+=box(16,y,74,11,GOLD2,GOLD,2,1)+T(53,y+8,a,4.6,INK,700)+line(f"M92 {y+5.5} H142",GREY,1.2,arrow=True)+box(146,y,78,11,JADE2,JADE,2,1)+T(185,y+8,c,4.6,INK,700)
save("fde-lane-to-demo",240,108,b)


import math
# fde-demo-clock：半天
b=T(120,14,"half a day",7,GREY,700)
x=14
for mins,c,lab in [(30,BLUE,"define"),(60,GOLD,"build"),(60,JADE,"run 20+ samples"),(60,RED,"fix + demo")]:
    w=mins*212/210
    b+=box(x,40,w-3,26,c,c,3,1)+T(x+(w-3)/2,57,lab,4.8,PAPER,700)+T(x+(w-3)/2,76,f"{mins} min",4.6,INK,700)
    x+=w
b+=T(120,96,"get water flowing first, then tighten every joint",4.8,INK,700)
save("fde-demo-clock",240,104,b)

# fde-five-gaps
b=T(120,14,"five gaps between demo and daily use",6.4,GREY,700)
for i,(t,c) in enumerate([("context",BLUE),("systems",JADE),("reliability",GOLD),("trust",RED),("habits",GREY)]):
    y=24+i*15
    b+=box(14,y,70,12,PAPER,c,3,1.2)+T(49,y+8.5,t,5,c,700)
    b+=line(f"M86 {y+6} H120",GREY,1,"2 2")+T(124,y+8.5,["lesson 6","lesson 7","lesson 9","lessons 5, 10","lesson 11"][i],4.6,INK,700,"start")
b+=T(120,106,"a sunny test drive vs the daily commute",4.6,GREY,700)
save("fde-five-gaps",240,112,b)

# fde-context-desk
b=T(120,14,"set up the desk",7,GREY,700)
b+=box(20,70,200,8,WARM,INK,2,1.2)+line("M30 78 V100 M210 78 V100",INK,1.6)
items=[("instructions",BLUE,26),("examples",JADE,64),("docs",GOLD,102),("tools",RED,140),("history",GREY,178)]
for t,c,x in items:
    b+=box(x,40,34,28,PAPER,c,3,1.2)+T(x+17,57,t,4.2,c,700)
b+=person(120,24,.6)+T(120,98,"too little: can't work · too much: can't find it",4.6,INK,700)
save("fde-context-desk",240,106,b)

# fde-context-budget
b=T(120,14,"more context, less focus",7,GREY,700)
b+=line("M28 86 H220",INK,1.2,arrow=True)+line("M28 86 V24",INK,1.2,arrow=True)
pts=" ".join(f"{28+i*19},{30+((i/9)**2)*52:.1f}" for i in range(10))
b+=f"<polyline points='{pts}' fill='none' stroke='{RED}' stroke-width='1.8'/>"
b+=T(24,22,"recall",4.6,INK,700,"start")+T(214,96,"tokens in context",4.6,INK,700,"end")
b+=box(40,32,64,14,JADE2,JADE,3,1)+T(72,41.5,"small, high-signal",4.4,JADE,700)
save("fde-context-budget",240,104,b)

# fde-three-ways
b=T(120,14,"three ways to bring knowledge",6.6,GREY,700)
for i,(t,sub,c) in enumerate([("hand it over","whole doc in prompt",BLUE),("librarian","retrieve top passages",GOLD),("library card","fetch on demand with tools",JADE)]):
    x=14+i*72
    b+=box(x,28,66,52,PAPER,c,5,1.4)+T(x+33,44,t,5.4,c,700)+T(x+33,56,sub,3.9,INK,700)
b+=T(120,96,"small, stable: hand over · big: retrieve · big, changing: on demand",4,INK,700)
save("fde-three-ways",240,104,b)

# fde-tool-contract
b=T(120,14,"the model asks, your code acts",6.6,GREY,700)
b+=box(14,34,58,34,GOLD2,GOLD,5,1.2)+T(43,50,"model",5.6,GOLD,700)+T(43,60,"decides",4.4,INK,700)
b+=box(91,34,58,34,BLUE2,BLUE,5,1.2)+T(120,50,"your code",5.4,BLUE,700)+T(120,60,"checks + runs",4.4,INK,700)
b+=box(168,34,58,34,JADE2,JADE,5,1.2)+T(197,50,"system",5.6,JADE,700)+T(197,60,"orders, tickets",4.4,INK,700)
b+=line("M72 44 H90",INK,1.2,arrow=True)+line("M149 44 H167",INK,1.2,arrow=True)
b+=line("M167 60 H150",GREY,1.2,arrow=True)+line("M90 60 H73",GREY,1.2,arrow=True)
b+=T(120,86,"call: orders_get_context(order_id)",4.8,INK,700)+T(120,96,"result goes back to the model",4.4,GREY,700)
save("fde-tool-contract",240,104,b)

# fde-tool-design
b=T(120,14,"don't read the whole phone book",6.6,GREY,700)
b+=box(16,28,90,62,PAPER,RED,4,1.2)+T(61,40,"list_contacts",5,RED,700)
for i in range(6): b+=line(f"M24 {48+i*6.5} H98",GREY,1,op=.6)
b+=T(61,98,"everything, every time",4.4,INK,700)
b+=box(134,28,90,62,PAPER,JADE,4,1.2)+T(179,40,"search_contacts",5,JADE,700)
b+=box(148,52,62,12,JADE2,JADE,2,1)+T(179,60,"Zhang San",4.6,INK,700)
b+=T(179,98,"just the page you need",4.4,INK,700)
save("fde-tool-design",240,106,b)

# fde-least-privilege
b=T(120,14,"least privilege",7,GREY,700)
for i in range(5):
    y=86-i*14; ok=i in (1,2)
    b+=box(60,y,120,12,JADE2 if ok else WARM,JADE if ok else GREY,2,1)+T(120,y+8.5,["lobby","orders (read)","drafts (write)","refunds","email out"][i],4.8,JADE if ok else GREY,700)
b+=box(190,46,36,22,GOLD2,GOLD,3,1.2)+T(208,56,"AI",5,GOLD,700)+T(208,64,"badge",4,INK,700)
b+=T(120,106,"only the floors the task needs",4.6,INK,700)
save("fde-least-privilege",240,112,b)

# fde-error-analysis
b=T(120,14,"look, note, group, count",7,GREY,700)
for i in range(5): b+=box(14,26+i*12,58,9,PAPER,INK,2,.8)+line(f"M20 {30.5+i*12} H64",GREY,1,op=.5)
b+=line("M76 52 H96",INK,1.2,arrow=True)
for i,(t,n,c) in enumerate([("missed node",9,RED),("wrong class",7,GOLD),("promised pay",4,BLUE),("tone",3,GREY)]):
    y=26+i*15; w=n*7
    b+=T(100,y+8,t,4.4,INK,700,"start")+f"<rect x='150' y='{y+1}' width='{w}' height='9' rx='2' fill='{c}' opacity='.8'/>"+T(154+w,y+8.5,str(n),4.6,INK,700,"start")
b+=T(120,100,"fix the biggest bucket first",4.8,RED,700)
save("fde-error-analysis",240,108,b)

# fde-checklist
b=T(120,14,"checkmarks, not vibes",7,GREY,700)
b+=box(16,26,96,70,PAPER,GREY,4,1.2)+T(64,40,"score 1-5?",5.4,GREY,700)+T(64,58,"3 or 4 ...?",7,GREY,700)+T(64,76,"two graders disagree",4.4,RED,700)
b+=box(128,26,96,70,PAPER,JADE,4,1.2)
for i,(t,ok) in enumerate([("facts match",1),("no promise",1),("answers ask",0),("next step",1)]):
    b+=T(140,44+i*13,"✓" if ok else "✗",6,JADE if ok else RED,700,"start")+T(152,44+i*13,t,4.8,INK,700,"start")
save("fde-checklist",240,104,b)

# fde-judge
b=T(120,14,"align the AI judge first",7,GREY,700)
b+=person(46,40,.8)+T(46,72,"expert",5,JADE,700)
b+=box(160,30,40,30,GOLD2,GOLD,4,1.2)+T(180,49,"judge",5,GOLD,700)
for i in range(4):
    y=34+i*8
    b+=T(80,y+4,"✓" if i!=2 else "✗",5,JADE,700)+T(146,y+4,"✓" if i not in (2,3) else "✗",5,GOLD,700)
b+=line("M90 52 H140",GREY,1,"2 2")
b+=T(120,88,"compare, fix the prompt, repeat until they agree",4.6,INK,700)+T(120,98,"report pass and fail agreement separately",4.2,GREY,700)
save("fde-judge",240,106,b)

# fde-pass-k
b=T(120,14,"every time vs at least once",6.6,GREY,700)
xs=[30,90,150,210]
for k,(x,pk,pa) in enumerate(zip(xs,[75,94,98,100],[75,56,42,32])):
    b+=f"<rect x='{x-18}' y='{86-pk*0.55:.1f}' width='14' height='{pk*0.55:.1f}' fill='{BLUE}' opacity='.75' rx='2'/>"
    b+=f"<rect x='{x+2}' y='{86-pa*0.55:.1f}' width='14' height='{pa*0.55:.1f}' fill='{RED}' opacity='.85' rx='2'/>"
    b+=T(x,96,f"k={k+1}",4.8,INK,700)
b+=line("M10 86 H230",INK,1,op=.5)
b+=box(60,20,8,8,BLUE,BLUE,2,1)+T(72,27,"pass@k",4.6,INK,700,"start")+box(130,20,8,8,RED,RED,2,1)+T(142,27,"pass^k",4.6,INK,700,"start")
save("fde-pass-k",240,104,b)

# fde-rollout
b=T(120,14,"probation to full trust",7,GREY,700)
for i,(t,c) in enumerate([("shadow",GREY),("review all",BLUE),("spot-check",GOLD),("exceptions",JADE)]):
    x=12+i*56
    b+=box(x,34,50,26,PAPER,c,4,1.4)+T(x+25,50,t,5,c,700)
    if i<3: b+=line(f"M{x+50} 47 H{x+56}",INK,1.2,arrow=True)
b+=line("M200 66 C160 90 80 90 40 66",RED,1.2,"3 3",arrow=True)+T(120,96,"one switch back to manual at every stage",4.6,RED,700)
save("fde-rollout",240,104,b)

# fde-observe
b=T(120,14,"a dashcam for every call",7,GREY,700)
for i,(t,c) in enumerate([("input + docs",BLUE),("tool calls",GOLD),("output",JADE),("version",GREY),("time + cost",RED),("human edits",INK)]):
    x=14+(i%3)*72; y=30+(i//3)*28
    b+=box(x,y,66,22,PAPER,c,3,1.2)+T(x+33,y+14,t,4.8,c,700)
b+=T(120,100,"no record, no diagnosis",4.8,INK,700)
save("fde-observe",240,108,b)

# fde-adoption
b=T(120,14,"why people don't use it",7,GREY,700)
for i,(t,c) in enumerate([("don't know",BLUE),("don't trust",RED),("clunky",GOLD),("no time",GREY),("no reason",JADE)]):
    y=26+i*14; w=200-i*28
    b+=box(120-w/2,y,w,11,PAPER,c,3,1.2)+T(120,y+8,t,4.8,c,700)
b+=T(120,104,"shadow them again to find out which",4.6,INK,700)
save("fde-adoption",240,110,b)

# fde-champions
b=T(120,14,"one champion per team",7,GREY,700)
b+=person(120,24,.7,GOLD2,GOLD)+T(136,30,"FDE",4.6,GOLD,700,"start")
for j,x in enumerate([50,120,190]):
    b+=line(f"M120 52 L{x} 62",GREY,1,"2 2")+person(x,66,.6,JADE2,JADE)
    for dx in (-16,0,16): b+=person(x+dx,86,.45)
b+=T(120,108,"champions answer first, collect feedback",4.6,INK,700)
save("fde-champions",240,114,b)

# fde-measure
b=T(120,14,"three layers of results",7,GREY,700)
for i,(t,sub,c) in enumerate([("use","is anyone using it",BLUE),("process","faster, steadier",GOLD),("business","customers, cost, revenue",JADE)]):
    y=26+i*22
    b+=box(20+i*14,y,200-i*28,18,PAPER,c,3,1.4)+T(120,y+8,t,5.4,c,700)+T(120,y+15,sub,4,INK,700)
b+=T(120,102,"always compare with the baseline",4.8,INK,700)
save("fde-measure",240,108,b)

# fde-floor
b=T(120,14,"one road first, then the network",6.6,GREY,700)
b+=line("M20 70 C60 40 100 80 140 50 S200 40 220 46",INK,3)+T(60,96,"one road, cars running",4.8,INK,700)
for (x1,y1,x2,y2) in [(140,50,170,90),(100,62,112,92),(200,44,226,80)]:
    b+=line(f"M{x1} {y1} L{x2} {y2}",GREY,1.6,"3 3")
b+=T(186,100,"then the standard",4.6,GREY,700)
save("fde-floor",240,108,b)

# fde-octopus
b=T(120,14,"avoid the octopus",7,GREY,700)
b+=circ(120,42,15,GOLD2,GOLD)+T(120,45,"core",5,GOLD,700)
for i in range(7):
    x=24+i*32
    b+=f"<path d='M{112+i*2.7:.1f} 55 Q{(120+x)/2:.1f} 80 {x} 82' fill='none' stroke='{GOLD}' stroke-width='2'/>"
    b+=box(x-12,82,24,9,PAPER,RED,2,1)+T(x,88.5,f"team {i+1}",3.6,RED,700)
b+=T(120,106,"one tentacle per team = endless upkeep",4.6,RED,700)
save("fde-octopus",240,114,b)

# fde-feedback-loop
b=T(120,14,"send field notes back",7,GREY,700)
b+=person(40,48,.8,GOLD2,GOLD)+T(40,78,"FDE in the field",4.6,GOLD,700)
for i,(t,c) in enumerate([("platform / IT",BLUE),("vendors",JADE),("management",GREY)]):
    y=28+i*22
    b+=box(150,y,74,16,PAPER,c,3,1.2)+T(187,y+10.5,t,4.8,c,700)+line(f"M56 {44+i*4} L148 {y+8}",c,1.2,arrow=True)
b+=T(120,104,"what breaks, with evidence",4.8,INK,700)
save("fde-feedback-loop",240,110,b)

# fde-twelve-weeks
b=T(120,14,"twelve weeks",7,GREY,700)
for i,(t,c) in enumerate([("discover",BLUE),("validate",BLUE),("build",GOLD),("eval",GOLD),("launch",JADE),("adopt",JADE)]):
    x=12+i*36
    b+=box(x,36,34,24,c,c,3,1)+T(x+17,51,t,4.4,PAPER,700)+T(x+17,72,f"wk {i*2+1}-{i*2+2}",4.2,INK,700)
b+=T(120,94,"look at the field, raise seedlings, plant, harvest, keep seeds",4.2,GREY,700)
save("fde-twelve-weeks",240,102,b)
print("ok")
