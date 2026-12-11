import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# gpq-pipeline：一道题要过五个人
b=T(120,12,"one question, five people before it counts",7,GREY,700)
steps=[("writer",JADE,JADE2),("expert 1",BLUE,BLUE2),("revise",JADE,JADE2),("expert 2",BLUE,BLUE2),("3 non-experts",RED,RED2)]
for i,(n,c,f) in enumerate(steps):
    x=10+i*45
    b+=box(x,22,40,18,f,c,3,.8)+T(x+20,33.5,n,4.6,c,700)
    if i<4: b+=line(f"M{x+40} 31 H{x+45}",GREY,.7,arrow=True)
b+=T(55,50,"same field, answer without seeing the key",4.2,BLUE,700)+T(190,50,"other fields, Google allowed",4.2,RED,700)
b+=T(190,57,"≥15 min each, average 37",4.2,RED,700)
b+=sep(64)
rows=[("Extended",546,"everything released",BLUE,BLUE2),("Main",448,"drop: both experts wrong and all non-experts right",JADE,JADE2),("Diamond",198,"both experts agree, at most 1 of 3 non-experts right",GOLD,GOLD2)]
for i,(n,v,d,c,f) in enumerate(rows):
    y=70+i*11
    b+=box(10,y,v*0.16,8,f,c,1,.6)+T(12,y+5.9,f"{n} {v}",4.4,c,700,"start")+T(102,y+5.9,d,4.1,INK,700,"start")
save("gpq-pipeline",240,106,b)

# gpq-gap：专家与非专家的差距（表 3）
b=T(120,12,"expert vs non-expert accuracy by domain (extended set)",6.4,GREY,700)
rows=[("Biology",105,66.7,43.2),("Physics",227,57.3,32.5),("Chemistry",214,72.0,31.4)]
X=lambda v:70+v*1.6
b+=line(f"M{X(0)} 84 H{X(100)}",INK,.6)
for v in (0,25,50,75,100): b+=T(X(v),91,str(v),4.2,GREY,700)
b+=line(f"M{X(25)} 20 V84",GREY,.5,"2 2")+T(X(25),97,"chance",3.8,GREY,700)
for i,(n,c,e,ne) in enumerate(rows):
    y=28+i*19
    b+=T(64,y+3,f"{n} ({c})",4.6,INK,700,"end")+line(f"M{X(ne)} {y} H{X(e)}",GREY,.8)
    b+=circ(X(e),y,2.4,BLUE2,BLUE,.9)+circ(X(ne),y,2.4,RED2,RED,.9)
    b+=T(X(e)+4,y+1.6,f"{e}",4,BLUE,700,"start")+T(X(ne)-4,y+1.6,f"{ne}",4,RED,700,"end")
    b+=T((X(e)+X(ne))/2,y-3,f"gap {e-ne:.1f}",3.8,INK,700)
b+=circ(150,99,2,BLUE2,BLUE,.8)+T(154,100.6,"expert",4.2,BLUE,700,"start")+circ(185,99,2,RED2,RED,.8)+T(189,100.6,"non-expert",4.2,RED,700,"start")
save("gpq-gap",240,106,b)

# gpq-subsets：子集越“精”，人类分数越失真
b=T(120,12,"human scores move with the filter that built the subset",6.4,GREY,700)
rows=[("Extended 546",64.8,34.1),("Main 448",71.9,30.4),("Diamond 198",81.3,22.1)]
X=lambda v:66+v*1.6
b+=line(f"M{X(0)} 70 H{X(100)}",INK,.6)
for v in (0,25,50,75,100): b+=T(X(v),77,str(v),4.2,GREY,700)
for i,(n,e,ne) in enumerate(rows):
    y=26+i*14
    b+=T(60,y+2,n,4.6,INK,700,"end")+line(f"M{X(ne)} {y} H{X(e)}",GREY,.8)
    b+=circ(X(e),y,2.4,BLUE2,BLUE,.9)+circ(X(ne),y,2.4,RED2,RED,.9)
    b+=T(X(e)+4,y+1.6,f"{e}",4,BLUE,700,"start")+T(X(ne)-4,y+1.6,f"{ne}",4,RED,700,"end")
b+=line(f"M{X(69.7)} 20 V70",GOLD,.8,"2 2")+T(X(69.7),86,"PhD experts recruited later by OpenAI: 69.7 on Diamond",4.2,GOLD,700)
b+=T(120,96,"the subsets were picked using these same validators' answers",4.4,INK,700)
save("gpq-subsets",240,102,b)

