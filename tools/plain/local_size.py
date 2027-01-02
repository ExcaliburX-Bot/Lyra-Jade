import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# los-photo：同一张照片，存小一点
b=T(120,13,"the same model, packed smaller",7.6,GREY,700)
for x,h,t,s,c,f in ((16,52,"16-bit","69.5",GREY,"#ffffff"),(74,28,"8-bit","69.4",JADE,JADE2),(132,17,"4-bit","69.2",JADE,JADE2),(190,12,"3-bit small","65.5",RED,RED2)):
    b+=box(x,76-h,36,h,f,c,1.5,1.3)+T(x+18,72-h,s,7.4,c,700)+T(x+18,86,t,6.8,INK,700)
b+=T(226,26,"number = test score",6.5,GREY,700,"end")
save("los-photo",240,92,b)

# los-case：行李箱要留一点空
b=T(62,13,"packed full: stuck",7.2,RED,700)+T(180,13,"half full: runs well",7.2,JADE,700)
for x0,w,c,f in ((16,84,RED,RED2),(134,44,JADE,JADE2)):
    b+=box(x0,30,92,40,"#ffffff",INK,5,1.6)+line(f"M{x0+36} 30 V24 H{x0+56} V30",INK,1.6)+box(x0+4,34,w,32,f,c,2,1.2)+T(x0+4+w/2,53,"the AI",7.2,INK,700)
b+=T(204,49,"room for",6.3,GREY,700)+T(204,58,"the chat",6.3,GREY,700)
save("los-case",240,78,b)
