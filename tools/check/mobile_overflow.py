# 手机宽度（390）下扫一遍站点，列出横向溢出的页面和撑宽的元素。先 npm run build，再在 dist 里起服务：(cd dist && python3 -m http.server 8765 &)
# 用法：python3 tools/check/mobile_overflow.py [页面…]，不给页面就扫全站
import glob,os,sys,json
from playwright.sync_api import sync_playwright
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'dist'))
pages=sys.argv[1:] or (["index.html","en/index.html","papers.html","en/papers.html","prices.html","en/prices.html","about.html","en/about.html","ideas.html","routes.html"]+sorted(glob.glob("t/*.html"))+sorted(glob.glob("en/t/*.html"))+sorted(glob.glob("a/*.html"))+sorted(glob.glob("en/a/*.html"))+sorted(glob.glob("i/*.html"))+sorted(glob.glob("r/*.html")))
JS="""(()=>{const W=document.documentElement.clientWidth;const out=[];
 for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();if(r.right>W+1&&r.width>0){
  let p=e.parentElement,clip=false;while(p&&p!==document.body){const cs=getComputedStyle(p);if(/(hidden|clip|auto|scroll)/.test(cs.overflowX)){clip=true;break}p=p.parentElement}
  if(!clip){const path=[];let q=e;for(let i=0;i<4&&q;i++){path.push(q.tagName+(typeof q.className==='string'&&q.className?'.'+q.className.trim().split(/\\s+/).join('.'):''));q=q.parentElement}
   out.push(Math.round(r.right)+' '+path.join(' < ')+' :: '+(e.innerText||'').slice(0,50).replace(/\\n/g,' '))}}}
 return out.slice(0,3)})()"""
res={}
with sync_playwright() as p:
    b=p.chromium.launch(); m=b.new_page(viewport={"width":390,"height":844})
    for u in pages:
        m.goto("http://localhost:8765/"+u,wait_until="domcontentloaded"); m.wait_for_timeout(150)
        sw=m.evaluate("document.documentElement.scrollWidth")
        if sw>391: res[u]=(sw,m.evaluate(JS))
    b.close()
print(len(pages),"pages;",len(res),"overflow")
for u,(sw,why) in res.items(): print(u,sw); [print("   ",w) for w in why]
