import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
# gqa-kvcache：每写一个词，都要把之前所有的 K、V 从显存里搬一遍
b=""
for i in range(6):
    x=14+i*30; b+=box(x,16,26,16,GOLD2,INK,3,1.1)+box(x,36,26,16,BLUE2,INK,3,1.1)
b+=T(200,28,"K",10,INK,700,"start")+T(200,48,"V",10,INK,700,"start")
b+=box(14+6*30,16,26,36,PAPER,JADE,4,1.8,"3 2")+T(14+6*30+13,38,"?",11,JADE)
b+=line("M100 60 v16",RED,2,arrow=True)
b+=box(60,82,80,26,JADE2,INK,6,1.4)+T(100,99,"GPU",10)
b+=T(170,100,"× every step",10,RED,600)
save("gqa-kvcache",240,118,b)
# gqa-groups：参考书每人一本、每组一本、全班一本
def row(y,lab,nkv,c):
    s=T(12,y+14,lab,10,INK,700,"start")
    for i in range(8): s+=circ(70+i*21,y+8,7,BLUE2,INK,1.2)
    grp=8//nkv
    for g in range(nkv):
        x0=70+g*grp*21-7; w=grp*21-4
        s+=f"<rect x='{x0}' y='{y+20}' width='{w}' height='10' rx='3' fill='{c}' stroke='{INK}' stroke-width='1.1'/>"
    return s
b=row(10,"MHA",8,GOLD2)+row(50,"GQA",2,GOLD)+row(90,"MQA",1,RED2)
save("gqa-groups",240,132,b)
# gqa-meanpool：把一组头的 K、V 矩阵取平均，合成一个
b=""
cols=[JADE2,BLUE2,GOLD2,RED2]
for i,c in enumerate(cols): b+=box(14+i*8,14+i*8,40,40,c,INK,4,1.3)
b+=T(46,92,"K₁…K₄",10,INK,600)
b+=line("M96 44 h30",INK,2,arrow=True)+T(111,34,"mean",10,JADE)
b+=box(140,24,40,40,"#d8d4c4",INK,4,1.6)+T(160,92,"K̄",12,JADE)
save("gqa-meanpool",240,104,b)
print("ok")
