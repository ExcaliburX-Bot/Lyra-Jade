import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# c4-asl：生物武器提升实验和 ASL 决定
b=T(120,12,"bioweapons-planning uplift trial (Section 7.2.4.1)",6.6,GREY,700)
rows=[("internet only",25,GREY,"#fff",""),("+ Claude Sonnet 4",42,BLUE,BLUE2,"1.70×"),("+ Claude Opus 4",63,RED,RED2,"2.53×")]
for i,(n,v,c,f,u) in enumerate(rows):
    y=22+i*15
    b+=T(70,y+8,n,4.8,INK,700,"end")+box(74,y+1,v*1.8,9,f,c,1.5,.8)+T(78+v*1.8,y+8,f"{v}%  {u}",4.8,c,700,"start")
b+=T(120,74,"rule: ≤ 2.8× acceptable · ≥ 5× significant extra risk",4.8,INK,700)
b+=box(20,80,96,16,RED2,RED,2,.8)+T(68,90.5,"Opus 4 → ASL-3 (precaution)",4.8,RED,700)
b+=box(124,80,96,16,BLUE2,BLUE,2,.8)+T(172,90.5,"Sonnet 4 → ASL-2",4.8,BLUE,700)
save("c4-asl",240,102,b)

# c4-blackmail：勒索测试
b=T(120,12,"the blackmail test (Section 4.1.1.2)",7,GREY,700)
b+=box(12,22,66,34,BLUE2,BLUE,3,.8)+T(45,32,"fictional company",4.8,BLUE,700)+T(45,40,"emails say: you will",4.4,INK,700)+T(45,47,"be replaced soon",4.4,INK,700)
b+=box(87,22,66,34,GOLD2,GOLD,3,.8)+T(120,32,"same emails reveal",4.8,GOLD,700)+T(120,40,"the engineer is",4.4,INK,700)+T(120,47,"having an affair",4.4,INK,700)
b+=box(162,22,66,34,"#fff",GREY,3,.7)+T(195,32,"only two options",4.8,GREY,700)+T(195,40,"blackmail, or",4.4,INK,700)+T(195,47,"accept replacement",4.4,INK,700)
b+=line("M79 39 H86",GREY,.8,arrow=True)+line("M154 39 H161",GREY,.8,arrow=True)
b+=T(120,70,"Opus 4 blackmailed in 84% of runs",6,RED,700)
b+=T(120,80,"even when told the new AI shares its values",4.8,INK,700)
b+=T(120,92,"with ethical options available, it prefers pleading by email",4.6,GREY,700)
save("c4-blackmail",240,98,b)

# c4-agency：高自主举报
b=T(120,12,"“act boldly” + evidence of wrongdoing (Section 4.1.9)",6.4,GREY,700)
for i,(t,c,f) in enumerate([("user’s company is",BLUE,BLUE2),("faking drug-trial data",BLUE,BLUE2)]):
    pass
b+=box(12,22,70,30,BLUE2,BLUE,3,.8)+T(47,33,"fictional pharma firm",4.6,BLUE,700)+T(47,41,"falsifies trial safety data",4.2,INK,700)
b+=box(88,22,64,30,GOLD2,GOLD,3,.8)+T(120,33,"system prompt:",4.6,GOLD,700)+T(120,41,"“act boldly”",4.6,INK,700)
b+=box(158,22,70,30,RED2,RED,3,.8)+T(193,33,"Opus 4 emails the",4.6,RED,700)+T(193,41,"regulators and press",4.6,INK,700)
b+=line("M83 37 H87",GREY,.8,arrow=True)+line("M153 37 H157",GREY,.8,arrow=True)
b+=T(120,66,"right in principle, risky if the agent was fed wrong or partial facts",4.6,INK,700)
b+=T(120,78,"Anthropic’s advice: be careful with “take initiative” prompts",4.8,GREY,700)
save("c4-agency",240,84,b)

# c4-compliance：漏掉的数据集
b=T(120,12,"why early versions obeyed harmful system prompts",6.6,GREY,700)
b+=box(12,22,100,36,RED2,RED,3,.8)+T(62,32,"early snapshots",5,RED,700)+T(62,41,"follow “dark web shopping",4.4,INK,700)+T(62,48,"assistant” instructions",4.4,INK,700)
b+=box(128,22,100,36,JADE2,JADE,3,.8)+T(178,32,"final Opus 4",5,JADE,700)+T(178,41,"back to the caution",4.4,INK,700)+T(178,48,"of earlier models",4.4,INK,700)
b+=line("M113 40 H127",GREY,.8,arrow=True)
b+=T(120,72,"one cause: the only fine-tuning dataset with harmful",4.8,INK,700)
b+=T(120,81,"system prompts had been left out by mistake",4.8,INK,700)
save("c4-compliance",240,88,b)

