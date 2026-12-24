import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

# ltm-u：答案放在第几份，答对多少（GPT-3.5-Turbo，20 份资料）
b=T(120,14,"where the answer sits, and how often it is found",7.5,GREY,700); X=lambda n:34+(n-1)*9.4; Y=lambda v:88-(v-50)*2.2
b+=line("M28 24 V90 H222",INK,1.2,op=.5)+line(f"M28 {Y(56.1):.1f} H222",GOLD,1.4,"4 3")+T(98,Y(56.1)-5,"no documents at all",7.5,GOLD,700,"start")
pts=[(1,75.8),(5,57.2),(10,53.8),(15,55.4),(20,63.2)]
b+=line("M"+" L".join(f"{X(n):.1f} {Y(v):.1f}" for n,v in pts),RED,2)
for n,v in pts: b+=circ(round(X(n),1),round(Y(v),1),3,RED2,RED,1.4)+T(round(X(n),1),101,{1:"1st"}.get(n,f"{n}th"),7.5,INK,600)
b+=T(X(1)+7,Y(75.8)+4,"76",7.5,RED,700,"start")+T(X(20),Y(63.2)-7,"63",7.5,RED,700)
save("ltm-u",240,108,b)

# ltm-line：一排人，只记得头尾
b=T(120,14,"you met nine people. who do you remember?",8,GREY,700)
for k in range(9):
    on=k in(0,1,8); x=24+k*24; b+=(person(x,36,.8,JADE2,JADE) if on else person(x,36,.8,PAPER,"#c9c4b8"))+T(x,76,k+1,7.5,JADE if on else GREY,700)
save("ltm-line",240,86,b)

# ltm-locker：在一长串钥匙里找一把
b=T(120,14,"just find the matching key",8,GREY,700)
for k in range(28):
    x=16+(k%14)*15; y=24+(k//14)*22; on=k==16; b+=box(x,y,12,16,GOLD2 if on else PAPER,GOLD if on else GREY,2,1.6 if on else .8)
b+=T(120,84,"easy for you, not always for a model",7.5,INK,600)
save("ltm-locker",240,94,b)

# ltm-more：找到的变多了，用上的没变多
b=T(120,14,"5 pages versus 50 pages",8,GREY,700)
for i,(t,p,q,c,f) in enumerate([("answer is in the pile",68,89,GOLD,GOLD2),("model gets it right",55,60,JADE,JADE2)]):
    y=22+i*38; b+=T(14,y+8,t,7.5,INK,700,"start")+box(14,y+12,p*1.9,9,f,c,2,.8)+T(18+p*1.9,y+20,p,7.5,c,700,"start")+box(14,y+22,q*1.9,9,c,c,2,0)+T(18+q*1.9,y+30,q,7.5,c,700,"start")
save("ltm-more",240,100,b)

# ltm-bread：问题放两头，资料夹中间
b=T(120,14,"ask, give the pages, ask again",8,GREY,700)
b+=box(50,22,140,16,JADE2,JADE,6,1.5)+T(120,33,"your question",7.5,JADE,700)+box(50,41,140,26,GOLD2,GOLD,3,1.2)+T(120,57,"long documents",7.5,GOLD,700)+box(50,70,140,16,JADE2,JADE,6,1.5)+T(120,81,"your question, again",7.5,JADE,700)
save("ltm-bread",240,94,b)

# ltm-rot：短的时候好用，长了就变差
b=T(120,14,"same question, more pages around it",8,GREY,700)
for i,(w,v,t,c,f) in enumerate([(26,99,"a few pages",JADE,JADE2),(120,70,"a small book",RED,RED2)]):
    y=26+i*30; b+=box(14,y,w,18,PAPER,GREY,3,1)+line(f"M{20} {y+6} H{8+w} M20 {y+12} H{4+w}",GREY,.9)+T(148,y+12,f"{v}% right",8.5,c,700,"start")+T(20+w if i==0 else 74,y+12 if i==0 else y+28,t,7.5,INK,600,"start" if i==0 else "middle")
save("ltm-rot",240,92,b)
