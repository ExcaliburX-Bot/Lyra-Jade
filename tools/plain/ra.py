import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, math; from pic import *

# ra-cook：边想边做菜
steps=[("think","no salt?",JADE),("act","open fridge",GOLD),("see","soy sauce",BLUE),("think","use it",JADE)]
b=""
for i,(k,t,c) in enumerate(steps):
    x=6+i*58
    b+=box(x,30,52,40,PAPER,c,6,1.5)+T(x+26,46,k,8,c,700)+T(x+26,61,t,7.5,INK,600)
    if i<3: b+=line(f"M{x+52} 50 H{x+58}",INK,1.3,arrow=True)
b+=T(120,18,"cooking a new dish",8,GREY,700)+T(120,90,"think a bit, do a bit, look",8,INK,600)
save("ra-cook",240,98,b)

# ra-loop：思考→行动→观察 循环
b=box(84,10,72,24,PAPER,JADE,6,1.6)+T(120,26,"Thought",9,JADE,700)
b+=box(160,76,72,24,PAPER,GOLD,6,1.6)+T(196,92,"Action",9,GOLD,700)
b+=box(8,76,80,24,PAPER,BLUE,6,1.6)+T(48,92,"Observation",9,BLUE,700)
b+=line("M150 36 L186 72",INK,1.4,arrow=True)+line("M158 88 H92",INK,1.4,arrow=True)+line("M54 72 L90 36",INK,1.4,arrow=True)
save("ra-loop",240,108,b)

# ra-ground：凭记忆写 vs 边查边写
b=box(10,22,100,60,PAPER,RED,6,1.4)+T(60,16,"from memory",8,RED,700)
b+=T(60,42,"“designed for",8,INK,600)+T(60,54,"Apple TV…” ✗",8,RED,700)+T(60,72,"wrong from step 1",7.5,GREY,600)
b+=box(130,22,100,60,PAPER,JADE,6,1.4)+T(180,16,"look it up",8,JADE,700)
b+=T(180,42,"search → Front Row",8,INK,600)+T(180,56,"search → software",8,INK,600)+T(180,72,"keyboard keys ✓",8,JADE,700)
save("ra-ground",240,92,b)

# ra-backoff：先自己想，没把握再查
b=box(10,30,70,34,PAPER,BLUE,6,1.4)+T(45,45,"think 21×",8,BLUE,700)+T(45,57,"(CoT-SC)",7.5,INK,600)
b+=line("M82 47 H104",INK,1.3,arrow=True)
b+=f"<polygon points='106,47 126,30 146,47 126,64' fill='{GOLD2}' stroke='{GOLD}' stroke-width='1.4'/>"+T(126,50,"≥ half?",7.5,INK,700)
b+=line("M146 47 H164",INK,1.3,arrow=True)+T(156,40,"no",7,RED,700)
b+=box(166,30,66,34,PAPER,JADE,6,1.4)+T(199,51,"ReAct: look up",8,JADE,700)
b+=line("M126 64 V82",INK,1.3,arrow=True)+T(140,76,"yes",7,JADE,700)+T(126,94,"answer",8,INK,700)
save("ra-backoff",240,100,b)

# ra-repeat：原地打转
b=f"<circle cx='120' cy='52' r='30' fill='none' stroke='{RED}' stroke-width='2' stroke-dasharray='5 4'/>"
b+=line("M150 50 L150 56",RED,2,arrow=True)
b+=T(120,48,"search[X]",8,INK,700)+T(120,60,"search[X]",8,GREY,600)
b+=T(120,100,"same thought, same action, again",8,RED,700)
save("ra-repeat",240,108,b)
