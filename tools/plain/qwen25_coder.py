import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def rows(x,y,w,n=3,c=GREY,gap=6,step=5): return "".join(line(f"M{x} {y+k*gap} H{x+w-k*step}",c,1.3) for k in range(n))
def bulb(x,y,on): return circ(x,y,8,GOLD2 if on else "#ffffff",GOLD if on else GREY,1.6)+box(x-3.5,y+8,7,5,"#ffffff",INK,1,1.2)+("".join(line(f"M{x+a} {y+c} L{x+a*1.35} {y+c*1.35}",GOLD,1.5) for a,c in ((-11,0),(11,0),(0,-11),(-8,-8),(8,-8))) if on else "")

# qc-bulb：自己出题，插上电试一试
b=T(120,14,"make it yourself, then switch it on",8,GREY,700)
b+=person(26,46,1.05,BLUE2)+T(28,90,"AI makes five",7.2,BLUE,700)+line("M46 50 H62",GREY,1.5,arrow=True)
for i in range(5):
    x=84+i*32; on=i not in (1,4)
    b+=bulb(x,42,on)+(tick(x,68) if on else cross(x,68))
b+=T(150,90,"keep only the ones that light up",7.4,JADE,700)
save("qc-bulb",240,98,b)

# qc-reverse：看着答案，倒过来出题
b=T(120,14,"start from the answer",8,GREY,700)
b+=box(22,30,62,40,JADE2,JADE,3,1.6)+T(53,54,"3 x 4 = 12",9,INK,700)+T(53,84,"a real answer",7.2,JADE,700)
b+=line("M92 50 H116",GREY,1.5,arrow=True)
b+=box(126,26,94,48,"#ffffff",INK,3,1.5)+T(173,42,"3 bags, 4 apples in",7.2,INK,700)+T(173,53,"each. How many",7.2,INK,700)+T(173,64,"apples?",7.2,INK,700)+T(173,86,"a question to match",7.2,INK,700)
save("qc-reverse",240,94,b)

# qc-sieve：四层筛子
b=T(120,14,"four sieves",8,GREY,700)
for i,(w,n) in enumerate(((150,"582"),(104,"370"),(50,"147"),(40,"118"))):
    y=26+i*15
    b+=box(110-w/2,y,w,10,JADE2 if i==3 else "#ffffff",JADE if i==3 else GREY,3,1.4)+T(204,y+8,n,8,JADE if i==3 else INK,700)
b+=T(120,96,"one fifth is left, and it teaches better",7.4,JADE,700)
save("qc-sieve",240,104,b)

# qc-plate：只吃一样
b=T(120,14,"only noodles, or a whole meal?",8,GREY,700)
def plate(x,s):
    o=circ(x,48,23,"#ffffff",GREY,1.6)
    if s: o+=f"<path d='M{x} 48 L{x} 29 A19 19 0 1 1 {x-18.1} 53.9 Z' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.3'/><path d='M{x} 48 L{x-18.1} 53.9 A19 19 0 0 1 {x-11.2} 32.6 Z' fill='{BLUE2}' stroke='{BLUE}' stroke-width='1.3'/><path d='M{x} 48 L{x-11.2} 32.6 A19 19 0 0 1 {x} 29 Z' fill='{JADE2}' stroke='{JADE}' stroke-width='1.3'/>"
    else: o+=circ(x,48,19,GOLD2,GOLD,1.3)
    return o
b+=plate(58,0)+plate(182,1)+T(58,84,"code only",7.4,GOLD,700)+T(182,84,"code, reading, maths",7.4,JADE,700)
b+=T(58,95,"codes best, by a hair",6.8,INK,700)+T(182,95,"nearly as good, knows more",6.8,INK,700)
save("qc-plate",240,102,b)

# qc-tests：自己出题，自己改卷
b=T(120,14,"who checks the checker?",8,GREY,700)
b+=person(28,46,1.05,BLUE2)+box(50,28,62,42,"#ffffff",BLUE,3,1.5)+T(81,41,"2 + 2 = 5",8,INK,700)+tick(81,57,BLUE,1.3)+T(66,88,"wrote it, marked it",7.2,BLUE,700)
b+=line("M118 50 H138",GREY,1.5,arrow=True)
b+=box(146,28,50,42,"#ffffff",RED,3,1.5)+T(171,41,"2 + 2 = 5",8,INK,700)+cross(171,57,RED,1.3)+person(214,46,1.05,JADE2)+T(184,88,"someone else looks",7.2,JADE,700)
save("qc-tests",240,96,b)

# qc-relay：上一代教下一代
b=T(120,14,"each one tidies up for the next",8,GREY,700)
for i,(t,c,f) in enumerate((("older",GREY,"#ffffff"),("this one",BLUE,BLUE2),("next one",JADE,JADE2))):
    x=40+i*80; b+=person(x-8,44+(-3*i),1+.12*i,f)+box(x+8,38,20,24,"#ffffff",c,1.5,1.4)+rows(x+11,45,13,3,c,6,2)+T(x+4,86,t,7.4,c,700)
b+=line("M76 52 H94",GREY,1.5,arrow=True)+line("M156 52 H174",GREY,1.5,arrow=True)
save("qc-relay",240,94,b)
