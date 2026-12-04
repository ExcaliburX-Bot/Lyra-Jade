import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# clip-match：连线题
b=T(120,14,"match each picture to its caption",8,GREY,700)
imgs=[("dog",BLUE2),("noodles",GOLD2),("city",WARM)]
caps=["“a dog on grass”","“a bowl of noodles”","“a city at night”"]
for i,(t,c) in enumerate(imgs):
    y=26+i*24
    b+=box(16,y,40,18,c,INK,3,1)+T(36,y+12,t,7,INK,700)
    b+=T(196,y+12,caps[i],7.5,INK,600)
    b+=line(f"M58 {y+9} L140 {y+9}",JADE,1.4,arrow=True)
save("clip-match",240,100,b)

# clip-guess：复述原话 vs 认出是哪句
b=T(60,14,"recite the caption",8,RED,700)+T(180,14,"pick the right caption",8,JADE,700)
b+=box(14,26,92,54,PAPER,RED,6,1.3)+T(60,46,"“Pepper the aussie",7.5,INK,600)+T(60,58,"pup…” word by word?",7.5,INK,600)+T(60,74,"hard",8,RED,700)
b+=box(134,26,92,54,PAPER,JADE,6,1.4)
for i,(t,c) in enumerate([("A  ✓",JADE),("B",GREY),("C",GREY)]): b+=T(180,42+i*13,t,8,c,700)
b+=T(120,94,"contrastive objective: 4× more efficient",7.5,GREY,700)
b+=line("M120 20 V84",GREY,1,dash="3 3")
save("clip-guess",240,100,b)

# clip-grid：N×N 表格的对角线
b=T(120,12,"similarity table: diagonal = true pairs",8,GREY,700)
for r in range(4):
    for c in range(4):
        x=66+c*28; y=20+r*18
        b+=box(x,y,26,16,JADE if r==c else WARM,JADE if r==c else GREY,2,1)
    b+=T(58,32+r*18,f"I{r+1}",7.5,BLUE,700,"end")
for c in range(4): b+=T(79+c*28,100,f"T{c+1}",7.5,GOLD,700)
b+=T(196,50,"push up ↑",7.5,JADE,700,"start")+T(196,64,"others ↓",7.5,GREY,700,"start")
save("clip-grid",240,106,b)

# clip-zeroshot：按描述找人
b=box(10,28,64,46,PAPER,INK,4,1.2)+T(42,54,"photo",8,INK,700)
b+=line("M76 51 H96",INK,1.2,arrow=True)
for i,(t,p,c) in enumerate([("a photo of a dog",0.82,JADE),("a photo of a cat",0.12,GREY),("a photo of a car",0.06,GREY)]):
    y=26+i*20
    b+=box(100,y,96,16,PAPER,c,3,1.3 if i==0 else 1)+T(148,y+11,t,7,INK,700 if i==0 else 600)+T(226,y+11,f"{p:.2f}",7.5,c,700,"end")
b+=T(120,96,"illustrative scores",6.5,GREY,600)
save("clip-zeroshot",240,100,b)

# clip-robust：背卷子的和真懂的
b=T(120,12,"same ImageNet score, different shifts",8,GREY,700)
rows=[("ImageNet",76.2,76.2),("Sketch",25.2,60.2),("ImageNet-R",37.7,88.9),("ImageNet-A",2.7,77.1)]
for i,(n,a,c) in enumerate(rows):
    y=22+i*19
    b+=T(66,y+10,n,7.5,INK,600,"end")
    b+=box(72,y,a*1.5,7,BLUE2,BLUE,1,0.8)+box(72,y+8,c*1.5,7,JADE2,JADE,1,0.8)
b+=box(150,96,8,6,BLUE2,BLUE,1,0.8)+T(162,102,"ResNet-101",6.5,BLUE,700,"start")+box(78,96,8,6,JADE2,JADE,1,0.8)+T(90,102,"zero-shot CLIP",6.5,JADE,700,"start")
save("clip-robust",240,108,b)

# clip-oneshot：一张示例的价值
b=T(60,14,"human",8,BLUE,700)+T(180,14,"CLIP",8,GOLD,700)
for i,(t,v) in enumerate([("0-shot",54),("1-shot",76)]):
    b+=box(20+i*44,86-v*0.8,30,v*0.8,BLUE2,BLUE,2,1)+T(35+i*44,96,t,7,INK,600)+T(35+i*44,82-v*0.8,f"{v}%",7,BLUE,700)
b+=T(180,48,"zero-shot strong;",7.5,INK,600)+T(180,60,"a few examples via",7.5,INK,600)+T(180,72,"a new classifier",7.5,INK,600)+T(180,84,"can dip first",7.5,GOLD,700)
b+=line("M120 20 V96",GREY,1,dash="3 3")
save("clip-oneshot",240,102,b)

# clip-years：看过多少张图
b=T(120,14,"12.8 billion images, one per second",8,GREY,700)
for i in range(8):
    b+=box(16+i*26,34,20,26,PAPER,GOLD,2,1)
b+=line("M16 72 H222",INK,1.2,arrow=True)+T(120,88,"≈ 405 years",9,GOLD,700)
save("clip-years",240,96,b)
