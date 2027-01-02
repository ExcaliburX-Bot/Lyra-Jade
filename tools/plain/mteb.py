import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def path(d,fill="none",stroke=INK,sw=1.3,extra=""):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round'{extra}/>"
def bubble(x,y,w,h,tx,ty,fill,stroke):
    """圆角气泡，尖角指向 (tx,ty)"""
    cx=max(x+8,min(x+w-8,tx)); up=ty<y; e=y if up else y+h; s=.7 if up else -.7
    return box(x,y,w,h,fill,stroke,6,1.3)+f"<path d='M{cx-4} {e+s} L{tx} {ty} L{cx+4} {e+s}' fill='{fill}' stroke='{stroke}' stroke-width='1.3' stroke-linejoin='round'/>"+f"<path d='M{cx-3.2} {e+s*1.2} H{cx+3.2}' stroke='{fill}' stroke-width='1.8' fill='none'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cup(x,y,s=1): return f"<g transform='translate({x} {y}) scale({s})'>"+path("M-4 -6 H4 Q4 1 0 2 Q-4 1 -4 -6 Z M0 2 V5 M-3 5.4 H3 M-4 -5 Q-7.4 -4.6 -4 -.6 M4 -5 Q7.4 -4.6 4 -.6",GOLD2,GOLD,1.3)+"</g>"
def key(x,y,c,f):
    return circ(x,y,5.6,f,c,1.7)+circ(x-1.4,y,1.3,"#ffffff",c,1)+line(f"M{x+5.6} {y} H{x+24} M{x+19} {y} V{y+5} M{x+23.6} {y} V{y+4}",c,2.2)

# mteb-sport：总分冠军，游泳排第十一
b=T(120,14,"best overall is not best at everything",8,GREY,700)
b+=box(16,24,88,68,"#ffffff",INK,4,1.4)+T(60,36,"all 7 sports",8,INK,700)+line("M22 41 H98",GREY,1)
b+=person(60,58,1.1,GOLD2)+cup(84,56,1.35)+T(36,62,"1st",11,"#8a6412",700)+T(60,102,"overall champion",7.6,"#8a6412",700)
b+=line("M108 58 H126",GREY,1.5,arrow=True)
b+=box(132,24,94,68,"#ffffff",INK,4,1.4)+T(179,36,"swimming only",8,INK,700)+line("M138 41 H220",GREY,1)
for i,(xx,f) in enumerate(((212,JADE2),(194,WARM),(153,GOLD2))):
    y=52+i*14.5; b+=line(f"M140 {y+6.5} Q146 {y+4.5} 152 {y+6.5} T164 {y+6.5} T176 {y+6.5} T188 {y+6.5} T200 {y+6.5} T218 {y+6.5}",BLUE,1,op=.4)+circ(xx,y,4.2,f,INK,1.3)
    b+=T(xx-15 if i<2 else xx+17,y+3,["1st","2nd","11th"][i],8,[JADE,INK,RED][i],700)
b+=T(179,102,"same person, 11th place",7.6,RED,700)
save("mteb-sport",240,110,b)

# mteb-key：找双胞胎，和找能开锁的钥匙，是两种本事
b=T(120,14,"two different skills",8,GREY,700)
b+=T(60,30,"find the twin",8,BLUE,700)+key(26,52,BLUE,BLUE2)+key(74,52,BLUE,BLUE2)+T(61,56,"=",12,BLUE,700)+T(60,80,"two things",7.6,INK,700)+T(60,90,"that look the same",7.6,INK,700)
b+=line("M120 24 V94",GREY,1,"3 3")
b+=T(180,30,"find what fits",8,JADE,700)
b+=box(142,44,24,20,JADE2,JADE,3,1.6)+path("M147.5 44 V40 A6.5 6.5 0 0 1 160.5 40 V44","none",JADE,1.8)+circ(154,52,2,JADE,JADE,1)+line("M154 53 V58",JADE,1.8)
b+=line("M172 53 H186",GREY,1.5,arrow=True)+key(196,53,JADE,JADE2)
b+=T(180,80,"a question and its answer",7.6,INK,700)+T(180,90,"look nothing alike",7.6,INK,700)
save("mteb-key",240,99,b)

