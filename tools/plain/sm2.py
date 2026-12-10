import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# sm2-arch：带记忆的流式结构
b=T(120,12,"one frame at a time, with a memory of the object",7,GREY,700)
for k in range(4):
    b+=box(10+k*4,22+k*3,26,18,"#fff",GREY,2,.7)
b+=T(25,52,"video frames",4.4,GREY,700)
b+=line("M40 34 H52",GREY,.8,arrow=True)
b+=box(52,24,40,20,BLUE2,BLUE,3,.8)+T(72,32,"image",4.8,BLUE,700)+T(72,39,"encoder",4.8,BLUE,700)
b+=line("M92 34 H104",GREY,.8,arrow=True)
b+=box(104,24,44,20,JADE2,JADE,3,.8)+T(126,32,"memory",4.8,JADE,700)+T(126,39,"attention",4.8,JADE,700)
b+=line("M148 34 H160",GREY,.8,arrow=True)
b+=box(160,24,40,20,GOLD2,GOLD,3,.8)+T(180,32,"mask",4.8,GOLD,700)+T(180,39,"decoder",4.8,GOLD,700)
b+=line("M200 34 H212",GREY,.8,arrow=True)+T(222,36,"mask",4.8,INK,700)
b+=box(164,4+50,32,12,"#fff",RED,2,.7)+T(180,62,"clicks",4.4,RED,700)+line("M180 54 V44",RED,.7,arrow=True)
b+=box(150,72,56,16,JADE2,JADE,3,.8)+T(178,82,"memory encoder",4.6,JADE,700)
b+=line("M200 44 C214 52 210 72 206 76",GREY,.7,arrow=True)
b+=box(76,72,62,16,JADE2,JADE,3,.8)+T(107,79,"memory bank",4.8,JADE,700)+T(107,85,"6 recent + prompted frames",3.8,JADE,700)
b+=line("M150 80 H138",GREY,.8,arrow=True)+line("M118 72 L124 44",JADE,.8,arrow=True)
b+=T(120,99,"for a single image the memory is empty, and it works like SAM",4.6,INK,700)
save("sm2-arch",240,104,b)

# sm2-engine：数据引擎三个阶段
b=T(120,12,"annotation time per frame, three phases of the data engine",6.4,GREY,700)
rows=[("Phase 1: SAM on every frame",37.8,GREY,"#e4e1d8",""),("Phase 2: SAM + SAM 2 Mask",7.4,BLUE,BLUE2,"5.1× faster"),("Phase 3: SAM 2 in the loop",4.5,JADE,JADE2,"8.4× faster")]
for i,(n,v,c,f,s) in enumerate(rows):
    y=24+i*18
    b+=T(14,y,n,5,c,700,"start")+box(14,y+3,v*4.6,8,f,c,1,.6)+T(18+v*4.6,y+9.4,(f"{v} s, {s}" if s else f"{v} s"),4.8,c,700,"start")
b+=T(120,84,"edited frames per masklet: 100% → 23% → 19%",5,INK,700)
b+=T(120,94,"clicks per edited frame: 4.80 → 3.61 → 2.68",5,INK,700)
save("sm2-engine",240,100,b)

# sm2-dataset：掩码数量对比（对数）
b=T(120,12,"number of masks in video segmentation datasets (log scale)",6.4,GREY,700)
rows=[("DAVIS 2017",27.1e3,GREY),("YouTube-VOS",197.3e3,GREY),("MOSE",431.7e3,GREY),("BURST",600.2e3,GREY),("UVO-dense",667.1e3,GREY),("SA-V manual",10.0e6,BLUE),("SA-V + auto",35.5e6,JADE)]
lab=["27.1K","197.3K","431.7K","600.2K","667.1K","10.0M","35.5M"]
X=lambda v:70+(math.log10(v)-4)*36
for i,((n,v,c),l) in enumerate(zip(rows,lab)):
    y=20+i*10.6
    f={GREY:"#e4e1d8",BLUE:BLUE2,JADE:JADE2}[c]
    b+=T(66,y+6,n,4.6,c,700,"end")+box(70,y,X(v)-70,7.4,f,c,.8,.5)+T(X(v)+3,y+6,l,4.4,c,700,"start")
b+=T(120,99,"35.5M ÷ 667.1K ≈ 53 times the largest earlier dataset",4.8,INK,700)
save("sm2-dataset",240,104,b)

# sm2-vos：第一帧给不同提示
b=T(120,12,"prompt only the first frame: average over 17 video datasets",6.2,GREY,700)
cats=[("1 click",64.7,56.7),("3 clicks",75.3,70.1),("5 clicks",77.6,72.2),("box",74.4,69.4),("true mask",79.3,74.1)]
for i,(n,g,o) in enumerate(cats):
    x=22+i*42
    b+=box(x,86-(g-40)*1.5,15,(g-40)*1.5,JADE2,JADE,1,.6)+T(x+7.5,84-(g-40)*1.5,f"{g}",4.2,JADE,700)
    b+=box(x+17,86-(o-40)*1.5,15,(o-40)*1.5,BLUE2,BLUE,1,.6)+T(x+24.5,84-(o-40)*1.5,f"{o}",4.2,BLUE,700)
    b+=T(x+16,93,n,4.6,INK,700)
