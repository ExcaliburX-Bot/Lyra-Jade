# 在手机、平板和小笔记本的宽度下扫一遍站点，列出横向溢出的页面和撑宽的元素。先 npm run build，再在 dist 里起服务：(cd dist && python3 -m http.server 8765 &)
# 用法：python3 tools/check/mobile_overflow.py [页面…]，不给页面就扫全站（每页都看，中英文）；W=390 只看一种宽度，PART=0/2 分两份同时跑
import glob,os,sys,json
from playwright.sync_api import sync_playwright
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'dist'))
widths=[int(x) for x in os.environ.get("W","360,390,600,768,800,834,1024,1180").split(",")]
k,n=map(int,os.environ.get("PART","0/1").split("/"))
pages=sys.argv[1:] or [f for f in sorted(glob.glob("**/*.html",recursive=True)) if 'http-equiv="refresh"' not in open(f,encoding="utf8").read(900)][k::n]
JS="""(()=>{const W=document.documentElement.clientWidth;const out=[];
 for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();if(r.right>W+1&&r.width>0){
  let p=e.parentElement,clip=false;while(p&&p!==document.body){const cs=getComputedStyle(p);if(/(hidden|clip|auto|scroll)/.test(cs.overflowX)){clip=true;break}p=p.parentElement}
  if(!clip){const path=[];let q=e;for(let i=0;i<4&&q;i++){path.push(q.tagName+(typeof q.className==='string'&&q.className?'.'+q.className.trim().split(/\\s+/).join('.'):''));q=q.parentElement}
   out.push(Math.round(r.right)+' '+path.join(' < ')+' :: '+(e.innerText||'').slice(0,50).replace(/\\n/g,' '))}}}
 return out.slice(0,3)})()"""
res={}
with sync_playwright() as p:
    b=p.chromium.launch(); m=b.new_page(viewport={"width":widths[0],"height":844}); m.route("**/*",lambda q:q.continue_() if "localhost" in q.request.url else q.abort())
    for u in pages:
        m.set_viewport_size({"width":widths[0],"height":844}); m.goto("http://localhost:8765/"+u,wait_until="load"); m.evaluate("document.fonts.ready.then(()=>1)")
        for w in widths:
            m.set_viewport_size({"width":w,"height":844}); m.wait_for_timeout(180)   # 等字体、过场和按宽度重画的连线
            sw=m.evaluate("document.documentElement.scrollWidth")
            if sw>w: res[f"{u} @{w}"]=(sw-w,m.evaluate(JS))
    b.close()
print(len(pages),"pages x",len(widths),"widths;",len(res),"overflow")
for u,(sw,why) in res.items(): print(u,"+%dpx"%sw); [print("   ",w) for w in why]
