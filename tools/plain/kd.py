import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# kd-larva：幼虫与成虫
b=T(120,12,"train big and slow, deploy small and fast",8,GREY,700)
b+=box(10,26,96,56,PAPER,BLUE,8,1.2)
for i in range(5): b+=circ(30+i*14,52,8,BLUE2,BLUE,1)
b+=T(58,74,"caterpillar: eats data",7,BLUE,700)
b+=line("M108 54 H130",INK,1.2,arrow=True)+T(119,48,"distill",7,JADE,700)
b+=box(134,26,96,56,PAPER,JADE,8,1.2)
b+=f"<path d='M182 54 C 160 30, 150 70, 182 56 C 214 70, 204 30, 182 54 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.2'/>"
b+=T(182,74,"butterfly: flies to users",7,JADE,700)
b+=T(120,98,"ensemble / huge model → one small model",7.5,INK,700)
save("kd-larva",240,104,b)

# kd-soft：硬标签和软标签
b=T(120,12,"hard label vs. what the big model actually thinks",8,GREY,700)
labs=["BMW","truck","carrot"]
for k,(title,vals,col) in enumerate([("hard label",[1,0,0],GREY),("soft target",[0.9,0.09,0.01],JADE)]):
    x0=14+k*116
    b+=T(x0+48,28,title,7.5,col,700)
    for i,v in enumerate(vals):
        h=max(1.5,v*46); x=x0+i*32
        b+=box(x+4,84-h,22,h,JADE2 if k else PAPER,col,2,1.1)
        b+=T(x+15,96,labs[i],6.5,INK,700)
b+=line("M14 84 H110",GREY,0.8)+line("M130 84 H226",GREY,0.8)
b+=T(212,62,"truck ≫ carrot",7,GOLD,700)
save("kd-soft",240,104,b)

# kd-temp：温度
b=T(120,12,"raise the temperature T: the hidden ranks show up",8,GREY,700)
data=[("T = 1",[0.9975,0.0025,0.00005,0.00001]),("T = 4",[0.738,0.165,0.061,0.037]),("T = 20",[0.345,0.256,0.209,0.190])]
labs=["2","3","7","1"]
for k,(t,v) in enumerate(data):
    x0=10+k*78
    b+=T(x0+34,28,t,7.5,INK,700)
    for i,p in enumerate(v):
        h=max(1.2,p*50); x=x0+i*17
        b+=box(x+2,86-h,13,h,[BLUE2,GOLD2,RED2,JADE2][i],[BLUE,GOLD,RED,JADE][i],1,1)
        b+=T(x+8.5,96,labs[i],6.5,INK,700)
    b+=line(f"M{x0} 86 H{x0+70}",GREY,0.8)
b+=T(120,106,"same logits, divided by T before softmax",7,GREY,700)
save("kd-temp",240,112,b)

# kd-loss：两个损失
b=T(120,12,"distillation loss = soft part + a little hard part",8,GREY,700)
b+=box(8,26,104,40,JADE2,JADE,8,1.2)+T(60,40,"match teacher at T",7.5,JADE,700)+T(60,54,"× T²",8,JADE,700)
b+=T(120,50,"+",12,INK,700)
b+=box(128,26,104,40,PAPER,BLUE,8,1.2)+T(180,40,"true label at T=1",7.5,BLUE,700)+T(180,54,"small weight",7,BLUE,700)
b+=T(120,84,"× T² keeps the two parts balanced when T changes",7,GREY,700)
b+=T(120,98,"after training, the student runs at T = 1",7,INK,700)
save("kd-loss",240,104,b)

# kd-three：没见过的 3
b=T(120,12,"a student that never saw a single “3”",8,GREY,700)
b+=box(10,26,100,54,PAPER,GREY,6,1)+T(60,40,"transfer set",7.5,INK,700)
for i,d in enumerate(["0","1","2","4","5","…"]):
    b+=T(22+i*16,62,d,10,BLUE,700)
b+=line("M112 53 H130",INK,1.2,arrow=True)
b+=box(132,26,100,54,JADE2,JADE,6,1.2)+T(182,44,"test 3s correct",7.5,JADE,700)+T(182,62,"98.6%",11,JADE,700)
b+=T(182,74,"(after fixing one bias)",6.5,INK,600)
b+=T(120,96,"learned from how much other digits “look like a 3” to the teacher",7,GREY,700)
save("kd-three",240,102,b)

# kd-ensemble：十个模型变一个
b=T(120,12,"10 models' wisdom into 1 model of the same size",8,GREY,700)
for i in range(10):
    r,c=divmod(i,5); b+=box(10+c*18,28+r*22,14,18,BLUE2,BLUE,3,1)
b+=T(54,84,"10 × 85M",7.5,BLUE,700)
b+=line("M104 50 H128",INK,1.2,arrow=True)
b+=box(132,30,28,36,JADE2,JADE,4,1.4)+T(146,84,"1 × 85M",7.5,JADE,700)
b+=T(198,40,"frame acc.",7,INK,700)+T(198,54,"58.9 → 60.8",7.5,JADE,700)+T(198,66,"(ensemble 61.1)",6.5,GREY,600)
b+=T(120,100,"most of the ensemble's gain, at one model's cost",7,GREY,700)
save("kd-ensemble",240,106,b)

# kd-special：通才和专才
b=T(120,12,"one generalist + many specialists",8,GREY,700)
b+=box(84,24,72,24,BLUE2,BLUE,8,1.2)+T(120,40,"generalist",7.5,BLUE,700)
for i,(t1,t2) in enumerate([("bridges","+ dustbin"),("cars","+ dustbin"),("parties","+ dustbin")]):
    x=12+i*76
    b+=line(f"M120 48 L{x+32} 62",GREY,1,arrow=True)
    b+=box(x,64,64,30,PAPER,JADE,6,1.2)+T(x+32,76,t1,7,JADE,700)+T(x+32,88,t2,6.5,GREY,600)
b+=T(120,106,"61 specialists × 300 classes, trained in parallel",7,INK,700)
save("kd-special",240,112,b)