# gpq-baselines：模型和人（主集，表 5）
b=T(120,12,"accuracy on the main set (448 questions), Table 5",6.6,GREY,700)
rows=[("Non-expert validators*",30.5,RED,RED2),("GPT-3.5-turbo-16k, few-shot CoT",28.0,GREY,WARM),("Llama-2-70B-chat, few-shot CoT",29.1,GREY,WARM),("GPT-4, few-shot CoT",39.7,JADE,JADE2),("GPT-4 + search (backoff)",41.0,JADE,JADE2),("Expert validators*",72.5,BLUE,BLUE2)]
for i,(n,v,c,f) in enumerate(rows):
    y=20+i*11
    b+=T(96,y+6,n,4.3,c if c!=GREY else INK,700,"end")+box(100,y,v*1.6,7.4,f,c,.8,.6)+T(103+v*1.6,y+5.8,f"{v}",4.2,c if c!=GREY else INK,700,"start")
b+=line(f"M{100+25*1.6} 18 V86",GREY,.6,"2 2")+T(100+25*1.6,92,"chance 25",4,GREY,700)
b+=T(120,100,"* skewed by selection: the main set was filtered using these validators",4,INK,700)
save("gpq-baselines",240,104,b)

# gpq-search：带搜索的 GPT-4 其实靠“回退”
b=T(120,12,"GPT-4 with search on the main set",7,GREY,700)
rows=[("search alone",28.7,"abstains on 37.2%",RED,RED2),("search, fall back to CoT when it abstains",41.0,"the headline number",JADE,JADE2),("few-shot CoT, no search",39.7,"abstains on 4.0%",BLUE,BLUE2)]
for i,(n,v,d,c,f) in enumerate(rows):
    y=24+i*20
    b+=T(14,y,n,4.8,c,700,"start")+box(14,y+3,v*2.6,8,f,c,1,.6)+T(17+v*2.6,y+9,f"{v}%",4.6,c,700,"start")+T(226,y+9,d,4.2,GREY,700,"end")
b+=T(120,94,"answered questions only: 28.7 ÷ 62.8 ≈ 45.7% for search alone",4.6,INK,700)
save("gpq-search",240,100,b)

# gpq-mistakes：第二位专家答错的 191 次，事后怎么说
b=T(120,12,"what the 2nd expert said after seeing the key (191 misses)",6.2,GREY,700)
rows=[("clear mistake identified",48,JADE),("understands the explanation",15,JADE),("good, no reason given",24,JADE),("disclaims expertise",32,GOLD),("expresses doubt",14,GOLD),("answer is arguable",15,RED),("missing assumptions",16,RED),("answer is wrong",23,RED),("feedback missing",4,GREY)]
for i,(n,v,c) in enumerate(rows):
    y=19+i*8.6
    b+=T(96,y+5,n,4.3,c,700,"end")+box(100,y,v*2.2,6,"#fff",c,.9,.5)+T(103+v*2.2,y+5,f"{v}",4.2,c,700,"start")
b+=T(120,101,"question fine 87 · unsure 46 · question bad 54 · missing 4",4.6,INK,700)
save("gpq-mistakes",240,106,b)

# gpq-power：198 道题能分辨多大的差距
b=T(120,12,"how precise is a GPQA score? (95% interval, model near 85%)",6.2,GREY,700)
for i,(n,q,h,c,f) in enumerate([("Main",448,3.3,JADE,JADE2),("Diamond",198,5.0,GOLD,GOLD2)]):
    y=26+i*24
    b+=T(46,y+8,f"{n} ({q})",5,c,700,"end")
    X0=120
    b+=box(X0-h*12,y+2,h*24,10,f,c,2,.8)+line(f"M{X0} {y} V{y+14}",INK,.8)
    b+=T(X0-h*12-3,y+9,f"−{h}",4.4,c,700,"end")+T(X0+h*12+3,y+9,f"+{h}",4.4,c,700,"start")
b+=T(120,84,"on Diamond one question = 0.51 points",5.6,INK,700)
b+=T(120,95,"a 0.6-point lead is about one question",4.6,GREY,700)
save("gpq-power",240,102,b)

# gpq-mix：Diamond 的学科比例被筛歪了（Epoch AI 统计）
b=T(120,12,"share of questions by domain",7,GREY,700)
rows=[("Biology",19.2,9.6,JADE,JADE2),("Chemistry",39.2,47.0,BLUE,BLUE2),("Physics",41.6,43.4,GOLD,GOLD2)]
for j,(lab,idx) in enumerate((("Extended 546 (paper)",1),("Diamond 198 (Epoch AI)",2))):
    y=26+j*26
    b+=T(14,y-3,lab,4.6,INK,700,"start"); x=14
    for r in rows:
        w=r[idx]*2.1
        lab2=f"{r[0]} {r[idx]}%" if w>40 else f"Bio {r[idx]}%"
        b+=box(x,y,w,12,r[4],r[3],1,.6)+T(x+w/2,y+8,lab2,4.2 if w>40 else 3.6,r[3],700); x+=w
b+=T(120,86,"biology drops to 19 questions in Diamond",5,INK,700)
save("gpq-mix",240,94,b)
print("ok")
