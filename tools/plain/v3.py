import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys; from pic import *

# ds-sparse：一座仓库 257 间房，每次只亮 1 间常驻 + 8 间专科
b=box(14,14,34,72,GOLD,INK,5,1.6)+T(31,54,"S",13,INK)
lit={3,17,22,40,51,66,90,101}
for r in range(8):
    for c in range(16):
        k=r*16+c
        b+=f"<rect x='{58+c*10.6:.1f}' y='{14+r*9}' width='8' height='7' rx='1.5' fill='{JADE if k in lit else WARM}'/>"
b+=T(31,104,"1 shared",10,INK,600)+T(143,104,"8 of 256 routed",10,JADE,700)
b+=T(120,122,"671B stored · 37B used",11,INK,700)
save("ds-sparse",240,134,b)

# ds-mla：每个 token 每层缓存的数：MHA 32768（画不下）、GQA-8 2048、MLA 576
mx=2048; L=150
def bar(y,label,v,col,over=False):
    w=L*min(v,mx)/mx
    s=T(14,y+12,label,11,INK,700,"start")+f"<rect x='74' y='{y}' width='{w:.1f}' height='16' rx='3' fill='{col}'/>"
    if over: s+=line(f"M{74+w+2} {y+8} h10",RED,2,arrow=True)
    return s+T(74+w-4 if not over else 74+w-6,y+12,f"{v}",10,PAPER,700,"end")
b=bar(16,"MHA",32768,RED,True)+bar(44,"GQA-8",2048,GOLD)+bar(72,"MLA",576,JADE)
b+=box(74,100,L*512/mx,12,JADE2,INK,2,1)+box(74+L*512/mx,100,L*64/mx,12,BLUE,INK,2,1)
b+=T(74,126,"512 latent",10,JADE,700,"start")+T(150,126,"+64 RoPE",10,BLUE,700,"start")
save("ds-mla",240,136,b)

# ds-moe：一位共享专家（全科），256 位路由专家里挑 8 位
b=person(26,40,1.1)+line("M38 52 H66",INK,1.6,arrow=True)
b+=box(72,34,40,34,GOLD,INK,6,1.6)+T(92,56,"S",13)
b+=line("M114 51 H128",INK,1.6,arrow=True)
pick={1,4,9,12,18,21,27,30}
for i in range(32):
    r,c=divmod(i,8)
    b+=circ(140+c*12,22+r*14,5,JADE if i in pick else PAPER,INK,1.1)
b+=T(92,90,"always",10,GOLD,700)+T(182,90,"pick 8 / 256",10,JADE,700)
save("ds-moe",240,100,b)

# ds-bias：热门的专家价签涨一点，冷门的打折，负载拉平
vals=[9,3,6,2]; cols=[RED,JADE,GOLD,JADE]
b=T(60,16,"load",10,INK,600)
for i,v in enumerate(vals):
    x=22+i*24; h=v*6
    b+=f"<rect x='{x}' y='{78-h}' width='16' height='{h}' rx='2' fill='{cols[i]}'/>"+T(x+8,92,"ABCD"[i],10)
b+=line("M20 78 H112",INK,1.2,op=.5)
b+=line("M20 48 H112",GREY,1.2,"4 3")+T(114,46,"avg",9,GREY,600,"start")
b+=line("M124 50 H140",INK,1.8,arrow=True)
b+=T(36,108,"b−",11,RED)+T(60,108,"b+",11,JADE)+T(108,108,"b+",11,JADE)
for i in range(4):
    x=150+i*20
    b+=f"<rect x='{x}' y='{78-30}' width='14' height='30' rx='2' fill='{BLUE}'/>"+T(x+7,92,"ABCD"[i],10)
b+=line("M146 78 H232",INK,1.2,op=.5)+T(191,108,"balanced",10,BLUE,700)
save("ds-bias",240,118,b)

# ds-mtp：每一列：主模型预测下一个词（蓝），MTP 模块再预测下下个（绿）
b=""
for i in range(4):
    x=36+i*52
    b+=box(x-15,118,30,18,PAPER,INK,3,1.2)+T(x,131,f"t{i+1}",10)
    b+=line(f"M{x} 116 V106",INK,1.2,arrow=True)
    b+=box(x-18,86,36,18,BLUE2,INK,4,1.3)+T(x,99,"main",9,BLUE)
    b+=line(f"M{x} 84 V76",INK,1.2,arrow=True)+T(x,72,f"t{i+2}",11,BLUE)
    b+=line(f"M{x} 62 V54",JADE,1.3,arrow=True)
    b+=box(x-18,34,36,18,JADE2,INK,4,1.3)+T(x,47,"MTP",9,JADE)
    b+=line(f"M{x} 32 V24",JADE,1.2,arrow=True)+T(x,18,f"t{i+3}",11,JADE)
