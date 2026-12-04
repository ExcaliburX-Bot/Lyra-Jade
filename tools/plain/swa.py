import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# swa-aci：同一个模型，两种界面
b=T(60,14,"raw shell",8,RED,700)+T(180,14,"ACI for models",8,JADE,700)
b+=box(12,24,96,60,PAPER,RED,6,1.3)
for i,t in enumerate(["$ cd pvlib/","$ ls","$ cat big.py","…3,000 lines…"]):
    b+=T(20,38+i*12,t,7.5,INK if i<3 else GREY,600,"start")
b+=box(132,24,96,60,PAPER,JADE,6,1.5)
for i,t in enumerate(["search_dir","open file.py","edit 404:407","✓ lint passed"]):
    b+=T(140,38+i*12,t,7.5,JADE if i==3 else INK,700,"start")
b+=T(120,96,"same model, different tools",7.5,GREY,700)
b+=line("M120 20 V88",GREY,1,dash="3 3")
save("swa-aci",240,102,b)

# swa-search：汇总 vs 逐条
b=T(60,14,"summarized",8,JADE,700)+T(180,14,"one by one",8,RED,700)
b+=box(12,24,96,56,PAPER,JADE,6,1.4)+T(60,38,"2 files match:",7.5,INK,700)
for i,t in enumerate(["pvsystem.py (1)","modelchain.py (2)"]): b+=T(60,52+i*12,t,7.5,INK,600)
b+=box(132,24,96,56,PAPER,RED,6,1.3)+T(180,38,"[Result 1/15]",7.5,INK,700)+T(180,52,"next…next…",7.5,INK,600)+T(180,66,"next… (budget gone)",7,RED,700)
b+=T(60,94,">50 hits → refine query",7,GREY,700)
b+=line("M120 20 V88",GREY,1,dash="3 3")
save("swa-search",240,100,b)

# swa-window：窗口大小
rows=[("30 lines","too little","14.3",GOLD),("100 lines","just right","18.0",JADE),("whole file","flooded","12.7",RED)]
b=T(120,14,"file viewer window size (Lite %)",8,GREY,700)
for i,(k,t,v,c) in enumerate(rows):
    y=24+i*24; w=[20,44,74][i]
    b+=box(14,y,w,18,PAPER,c,3,1.3)+T(96,y+12.5,k,7.5,c,700,"start")+T(150,y+12.5,t,7,INK,600,"start")+T(232,y+12.5,v,8,c,700,"end")
save("swa-window",240,100,b)

# swa-lint：编辑护栏
b=box(10,24,64,46,PAPER,BLUE,6,1.3)+T(42,40,"edit",8,BLUE,700)+T(42,56,"404:407",7.5,INK,600)
b+=line("M76 47 H96",INK,1.2,arrow=True)
b+=f"<polygon points='98,47 120,28 142,47 120,66' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.3'/>"+T(120,50,"lint",8,INK,700)
b+=line("M142 47 H162",JADE,1.2,arrow=True)+T(152,40,"ok",7,JADE,700)+box(164,30,66,34,PAPER,JADE,6,1.4)+T(197,45,"applied,",7.5,JADE,700)+T(197,57,"show new code",7,INK,600)
b+=line("M120 66 V80",RED,1.2,arrow=True)+T(120,92,"syntax error → rejected, try again",7.5,RED,700)
save("swa-lint",240,98,b)

# swa-memo：只保留最近 5 次观察
b=T(120,14,"history sent to the model",8,GREY,700)
for i in range(9):
    x=10+i*25; full=i>=4
    h=48 if full else 10
    b+=box(x,78-h,20,h,PAPER if full else WARM,JADE if full else GREY,3,1.2)
b+=T(55,90,"older: 1 line each",7,GREY,700)+T(172,90,"last 5: full",7,JADE,700)
save("swa-memo",240,98,b)

# swa-loop：复现 → 定位 → 编辑 → 运行
steps=[("reproduce",BLUE),("locate",GOLD),("edit",JADE),("run",INK)]
b=""
for i,(t,c) in enumerate(steps):
    x=10+i*58
    b+=box(x,30,50,24,PAPER,c,6,1.4)+T(x+25,46,t,8,c,700)
    if i<3: b+=line(f"M{x+50} 42 H{x+58}",INK,1.2,arrow=True)
b+=line("M207 56 C 207 80, 141 80, 141 58",GREY,1.2,dash="3 2",arrow=True)+T(174,90,"edit ↔ run loop",7.5,GREY,700)
b+=T(120,18,"typical trajectory",8,GREY,700)
save("swa-loop",240,98,b)
