import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
import math
# moe-clinic：门控只叫两个专家
b=box(14,52,40,34,GOLD2,INK,6,1.6)+T(34,74,"G(x)",11)
b+=person(34,14,.75)
for i in range(8):
    x=76+(i%4)*42; y=24+(i//4)*62
    on=i in (2,5)
    b+=box(x,y,32,40,JADE if on else PAPER,INK,6,1.5,None if on else "3 3")+T(x+16,y+25,f"E{i+1}",10,PAPER if on else GREY)
for i in (2,5):
    x=76+(i%4)*42+16; y=24+(i//4)*62+20
    b+=line(f"M56 69 Q{(56+x)/2} {69+(y-69)*0.2} {x-18} {y}",JADE,1.8,arrow=True)
save("moe-clinic",240,136,b)
# moe-topk：8 个分数，只留前 2
sc=[1.2,0.4,2.6,0.8,1.0,2.1,0.3,0.9]
b=""
for i,v in enumerate(sc):
    x=18+i*26; h=v*26; top=i in (2,5)
    b+=f"<rect x='{x}' y='{96-h}' width='18' height='{h}' rx='2' fill='{JADE if top else GREY}' opacity='{1 if top else .45}'/>"
    if not top: b+=line(f"M{x+2} {96-h/2-6} l14 12M{x+16} {96-h/2-6} l-14 12",RED,1.6)
b+=line("M14 96 h214",INK,1.3,op=.5)
for i in range(8): b+=T(27+i*26,112,f"{i+1}",9,INK,600)
b+=T(120,22,"top-2",12,JADE)
save("moe-topk",240,124,b)
# moe-carpool：每个专家分到的样本太少，拼车
b=T(16,22,"A",13,INK,700,"start")
for m in range(3):
    x=40+m*64; b+=box(x,30,46,26,PAPER,INK,5,1.4)
    b+=circ(x+12,43,5,GOLD,INK,1)
b+=T(16,84,"B",13,INK,700,"start")
b+=box(40,92,174,26,PAPER,INK,5,1.4)
for k in range(9): b+=circ(54+k*18,105,5,JADE,INK,1)
for m in range(3): b+=line(f"M{63+m*64} 60 L{90+m*40} 88",GREY,1.4,arrow=True)
save("moe-carpool",240,130,b)
# moe-balance：重要性不均衡的四个专家，加惩罚后变平
def q(x,vals,c):
    s=""
    for i,v in enumerate(vals): h=v*16; s+=f"<rect x='{x+i*18}' y='{96-h}' width='13' height='{h}' rx='2' fill='{c}'/>"
    return s+line(f"M{x-3} 96h74",INK,1.2,op=.5)
b=q(16,[4.6,0.8,0.4,0.2],RED)+T(48,114,"CV²↑",11,RED)
b+=line("M98 70 h30",INK,2,arrow=True)+T(113,60,"+ L",10,INK)
b+=q(146,[1.6,1.5,1.4,1.5],JADE)+T(178,114,"CV²↓",11,JADE)
save("moe-balance",240,126,b)
# sw-one：每个 token 只去一个专家
b=box(14,46,40,30,BLUE2,INK,5,1.5)+T(34,66,"tok",10)
b+=box(72,44,38,34,GOLD2,INK,6,1.5)+T(91,66,"W_r",10)
b+=line("M56 61 h12",INK,1.6,arrow=True)
for i in range(4):
    y=14+i*28; on=i==1
    b+=box(164,y,58,22,JADE if on else PAPER,INK,5,1.4,None if on else "3 3")+T(193,y+15,f"E{i+1}",10,PAPER if on else GREY)
b+=line("M112 58 C130 58 140 39 160 39",JADE,2.2,arrow=True)+T(138,96,"× p",11,JADE)
save("sw-one",240,130,b)
# sw-capacity：每辆车座位有限，坐不下的走另一条路
b=""
loads=[6,4,2]; cap=4
for k,ld in enumerate(loads):
    x=18+k*72; b+=box(x,34,62,46,PAPER,INK,8,1.6)
    for s in range(cap):
        cx=x+10+(s%2)*22; cy=48+(s//2)*18
        filled=s<ld
        b+=f"<rect x='{cx-3}' y='{cy-6}' width='16' height='12' rx='3' fill='{JADE if filled else PAPER}' stroke='{INK}' stroke-opacity='.4'/>"
    b+=circ(x+14,86,4,INK,INK,1)+circ(x+48,86,4,INK,INK,1)
b+=circ(80,24,5,RED2,RED,1.4)+circ(68,22,5,RED2,RED,1.4)
b+=line("M76 18 C110 4 200 4 222 30",RED,1.6,"4 3",arrow=True)+T(150,14,"skip",10,RED)
b+=T(120,112,"capacity = 4",11,INK,600)
save("sw-capacity",240,124,b)
# sw-parallel：三种分工
def core(x,y,fill,txt):
    return box(x,y,30,30,fill,INK,5,1.4)+T(x+15,y+19,txt,9,INK,600)
b=T(16,22,"data",11,INK,700,"start")
for i in range(4): b+=core(70+i*38,8,JADE2,"M")
b+=T(16,62,"model",11,INK,700,"start")
for i in range(4): b+=core(70+i*38,48,BLUE2,f"¼")
b+=T(16,102,"expert",11,INK,700,"start")
for i in range(4): b+=core(70+i*38,88,GOLD2,f"E{i+1}")
save("sw-parallel",240,128,b)
# bah-bottleneck：长句子塞进一个固定的盒子
words=["The","agreement","on","the","European","Economic","Area"]
b=""
for i,w in enumerate(words):
    b+=box(10+(i%4)*56,12+(i//4)*26,52,20,PAPER,INK,4,1.3)+T(36+(i%4)*56,26+(i//4)*26,w,8,INK,600)
b+=line("M60 70 L104 88M180 70 L136 88",GREY,1.6)
b+=box(104,88,32,24,RED2,RED,4,1.8)+T(120,104,"c",12,RED)
save("bah-bottleneck",240,124,b)
# bah-flashlight：每写一个词，都用手电筒扫一遍原句，亮度不同
src=["European","Economic","Area","&lt;end&gt;"]; al=[0.09,0.08,0.81,0.02]
b=""
for i,(w,a) in enumerate(zip(src,al)):
    x=10+i*56
    b+=f"<rect x='{x}' y='18' width='52' height='22' rx='4' fill='{GOLD}' fill-opacity='{0.1+0.85*a:.2f}' stroke='{INK}' stroke-width='1.3'/>"+T(x+26,33,w,9,INK,600)
    b+=T(x+26,54,f"{a:.2f}",10,GOLD if a>0.5 else GREY)
b+=f"<path d='M120 100 L{10+2*56} 60 L{10+2*56+52} 60 Z' fill='{GOLD2}' opacity='.7'/>"
b+=box(96,100,48,22,JADE2,INK,5,1.5)+T(120,115,"zone",10)
save("bah-flashlight",240,132,b)
# bah-bidir：两个人分别从左往右、从右往左读，拼起来
b=""
for i in range(5): b+=box(22+i*42,52,36,20,PAPER,INK,4,1.3)+T(40+i*42,66,f"x{i+1}",9,INK,600)
b+=line("M22 40 H214",JADE,2.2,arrow=True)
b+=line("M214 86 H22",BLUE,2.2,arrow=True)
b+=f"<rect x='{22+2*42}' y='96' width='16' height='20' rx='3' fill='{JADE}'/><rect x='{22+2*42+18}' y='96' width='16' height='20' rx='3' fill='{BLUE}'/>"
b+=T(40+2*42,130,"h₃ = [→ ; ←]",10,INK)
save("bah-bidir",240,138,b)
print("ok")