b+=T(226,72,"next",9,BLUE,700,"end")+T(226,18,"",9)
save("ds-mtp",240,146,b)

# ds-fp8：一把尺子量全部（小数都成 0） vs 每组一把尺子
def ticks(x0,y,n,w,col):
    s=line(f"M{x0} {y}h{w}",col,1.6)
    for k in range(n+1): s+=line(f"M{x0+w*k/n:.1f} {y-4}v8",col,1.2)
    return s
b=T(14,20,"A",13,INK,700,"start")+ticks(34,32,4,190,RED)
for v in (0.1,0.2,0.3): b+=circ(34+190*v/12,32,3.5,GOLD,INK,1)
b+=circ(224,32,4,RED,INK,1)+T(48,52,"→ 0, 0, 0",10,RED,700,"start")
b+=sep(64)
b+=T(14,84,"B",13,INK,700,"start")+ticks(34,96,15,90,JADE)
for v in (0.1,0.2,0.3): b+=circ(34+90*v/0.3,96,3.5,GOLD,INK,1)
b+=ticks(144,96,4,80,RED)+circ(224,96,4,RED,INK,1)
b+=T(79,118,"group 1",10,JADE,700)+T(184,118,"group 2",10,RED,700)
save("ds-fp8",240,128,b)

# ds-acc：小零钱罐每攒 128 个就倒进 FP32 账户
b=f"<path d='M30 40 h44 l-4 44 h-36 z' fill='{GOLD2}' stroke='{INK}' stroke-width='1.6'/>"
for k in range(5): b+=circ(42+k*5,74-k*6,4,GOLD,INK,1)
b+=T(52,100,"14-bit",10,GOLD,700)+T(52,30,"×128",11,INK,700)
b+=line("M80 60 C110 40 130 40 150 54",JADE,2.2,arrow=True)
b+=box(156,40,68,40,JADE,INK,6,1.6)+T(190,64,"FP32",12,PAPER)
b+=T(190,100,"exact total",10,JADE,700)
save("ds-acc",240,112,b)

# ds-overlap：串行（计算、通信交替） vs 重叠（通信藏在计算下面）
def lane(y,segs):
    s=""
    for x,w,c in segs: s+=f"<rect x='{x}' y='{y}' width='{w}' height='14' rx='3' fill='{c}'/>"
    return s
b=T(14,24,"A",13,INK,700,"start")
b+=lane(14,[(34,34,JADE),(102,34,JADE),(170,34,JADE)])+lane(32,[(68,34,GOLD),(136,34,GOLD),(204,22,GOLD)])
b+=sep(56)
b+=T(14,80,"B",13,INK,700,"start")
b+=lane(70,[(34,186,JADE)])+lane(88,[(48,34,GOLD),(96,34,GOLD),(144,34,GOLD),(192,24,GOLD)])
b+=T(60,122,"compute",10,JADE,700)+T(150,122,"comm",10,GOLD,700)
save("ds-overlap",240,132,b)

# ds-route：长途卡车（IB）到目标城市同号仓库，再由电动车（NVLink）送到门店
def node(x,y,label):
    s=box(x,y,64,56,WARM,INK,8,1.4,"4 3")+T(x+32,y+70,label,10,INK,600)
    for k in range(4): s+=box(x+6+k*14,y+30,10,14,PAPER,INK,2,1)
    return s
b=node(12,14,"node 1")+node(164,14,"node 2")
b+=f"<rect x='18' y='44' width='10' height='14' rx='2' fill='{BLUE}'/>"
b+=line("M28 30 C80 4 130 4 176 30",RED,2.2,arrow=True)+T(102,32,"IB",11,RED,700)
b+=f"<rect x='170' y='44' width='10' height='14' rx='2' fill='{BLUE}'/>"
b+=f"<rect x='212' y='44' width='10' height='14' rx='2' fill='{JADE}'/>"
b+=line("M180 62 C190 70 205 70 214 60",JADE,1.8,arrow=True)+T(196,106,"NVLink",10,JADE,700)
b+=T(120,124,"≤ 4 nodes per token",10,INK,700)
save("ds-route",240,134,b)

# ds-grpo：同一道题 4 份回答，跟组平均比
vals=[1,0,0,0]
b=line("M20 64 H220",INK,1.2,op=.5)
my=64-0.25*40
b+=line(f"M20 {my} H220",GOLD,1.6,"5 4")+T(222,my-4,"mean",10,GOLD,700,"end")
for i,v in enumerate(vals):
    x=40+i*48
    b+=circ(x,64-v*40,8,JADE if v else RED2,INK,1.3)+T(x,68-v*40,"✓" if v else "✗",10,INK)
    adv="+1.73" if v else "−0.58"
    b+=T(x,96,adv,11,JADE if v else RED,700)
b+=T(120,116,"advantage = (r − mean) ÷ std",10,INK,600)
save("ds-grpo",240,126,b)
print("ok")
