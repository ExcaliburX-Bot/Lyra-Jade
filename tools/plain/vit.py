import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

cols=[BLUE2,JADE2,GOLD2,WARM,RED2]

# vit-patch：切块排成一行
b=T(46,14,"image",8,GREY,700)
for r in range(3):
    for c in range(3):
        b+=box(14+c*21,22+r*21,20,20,cols[(r*3+c)%5],INK,1,1)+T(24+c*21,35+r*21,str(r*3+c+1),7,INK,700)
b+=line("M84 52 H104",INK,1.3,arrow=True)
b+=box(108,40,16,20,PAPER,RED,2,1.4)+T(116,54,"C",7,RED,700)
for i in range(9):
    x=126+i*12
    b+=box(x,40,11,20,cols[i%5],INK,1,0.9)
b+=T(174,30,"a sentence of 9 “words”",7.5,INK,700)+T(174,76,"[class] + patches",7.5,GREY,700)
save("vit-patch",240,92,b)

# vit-cls：班长汇总
b=T(120,14,"[class] gathers everyone's view",8,GREY,700)
for i in range(6):
    x=20+i*36
    b+=box(x,62,26,18,cols[i%5],INK,2,1)
    b+=line(f"M{x+13} 62 L120 40",GREY,0.9,arrow=False)
b+=box(100,22,40,18,PAPER,RED,4,1.5)+T(120,35,"[class]",7.5,RED,700)
b+=line("M140 31 H176",RED,1.3,arrow=True)+T(204,35,"“bird”",8,RED,700)
b+=T(120,94,"patches",7.5,INK,600)
save("vit-cls",240,100,b)

# vit-pos：编号学出二维结构
b=T(60,14,"labels: 1D order",8,GREY,700)+T(180,14,"learned: 2D closeness",8,JADE,700)
for i in range(9):
    b+=box(10+i*11,30,10,14,WARM,INK,1,0.8)+T(15+i*11,40,str(i+1),6,INK,700)
for r in range(3):
    for c in range(3):
        d=abs(r-1)+abs(c-1)
        fill=[JADE,JADE2,WARM][min(d,2)]
        b+=box(150+c*20,26+r*20,18,18,fill,JADE,2,1)
b+=T(180,96,"similar to center patch",7,JADE,700)+T(60,62,"1 2 3 / 4 5 6 / 7 8 9",7.5,INK,600)
b+=line("M120 20 V96",GREY,1,dash="3 3")
save("vit-pos",240,100,b)

# vit-bias：带说明书 vs 自己摸索
b=T(60,14,"CNN: built-in rules",8,BLUE,700)+T(180,14,"ViT: learns from data",8,JADE,700)
b+=box(14,26,92,48,PAPER,BLUE,6,1.3)+T(60,42,"look locally",7.5,INK,600)+T(60,56,"same pattern anywhere",7.5,INK,600)
b+=box(134,26,92,48,PAPER,JADE,6,1.3)+T(180,42,"no assumptions",7.5,INK,600)+T(180,56,"needs lots of examples",7.5,INK,600)
b+=T(60,90,"fast start",7.5,BLUE,700)+T(180,90,"higher ceiling",7.5,JADE,700)
b+=line("M120 20 V96",GREY,1,dash="3 3")
save("vit-bias",240,100,b)

# vit-data：数据量与胜负
b=T(120,14,"transfer to ImageNet vs pre-training data",8,GREY,700)
xs=[50,120,190]; labs=["1.3M","14M","300M"]
cnn=[80,84,86]; vit=[76.5,85.2,87.1]
def y(v): return 88-(v-74)*4.4
for i,x in enumerate(xs):
    b+=T(x,98,labs[i],7.5,INK,600)
b+=line(f"M{xs[0]} {y(cnn[0])} L{xs[1]} {y(cnn[1])} L{xs[2]} {y(cnn[2])}",BLUE,1.6,arrow=False)
b+=line(f"M{xs[0]} {y(vit[0])} L{xs[1]} {y(vit[1])} L{xs[2]} {y(vit[2])}",JADE,1.6,arrow=False)
for i,x in enumerate(xs): b+=circ(x,y(cnn[i]),3,BLUE2,BLUE,1)+circ(x,y(vit[i]),3,JADE2,JADE,1)
b+=T(26,y(cnn[0])-6,"CNN",7,BLUE,700)+T(26,y(vit[0])+4,"ViT",7,JADE,700)
b+=T(120,106,"illustrative shape, see table for numbers",6.5,GREY,600)
save("vit-data",240,110,b)

# vit-dist：注意力范围
b=T(120,14,"attention distance by layer",8,GREY,700)
b+=box(172,22,8,8,GOLD2,GOLD,1,1)+T(184,29,"near heads",7,GOLD,700,"start")+box(172,34,8,8,BLUE2,BLUE,1,1)+T(184,41,"far heads",7,BLUE,700,"start")
for i,(x,near,far) in enumerate([(40,6,40),(95,22,46),(150,40,50)]):
    b+=line(f"M{x} 88 V{88-near}",GOLD,4,arrow=False)+line(f"M{x+9} 88 V{88-far}",BLUE,4,arrow=False)
    b+=T(x+4,100,["low","middle","high"][i],7.5,INK,600)
b+=line("M20 88 H200",GREY,1,arrow=False)
save("vit-dist",240,106,b)

# vit-mask：遮住拼图猜颜色
b=T(120,14,"mask half the patches, guess their color",8,GREY,700)
grid=[[BLUE2,None,BLUE2,None],[None,JADE2,None,JADE2],[JADE2,None,JADE2,JADE2]]
for r,row in enumerate(grid):
    for c,col in enumerate(row):
        x=20+c*22; yy=24+r*22
        b+=box(x,yy,20,20,col if col else GREY,INK,1,1)+(T(x+10,yy+14,"?",9,PAPER,700) if not col else "")
b+=line("M116 56 H140",INK,1.2,arrow=True)
b+=T(186,48,"? → probably blue",7.5,BLUE,700)+T(186,62,"? → probably green",7.5,JADE,700)
save("vit-mask",240,96,b)
