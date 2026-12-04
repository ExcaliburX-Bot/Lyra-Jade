import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# ax-learn：人定规则 vs 从例子里学
b=T(60,14,"hand-written rules",8,GREY,700)+T(180,14,"learn from examples",8,JADE,700)
b+=box(12,24,96,58,PAPER,GREY,6,1.2)
for i,t in enumerate(["if pointy ears…","if whiskers…","if vertical pupil…"]): b+=T(60,40+i*13,t,7.5,INK,600)
b+=box(132,24,96,58,PAPER,JADE,6,1.4)
for r in range(3):
    for c in range(5): b+=box(140+c*17,30+r*15,13,11,JADE2 if (r+c)%2 else WARM,JADE,2,0.8)
b+=T(180,94,"1.2 million labeled images",7.5,JADE,700)
b+=line("M120 20 V96",GREY,1,dash="3 3")
save("ax-learn",240,100,b)

# ax-top5：五次猜中的机会
b=T(120,14,"top-5: is the answer among 5 guesses?",8,GREY,700)
g=[("leopard",0.62,JADE),("jaguar",0.20,GREY),("cheetah",0.09,GREY),("snow leopard",0.05,GREY),("cat",0.02,GREY)]
for i,(t,p,c) in enumerate(g):
    y=26+i*13
    b+=T(80,y+8,t,7.5,c if i==0 else INK,700 if i==0 else 600,"end")+box(86,y,max(2,p*200),9,JADE2 if i==0 else WARM,c,2,1)
b+=T(120,96,"illustrative probabilities",7,GREY,600)
save("ax-top5",240,100,b)

# ax-conv：同一个小模板扫全图
b=box(10,20,110,72,PAPER,INK,3,1.2)
b+=line("M40 30 V82",INK,2.5)+line("M92 30 V82",INK,2.5)
b+=box(30,40,20,20,"none",JADE,2,1.8)+box(82,52,20,20,"none",JADE,2,1.8,dash="3 2")
b+=line("M52 50 L80 60",JADE,1.2,dash="3 2",arrow=True)
b+=box(150,36,30,30,PAPER,JADE,3,1.6)+line("M165 40 V62",JADE,2.5)+T(165,82,"one small",7.5,INK,600)+T(165,92,"filter",7.5,INK,600)
b+=T(212,46,"reused",7.5,JADE,700)+T(212,58,"everywhere",7.5,JADE,700)
save("ax-conv",240,100,b)

# ax-relu：饱和 vs 不饱和
b=T(60,14,"tanh saturates",8,RED,700)+T(180,14,"ReLU keeps going",8,JADE,700)
b+=line("M12 54 H108",GREY,1)+line("M60 88 V20",GREY,1)
b+=f"<path d='M14 80 C 40 80, 48 78, 60 54 S 80 28, 106 28' fill='none' stroke='{RED}' stroke-width='2'/>"
b+=T(98,40,"flat",7,RED,700)+T(22,74,"flat",7,RED,700)
b+=line("M132 70 H228",GREY,1)+line("M180 88 V20",GREY,1)
b+=line("M134 70 H180 L224 26",JADE,2)+T(222,62,"slope 1",7,JADE,700,"end")
b+=line("M120 20 V92",GREY,1,dash="3 3")
save("ax-relu",240,96,b)

# ax-gpu：两块 GPU 各算一半
b=box(10,18,220,30,PAPER,BLUE,6,1.3)+T(40,37,"GPU 1",8,BLUE,700)
b+=box(10,58,220,30,PAPER,GOLD,6,1.3)+T(40,77,"GPU 2",8,GOLD,700)
for i,x in enumerate([80,120,160,200]):
    b+=box(x-12,24,24,18,WARM,BLUE,3,1)+box(x-12,64,24,18,WARM,GOLD,3,1)
b+=line("M112 42 L128 64",INK,1.2,arrow=True)+line("M112 64 L128 42",INK,1.2,arrow=True)
b+=T(120,100,"talk only at some layers",7.5,GREY,700)
save("ax-gpu",240,104,b)

# ax-pool：重叠池化
b=T(120,14,"max pooling: 3×3 window, stride 2",8,GREY,700)
for r in range(5):
    for c in range(5):
        b+=box(40+c*16,24+r*14,16,14,PAPER,GREY,0,0.6)
b+=box(40,24,48,42,"none",JADE,0,2)+box(72,24,48,42,"none",GOLD,0,2,dash="4 2")
b+=T(160,40,"windows overlap",7.5,INK,700,"start")+T(160,54,"by one column",7.5,INK,600,"start")
b+=T(160,74,"edge values",7.5,INK,600,"start")+T(160,86,"aren't lost",7.5,INK,600,"start")
save("ax-pool",240,100,b)

# ax-aug：裁剪和镜像
b=box(10,24,70,60,PAPER,INK,3,1.2)+T(45,58,"256×256",7.5,INK,700)
b+=box(16,30,50,44,"none",JADE,2,1.5,dash="3 2")
b+=line("M84 54 H100",INK,1.2,arrow=True)
for i,(x,t) in enumerate([(104,"crop A"),(146,"crop B"),(188,"mirror")]):
    b+=box(x,32,38,38,PAPER,JADE,3,1.3)+T(x+19,54,t,7,INK,600)
b+=T(150,90,"same cat, new samples",7.5,JADE,700)
save("ax-aug",240,98,b)

# ax-dropout：训练时随机一半休息
b=T(60,14,"training: half sit out",8,GOLD,700)+T(180,14,"test: all play ×0.5",8,JADE,700)
for i in range(6):
    x=16+(i%3)*30; y=34+(i//3)*28; off=i in (1,3,5)
    b+=circ(x+10,y+8,9,WARM if off else JADE2,GREY if off else JADE,1.2)+(T(x+10,y+11,"×",9,GREY,700) if off else "")
for i in range(6):
    x=136+(i%3)*30; y=34+(i//3)*28
    b+=circ(x+10,y+8,9,JADE2,JADE,1.2)
b+=line("M120 20 V92",GREY,1,dash="3 3")
save("ax-dropout",240,96,b)
