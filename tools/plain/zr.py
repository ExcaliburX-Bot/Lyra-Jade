import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# zr-copy：每块卡都存一整份
b=T(120,12,"plain data parallel: every GPU keeps a full copy",8,GREY,700)
for i in range(4):
    x=10+i*57
    b+=box(x,26,50,56,PAPER,GREY,6,1)+T(x+25,94,f"GPU {i+1}",7,INK,700)
    for j,(c,s) in enumerate([(BLUE2,BLUE),(GOLD2,GOLD),(RED2,RED)]):
        b+=box(x+6,30+j*16,38,13,c,s,2,1)
b+=T(120,106,"params · grads · optimizer states, ×4",7,GREY,700)
save("zr-copy",240,112,b)

# zr-16：每个参数 16 字节
b=T(120,12,"mixed-precision Adam: 16 bytes per parameter",8,GREY,700)
parts=[(2,BLUE2,BLUE,"fp16 w"),(2,BLUE2,BLUE,"fp16 g"),(4,GOLD2,GOLD,"fp32 w"),(4,GOLD2,GOLD,"momentum"),(4,GOLD2,GOLD,"variance")]
x=12; W=216/16
for n,f,s,l in parts:
    b+=box(x,32,n*W,28,f,s,2,1.2)+T(x+n*W/2,50,f"{n}",9,s,700)+T(x+n*W/2,72,l,6.5,INK,700); x+=n*W
b+=line("M12 84 H66",BLUE,1.2)+T(39,96,"4 bytes",7,BLUE,700)
b+=line("M66 84 H228",GOLD,1.2)+T(147,96,"optimizer states: K = 12 bytes",7,GOLD,700)
save("zr-16",240,104,b)

# zr-stages：三阶段每卡显存
b=T(120,12,"7.5B model on 64 GPUs: memory per GPU",8,GREY,700)
vals=[("DP",120,GREY),("P_os",31.4,BLUE),("P_os+g",16.6,GOLD),("P_os+g+p",1.9,JADE)]
H=58; base=92
for i,(l,v,c) in enumerate(vals):
    x=22+i*54; h=max(2,v/120*H)
    b+=box(x,base-h,34,h,PAPER if i==0 else (BLUE2,GOLD2,JADE2)[i-1],c,2,1.2)
    y32=base-32/120*H
    ly=base-h-4 if v>40 or v<5 else y32-4
    b+=T(x+17,ly,f"{v} GB",7,c,700)+T(x+17,base+12,l,7,INK,700)
b+=line(f"M14 {base} H230",GREY,1)
b+=line(f"M18 {y32:.1f} H230",RED,0.8,dash="4 3")+T(39,y32-3,"32 GB",6.5,RED,700)
save("zr-stages",240,110,b)

# zr-share：用到哪页借哪页
b=T(120,12,"P_p: borrow a layer's weights just when needed",8,GREY,700)
for i in range(4):
    x=10+i*57
    b+=box(x,26,50,40,PAPER,GREY,6,1)+box(x+12,32,26,12,JADE2,JADE,2,1)+T(x+25,58,f"owns 1/4",6.5,INK,700)
b+=line("M35 70 C 35 86, 92 86, 92 70",JADE,1.2,arrow=True)
b+=line("M35 70 C 35 92, 149 92, 149 70",JADE,1.2,arrow=True)
b+=line("M35 70 C 35 98, 206 98, 206 70",JADE,1.2,arrow=True)
b+=T(120,108,"broadcast → compute → throw away",7,JADE,700)
save("zr-share",240,114,b)

# zr-comm：通信量
b=T(120,12,"traffic per step (Ψ = number of parameters)",8,GREY,700)
rows=[("plain DP",[("reduce-scatter",1,BLUE),("all-gather",1,BLUE)],"2Ψ"),("P_os+g",[("reduce-scatter",1,GOLD),("all-gather",1,GOLD)],"2Ψ"),("P_os+g+p",[("fwd gather",1,JADE),("bwd gather",1,JADE),("reduce-scatter",1,JADE)],"3Ψ")]
for r,(l,segs,tot) in enumerate(rows):
    y=26+r*24; b+=T(46,y+12,l,7,INK,700,"end")
    x=52
    for t,n,c in segs:
        b+=box(x,y,52,16,PAPER,c,3,1)+T(x+26,y+11,t,6,c,700); x+=54
    b+=T(x+6,y+12,tot,8,INK,700,"start")
b+=T(120,104,"only the last stage costs 1.5× more",7,GREY,700)
save("zr-comm",240,110,b)

# zr-frag：碎片
b=T(120,12,"fragmentation: free space, but not in one piece",8,GREY,700)
pat=[1,0,1,1,0,1,0,0,1,0,1,1,0,1,0,1]
for i,u in enumerate(pat):
    b+=box(12+i*13.5,34,12,26,GOLD2 if u else PAPER,GOLD if u else GREY,1,1,dash=None if u else "2 2")
b+=box(150,72,78,14,RED2,RED,2,1)+T(189,82,"needs 6 slots in a row",6.5,RED,700)
b+=T(70,82,"7 free slots in total",7,INK,700)
b+=T(120,102,"ZeRO pre-reserves contiguous space for long-lived tensors",6.5,JADE,700)
save("zr-frag",240,108,b)

# zr-super：超线性
b=T(120,12,"more GPUs → less memory each → bigger batch each",8,GREY,700)
for i,(n,bs) in enumerate([(64,1),(128,2),(256,3)]):
    x=14+i*76
    b+=box(x,28,64,42,PAPER,GREY,6,1)+T(x+32,42,f"{n} GPUs",7.5,INK,700)
    for k in range(bs): b+=box(x+10+k*16,50,12,12,JADE2,JADE,2,1)
    b+=T(x+32,82,["small batch","bigger","biggest"][i],7,JADE,700)
b+=T(120,100,"so throughput can more than double when GPUs double",7,GREY,700)
save("zr-super",240,106,b)
