import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)
def dog(x,y,s=1,f=GOLD2):
    return (f"<ellipse cx='{x}' cy='{y}' rx='{13*s}' ry='{7*s}' fill='{f}' stroke='{INK}' stroke-width='1.4'/>"+circ(x+14*s,y-7*s,5.5*s,f,INK,1.4)
      +line(f"M{x-8*s} {y+6*s} V{y+14*s} M{x+7*s} {y+6*s} V{y+14*s} M{x-12*s} {y-3*s} L{x-18*s} {y-10*s} M{x+11*s} {y-11*s} L{x+9*s} {y-16*s}",INK,1.6))
def photo(x,y): return box(x,y,56,42,"#ffffff",GREY,2,1.4)+circ(x+46,y+10,4.5,GOLD2,GOLD,1.2)+line(f"M{x+3} {y+36} Q{x+16} {y+32} {x+28} {y+36} T{x+53} {y+36}",BLUE,1.4)+dog(x+26,y+22,.75)

# bl-alt：照片旁边的字，常常没有说照片
b=T(120,14,"what the web writes under a photo",8,GREY,700)
b+=photo(16,28)+box(84,28,138,18,RED2,RED,4,1.4)+T(153,40,"\"best Sunday ever!\"",7.6,INK,700)
b+=box(84,54,138,18,JADE2,JADE,4,1.4)+T(153,66,"a dog runs on the beach",7.6,INK,700)
b+=T(120,90,"both are true. only one tells you what you'd see",7.2,INK,700)
save("bl-alt",240,98,b)

# bl-two：一个写，一个查
b=T(120,14,"one writes, one checks",8,GREY,700)
b+=person(30,46,1.05,BLUE2)+T(32,86,"writer",7.4,BLUE,700)+line("M48 50 H64",GREY,1.5,arrow=True)
for i,(t,ok) in enumerate((("a dog on sand",1),("a cat in a hat",0),("sea and sun",1))):
    b+=box(72,26+i*17,76,13,"#ffffff",JADE if ok else RED,2,1.3)+T(76,35+i*17,t,6.8,INK,700,"start")+(tick(140,32+i*17,JADE,.75) if ok else cross(140,32.5+i*17,RED,.75))
b+=line("M156 50 H172",GREY,1.5,arrow=True)+person(196,46,1.05,JADE2)+T(198,86,"checker",7.4,JADE,700)
save("bl-two",240,94,b)

# bl-self：自己写自己查
b=T(120,14,"who finds more mistakes?",8,GREY,700)
def pile(x,n,c,f): return "".join(box(x+(i%5)*9,62-(i//5)*9,7,7,f,c,1,1.1) for i in range(n))
b+=person(28,44,1,BLUE2)+pile(48,2,RED,RED2)+T(60,84,"same one wrote it: 8%",7.2,RED,700)
b+=line("M120 26 V78",GREY,1)+person(146,44,1,JADE2)+pile(166,6,JADE,JADE2)+T(182,84,"a different one: 25%",7.2,JADE,700)
save("bl-self",240,92,b)

# bl-brave：只说稳当话，学不到新的
b=T(120,14,"safe words, or fresh words",8,GREY,700)
for i in range(3): b+=box(20,27+i*16,84,12,"#ffffff",GREY,2,1.2)+T(62,35.8+i*16,"a dog outside",7,GREY,700)
for i,t in enumerate(("wet paws at low tide","a dog chasing foam","sandy nose, long tail")): b+=box(130,27+i*16,94,12,GOLD2 if i%2 else BLUE2,GOLD if i%2 else BLUE,2,1.2)+T(177,35.8+i*16,t,7,INK,700)
b+=T(62,88,"never wrong, never new",7.2,GREY,700)+T(177,88,"some misses, more to learn",7.2,JADE,700)
save("bl-brave",240,96,b)

# bl-name：照片里看不见的
b=T(120,14,"some things aren't in the picture",8,GREY,700)
b+=line("M26 48 L52 28 L78 48",INK,1.8)+box(32,48,40,26,GOLD2,INK,1,1.6)+box(47,58,10,16,"#ffffff",INK,1,1.4)+box(37,53,7,7,BLUE2,INK,.5,1.1)+box(60,53,7,7,BLUE2,INK,.5,1.1)
b+=box(98,26,124,18,"#ffffff",GREY,4,1.4)+T(160,38,"AI: a house with two windows",7,INK,700)
b+=box(98,54,124,18,JADE2,JADE,4,1.4)+T(160,66,"you: Grandma built it herself",7,INK,700)
b+=T(120,92,"keep both",7.6,JADE,700)
save("bl-name",240,100,b)

# bl-ear：看不见的人，没法自己核对
b=T(120,14,"she can't check the photo herself",8,GREY,700)
b+=person(34,48,1.1,GOLD2)+line("M29 45 H33 M37 45 H41",INK,1.6)
b+=box(60,28,74,16,BLUE2,BLUE,4,1.3)+T(97,39,"\"bus 12\"",7.2,INK,700)+box(60,52,74,16,GOLD2,GOLD,4,1.3)+T(97,63,"\"bus 72\"",7.2,INK,700)
b+=T(150,51,"?",15,RED,700)+line("M160 48 H176",GREY,1.5,arrow=True)+person(200,46,1.05,JADE2)+T(120,94,"two answers differ: ask a person",7.4,JADE,700)
save("bl-ear",240,102,b)
