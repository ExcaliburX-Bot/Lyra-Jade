import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *
# w2v-cost：三项成本，中间那项最大（用了分层 softmax 后）
vals=[5000,2500000,10000]; labels=["N·D","N·D·H","H·log V"]
b=""
for i,(v,l) in enumerate(zip(vals,labels)):
    y=22+i*32
    b+=f"<rect x='86' y='{y}' width='{max(3,140*v/2500000)}' height='18' rx='3' fill='{RED if i==1 else GREY}'/>"+T(80,y+14,l,10,INK,600,"end")
b+=line("M140 46 L176 70M176 46 L140 70",JADE,3)
save("w2v-cost",240,112,b)
# w2v-cbow：两个方向
def wb(x,y,t,fill=PAPER): return box(x,y,40,20,fill,INK,4,1.3)+T(x+20,y+14,t,9,INK,600)
xs=[12,56,100,144,188]; ws=["the","cat","sat","on","mat"]
b=T(14,18,"CBOW",11,INK,700,"start")
for x,t in zip(xs,ws): b+=wb(x,26,t,JADE2 if t=="sat" else PAPER)
for x in (12,56,144,188): b+=line(f"M{x+20} 50 Q{(x+20+120)/2} 66 {120+(-6 if x<100 else 6)} 52",GREY,1.5,arrow=True)
b+=T(14,90,"Skip-gram",11,INK,700,"start")
for x,t in zip(xs,ws): b+=wb(x,98,t,PAPER if t=="sat" else GOLD2)
for x in (12,56,144,188): b+=line(f"M{120+(-6 if x<100 else 6)} 122 Q{(x+20+120)/2} 138 {x+20} 124",GOLD,1.6,arrow=True)
save("w2v-cbow",240,146,b)
# w2v-analogy：平行四边形
P={"king":(70,30),"man":(40,96),"queen":(190,30),"woman":(160,96)}
b=""
b+=line(f"M{P['man'][0]} {P['man'][1]} L{P['king'][0]} {P['king'][1]}",JADE,2,arrow=True)
b+=line(f"M{P['woman'][0]} {P['woman'][1]} L{P['queen'][0]} {P['queen'][1]}",JADE,2,arrow=True)
b+=line(f"M{P['man'][0]} {P['man'][1]} L{P['woman'][0]} {P['woman'][1]}",GOLD,2,arrow=True)
b+=line(f"M{P['king'][0]} {P['king'][1]} L{P['queen'][0]} {P['queen'][1]}",GOLD,2,"5 4",arrow=True)
for k,(x,y) in P.items():
    b+=circ(x,y,5,PAPER,INK,1.6)+T(x+(0),y+(-10 if y<60 else 20),k,11)
save("w2v-analogy",240,128,b)
# gpt1-next：接龙，只能看前面
toks=["The","cat","sat","on","the"]
b=""
for i,t in enumerate(toks): b+=box(10+i*38,40,34,22,BLUE2 if i<4 else BLUE2,INK,4,1.3)+T(27+i*38,55,t,9,INK,600)
b+=box(10+5*38,40,34,22,GOLD2,GOLD,4,1.8,"3 2")+T(27+5*38,55,"?",12,GOLD)
b+=f"<path d='M10 30 H{10+5*38-4}' stroke='{JADE}' stroke-width='2' fill='none' marker-end='url(#h0e7c5d)'/>"
b+=T(120,92,"mat · floor · sofa …",11,GOLD)
save("gpt1-next",240,108,b)
# gpt1-format：各种任务拼成一条
def strip(y,parts):
    s="";x=12
    for t,c in parts:
        w=10+len(t)*6.2; s+=box(x,y,w,20,c,INK,4,1.2)+T(x+w/2,y+14,t,9,INK,600); x+=w+3
    return s
b=strip(12,[("s",GREY2 if False else WARM),("text",BLUE2),("e",WARM)])
b+=strip(42,[("s",WARM),("premise",BLUE2),("$",GOLD2),("hypothesis",BLUE2),("e",WARM)])
b+=strip(72,[("s",WARM),("context",BLUE2),("$",GOLD2),("answer",BLUE2),("e",WARM)])
b+=line("M120 100 v10",INK,1.6,arrow=True)+box(80,114,80,20,JADE2,INK,5,1.4)+T(120,128,"GPT",10)
save("gpt1-format",240,144,b)
# bert-mask：80/10/10
b=""
rows=[("[MASK]",JADE,"80"),("apple",RED,"10"),("hairy",GOLD,"10")]
for i,(t,c,p) in enumerate(rows):
    y=16+i*34
    for j,w in enumerate(["my","dog","is"]): b+=box(14+j*40,y,36,22,PAPER,INK,4,1.2)+T(32+j*40,y+15,w,9,INK,600)
    b+=box(134,y,58,22,c if i==0 else PAPER,c,4,1.8)+T(163,y+15,t,9,PAPER if i==0 else c,700)
    b+=T(214,y+15,p,11,c)
save("bert-mask",240,124,b)
# bert-embed：三层相加
toks=["[CLS]","my","dog","[SEP]","he"]
b=""
for i,t in enumerate(toks):
    x=12+i*44
    b+=box(x,12,40,18,BLUE2,INK,4,1.2)+T(x+20,25,t,8,INK,600)
    b+=T(x+20,44,"+",11,INK)
    b+=box(x,50,40,18,GOLD2 if i<4 else JADE2,INK,4,1.2)+T(x+20,63,"A" if i<4 else "B",9,INK,600)
    b+=T(x+20,82,"+",11,INK)
    b+=box(x,88,40,18,WARM,INK,4,1.2)+T(x+20,101,f"p{i}",9,INK,600)
save("bert-embed",240,118,b)
# bert-span：起点箭头、终点箭头
words=["猫","坐在","软","垫子","上","睡觉"]
words=["cat","sat","soft","mat","on","nap"]
b=""
for i,w in enumerate(words):
    x=10+i*38; hl=i in (2,3)
    b+=box(x,50,34,22,GOLD2 if hl else PAPER,INK,4,1.3)+T(x+17,65,w,9,INK,600)
b+=line(f"M{10+2*38+17} 20 v24",JADE,2.4,arrow=True)+T(10+2*38+17,16,"start",10,JADE)
b+=line(f"M{10+3*38+17} 100 v-24",BLUE,2.4,arrow=True)+T(10+3*38+17,112,"end",10,BLUE)
save("bert-span",240,122,b)
print("ok")
