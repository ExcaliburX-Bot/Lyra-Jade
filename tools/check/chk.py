"""链接与手机溢出检查：python3 tools/check/chk.py <slug>
1）文中每个《X》精读 都要对应一篇以“精读《X》”开头的已发布文章；
2）在 390px 宽度下列出横向溢出的元素（需先在 dist/ 起 8765 端口的本地服务）。
"""
import json, glob, re, sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
slug = sys.argv[1]
pub = [json.load(open(f))["title"] for f in glob.glob(f"{ROOT}/content/articles/*.json")]
a = json.dumps(json.load(open(f"{ROOT}/content/articles/{slug}.json")), ensure_ascii=False)
for m in sorted(set(re.findall(r"《([^》]+)》精读", a))):
    print("link", m, any(t.startswith("精读《" + m + "》") for t in pub))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); pg = b.new_page(viewport={"width": 390, "height": 800})
    pg.goto(f"http://localhost:8765/a/{slug}.html"); pg.wait_for_timeout(800)
    print(pg.evaluate("""[...document.querySelectorAll('article *')].filter(e=>e.scrollWidth>e.clientWidth+1 && getComputedStyle(e).overflowX!=='visible').map(e=>e.tagName+'.'+e.className+':'+(e.scrollWidth-e.clientWidth)+':'+e.textContent.slice(0,50))"""))
    print("page", pg.evaluate("document.documentElement.scrollWidth"))
    b.close()