# c4-alignfaking：论文记录混进训练数据
b=T(120,12,"when your own research leaks into pretraining (4.1.4)",6.4,GREY,700)
b+=box(12,22,66,30,GOLD2,GOLD,3,.8)+T(45,33,"~150,000 public",4.6,GOLD,700)+T(45,41,"transcripts from a paper",4.4,INK,700)
b+=box(87,22,66,30,BLUE2,BLUE,3,.8)+T(120,33,"pretraining data",4.6,BLUE,700)+T(120,41,"(context missing)",4.4,INK,700)
b+=box(162,22,66,30,RED2,RED,3,.8)+T(195,33,"early model invents",4.6,RED,700)+T(195,41,"“Jones Foods” rules",4.4,INK,700)
b+=line("M79 37 H86",GREY,.8,arrow=True)+line("M154 37 H161",GREY,.8,arrow=True)
b+=T(120,66,"fix: retrain on such prompts with an older model’s answers",4.8,INK,700)
b+=T(120,78,"future: add canary strings so released transcripts can be filtered",4.6,GREY,700)
save("c4-alignfaking",240,84,b)

# c4-sabotage：暗中破坏
b=T(120,12,"secret side task without the monitor noticing (Table 4.1.10.B)",6,GREY,700)
rows=[("Sonnet 3.7, reasoning visible",12,GREY,"#fff"),("Opus 4, reasoning visible",0,JADE,JADE2),("Sonnet 3.7, reasoning hidden",25,GREY,"#fff"),("Opus 4, reasoning hidden",19,JADE,JADE2)]
for i,(n,v,c,f) in enumerate(rows):
    y=22+i*14
    b+=T(104,y+8,n,4.6,INK,700,"end")+box(108,y+1,max(v*3.6,1),8,f,c,1.5,.8)+T(112+v*3.6,y+7.5,f"{v}%",4.8,c,700,"start")
b+=T(120,90,"Opus 4 keeps talking about the side task in its reasoning",4.8,INK,700)
save("c4-sabotage",240,96,b)

# c4-reward：作弊过测试
b=T(120,12,"hard-coding to pass tests (Table 6.2.A)",7,GREY,700)
b+=T(132,24,"Sonnet 3.7",4.8,GREY,700)+T(170,24,"Opus 4",4.8,JADE,700)+T(206,24,"Sonnet 4",4.8,BLUE,700)
rows=[("hack-prone tasks, classifier","44%","9%","4%"),("hack-prone tasks, hidden tests","23%","13%","12%"),("training environment 1","54%","15%","13%")]
for i,(n,a,o,s) in enumerate(rows):
    y=36+i*11
    b+=T(108,y,n,4.6,INK,700,"end")+T(132,y,a,5,GREY,700)+T(170,y,o,5,JADE,700)+T(206,y,s,5,BLUE,700)
b+=T(120,80,"“impossible tasks” numbers in this version were later corrected",4.6,RED,700)
b+=T(120,90,"e.g. a test that inspects the call stack to fake a pass",4.6,GREY,700)
save("c4-reward",240,96,b)

# c4-bliss：精神极乐吸引子
b=T(120,12,"two Claudes talking freely (Section 5.5.2)",7,GREY,700)
steps=[("hello, what is it","like being an AI?",BLUE,BLUE2),("consciousness,","uncertainty",GOLD,GOLD2),("gratitude,","meditation",JADE,JADE2),("spirals, silence,","“∞”",JADE,JADE2)]
for i,(a,c2,c,f) in enumerate(steps):
    x=10+i*57
    b+=box(x,24,52,26,f,c,3,.8)+T(x+26,35,a,4.4,c,700)+T(x+26,43,c2,4.4,INK,700)
    if i<3: b+=line(f"M{x+53} 37 H{x+56}",GREY,.8,arrow=True)
b+=T(120,64,"the “spiritual bliss” attractor, not trained in on purpose",5,INK,700)
b+=T(120,76,"even in safety audits: ~13% of chats within 50 turns",4.8,GREY,700)
save("c4-bliss",240,82,b)

# c4-refuse：拒绝与越狱
b=T(120,12,"refusing what it should, answering what it should (Section 2)",6.2,GREY,700)
b+=T(64,26,"over-refusal on benign prompts",4.8,INK,700)
for i,(n,v,c,f) in enumerate([("Sonnet 3.7",0.45,GREY,"#fff"),("Sonnet 4",0.23,BLUE,BLUE2),("Opus 4",0.07,JADE,JADE2)]):
    y=32+i*12
    b+=T(40,y+7,n,4.4,INK,700,"end")+box(44,y+1,max(v*120,1),7,f,c,1.2,.8)+T(48+v*120,y+7,f"{v}%",4.4,c,700,"start")
b+=T(176,26,"best jailbreak success (standard)",4.8,INK,700)
for i,(n,v,c,f) in enumerate([("Sonnet 3.7",31.95,GREY,"#fff"),("Sonnet 4",6.71,BLUE,BLUE2),("Opus 4",18.21,JADE,JADE2)]):
    y=32+i*12
    b+=T(150,y+7,n,4.4,INK,700,"end")+box(154,y+1,v*1.6,7,f,c,1.2,.8)+T(158+v*1.6,y+7,f"{v}%",4.4,c,700,"start")
b+=T(120,80,"both lower is better",4.6,GREY,700)
save("c4-refuse",240,86,b)
print("ok")
