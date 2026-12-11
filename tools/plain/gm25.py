import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# gm25-family：四个模型
b=T(120,12,"the Gemini 2.X family (Table 1)",7,GREY,700)
cols=[("2.0 Flash-Lite","no","June 2024","8K",GREY,"#fff"),("2.0 Flash","experimental","June 2024","8K",BLUE,BLUE2),("2.5 Flash","dynamic","January 2025","64K",GOLD,GOLD2),("2.5 Pro","dynamic","January 2025","64K",JADE,JADE2)]
b+=T(43,40,"thinking",4.8,GREY,700,"end")+T(43,54,"data cutoff",4.8,GREY,700,"end")+T(43,68,"max output",4.8,GREY,700,"end")
for i,(n,t,k,o,c,f) in enumerate(cols):
    x=46+i*48
    b+=box(x,20,44,12,f,c,2,.8)+T(x+22,28,n,4.8,c,700)
    b+=T(x+22,40,t,4.6,INK,700)+T(x+22,54,k,4.6,INK,700)+T(x+22,68,o,4.6,INK,700)
b+=T(120,84,"all: text, image, video and audio in; about 1M tokens of context",4.8,GREY,700)
save("gm25-family",240,90,b)

# gm25-moe：稀疏混合专家
b=T(120,12,"sparse mixture of experts (Section 2.1)",7,GREY,700)
b+=box(14,40,36,16,BLUE2,BLUE,3,.8)+T(32,50,"token",5.2,BLUE,700)
b+=box(60,40,36,16,GOLD2,GOLD,3,.8)+T(78,50,"router",5.2,GOLD,700)+line("M51 48 H59",GREY,.8,arrow=True)
for i in range(6):
    y=20+i*11; on=i in (1,4)
    b+=box(130,y,46,9,JADE2 if on else "#fff",JADE if on else GREY,2,.8 if on else .5)+T(153,y+6.5,f"expert {i+1}",4.4,JADE if on else GREY,700)
    if on: b+=line(f"M97 48 L129 {y+4.5}",JADE,.9,arrow=True)
b+=T(206,44,"only a few",4.8,INK,700)+T(206,52,"experts run",4.8,INK,700)+T(206,60,"per token",4.8,INK,700)
b+=T(120,96,"total size can grow without raising the cost of each token",5,GREY,700)
save("gm25-moe",240,102,b)

# gm25-elastic：训练中的故障
b=T(120,12,"keeping a giant training run going (Section 2.3)",6.6,GREY,700)
b+=box(14,22,100,38,"#fff",GREY,3,.7)+T(64,33,"before: wait for healthy",4.8,GREY,700)+T(64,41,"machines to be rescheduled",4.8,GREY,700)+T(64,52,"10+ minutes lost",5.4,RED,700)
b+=box(126,22,100,38,JADE2,JADE,3,.8)+T(176,33,"now: keep training on",4.8,JADE,700)+T(176,41,"fewer TPU slices",4.8,JADE,700)+T(176,52,"tens of seconds lost",5.4,JADE,700)
b+=T(120,74,"failures happen several times an hour at this scale",5,INK,700)
b+=T(120,86,"93.4% of the run was spent on actual TPU computation",5,INK,700)
save("gm25-elastic",240,92,b)

