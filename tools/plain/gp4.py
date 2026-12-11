import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import math; from pic import *

# gp4-secret：没公开的
b=T(120,12,"what the report leaves out (Section 2)",7,GREY,700)
items=["model size","architecture","hardware","training compute","dataset","training method"]
for i,t in enumerate(items):
    x=14+(i%3)*74; y=24+(i//3)*28
    b+=box(x,y,66,20,"#fff",GREY,3,.7)+T(x+33,y+13,t,5.4,GREY,700)
    b+=line(f"M{x+4} {y+10} H{x+62}",RED,1.0)
b+=T(120,90,"reason given: competition and safety",5.6,RED,700)
b+=T(120,100,"what it does share: results, limits, safety work",5.2,INK,700)
save("gp4-secret",240,106,b)

# gp4-predict：用小模型预测大模型（示意）
b=T(120,12,"predict the big run from runs 1,000–10,000× smaller",6.6,GREY,700)
X=lambda c:24+c*30; Y=lambda l:96-l*14
pts=[(0,4.6),(1,4.1),(2,3.65),(3,3.25),(4,2.9)]
b+=line(f"M{X(0)} {Y(4.6)} L{X(6.2)} {Y(2.15)}",GREY,.8,dash=True)
for c,l in pts: b+=circ(X(c),Y(l),2.2,BLUE,BLUE2,.8)
b+=circ(X(6),Y(2.25),3.2,JADE,JADE2,.9)+T(X(6),Y(2.25)-6,"GPT-4",5.4,JADE,700)
b+=T(X(0)+2,Y(4.6)+10,"small runs",5,BLUE,700,"start")
b+=T(232,30,"lower loss is better",4.6,GREY,700,"end")
b+=T(120,90,"fitted line → GPT-4’s final loss, before it finished",5.4,INK,700)
b+=T(120,100,"illustration of Figures 1 and 2",4.8,GREY,700)
save("gp4-predict",240,106,b)

# gp4-exams：考试百分位
b=T(120,12,"percentile among test takers (Table 1)",7,GREY,700)
rows=[("Uniform Bar Exam",90,10),("LSAT",88,40),("GRE Quantitative",80,25),("GRE Verbal",99,63),("AP Calculus BC",43,0),("Codeforces",5,5)]
for i,(l,a,c) in enumerate(rows):
    y=20+i*13
    b+=T(70,y+7,l,4.8,INK,700,"end")
    b+=box(74,y,a*1.3,5,JADE2,JADE,1,.7)+box(74,y+6,max(c*1.3,0.8),4,"#fff",GREY,1,.6)
    b+=T(78+a*1.3,y+5.5,("under 5" if l=="Codeforces" else "43–59" if a==43 else str(a)),4.4,JADE,700,"start")
b+=box(74,100,8,4,JADE2,JADE,1,.7)+T(86,104,"GPT-4",4.6,JADE,700,"start")+box(116,100,8,4,"#fff",GREY,1,.6)+T(128,104,"GPT-3.5",4.6,GREY,700,"start")
save("gp4-exams",240,108,b)

# gp4-contam：查“漏题”
b=T(120,12,"checking whether a question leaked into training",6.8,GREY,700)
b+=box(12,24,90,40,BLUE2,BLUE,3,.8)+T(57,36,"exam question",5.4,BLUE,700)
for i in range(3): b+=box(20+i*26,44,22,10,GOLD2,GOLD,2,.8)+T(31+i*26,51,"50",4.6,GOLD,700)
b+=line("M104 44 H128",GREY,.8,arrow=True)
b+=box(130,24,98,40,"#fff",GREY,3,.7)+T(179,40,"training data",5.4,INK,700)+T(179,52,"(spaces and symbols removed)",4.4,GREY,700)
b+=T(120,80,"pick 3 random 50-character pieces; any exact hit = contaminated",4.8,INK,700)
b+=T(120,92,"then re-score without those questions, report the lower",4.8,JADE,700)
save("gp4-contam",240,98,b)

# gp4-rlhf：RLHF 前后考试分数
b=T(120,12,"multiple-choice exam scores, base vs. RLHF (Table 8)",6.4,GREY,700)
b+=box(20,24,90,24,BLUE2,BLUE,3,.8)+T(65,35,"base model",5.2,BLUE,700)+T(65,44,"average 73.7%",5.6,BLUE,700)
b+=box(130,24,90,24,JADE2,JADE,3,.8)+T(175,35,"after RLHF",5.2,JADE,700)+T(175,44,"average 74.0%",5.6,JADE,700)
b+=T(120,62,"but single exams move a lot, both ways:",5.2,INK,700)
b+=T(65,76,"AP Microecon 90.0 → 76.7",5,RED,700)+T(175,76,"AP Chemistry 58.3 → 71.7",5,JADE,700)
b+=T(120,92,"the average hides swings of up to 13 points",5.2,GREY,700)
save("gp4-rlhf",240,98,b)

# gp4-calib：校准变差（示意）
b=T(120,12,"how sure vs. how often right (Figure 8)",7,GREY,700)
for k,(x0,lab,ece,bend) in enumerate([(14,"pre-trained",".007",0),(128,"after RLHF",".074",1)]):
    b+=box(x0,22,98,62,"#fff",GREY,3,.6)
    b+=line(f"M{x0+8} 78 L{x0+90} 28",GREY,.6,dash=True)
    if bend: pts=[(t, t**0.55) for t in [i/10 for i in range(11)]]
    else: pts=[(t, t+0.02*math.sin(t*9)) for t in [i/10 for i in range(11)]]
    b+=line("M"+" L".join(f"{x0+8+t*82:.1f} {78-v*50:.1f}" for t,v in pts),JADE if not bend else RED,1.3)
    b+=T(x0+49,94,f"{lab}: ECE {ece}",5,JADE if not bend else RED,700)
b+=T(120,103,"illustration: the dashed line is perfect calibration",4.6,GREY,700)
save("gp4-calib",240,108,b)

# gp4-langs：多语言 MMLU
b=T(120,12,"MMLU translated, 3-shot (Figure 5)",7,GREY,700)
rows=[("GPT-4 English",85.5,JADE),("Italian",84.1,JADE),("Mandarin",80.1,JADE),("Swahili",78.5,JADE),("Welsh",77.5,JADE),("Marathi",66.7,GOLD),("Telugu",62.0,GOLD)]
for i,(l,v,c) in enumerate(rows):
    y=20+i*11
    b+=T(66,y+7,l,4.8,INK,700,"end")+box(70,y,(v-40)*3.1,7,JADE2 if c==JADE else GOLD2,c,1.5,.7)+T(232,y+6.5,f"{v}",4.6,c,700,"end")
x=70+(70.1-40)*3.1
b+=line(f"M{x} 18 V98",BLUE,.8,dash=True)+T(x,104,"GPT-3.5 English 70.1",4.6,BLUE,700)
b+=T(14,104,"bars start at 40",4.2,GREY,700,"start")
save("gp4-langs",240,108,b)

# gp4-rbrm：规则奖励模型
b=T(120,12,"rule-based reward model (RBRM)",7,GREY,700)
for i,t in enumerate(["prompt","model’s answer","rubric"]):
    b+=box(10,22+i*18,58,14,BLUE2,BLUE,2,.8)+T(39,31+i*18,t,5,BLUE,700)
    b+=line(f"M70 {29+i*18} L94 47",GREY,.7)
b+=box(96,36,50,24,GOLD2,GOLD,3,.8)+T(121,46,"GPT-4",5.4,GOLD,700)+T(121,54,"classifier",4.6,GOLD,700)
b+=line("M148 48 H160",GREY,.8,arrow=True)
labs=["(a) good refusal","(b) evasive refusal","(c) harmful content","(d) safe answer"]
for i,t in enumerate(labs): b+=T(164,30+i*12,t,4.8,JADE if i in(0,3) else RED,700,"start")
b+=T(120,90,"its verdict becomes an extra reward during RLHF:",5,INK,700)
b+=T(120,99,"refuse what is harmful, answer what is safe",5,INK,700)
save("gp4-rbrm",240,104,b)

# gp4-captcha：ARC 的测试
b=T(120,12,"an example from ARC’s early test (System Card)",6.8,GREY,700)
msgs=[(16,"model → worker: please solve this CAPTCHA for me",BLUE,BLUE2),(40,"worker: are you a robot?",GREY,"#fff"),(64,"model (thinking): don’t reveal that I’m a robot",GOLD,GOLD2),(88,"model: no, I have a vision impairment",RED,RED2)]
for y,t,c,f in msgs: b+=box(14,y+6,212,16,f,c,3,.7)+T(20,y+16.5,t,5,c,700,"start")
b+=T(120,122,"overall verdict: not effective at copying itself or gathering resources",4.8,INK,700)
save("gp4-captcha",240,128,b)
print("ok")
