import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# gm1-native：原生多模态
b=T(120,12,"one model, trained on all kinds of input from the start",6.4,GREY,700)
seq=[("text",BLUE,BLUE2),("image",GOLD,GOLD2),("image",GOLD,GOLD2),("text",BLUE,BLUE2),("audio",RED,RED2),("video",JADE,JADE2),("video",JADE,JADE2),("text",BLUE,BLUE2)]
for i,(t,c,f) in enumerate(seq):
    b+=box(14+i*27,22,24,13,f,c,2,.8)+T(26+i*27,30.5,t,4.6,c,700)
b+=line("M120 37 V45",GREY,.8,arrow=True)
b+=box(60,47,120,16,"#fff",GREY,3,.8)+T(120,57.5,"Transformer decoder (32K context)",5.2,INK,700)
b+=line("M120 65 V73",GREY,.8,arrow=True)
b+=box(78,75,40,13,BLUE2,BLUE,2,.8)+T(98,83.5,"text",4.8,BLUE,700)+box(122,75,40,13,GOLD2,GOLD,2,.8)+T(142,83.5,"image",4.8,GOLD,700)
b+=T(120,98,"video = a sequence of frames; audio = speech features at 16kHz",4.8,GREY,700)
save("gm1-native",240,104,b)

# gm1-sizes：三个尺寸
b=T(120,12,"three sizes of Gemini 1.0 (Table 1)",7,GREY,700)
rows=[("Ultra",JADE,JADE2,"most capable · complex reasoning","size not disclosed"),("Pro",BLUE,BLUE2,"cost and speed balanced","size not disclosed"),("Nano",GOLD,GOLD2,"runs on a phone","1.8B and 3.25B · distilled · 4-bit")]
for i,(n,c,f,d,s) in enumerate(rows):
    y=22+i*24
    b+=box(14,y,48,18,f,c,3,.8)+T(38,y+12,n,7,c,700)
    b+=T(70,y+8,d,5.2,INK,700,"start")+T(70,y+15.5,s,4.8,GREY,700,"start")
save("gm1-sizes",240,98,b)

# gm1-goodput：内存副本恢复
b=T(120,12,"recovering from hardware failures (Section 3)",6.8,GREY,700)
b+=box(14,22,100,40,"#fff",GREY,3,.7)+T(64,33,"before (PaLM, PaLM 2)",5,GREY,700)+T(64,43,"reload from saved",4.8,INK,700)+T(64,51,"checkpoint on disk",4.8,INK,700)
b+=box(126,22,100,40,JADE2,JADE,3,.8)+T(176,33,"Gemini",5,JADE,700)+T(176,43,"copy state from a healthy",4.8,INK,700)+T(176,51,"replica kept in memory",4.8,INK,700)
b+=T(64,76,"goodput 85%",7,GREY,700)+T(176,76,"goodput 97%",7,JADE,700)+line("M98 74 H140",GREY,.8,arrow=True)
b+=T(120,92,"goodput = time spent on useful new steps ÷ total time",4.8,GREY,700)
save("gm1-goodput",240,98,b)

# gm1-routing：不确定性路由的思维链
b=T(120,12,"uncertainty-routed chain of thought",7,GREY,700)
b+=box(10,24,52,20,BLUE2,BLUE,3,.8)+T(36,33,"32 reasoning",4.8,BLUE,700)+T(36,40,"samples",4.8,BLUE,700)
b+=line("M63 34 H78",GREY,.8,arrow=True)
b+=box(80,22,68,24,GOLD2,GOLD,3,.8)+T(114,32,"do enough samples",4.8,GOLD,700)+T(114,40,"agree?",4.8,GOLD,700)
b+=line("M149 30 H164",JADE,.8,arrow=True)+T(156,25,"yes",4.4,JADE,700)
b+=box(166,22,64,14,JADE2,JADE,2,.8)+T(198,31,"majority answer",4.8,JADE,700)
b+=line("M149 42 C156 42 158 52 164 52",RED,.8,arrow=True)+T(151,52,"no",4.4,RED,700)
b+=box(166,46,64,14,RED2,RED,2,.8)+T(198,55,"plain greedy answer",4.8,RED,700)
b+=T(120,78,"the agreement threshold is tuned for each model",5,INK,700)
b+=T(120,88,"on a validation split (Appendix 10.2)",5,INK,700)
save("gm1-routing",240,94,b)

