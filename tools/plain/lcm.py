import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def house(x,y,s=1): return f"<path d='M{x-11*s} {y-11*s} L{x} {y-21*s} L{x+11*s} {y-11*s} Z' fill='{RED2}' stroke='{RED}' stroke-width='1.5'/>"+box(x-8*s,y-11*s,16*s,11*s,"#ffffff",INK,.5,1.4)+box(x-2.4*s,y-6.5*s,4.8*s,6.5*s,GOLD2,GOLD,.3,1)
def frog(x,y,c=JADE,f=JADE2): return f"<path d='M{x-9} {y} Q{x-10} {y-9} {x} {y-10} Q{x+10} {y-9} {x+9} {y} Z' fill='{f}' stroke='{c}' stroke-width='1.5'/>"+circ(x-4,y-11,2.6,"#ffffff",c,1.3)+circ(x+4,y-11,2.6,"#ffffff",c,1.3)+circ(x-4,y-11,.9,INK,INK,.5)+circ(x+4,y-11,.9,INK,INK,.5)

# lcm-jump：一小步一小步，还是四大步
b=T(120,14,"many tiny steps, or four big ones",8,GREY,700)
b+=line("M22 42 H190",GREY,1.2)+"".join(line(f"M{22+i*6} 39 V45",GREY,1.2) for i in range(29))+house(208,48,.9)+T(12,45,"50",7.4,GREY,700)
b+=line("M22 80 H190",GREY,1.2)+"".join(line(f"M{24+i*42} 79 Q{45+i*42} 54 {64+i*42} 79",JADE,1.8) for i in range(4))+house(208,86,.9)+T(12,83,"4",7.8,JADE,700)
save("lcm-jump",240,96,b)

# lcm-small：先压成小稿，在小稿上练
b=T(120,14,"practice on the small sketch",8,GREY,700)
b+=box(16,28,54,54,"#ffffff",GREY,2,1.5)+house(43,72,1.7)+line("M76 55 H92",GREY,1.5,arrow=True)
b+=person(108,52,.95,JADE2)+box(124,46,18,18,"#ffffff",JADE,1,1.6)+house(133,61.5,.6)+line("M150 55 H166",GREY,1.5,arrow=True)
b+=box(172,28,54,54,"#ffffff",BLUE,2,1.5)+house(199,72,1.7)
b+=T(43,95,"big picture",7,GREY,700)+T(124,95,"small sketch",7.2,JADE,700)+T(199,95,"big again",7,BLUE,700)
save("lcm-small",240,102,b)

# lcm-skip：和隔壁对答案太像了；和隔二十个的对，学得快
b=T(120,14,"check with someone further away",8,GREY,700)
for i in range(11): b+=person(20+i*20,58,.78,GOLD2 if i in(2,3) else (JADE2 if i in(6,10) else "#ffffff"))
b+=line("M60 47 Q70 38 80 47",GOLD,1.8)+T(70,34,"same as mine",6.6,GOLD,700)
b+=line("M140 47 Q180 24 220 47",JADE,1.8)+T(180,30,"oh, that differs!",6.8,JADE,700)
b+=T(70,96,"next door: learns little",7,GOLD,700)+T(180,96,"20 apart: learns fast",7,JADE,700)
save("lcm-skip",240,103,b)

# lcm-knob：旋钮也一起学进去，不用每步算两遍
b=T(120,14,"learn the knob too",8,GREY,700)
b+=person(26,44,.95,GOLD2)+box(46,32,42,18,"#ffffff",GOLD,2,1.3)+T(67,44,"with words",6.6,INK,700)+box(46,56,42,18,"#ffffff",GOLD,2,1.3)+T(67,68,"without",6.6,INK,700)+T(98,57,"x2",9,GOLD,700)
b+=line("M116 28 V80",GREY,1)+person(140,44,.95,JADE2)+circ(172,52,11,"#ffffff",JADE,1.8)+line("M172 52 L179 45",RED,2.4)+T(172,75,"8",7,INK,700)+line("M188 52 H200",GREY,1.5,arrow=True)+T(216,56,"x1",11,JADE,700)
b+=T(62,92,"asks twice, each step",7,GOLD,700)+T(180,92,"asks once",7.2,JADE,700)
save("lcm-knob",240,99,b)

# lcm-four：走四步刚好，走八步反而差一点
b=T(120,14,"four is enough. eight is not better",8,GREY,700)
for x,v,l,c,f in ((44,56,"1",RED,RED2),(94,21,"2",GOLD,GOLD2),(144,17.6,"4",JADE,JADE2),(194,18.8,"8",GOLD,GOLD2)):
    b+=box(x-13,82-v,26,v,f,c,1.5,1.4)+T(x,93,l,7.8,c,700)
b+=tick(144,54,JADE,1.2)+T(120,106,"shorter bar = more like real photos",7,GREY,700)
save("lcm-four",240,112,b)

# lcm-race：同样只给四步，学生赢；给够步数，就差不多了
b=T(120,14,"a fair question: who gets how long?",8,GREY,700)
for x,t in((14,"4 steps each"),(126,"8 steps each")): b+=box(x,26,100,54,"#ffffff",GREY,3,1.2)+T(x+44,37,t,7,INK,700)+line(f"M{x+90} 42 V76",GREY,1.4)
b+=frog(90,57)+frog(28,76,GREY,"#ffffff")+line("M18 58 H76",GREY,.8)+frog(200,57)+frog(198,76,GREY,"#ffffff")+line("M130 58 H186",GREY,.8)
b+=T(64,94,"far ahead",7.4,JADE,700)+T(176,94,"about the same",7.4,GOLD,700)
save("lcm-race",240,101,b)
