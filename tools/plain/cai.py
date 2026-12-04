import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# cai-evasive：横轴有帮助、纵轴无害；“我不知道”在左上角，RL-CAI 在右上
x0,y0=30,100
b=line(f"M{x0} {y0} H222",INK,1.2,arrow=True)+line(f"M{x0} {y0} V12",INK,1.2,arrow=True)
b+=T(222,y0+13,"helpful →",9,INK,600,"end")+T(x0+4,14,"harmless",9,INK,600,"start")
b+=circ(46,28,6,GREY,INK,1)+T(56,32,"“I don't know”",9,GREY,700,"start")
b+=circ(196,86,6,RED,INK,1)+T(186,82,"helpful only",9,RED,700,"end")
b+=circ(110,52,6,BLUE,INK,1)+T(120,56,"HH RLHF",9,BLUE,700,"start")
b+=circ(178,34,7,JADE,INK,1.2)+T(168,30,"RL-CAI",10,JADE,700,"end")
b+=line("M116 48 L170 36",JADE,1.4,"4 3",arrow=True)
save("cai-evasive",240,116,b)

# cai-judge-acc：模型越大越准，思维链更准；横线是人工偏好模型
x0,y0=28,98
def X(i): return x0+18+i*44
def Y(v): return y0-(v-0.5)*260
lm=[0.52,0.56,0.60,0.64,0.68]; cot=[0.51,0.55,0.62,0.69,0.73]
b=line(f"M{x0} {y0} H222",INK,1.2)+line(f"M{x0} {Y(0.74)} H222",GOLD,1.4,"5 4")+T(222,Y(0.74)-4,"human-trained PM",8,GOLD,700,"end")
for arr,col in ((lm,GREY),(cot,JADE)):
    b+=f"<polyline points='{' '.join(f'{X(i)},{Y(v):.1f}' for i,v in enumerate(arr))}' fill='none' stroke='{col}' stroke-width='2.2'/>"
    for i,v in enumerate(arr): b+=circ(X(i),Y(v),3,col,INK,1)
b+=T(X(4)+4,Y(0.68)+12,"plain",9,GREY,700,"end")+T(X(2),Y(0.62)-8,"+CoT",9,JADE,700)
b+=T(222,y0+13,"model size →",9,INK,600,"end")
save("cai-judge-acc",240,114,b)

# cai-revise：草稿 → 抽一条原则 → 批评 → 修改 → 循环
b=box(12,40,52,32,RED2,INK,6,1.4)+T(38,60,"draft",10,RED)
b+=box(96,8,48,26,GOLD2,INK,5,1.2)+T(120,25,"rule",10,INK)
b+=box(96,44,48,26,PAPER,INK,5,1.2)+T(120,61,"critique",9,INK)
b+=box(176,40,52,32,JADE2,INK,6,1.4)+T(202,60,"revision",9,JADE)
b+=line("M66 56 H92",INK,1.5,arrow=True)+line("M120 36 V40",INK,1.2,arrow=True)+line("M146 56 H172",INK,1.5,arrow=True)
b+=line("M202 74 C202 104 120 104 120 74",JADE,1.5,"5 4",arrow=True)+T(160,104,"repeat",9,JADE,700)
save("cai-revise",240,112,b)

# cai-judge：AI 评委看原则卡片，在 A、B 之间给出概率
b=box(14,20,60,30,GOLD2,INK,5,1.3)+T(44,39,"rule card",9,INK)
b+=box(96,12,46,24,PAPER,INK,4,1.2)+T(119,28,"(A)",10)+box(96,44,46,24,PAPER,INK,4,1.2)+T(119,60,"(B)",10)
b+=line("M76 35 H92",INK,1.2,arrow=True)
b+=circ(176,40,16,BLUE2,INK,1.4)+T(176,44,"AI",11,BLUE)
b+=line("M144 24 L160 34",INK,1,op=.5)+line("M144 56 L160 46",INK,1,op=.5)
b+=f"<rect x='40' y='86' width='{160*0.77:.0f}' height='14' rx='3' fill='{JADE}'/><rect x='{40+160*0.77:.0f}' y='86' width='{160*0.23:.0f}' height='14' rx='3' fill='{RED2}'/>"
b+=T(46,97,"A 0.77",9,PAPER,700,"start")+T(198,97,"B",9,RED,700,"end")
save("cai-judge",240,110,b)

# cai-elo：分差 → 胜率曲线
x0,y0=28,96
def px(d): return x0+d/400*190
def py(p): return y0-(p-0.5)*150
pts=" ".join(f"{px(d):.1f},{py(1/(1+10**(-d/400))):.1f}" for d in range(0,401,10))
b=line(f"M{x0} {y0} H224",INK,1.2)+f"<polyline points='{pts}' fill='none' stroke='{JADE}' stroke-width='2.4'/>"
for d in (0,100,200):
    p=1/(1+10**(-d/400)); b+=circ(px(d),py(p),3.5,GOLD,INK,1)+T(px(d)+4,py(p)-8,f"{round(p*100)}%",9,GOLD,700,"start")+T(px(d),y0+13,str(d),9,INK,600)
b+=T(224,y0+13,"Δ Elo",9,INK,600,"end")
save("cai-elo",240,114,b)
print("ok")
