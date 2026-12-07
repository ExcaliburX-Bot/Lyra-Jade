import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# px-overview：两个部件
b=T(120,12,"Pixtral 12B = an eye + a talking brain",7.5,GREY,700)
b+=box(12,30,40,30,WARM,INK,3,1)+T(32,42,"image",6,INK,700)+T(32,52,"any size",5,GREY,700)
b+=line("M52 45 H64",GREY,1,arrow=True)
b+=box(64,28,56,34,BLUE2,BLUE,4,1.2)+T(92,42,"vision encoder",5.8,BLUE,700)+T(92,53,"0.4B · new",5.4,BLUE,700)
b+=line("M120 45 H132",GREY,1,arrow=True)
b+=box(132,34,22,22,GOLD2,GOLD,3,1)+T(143,47,"MLP",5,GOLD,700)
b+=line("M154 45 H166",GREY,1,arrow=True)
b+=box(166,24,64,42,JADE2,JADE,4,1.2)+T(198,40,"decoder",6.2,JADE,700)+T(198,51,"Mistral NeMo",5.4,JADE,700)+T(198,60,"12B",5.4,JADE,700)
b+=box(166,74,64,14,PAPER,GREY,3,.8)+T(198,84,"text in",5.4,GREY,700)+line("M198 74 V66",GREY,1,arrow=True)
b+=T(120,100,"image patches become tokens, read like words",6.4,INK,700)
save("px-overview",240,108,b)

# px-native：按原尺寸 vs 切块
b=T(120,12,"tiles of a fixed size  vs  the image as it is",7.5,GREY,700)
b+=T(62,28,"usual: resize / cut into squares",5.8,RED,700)
b+=box(16,34,92,46,WARM,INK,2,1)
for i in range(1,4): b+=line(f"M{16+i*23} 34 V80",RED,1,"3 2")
b+=line("M16 57 H108",RED,1,"3 2")
b+=T(62,92,"each tile seen on its own",5.6,RED,700)
b+=T(180,28,"Pixtral: native size and ratio",5.8,JADE,700)
b+=box(134,34,92,46,WARM,JADE,2,1.4)
for i in range(1,12): b+=line(f"M{134+i*7.67:.1f} 34 V80",JADE,.4,op=.5)
for j in range(1,6): b+=line(f"M134 {34+j*7.67:.1f} H226",JADE,.4,op=.5)
b+=T(180,92,"one pass, 16×16 patches",5.6,JADE,700)
b+=T(120,106,"small image → few tokens; big image → many",6.2,INK,700)
save("px-native",240,112,b)

# px-break：同样面积、不同长宽比
b=T(120,12,"same 8 patches, different shapes",7.5,GREY,700)
def grid(x,y,cols,rows,c):
    s=""
    for r in range(rows):
        for k in range(cols): s+=box(x+k*12,y+r*12,10,10,JADE2,JADE,1.5,.8)
        s+=box(x+cols*12,y+r*12,10,10,RED2 if r<rows-1 else GOLD2,RED if r<rows-1 else GOLD,1.5,.8)
    return s
b+=grid(18,28,4,2,JADE)+T(48,66,"4 wide × 2 tall",5.6,INK,700)
b+=grid(140,28,2,4,JADE)+T(164,86,"2 wide × 4 tall",5.6,INK,700)
b+=box(18,94,8,8,RED2,RED,1.5,.8)+T(30,100.5,"[IMG BREAK] ends a row",5.2,RED,700,"start")
b+=box(128,94,8,8,GOLD2,GOLD,1.5,.8)+T(140,100.5,"[IMG END] ends the image",5.2,GOLD,700,"start")
save("px-break",240,108,b)

# px-pack：打包 + 块对角掩码
b=T(120,12,"pack images in one row, block their attention",7.5,GREY,700)
cols=[(4,BLUE,BLUE2),(6,JADE,JADE2),(3,GOLD,GOLD2)]
x=20
for n,s,f in cols:
    for k in range(n): b+=box(x+k*7,24,6,8,f,s,1,.6)
    x+=n*7+3
b+=T(120,44,"image A · image B · image C → one sequence",5.6,INK,700)
x0,y0,c=72,58,6.0
off=0
for n,s,f in cols:
    b+=box(x0+off*c,y0+off*c,n*c,n*c,f,s,1,1)
    off+=n
b+=box(x0,y0,13*c,13*c,"none",GREY,1,.6,"3 2")
b+=T(66,y0+6,"query",5,GREY,700,"end")+T(x0+13*c/2,y0-2.5,"key",5,GREY,700)
b+=T(170,74,"coloured = may attend",5.4,INK,700,"start")+T(170,86,"blank = blocked",5.4,GREY,700,"start")
save("px-pack",240,142,b)

# px-rope2d：一半维度记行、一半记列
b=T(120,12,"RoPE-2D: some dims turn with the row, others with the column",7,GREY,700)
for k in range(8):
    hr=k%2==0
    b+=box(16+k*26,24,22,14,BLUE2 if hr else GOLD2,BLUE if hr else GOLD,2,1)+T(27+k*26,34,"row i" if hr else "col j",5,BLUE if hr else GOLD,700)
