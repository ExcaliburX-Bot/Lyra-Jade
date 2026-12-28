import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# bh-sieve：一层一层筛
b=T(120,14,"sift, one rule at a time",8,GREY,700)
for i,(n,w,l,c,f) in enumerate(((209,190,"all of them",GREY,"#ffffff"),(78,118,"clean, with a human score",BLUE,BLUE2),(36,74,"AI still below people",GOLD,GOLD2),(23,50,"kept",JADE,JADE2))):
    y=24+i*19; b+=box(14,y,w*.62,14,f,c,2,1.4)+T(14+w*.31,y+10.4,str(n),8,INK,700)+T(140,y+10.2,l,7,c,700,"start")
save("bh-sieve",240,106,b)

# bh-out：最难的十三个，放到一边去了
b=T(120,14,"hard, but not the hardest",8,GREY,700)
b+=box(18,30,120,44,JADE2,JADE,3,1.4)
for i in range(23): b+=box(25+(i%12)*9.2,37+(i//12)*16,7,12,"#ffffff",JADE,1,1)
b+=box(164,30,58,44,"#ffffff",GREY,3,1.2)
for i in range(13): b+=box(170+(i%7)*7,37+(i//7)*16,5.4,12,RED2,RED,1,1)
b+=T(78,88,"23 on the test",7.4,JADE,700)+T(193,88,"13 set aside",7.4,RED,700)
save("bh-out",240,95,b)

# bh-steps：同一个学生，换一种问法
b=T(120,14,"same student, asked two ways",8,GREY,700)
b+=person(28,48,1,GOLD2)+box(46,30,58,18,"#ffffff",GREY,3,1.2)+T(75,41.6,"just the answer",6.4,INK,700)+T(75,64,"5 of 23",9,RED,700)
b+=line("M120 26 V84",GREY,1)+person(142,48,1,GOLD2)+box(160,30,62,18,"#ffffff",JADE,3,1.2)+T(191,41.6,"step by step",6.8,INK,700)+T(191,64,"17 of 23",9,JADE,700)
b+=T(120,96,"times it beat the average person",7,GREY,700)
save("bh-steps",240,103,b)

# bh-small：小的写步骤没有用，大的才有用
b=T(120,14,"steps only help once you are big enough",8,GREY,700)
b+=person(40,62,.62,BLUE2)+box(58,36,40,34,"#ffffff",GREY,2,1.2)+line("M64 44 L72 48 L68 52 L80 46 L76 58 L90 50 L84 62",GREY,1.4)+cross(108,53,RED,1)
b+=line("M122 26 V80",GREY,1)+person(148,46,1.15,JADE2)+box(172,36,40,34,"#ffffff",JADE,2,1.2)+"".join(line(f"M178 {44+i*8} H{206-i*5}",JADE,1.5) for i in range(3))+tick(224,53,JADE,1)
b+=T(60,92,"small model",7.2,BLUE,700)+T(182,92,"big model",7.2,JADE,700)
save("bh-small",240,99,b)

# bh-joke：笑话一解释，就不好笑了
b=T(120,14,"explaining a joke, step by step",8,GREY,700)
b+=person(30,48,1.05,GOLD2)+box(50,28,72,44,"#ffffff",GREY,3,1.3)+"".join(T(56,39+i*13,t,6.4,INK,700,"start") for i,t in enumerate(("1. he said fries","2. fries are food","3. food is normal")))
b+=line("M128 50 H146",GREY,1.5,arrow=True)+box(152,38,72,24,RED2,RED,3,1.4)+T(188,53,"“not a joke”",7.4,RED,700)
b+=T(120,90,"every step fine, the fun is gone",7.4,GREY,700)
save("bh-joke",240,97,b)

# bh-short：数三笔就说是三角形
b=T(120,14,"right, without looking",8,GREY,700)
b+=f"<path d='M22 66 L46 28 L70 66 Z' fill='{BLUE2}' stroke='{BLUE}' stroke-width='1.6'/>"+T(46,82,"3 strokes",7,BLUE,700)+line("M78 50 H94",GREY,1.5,arrow=True)
b+=person(114,48,1.05,GOLD2)+line("M105 48.5 H123",INK,4)+T(114,88,"never looked",7,GOLD,700)
b+=line("M134 50 H150",GREY,1.5,arrow=True)+box(156,38,66,24,JADE2,JADE,3,1.4)+T(189,53,"“triangle!”",7.6,JADE,700)+T(189,78,"3? always a triangle",6.6,GREY,700)
save("bh-short",240,95,b)