b+=line("M16 86 H232",INK,.8)
b+=box(64,97,6,4,JADE2,JADE,1,.5)+T(73,100.6,"SAM 2",4.4,JADE,700,"start")+box(124,97,6,4,BLUE2,BLUE,1,.5)+T(133,100.6,"SAM + Cutie (axis starts at 40)",4.4,BLUE,700,"start")
save("sm2-vos",240,104,b)

# sm2-image：图片上比 SAM 快 6 倍
b=T(120,12,"on images: 23 datasets from the SAM paper, 1 click",6.6,GREY,700)
rows=[("SAM, trained on SA-1B",58.1,21.7,GREY,"#e4e1d8"),("SAM 2, same SA-1B data",58.9,130.1,BLUE,BLUE2),("SAM 2, images + videos",61.9,130.1,JADE,JADE2)]
b+=T(70,26,"accuracy (mIoU)",5,INK,700)+T(176,26,"speed (frames/s, one A100)",5,INK,700)
for i,(n,a,s,c,f) in enumerate(rows):
    y=34+i*18
    b+=T(14,y,n,4.8,c,700,"start")
    b+=box(14,y+3,(a-50)*8,8,f,c,1,.6)+T(17+(a-50)*8,y+9.4,f"{a}",4.6,c,700,"start")
    b+=box(130,y+3,s*0.62,8,f,c,1,.6)+T(133+s*0.62,y+9.4,f"{s}",4.6,c,700,"start")
b+=T(120,97,"130.1 ÷ 21.7 ≈ 6 times faster (accuracy axis starts at 50)",4.8,INK,700)
save("sm2-image",240,102,b)

# sm2-res：分辨率越高越好吗
b=T(120,12,"higher resolution in the ablation: SA-V val vs speed",6.6,GREY,700)
rows=[("512",68.3,1.00),("768",71.1,0.43),("1024",70.1,0.22)]
for i,(n,a,s) in enumerate(rows):
    x=30+i*66
    b+=box(x,86-(a-60)*5,22,(a-60)*5,JADE2,JADE,1,.6)+T(x+11,84-(a-60)*5,f"{a}",4.6,JADE,700)
    b+=box(x+25,86-s*44,22,s*44,GOLD2,GOLD,1,.6)+T(x+36,84-s*44,f"{s:.2f}×",4.6,GOLD,700)
    b+=T(x+23.5,94,n+" px",4.8,INK,700)
b+=line("M20 86 H226",INK,.8)
b+=box(56,97,6,4,JADE2,JADE,1,.5)+T(65,100.6,"SA-V val J&amp;F (from 60)",4.4,JADE,700,"start")+box(140,97,6,4,GOLD2,GOLD,1,.5)+T(149,100.6,"relative speed",4.4,GOLD,700,"start")
save("sm2-res",240,104,b)

# sm2-fair：性别与年龄
b=T(120,12,"segmenting people in Ego-Exo4D clips (J&amp;F)",6.8,GREY,700)
cats=[("1 click",81.9,75.1),("3 clicks",95.1,94.1),("true mask",95.9,95.2)]
for i,(n,m,f_) in enumerate(cats):
    x=30+i*66
    b+=box(x,86-(m-60)*1.6,22,(m-60)*1.6,BLUE2,BLUE,1,.6)+T(x+11,84-(m-60)*1.6,f"{m}",4.6,BLUE,700)
    b+=box(x+25,86-(f_-60)*1.6,22,(f_-60)*1.6,RED2,RED,1,.6)+T(x+36,84-(f_-60)*1.6,f"{f_}",4.6,RED,700)
    b+=T(x+23.5,94,n,4.8,INK,700)
b+=line("M20 86 H226",INK,.8)
b+=box(70,97,6,4,BLUE2,BLUE,1,.5)+T(79,100.6,"male",4.4,BLUE,700,"start")+box(120,97,6,4,RED2,RED,1,.5)+T(129,100.6,"female (axis starts at 60)",4.4,RED,700,"start")
save("sm2-fair",240,104,b)

# sm2-masklets：三期标注量与数据集对账
b=T(120,12,"masklets collected vs masklets in the training sets",6.6,GREY,700)
b+=T(60,26,"collected (section 5.1)",5,INK,700)+T(180,26,"training data (section 5.2)",5,INK,700)
L=[("Phase 1",16,GREY,"#e4e1d8"),("Phase 2",63.5,BLUE,BLUE2),("Phase 3",197.0,JADE,JADE2)]
y=32
for n,v,c,f in L:
    h=v*0.2; b+=box(36,y,48,max(h,4),f,c,1,.6)+T(32,y+max(h,4)/2+2,n,4.4,c,700,"end")+T(88,y+max(h,4)/2+2,f"{v}K",4.4,c,700,"start"); y+=max(h,4)+1.5
R=[("SA-V manual",190.9,JADE,JADE2),("internal",69.6,BLUE,BLUE2)]
y=37
for n,v,c,f in R:
    h=v*0.2; b+=box(156,y,48,h,f,c,1,.6)+T(180,y+h/2+2,f"{n} {v}K",4.4,c,700); y+=h+1.5
b+=T(120,99,"63.5K + 197.0K = 190.9K + 69.6K = 260.5K; where did phase 1's 16K go?",4.4,RED,700)
save("sm2-masklets",240,104,b)
