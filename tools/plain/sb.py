import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# sb-cross：两两面试 vs 名片
b=T(58,14,"cross-encoder",8,RED,700)
pts=[(26,40),(58,30),(90,40),(34,74),(82,74)]
for i in range(5):
    for j in range(i+1,5):
        b+=line(f"M{pts[i][0]} {pts[i][1]} L{pts[j][0]} {pts[j][1]}",RED,1,op=.6)
for x,y in pts: b+=circ(x,y,6,GREY)
b+=T(58,98,"every pair, one by one",7.5,RED,600)
b+=T(182,14,"SBERT",8,JADE,700)
for i in range(5):
    y=26+i*14; b+=circ(140,y,5,GREY)+line(f"M147 {y} H160",GREY,1)+box(162,y-5,40,10,JADE2,JADE,2,1)
b+=T(182,98,"one card each, compare cards",7.5,JADE,600)
save("sb-cross",240,106,b)

# sb-siamese：同一个 BERT（共享）
b=T(50,16,"sentence A",8,INK,600)+T(190,16,"sentence B",8,INK,600)
b+=box(20,26,60,28,PAPER,JADE,5,1.6)+T(50,44,"BERT",10,JADE,700)
b+=box(160,26,60,28,PAPER,JADE,5,1.6)+T(190,44,"BERT",10,JADE,700)
b+=line("M82 40 H158",JADE,1.4,"4 3")+T(120,34,"same weights",8,JADE,700)
b+=line("M50 56 V70",INK,1.2,arrow=True)+line("M190 56 V70",INK,1.2,arrow=True)
b+=box(34,72,32,16,GOLD2,GOLD,3,1.2)+T(50,84,"u",9,INK,700)+box(174,72,32,16,GOLD2,GOLD,3,1.2)+T(190,84,"v",9,INK,700)
b+=T(120,84,"cosine(u, v)",9,INK,700)
save("sb-siamese",240,96,b)

# sb-triplet：拉近 p，推开 n
b=circ(120,52,8,INK)+T(120,74,"a",9,INK,700)
b+=circ(160,52,7,JADE)+T(160,74,"p",9,JADE,700)+line("M186 52 L170 52",JADE,1.6,arrow=True)
b+=circ(50,52,7,RED)+T(50,74,"n",9,RED,700)+line("M64 52 L36 52",RED,1.6,arrow=True)
b+=T(120,22,"pull p closer, push n away",8,INK,700)
b+=line("M120 90 H160",JADE,1.2)+T(140,100,"near",7,JADE,600)+line("M50 90 H120",RED,1.2)+T(85,100,"at least 1 farther",7,RED,600)
save("sb-triplet",240,106,b)

# sb-cos：方向一致 vs 不一致
o=(40,80)
b=line("M40 80 L120 30",JADE,2.4,arrow=True)+line("M40 80 L130 44",JADE,2.4,arrow=True)+line("M40 80 L20 22",RED,2.4,arrow=True)
b+=T(186,66,"similar: cos ≈ 0.96",8,JADE,700)+T(60,20,"different",8,RED,700)
b+=T(130,96,"direction matters, not length",8,INK,600)
save("sb-cos",240,104,b)
