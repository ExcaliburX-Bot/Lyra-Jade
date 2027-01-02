import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from pic import *

def circ(x,y,r,f="none",c=INK,sw=1.4): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='{c}' stroke-width='{sw}'/>"
def tick(x,y,c=JADE,s=1): return line(f"M{x-4*s} {y} L{x-1*s} {y+3.5*s} L{x+5*s} {y-4.5*s}",c,2.2)
def cross(x,y,c=RED,s=1): return line(f"M{x-3.6*s} {y-3.6*s} L{x+3.6*s} {y+3.6*s} M{x+3.6*s} {y-3.6*s} L{x-3.6*s} {y+3.6*s}",c,2.2)

# ptm-form：不变的印好，会变的留空格
b=T(66,14,"write it all, every time",7.2,GREY,700)+T(178,14,"fill in two blanks",7.2,JADE,700)
b+=box(28,22,76,58,"#ffffff",GREY,3,1.4)
for i in range(5): b+=line(f"M36 {32+i*9.5} H{(96,90,96,84,70)[i]}",GREY,2)
b+=box(140,22,76,58,"#ffffff",JADE,3,1.4)
b+=line("M148 32 H208",JADE2,3)+T(148,47,"name",6.8,INK,700,"start")+box(172,39,36,11,GOLD2,GOLD,2,1.2)
b+=T(148,62,"date",6.8,INK,700,"start")+box(172,54,36,11,GOLD2,GOLD,2,1.2)+line("M148 73 H200",JADE2,3)
b+=line("M110 51 H134",GREY,1.6,arrow=True)
save("ptm-form",240,88,b)

# ptm-notebook：食谱贴在别人家的冰箱上，搬走就没了
b=T(62,14,"only on their fridge",7.2,RED,700)+T(180,14,"a copy in my notebook",7.2,JADE,700)
b+=box(40,22,44,62,"#ffffff",GREY,4,1.5)+line("M40 44 H84",GREY,1.4)+line("M46 30 V38 M46 50 V60",GREY,2)
b+=box(54,49,24,26,RED2,RED,1.5,1.2)+T(66,65,"gone",7,RED,700)
b+=box(146,26,68,54,JADE2,JADE,3,1.5)+line("M158 26 V80",JADE,1.4)
b+=T(186,42,"soup",7.6,INK,700)
for i in range(3): b+=line(f"M166 {51+i*8} H{(206,200,204)[i]}",INK,1.4)
save("ptm-notebook",240,90,b)

# ptm-invite：去年的请帖，日期忘了改
b=T(120,14,"last year's card, sent again",7.6,GREY,700)
b+=box(30,22,84,48,"#ffffff",INK,3,1.4)+T(72,38,"Party!",8.4,INK,700)+T(72,54,"May 3, last year",7.2,RED,700)
b+=line("M119 46 H137",GREY,1.6,arrow=True)
b+=box(142,22,68,48,GREY2 if "GREY2" in globals() else "#ffffff",GREY,3,1.4)+T(176,42,"nobody",7.6,GREY,700)+T(176,54,"came",7.6,GREY,700)
save("ptm-invite",240,80,b)
