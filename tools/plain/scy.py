import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# scy-ask：同一道题算三遍，再投票
b=box(8,44,46,26,PAPER,GREY,5,1.3)+T(31,60,"question",7.5,INK,700)
for i,(t,o) in enumerate([("$18",1),("$26",0),("$18",1)]):
    y=22+i*26; c=JADE if o else RED; b+=line(f"M57 57 C74 57 72 {y+10} 86 {y+10}",GREY,1.2,arrow=True)+box(90,y,50,20,JADE2 if o else RED2,c,4,1.2)+T(115,y+13.5,t,8.5,c,700)+line(f"M143 {y+10} C158 {y+10} 158 57 170 57",GREY,1.2,arrow=(i==1))
b+=box(174,44,56,26,JADE2,JADE,5,1.6)+T(202,61,"$18 wins",8.5,JADE,700)+T(120,14,"work it out three times, then vote",8,GREY,700)
save("scy-ask",240,106,b)

# scy-scatter：对的聚在一起，错的各错各的
b=T(120,14,"right answers pile up, wrong ones scatter",8,GREY,700)+line("M16 78 H224",INK,1.3,op=.5)
for k in range(5): b+=circ(120,71-k*11,4.6,JADE2,JADE,1.4)
for x in (34,62,88,160,190,212): b+=circ(x,71,4.6,RED2,RED,1.3)
for x,t,c in ((34,11,RED),(62,14,RED),(88,16,RED),(120,18,JADE),(160,21,RED),(190,26,RED),(212,30,RED)): b+=T(x,90,t,7.5,c,700)
save("scy-scatter",240,98,b)

# scy-flip：投票会放大优势，也会放大劣势
b=T(120,14,"voting pushes you further the way you lean",8,GREY,700)
for i,(p,q,c,f,t) in enumerate([(60,68,JADE,JADE2,"usually right"),(40,32,RED,RED2,"usually wrong")]):
    y=24+i*36; b+=T(66,y+17,t,7.5,INK,700,"end")+box(72,y,p*1.4,11,f,c,2,.8)+T(77+p*1.4,y+9,f"{p}% one try",7.5,c,700,"start")+box(72,y+14,q*1.4,11,c,c,2,0)+T(77+q*1.4,y+23,f"{q}% five votes",7.5,c,700,"start")
save("scy-flip",240,98,b)

# scy-curve：多算几遍的收益（图 4 量出来的约数）
b=T(120,14,"more tries help, then level off",8,GREY,700); X=lambda n:30+n*4.6; Y=lambda v:92-(v-44)*2
b+=line("M30 24 V92 H222",INK,1.2,op=.5)+line(f"M30 {Y(56.5)} H214",GOLD,1.4,"4 3")+T(214,Y(56.5)+11,"one careful answer",7.5,GOLD,700,"end")
pts=[(1,50),(5,63.4),(10,69.5),(20,72.6),(40,74.4)]
b+=line("M"+" L".join(f"{X(n):.1f} {Y(v):.1f}" for n,v in pts),JADE,2)
for n,v in pts: b+=circ(round(X(n),1),round(Y(v),1),3,JADE2,JADE,1.4)+T(round(X(n),1),102,n,7.5,INK,600)
b+=T(X(30),102,"tries",7.5,GREY,600)
save("scy-curve",240,108,b)

# scy-doubt：意见一致就放心，意见分散就停下
b=T(120,14,"how much they agree tells you something",8,GREY,700)
for i,(v,c,f,t) in enumerate([("7 7 7 7 7",JADE,JADE2,"probably fine"),("7 3 9 7 4",RED,RED2,"stop and check")]):
    y=26+i*30
    for k,d in enumerate(v.split()): b+=box(14+k*22,y,18,18,f if d=="7" or i else PAPER,c,4,1.2)+T(23+k*22,y+13,d,8.5,c,700)
    b+=line(f"M127 {y+9} H143",INK,1.1,arrow=True)+T(150,y+12,t,8,c,700,"start")
save("scy-doubt",240,88,b)

# scy-same：五个人看同一张错地图
b=box(78,22,84,20,RED2,RED,5,1.4)+T(120,35,"the same wrong map",7.5,RED,700)+T(120,14,"five votes, one mistake",8,GREY,700)
for k in range(5): x=40+k*40; b+=line(f"M120 44 L{x} 56",GREY,1)+person(x,65,.75)+T(x,100,"left!",7.5,RED,700)
save("scy-same",240,108,b)
