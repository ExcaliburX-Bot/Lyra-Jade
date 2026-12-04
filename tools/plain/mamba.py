import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
# mb-diary：注意力把每一页都留着，RNN 只留一张小卡片
b=T(16,20,"A",13,INK,700,"start")
for i in range(9): b+=box(34+i*20,10,16,22,GOLD2 if i<8 else JADE2,INK,2,1.1)
b+=line("M34 40 h176",RED,1.6,arrow=True)+T(122,54,"KV cache ↑",10,RED)
b+=sep(66)
b+=T(16,88,"B",13,INK,700,"start")
for i in range(5): b+=box(34+i*22,78,18,20,PAPER,INK,2,1.1,"2 2")
b+=line("M150 88 h16",INK,1.6,arrow=True)+box(172,74,40,28,JADE,INK,5,1.5)+T(192,93,"h",12,PAPER)
b+=T(192,116,"fixed",10,JADE)
save("mb-diary",240,124,b)
# mb-tank：水箱：B 往里灌，A 慢慢漏，C 读水位
b=f"<path d='M70 30 V104 H150 V30' fill='none' stroke='{INK}' stroke-width='2.2'/>"
b+=f"<rect x='72' y='66' width='76' height='36' fill='{BLUE2}'/>"+T(110,90,"h",13,BLUE)
b+=line("M40 20 C70 20 90 22 96 50",JADE,2.4,arrow=True)+T(34,16,"B · x",11,JADE,700,"start")
b+=line("M150 98 C170 98 176 108 184 114",RED,2,"4 3",arrow=True)+T(190,120,"A",11,RED,700,"start")
b+=line("M150 72 H186",GOLD,2,arrow=True)+T(192,76,"C → y",11,GOLD,700,"start")
save("mb-tank",240,130,b)
# mb-copy：选择性复制：彩色的要记住，白色的要忽略，间隔每次都不同
b=""
seqs=[[1,0,0,2,0,3,0,0,0,4],[0,1,2,0,0,0,3,0,4,0]]
cols=[None,JADE,GOLD,BLUE,RED]
for r,sq in enumerate(seqs):
    y=16+r*36
    for i,v in enumerate(sq): b+=box(12+i*16,y,13,20,cols[v] if v else PAPER,INK,3,1.1)
    b+=line(f"M{12+10*16+2} {y+10} h10",INK,1.4,arrow=True)
    for k in range(4): b+=box(206-0+0 if False else 200+0,y,0,0) if False else ""
    for k in range(1,5): b+=f"<rect x='{190+(k-1)*10}' y='{y+3}' width='7' height='14' rx='2' fill='{cols[k]}'/>"
b+=T(120,100,"spacing changes every time",10,INK,600)
save("mb-copy",240,110,b)
# mb-gate：Δ 大：注意当前输入、重置；Δ 小：忽略当前输入、保持
b=T(60,18,"Δ large",11,JADE)+T(180,18,"Δ small",11,GREY)
b+=box(26,30,30,24,JADE2,INK,4,1.3)+T(41,46,"x",11)
b+=line("M58 42 h20",JADE,2.4,arrow=True)+box(82,28,30,28,JADE,INK,5,1.5)+T(97,46,"h",11,PAPER)
b+=box(146,30,30,24,PAPER,INK,4,1.3,"3 2")+T(161,46,"um",10,GREY)
b+=line("M178 42 h12",GREY,1.4,"3 3")+box(196,28,30,28,BLUE2,INK,5,1.5)+T(211,46,"h",11)
b+=line("M211 62 C211 78 196 78 196 66",BLUE,1.8,arrow=True)
b+=T(60,84,"g → 1",11,JADE)+T(180,84,"g → 0",11,GREY)
save("mb-gate",240,96,b)
# mb-scan：一步接一步 vs 分段同时算再拼起来
b=T(16,20,"A",13,INK,700,"start")
for i in range(8):
    b+=circ(36+i*25,30,7,BLUE2,INK,1.2)
    if i<7: b+=line(f"M{44+i*25} 30 h10",INK,1.3,arrow=True)
b+=sep(48)
b+=T(16,66,"B",13,INK,700,"start")
for i in range(8): b+=circ(36+i*25,64,7,BLUE2,INK,1.2)
for i in range(0,8,2): b+=line(f"M{36+i*25} 72 L{48+i*25} 86 L{61+i*25} 72",JADE,1.4)+circ(48+i*25,88,4,JADE,INK,1)
for i in range(0,8,4): b+=line(f"M{48+i*25} 92 L{73+i*25} 104 L{98+i*25} 92",GOLD,1.4)+circ(73+i*25,106,4,GOLD,INK,1)
b+=line("M73 110 L123 122 L173 110",RED,1.4)+circ(123,124,4,RED,INK,1)
save("mb-scan",240,134,b)
print("ok")
