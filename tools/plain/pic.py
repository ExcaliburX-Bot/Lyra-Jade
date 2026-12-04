import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
INK="#2b2b30"; JADE="#0e7c5d"; JADE2="#bfe6d6"; GOLD="#c9962e"; GOLD2="#f3e2b8"; RED="#d0573c"; RED2="#f6d3c8"; BLUE="#3f6fe0"; BLUE2="#d6e2fb"; PAPER="#fbf8f1"; WARM="#efe9da"; GREY="#9a968c"
FONT="font-family='Space Grotesk,Helvetica,Arial,sans-serif'"
OUT=_os.path.join(ROOT, "site", "assets", "plain") + "/"
def save(name,w,h,body):
    defs="<defs>"+"".join(f"<marker id='h{c[1:]}' viewBox='0 0 10 10' refX='7' refY='5' markerUnits='userSpaceOnUse' markerWidth='9' markerHeight='9' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='{c}'/></marker>" for c in (INK,JADE,RED,GOLD,BLUE,GREY))+"</defs>"
    open(OUT+name+".svg","w").write(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}'>{defs}<rect x='1' y='1' width='{w-2}' height='{h-2}' rx='14' fill='{PAPER}' stroke='{INK}' stroke-opacity='.12'/>{body}</svg>")
def T(x,y,t,size=12,color=INK,weight=700,anchor="middle"):
    return f"<text x='{x}' y='{y}' {FONT} font-size='{size}' font-weight='{weight}' fill='{color}' text-anchor='{anchor}'>{t}</text>"
def line(d,color=INK,w=2,dash=None,arrow=False,op=1):
    return f"<path d='{d}' fill='none' stroke='{color}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'"+(f" stroke-dasharray='{dash}'" if dash else "")+(f" opacity='{op}'" if op!=1 else "")+(f" marker-end='url(#h{color[1:]})'" if arrow else "")+"/>"
def box(x,y,w,h,fill=PAPER,stroke=INK,r=6,sw=1.8,dash=None):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'"+(f" stroke-dasharray='{dash}'" if dash else "")+"/>"
def circ(x,y,r,fill=JADE2,stroke=INK,sw=1.6):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
def person(x,y,s=1,fill=PAPER,color=INK):
    return (f"<g transform='translate({x} {y}) scale({s})' stroke='{color}' stroke-width='2' stroke-linecap='round' fill='none'>"
            f"<circle cx='0' cy='0' r='6' fill='{fill}'/><path d='M0 6v12M-7 12l7-4 7 4M0 18l-6 10M0 18l6 10'/></g>")
def bars(x,y,vals,w=14,gap=6,maxh=50,colors=None,base=True):
    s=""; mx=max(vals) or 1
    for i,v in enumerate(vals):
        h=maxh*v/mx; c=(colors[i] if colors else JADE)
        s+=f"<rect x='{x+i*(w+gap)}' y='{y-h}' width='{w}' height='{h}' rx='2' fill='{c}'/>"
    if base: s+=line(f"M{x-4} {y}h{len(vals)*(w+gap)+2}",INK,1.4,op=.5)
    return s
def sep(y,x0=14,x1=226): return line(f"M{x0} {y}H{x1}",INK,1,"4 4",op=.25)
