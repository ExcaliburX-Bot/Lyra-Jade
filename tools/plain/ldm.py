import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math, random; from pic import *
random.seed(7)

# ldm-zip：先压成小草图，在草图上画，再放大
b=T(120,12,"compress → diffuse in the small space → decode",8,GREY,700)
b+=box(8,26,52,52,PAPER,BLUE,4,1.2)
for r in range(6):
    for c in range(6): b+=box(10+c*8,28+r*8,8,8,[BLUE2,PAPER][(r*c+r)%2],BLUE,0,0.3)
b+=T(34,90,"image",7,INK,700)
b+=line("M62 52 H80",INK,1.2,arrow=True)+T(71,46,"E",7,BLUE,700)
b+=box(84,38,28,28,JADE2,JADE,3,1.4)+T(98,90,"latent z",7,JADE,700)
for r in range(3):
    for c in range(3): b+=box(86+c*8,40+r*8,8,8,JADE2,JADE,0,0.4)
b+=line("M114 52 H132",INK,1.2,arrow=True)
b+=box(134,38,28,28,PAPER,GOLD,3,1.4)+T(148,56,"↺",12,GOLD,700)+T(148,90,"diffusion",7,GOLD,700)
b+=line("M164 52 H180",INK,1.2,arrow=True)+T(172,46,"D",7,BLUE,700)
b+=box(182,26,52,52,PAPER,BLUE,4,1.2)+circ(208,52,14,BLUE2,BLUE,1.2)+T(208,90,"new image",7,INK,700)
b+=T(120,104,"the slow part now runs on a far smaller grid",7.5,JADE,700)
save("ldm-zip",240,110,b)

# ldm-bits：大部分比特是看不出的细节
b=T(120,12,"where the bits of an image go",8,GREY,700)
b+=box(16,30,150,26,GOLD2,GOLD,3,1.2)+T(91,47,"imperceptible detail",7.5,INK,700)
b+=box(166,30,58,26,JADE2,JADE,3,1.2)+T(195,47,"meaning",7.5,JADE,700)
b+=line("M16 66 H166",GOLD,1.4)+T(91,78,"autoencoder handles this",7,GOLD,700)
b+=line("M166 66 H224",JADE,1.4)+T(195,78,"diffusion",7,JADE,700)+T(195,88,"learns this",7,JADE,700)
b+=T(120,102,"perceptual compression  ·  semantic compression",7,GREY,700)
save("ldm-bits",240,108,b)

# ldm-f：缩多少合适
b=T(120,12,"how small to shrink? (factor f)",8,GREY,700)
for i,(f,n,col,st) in enumerate([(1,16,GREY,GREY),(4,8,JADE2,JADE),(8,4,JADE2,JADE),(32,2,RED2,RED)]):
    x=10+i*58; s=44/n
    b+=box(x,24,48,48,PAPER,st,3,1.2)
    for r in range(n):
        for c in range(n): b+=box(x+2+c*s,26+r*s,s,s,col if (r+c)%2 else PAPER,st,0,0.3)
    b+=T(x+24,84,f"f = {f}",7.5,INK,700)
b+=T(34,96,"slow",7,GREY,700)+T(97,96,"sweet spot",7,JADE,700)+T(155,96,"sweet spot",7,JADE,700)+T(213,96,"loses detail",7,RED,700)
save("ldm-f",240,104,b)

# ldm-cross：画的每一块都去查一下文字
b=T(120,12,"each image patch looks up the prompt",8,GREY,700)
for r in range(4):
    for c in range(4): b+=box(12+c*16,26+r*16,16,16,JADE2 if (r,c)==(1,2) else PAPER,JADE,0,0.6)
b+=T(44,104,"latent patches (Q)",7,JADE,700)
words=["a","squirrel","eating","a burger"]
for i,w in enumerate(words):
    b+=box(150,24+i*18,76,14,PAPER,BLUE,4,1)+T(188,34+i*18,w,7,BLUE,700)
for i,op in enumerate([0.2,1,0.5,0.8]):
    b+=f"<path d='M62 50 C 100 50, 110 {31+i*18}, 148 {31+i*18}' fill='none' stroke='{GOLD}' stroke-width='{0.5+1.6*op}' stroke-opacity='{op}'/>"
b+=T(188,104,"text tokens (K, V)",7,BLUE,700)
save("ldm-cross",240,110,b)

# ldm-guide：无分类器引导
b=T(120,12,"classifier-free guidance: push past the prompt",8,GREY,700)
b+=circ(30,86,4,GREY,GREY,1)+T(30,100,"now",7,INK,700)
b+=line("M34 86 L108 84",GREY,1.4,arrow=True)+T(150,90,"no prompt",7,GREY,700)
b+=line("M33 84 L116 59",BLUE,1.4,arrow=True)+T(76,60,"with prompt",7,BLUE,700)
b+=line("M110 84 L126 32",JADE,1.8,dash="4 3",arrow=True)+T(150,36,"× s (guided)",7.5,JADE,700)
b+=T(120,108,"step = no-prompt + s·(with − no-prompt)",7.5,JADE,700)
save("ldm-guide",240,114,b)

# ldm-conv：铺瓷砖
b=T(120,12,"trained on small tiles, can pave a bigger floor",8,GREY,700)
b+=box(14,30,40,40,JADE2,JADE,2,1.4)+T(34,82,"256²",7.5,JADE,700)
for r in range(3):
    for c in range(6):
        b+=box(80+c*24,26+r*20,24,20,[JADE2,GOLD2,BLUE2][(r+c)%3],INK,0,0.4)
b+=T(152,98,"512×1024 landscape",7.5,INK,700)
b+=line("M58 50 H76",INK,1.2,arrow=True)
save("ldm-conv",240,106,b)

# ldm-reuse：底料只做一次
b=T(120,12,"train the autoencoder once, reuse it everywhere",8,GREY,700)
b+=box(84,24,72,26,BLUE2,BLUE,6,1.4)+T(120,41,"autoencoder",8,BLUE,700)
tasks=["text→image","inpaint","super-res","layout"]
for i,t in enumerate(tasks):
    x=6+i*58
    b+=box(x,72,52,22,PAPER,JADE,6,1.2)+T(x+26,86,t,7,JADE,700)
    b+=line(f"M120 50 L{x+26} 70",GREY,1,arrow=True)
save("ldm-reuse",240,102,b)