b+=T(120,52,"each pair of dims is a little clock hand",5.8,INK,700)
def clock(cx,cy,ang,col):
    import math
    return circ(cx,cy,12,PAPER,col,1)+line(f"M{cx} {cy} L{cx+10*math.cos(ang):.1f} {cy-10*math.sin(ang):.1f}",col,1.4)
b+=clock(48,74,0.4,BLUE)+T(48,96,"turned by i",5.4,BLUE,700)
b+=clock(98,74,1.3,GOLD)+T(98,96,"turned by j",5.4,GOLD,700)
b+=T(178,72,"q·k depends only on",5.6,INK,700)+T(178,82,"(i − i′, j − j′)",6,JADE,700)
b+=T(178,96,"→ any image size works",5.4,JADE,700)
save("px-rope2d",240,104,b)

# px-tokens：分辨率与 token 数
b=T(120,12,"how many tokens one image costs",7.5,GREY,700)
rows=[("256×256",272),("512×512",1056),("1024×1024",4160)]
for i,(l,n) in enumerate(rows):
    y=26+i*20
    b+=T(52,y+9,l,6,INK,700,"end")+box(58,y,max(2,n/4160*150),11,JADE2,JADE,1.5,.8)+T(62+n/4160*150,y+8.5,f"{n:,}",5.8,JADE,700,"start")
b+=T(120,94,"patches + one marker per row (16-pixel patches)",5.6,GREY,700)
b+=T(120,106,"128K context ≈ 31 full-size images",6.4,INK,700)
save("px-tokens",240,112,b)

# px-prompt：模糊提示 vs 明确提示
b=T(120,12,"same model, vague vs explicit answer format",7.5,GREY,700)
data=[("GPT-4o",58.0,85.1),("Claude 3.5 Sonnet",39.6,87.6),("Qwen2-VL 7B",83.4,41.2),("Pixtral 12B",84.3,81.8)]
for i,(l,a,m) in enumerate(data):
    y=24+i*18
    b+=T(70,y+9,l,5.6,INK,700,"end")
    b+=box(76,y,a*1.4,6,"#e4e1d8",GREY,1,.6)+box(76,y+7,m*1.4,6,JADE2,JADE,1,.6)
    b+=T(80+a*1.4,y+5.5,f"{a}",4.8,GREY,700,"start")+T(80+m*1.4,y+12.5,f"{m}",4.8,JADE,700,"start")
b+=box(76,99,6,5,"#e4e1d8",GREY,1,.6)+T(85,103.5,"naive",5,GREY,700,"start")+box(118,99,6,5,JADE2,JADE,1,.6)+T(127,103.5,"explicit",5,JADE,700,"start")+T(226,103.5,"ChartQA",5,GREY,700,"end")
save("px-prompt",240,110,b)

# px-parse：判分越来越松
b=T(120,12,"loosen the answer check, step by step (ChartQA)",7.5,GREY,700)
lv=["strict","L1","L2","L3"]
ser=[("Llama 3.2 11B",[14.8,20.4,29.9,78.5],RED),("Qwen2-VL 7B",[41.2,73.8,73.8,77.5],GOLD),("Pixtral 12B",[81.8,81.9,81.9,82.0],JADE)]
X=lambda k:92+k*40; Y=lambda v:92-v*0.7
for k,l in enumerate(lv): b+=T(X(k),102,l,5.6,GREY,700)+line(f"M{X(k)} 30 V92",GREY,.5,"2 2",op=.5)
for nm,vs,c in ser:
    b+=line("M"+" L".join(f"{X(k)} {Y(v):.1f}" for k,v in enumerate(vs)),c,1.6)
    for k,v in enumerate(vs): b+=circ(X(k),Y(v),1.8,c,c,.5)
    b+=T(X(0)-5,Y(vs[0])+2,nm,5,c,700,"end")
b+=T(120,24,"L3 counts any answer that merely appears in the text",5.2,GREY,700)
save("px-parse",240,108,b)

# px-mmmt：MM-MT-Bench
b=T(120,12,"MM-MT-Bench: 92 conversations, graded by a judge",7.5,GREY,700)
cats=[("PDF pages",24,BLUE,BLUE2),("charts",21,JADE,JADE2),("diagrams",20,GOLD,GOLD2),("tables",19,RED,RED2),("misc",8,GREY,"#e4e1d8")]
x=14
for l,n,s,f in cats:
    w=n*2.3; b+=box(x,24,w,14,f,s,1,.8)+T(x+w/2,34,str(n),5.6,s,700)+T(x+w/2,48,l,5,s,700); x+=w
b+=box(16,60,46,22,WARM,INK,3,.8)+T(39,69,"image +",5.4,INK,700)+T(39,77,"question",5.4,INK,700)
b+=line("M62 71 H76",GREY,1,arrow=True)+box(76,60,46,22,JADE2,JADE,3,.8)+T(99,73,"model answer",5.2,JADE,700)
b+=line("M122 71 H136",GREY,1,arrow=True)+box(136,56,46,30,GOLD2,GOLD,3,.8)+T(159,67,"GPT-4o judge",5,GOLD,700)+T(159,78,"+ reference",5,GOLD,700)
b+=line("M182 71 H196",GREY,1,arrow=True)+T(212,74,"1–10",6.4,INK,700)
b+=T(120,100,"real tasks: read, summarise, reason over an image",6,INK,700)
save("px-mmmt",240,108,b)
print("ok")