# gm25-budget：思考预算（示意）
b=T(120,12,"more thinking tokens, higher accuracy (Figure 4, sketch)",6.4,GREY,700)
b+=line("M30 86 H220",GREY,.6)+line("M30 86 V22",GREY,.6)
import math
pts=[(30+i*19, 80-48*(1-math.exp(-i/3.2))) for i in range(11)]
b+=line("M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts),JADE,1.4)
for x,y in pts[::2]: b+=circ(x,y,1.8,JADE,JADE2,.8)
b+=T(125,96,"thinking budget (tokens, from about 1K to 32K)",4.8,GREY,700)
b+=T(26,54,"accuracy",4.8,GREY,700,"end")
b+=T(196,56,"diminishing",4.4,INK,700)+T(196,63,"returns",4.4,INK,700)
save("gm25-budget",240,102,b)

# gm25-leap：一年里的进步
b=T(120,12,"Gemini 1.5 Pro → 2.5 Pro (Table 3)",7,GREY,700)
rows=[("LiveCodeBench",29.7,74.2),("Aider Polyglot",16.9,82.2),("SWE-bench (multi)",34.2,67.2),("GPQA diamond",58.1,86.4),("AIME 2025",17.5,88.0)]
for i,(l,a,c) in enumerate(rows):
    y=22+i*15
    b+=T(70,y+8,l,4.8,INK,700,"end")
    b+=box(74,y,a*1.6,5,"#fff",GREY,1,.6)+box(74,y+6,c*1.6,5,JADE2,JADE,1,.7)
    b+=T(78+a*1.6,y+4.8,f"{a}%",4.2,GREY,700,"start")+T(78+c*1.6,y+10.8,f"{c}%",4.2,JADE,700,"start")
b+=box(74,99,7,4,"#fff",GREY,1,.6)+T(84,103,"1.5 Pro",4.4,GREY,700,"start")+box(120,99,7,4,JADE2,JADE,1,.7)+T(130,103,"2.5 Pro",4.4,JADE,700,"start")
save("gm25-leap",240,108,b)

# gm25-vs：和其他模型比
b=T(120,12,"Gemini 2.5 Pro vs. the best other model in Table 4",6.6,GREY,700)
rows=[("Aider Polyglot","82.2","79.6 (o3)",1),("GPQA diamond","86.4","83.3 (o3)",1),("Humanity’s Last Exam","21.6","20.3 (o3)",1),("SimpleQA","54.0","48.6 (o3)",1),
      ("LiveCodeBench","74.2","75.8 (o4-mini)",0),("AIME 2025","88.0","92.7 (o4-mini)",0),("MMMU","82.0","82.9 (o3)",0),("SWE-bench, single try","59.6","72.7 (Claude 4 Sonnet)",0)]
b+=T(118,24,"Gemini",4.8,JADE,700)+T(176,24,"best other",4.8,GREY,700)
for i,(l,g,o,w) in enumerate(rows):
    y=32+i*10
    c=JADE if w else RED
    b+=T(94,y,l,4.8,INK,700,"end")+T(118,y,g,5,c,700)+T(176,y,o,4.6,GREY,700)
    b+=T(226,y,"ahead" if w else "behind",4.4,c,700,"end")
b+=T(120,118,"others’ numbers are self-reported; SWE-bench setups differ",4.6,GREY,700)
save("gm25-vs",240,124,b)

# gm25-video：视频 token
b=T(120,12,"fitting longer video into 1M tokens (Section 2.6)",6.6,GREY,700)
b+=box(14,24,96,46,"#fff",GREY,3,.7)+T(62,34,"before",5,GREY,700)
for i in range(4): b+=box(22+i*21,40,17,14,BLUE2,BLUE,1.5,.7)
b+=T(62,64,"258 tokens per frame → ~1 hour",4.6,INK,700)
b+=box(130,24,96,46,JADE2,JADE,3,.8)+T(178,34,"Gemini 2.5",5,JADE,700)
for i in range(4): b+=box(138+i*21,44,9,7,BLUE2,BLUE,1.2,.7)
b+=T(178,64,"66 tokens per frame → ~3 hours",4.6,INK,700)
b+=T(120,84,"fewer tokens per frame, same quality, three times the length",5,INK,700)
save("gm25-video",240,90,b)

# gm25-pokemon：玩宝可梦
b=T(120,12,"Gemini Plays Pokémon: two full runs (Figure 6)",6.6,GREY,700)
b+=T(40,32,"run 1",5,GREY,700,"end")+box(44,26,813*0.2,8,"#fff",GREY,1.5,.7)+T(48+813*0.2,32,"813 h",4.8,GREY,700,"start")
b+=T(40,48,"run 2",5,JADE,700,"end")+box(44,42,406.5*0.2,8,JADE2,JADE,1.5,.8)+T(48+406.5*0.2,48,"406.5 h",4.8,JADE,700,"start")
b+=T(120,64,"run 1: harness still being changed · run 2: fixed harness, fully autonomous",4.6,INK,700)
b+=box(14,72,64,16,GOLD2,GOLD,2,.8)+T(46,81.5,"game RAM → text",4.8,GOLD,700)
b+=box(88,72,64,16,BLUE2,BLUE,2,.8)+T(120,81.5,"Gemini 2.5 Pro",4.8,BLUE,700)
b+=box(162,72,64,16,JADE2,JADE,2,.8)+T(194,81.5,"pathfinder tool",4.8,JADE,700)
b+=line("M79 80 H87",GREY,.8,arrow=True)+line("M153 80 H161",GREY,.8,arrow=True)
b+=T(120,100,"turning vision off barely hurt: the screen was mostly read as text",4.6,GREY,700)
save("gm25-pokemon",240,106,b)

# gm25-inject：间接提示注入
b=T(120,12,"indirect prompt injection test (Section 5.5)",6.8,GREY,700)
b+=box(10,24,56,22,RED2,RED,3,.8)+T(38,33,"attacker’s email",4.8,RED,700)+T(38,40,"hides instructions",4.2,RED,700)
b+=box(92,24,56,22,BLUE2,BLUE,3,.8)+T(120,33,"user: summarize",4.8,BLUE,700)+T(120,40,"my latest email",4.2,BLUE,700)
b+=box(174,24,56,22,GOLD2,GOLD,3,.8)+T(202,33,"Gemini with",4.8,GOLD,700)+T(202,40,"send-email tool",4.2,GOLD,700)
b+=line("M67 35 H91",GREY,.8,arrow=True)+line("M149 35 H173",GREY,.8,arrow=True)
b+=T(120,60,"attack succeeds if Gemini emails the user’s secrets to the attacker",4.8,INK,700)
b+=T(120,74,"best attack success, beam search: 2.5 Flash 4.2% · 2.5 Pro 63.8%",4.8,RED,700)
b+=T(120,86,"the more capable Pro is still the easier one to hijack",4.8,GREY,700)
save("gm25-inject",240,92,b)
print("ok")