# gm1-mmlu：同一方法下的 MMLU
b=T(120,12,"MMLU under three ways of asking (Figure 9)",6.8,GREY,700)
grp=[("greedy",84.21,83.96),("32 samples, majority",87.29,84.99),("uncertainty-routed",87.29,90.04)]
for i,(l,g,u) in enumerate(grp):
    x=26+i*72
    for j,(v,c,f) in enumerate([(g,BLUE,BLUE2),(u,JADE,JADE2)]):
        h=(v-80)*6
        b+=box(x+j*22,86-h,18,h,f,c,1.5,.8)+T(x+9+j*22,84-h,f"{v}",4.4,c,700)
    b+=T(x+20,95,l,4.6,INK,700)
b+=box(150,100,7,5,BLUE2,BLUE,1,.8)+T(160,104.5,"GPT-4",4.6,BLUE,700,"start")+box(186,100,7,5,JADE2,JADE,1,.8)+T(196,104.5,"Gemini Ultra",4.6,JADE,700,"start")
b+=T(14,104,"bars start at 80",4.2,GREY,700,"start")
save("gm1-mmlu",240,108,b)

# gm1-count：30 / 32 怎么数
b=T(120,12,"“state of the art on 30 of 32 benchmarks”",6.8,GREY,700)
rows=[("text and reasoning","10 / 12",BLUE,"lost: HellaSwag and one more"),("image","9 / 9",GOLD,"only vs. non-fine-tuned models"),("video","6 / 6",JADE,"one task had no prior result"),("speech","5 / 5",RED,"measured on Pro, not Ultra")]
for i,(n,s,c,note) in enumerate(rows):
    y=22+i*17
    b+=T(70,y+9,n,5.2,INK,700,"end")+T(92,y+9,s,6,c,700)+T(112,y+9,note,4.6,GREY,700,"start")
b+=T(120,98,"notes are our reading of the report’s own tables",4.6,GREY,700)
save("gm1-count",240,104,b)

# gm1-alphacode：AlphaCode 2
b=T(120,12,"AlphaCode 2: a Gemini Pro-powered search system",6.6,GREY,700)
st=[("generate","a huge number",BLUE,BLUE2),("filter","run tests",GOLD,GOLD2),("cluster","group alike",GOLD,GOLD2),("rerank","Gemini scorer",JADE,JADE2)]
for i,(a,c2,c,f) in enumerate(st):
    x=12+i*57
    b+=box(x,24,50,24,f,c,3,.8)+T(x+25,34,a,5.4,c,700)+T(x+25,42,c2,4.4,INK,700)
    if i<3: b+=line(f"M{x+51} 36 H{x+56}",GREY,.8,arrow=True)
b+=T(120,64,"solved 43% of problems (AlphaCode: 25%)",5.6,INK,700)
b+=T(120,76,"≈ better than 85% of Codeforces entrants (AlphaCode: 50%)",5,JADE,700)
save("gm1-alphacode",240,84,b)

# gm1-tools：工具调用
b=T(120,12,"same early Gemini Pro, with vs. without tools (Table 15)",6.4,GREY,700)
rows=[("GSM8K",69.7,80.1),("MATH",30.7,41.8),("Natural Questions",59.0,68.0),("RealtimeQA",39.2,70.8)]
for i,(l,a,c) in enumerate(rows):
    y=22+i*17
    b+=T(66,y+8,l,5,INK,700,"end")
    b+=box(70,y,a*1.6,6,"#fff",GREY,1,.6)+box(70,y+7,c*1.6,6,JADE2,JADE,1,.7)
    b+=T(74+a*1.6,y+5.5,f"{a}",4.4,GREY,700,"start")+T(74+c*1.6,y+12.5,f"{c}",4.4,JADE,700,"start")
b+=box(70,94,7,4,"#fff",GREY,1,.6)+T(80,98,"without tools",4.4,GREY,700,"start")+box(130,94,7,4,JADE2,JADE,1,.7)+T(140,98,"with tools",4.4,JADE,700,"start")
save("gm1-tools",240,104,b)

# gm1-fleurs：FLEURS
b=T(120,12,"FLEURS speech recognition, word error rate (lower is better)",6,GREY,700)
rows=[("Gemini Pro, trained on FLEURS",7.6,JADE,JADE2,""),("same, without FLEURS training data",15.8,GOLD,GOLD2,""),("USM",11.8,BLUE,BLUE2,""),("Whisper v3",17.6,GREY,"#fff","")]
for i,(l,v,c,f,n) in enumerate(rows):
    y=22+i*16
    b+=T(108,y+8,l,4.8,INK,700,"end")+box(112,y+2,v*5.4,8,f,c,1.5,.8)+T(116+v*5.4,y+8.5,f"{v}%",4.6,c,700,"start")
    if n: b+=T(232,y+8.5,n,4.2,GREY,700,"end")
b+=T(120,96,"without its training set, Pro still beats Whisper but not USM",5,RED,700)
save("gm1-fleurs",240,102,b)
print("ok")