# mteb-mail：一个慢而细，一个快而差不多
def pile(x,y,n,c,f): return "".join(box(x,y-i*4.2,24,4.2,f,c,1,1) for i in range(n))
b=T(120,14,"two mail sorters, one hour",8,GREY,700)
b+=person(28,42,1.15,GOLD2)+box(44,60,30,12,WARM,INK,2,1.3)+T(84,71,"",8)+box(82,68,24,4.2,GOLD2,GOLD,1,1)+T(60,86,"reads every word",7.6,INK,700)+T(60,96,"slow, few mistakes",7.6,"#8a6412",700)
b+=line("M120 24 V100",GREY,1,"3 3")
b+=person(148,42,1.15,JADE2)+box(164,60,30,12,WARM,INK,2,1.3)+pile(200,68,10,JADE,JADE2)+T(180,86,"takes one look",7.6,INK,700)+T(180,96,"fast, a few more mistakes",7.6,JADE,700)
save("mteb-mail",240,105,b)

# mteb-exam：四张卷子里，有一张他在家做过
b=T(120,14,"he had practised one of these papers at home",8,GREY,700)
for i in range(4):
    x=18+i*37; hot=i==2
    b+=box(x,26,30,38,RED2 if hot else "#ffffff",RED if hot else INK,2,1.5)
    for k in range(3): b+=line(f"M{x+5} {34+k*6} H{x+25}",RED if hot else GREY,1.3)
    b+=T(x+15,60,["66","31","89","52"][i],8.5,RED if hot else INK,700)
b+=T(107,76,"seen before",7.6,RED,700)
b+=person(190,34,1.15,WARM)+T(216,40,"1st",10,"#8a6412",700)
b+=line("M18 82 H222",GREY,1,"3 3")
b+=T(120,95,"leave that paper out, and the ranking changes",8,JADE,700)
save("mteb-exam",240,104,b)

# mteb-hello：会用一百种语言打招呼，菜单只有英文
b=T(120,14,"greets in 100 languages",8,GREY,700)
b+=person(120,48,1.2,JADE2)+path("M106 67 H134","none",INK,1.4)
b+=bubble(24,22,34,15,60,42,"#ffffff",BLUE)+T(41,32.5,"Hola!",8,BLUE,700)+box(44,50,38,15,"#ffffff",JADE,6,1.3)+T(63,60.5,"Ciao!",8,JADE,700)
b+=bubble(68,22,36,15,108,42,"#ffffff",GOLD)+T(86,32.5,"Salut!",8,"#8a6412",700)
b+=box(168,22,50,56,"#ffffff",INK,3,1.6)+T(193,35,"MENU",9,INK,700)+line("M174 40 H212",GREY,1)+"".join(line(f"M176 {48+k*7} H{208-k*5}",GREY,1.4) for k in range(3))+T(193,73.5,"English only",7,RED,700)
b+=line("M136 56 H163",GREY,1.5,arrow=True)
b+=T(120,94,"a friendly hello is not a menu you can read",7.8,RED,700)
save("mteb-hello",240,103,b)

# mteb-seal：贴在墙上的题，和封在信封里的题
b=T(120,14,"questions on the wall, questions in an envelope",8,GREY,700)
b+=box(20,24,80,46,"#ffffff",INK,3,1.5)+T(60,36,"open questions",7.8,INK,700)+"".join(line(f"M28 {44+k*7} H{92-k*8}",GREY,1.4) for k in range(3))+circ(60,24,2.2,RED,RED,1)+T(60,84,"anyone can practise",7.6,INK,700)
b+=line("M120 24 V90",GREY,1,"3 3")
b+=box(142,28,76,42,GOLD2,GOLD,3,1.6)+path("M142.6 30 L180 52 L217.4 30","none",GOLD,1.6)+circ(180,53,6,RED,RED,1)+T(180,56,"?",8.5,"#ffffff",700)+T(180,84,"nobody has seen them",7.6,JADE,700)
b+=T(120,100,"a big gap between the two is a warning sign",7.8,RED,700)
save("mteb-seal",240,109,b)
