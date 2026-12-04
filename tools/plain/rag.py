import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# rag-openbook：闭卷 vs 开卷
b=box(10,22,100,60,PAPER,RED,6,1.4)+T(60,16,"closed book",8,RED,700)
b+=person(40,46,1.2)+T(80,56,"“I think…”",8,RED,700)
b+=box(130,22,100,60,PAPER,JADE,6,1.4)+T(180,16,"open book",8,JADE,700)
b+=person(152,46,1.2)+box(176,36,40,30,JADE2,JADE,3,1.2)+line("M196 36 V66",JADE,1)+T(180,96,"look it up, then answer",8,INK,600)
save("rag-openbook",240,104,b)

# rag-memory：脑子 vs 笔记本
b=f"<ellipse cx='60' cy='52' rx='40' ry='28' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.5'/>"+T(60,50,"in the head",8,GOLD,700)+T(60,64,"BART 400M",8,INK,600)
b+=T(60,96,"hard to edit",8,GREY,600)
for i in range(4):
    b+=box(140+i*6,26+i*4,62,46,PAPER,JADE,3,1.2)
b+=T(189,56,"21M pages",8,JADE,700)+T(180,96,"easy to swap",8,GREY,600)
b+=T(120,56,"+",14,INK,700)
save("rag-memory",240,104,b)

# rag-seqtok：整篇一本书 vs 每句换书
b=T(60,14,"RAG-Sequence",8,INK,700)+T(180,14,"RAG-Token",8,INK,700)
b+=box(36,22,48,18,BLUE2,BLUE,3,1.2)+T(60,35,"book 1",8,BLUE,700)
for i in range(3): b+=box(24,50+i*14,72,10,PAPER,BLUE,2,1)+line(f"M60 40 L60 50",BLUE,1)
cols=[(BLUE,BLUE2,"book 1"),(GOLD,GOLD2,"book 2"),(JADE,JADE2,"book 3")]
for i,(c,c2,l) in enumerate(cols):
    b+=box(140+i*28,22,26,18,c2,c,3,1.2)+T(153+i*28,35,str(i+1),8,c,700)
    b+=box(144,50+i*14,72,10,PAPER,c,2,1)+line(f"M{153+i*28} 40 L{180} {50+i*14}",c,1)
save("rag-seqtok",240,96,b)

# rag-hint：提醒一个词就想起来
b=box(14,30,78,30,PAPER,JADE,5,1.4)+T(53,49,"doc: “The Sun…”",8,JADE,700)
b+=line("M94 45 H116",INK,1.4,arrow=True)
b+=box(118,30,110,30,PAPER,INK,5,1.4)+T(150,49,"Sun",10,JADE,700)+T(196,49,"Also Rises",9,GOLD,700)
b+=T(150,74,"from doc",7.5,JADE,600)+T(196,74,"from memory",7.5,GOLD,600)
save("rag-hint",240,86,b)

# rag-swap：换百科全书
b=box(14,24,58,50,GREY,INK,4,1.2)+T(43,52,"2016",11,PAPER,700)
b+=line("M78 49 H100",INK,1.6,arrow=True)
b+=box(106,24,58,50,JADE,INK,4,1.2)+T(135,52,"2018",11,PAPER,700)
b+=T(200,40,"same model,",8,INK,600)+T(200,54,"new index",8,JADE,700)
b+=T(120,92,"“Who is the President of Peru?”",8,GREY,600)
save("rag-swap",240,100,b)
