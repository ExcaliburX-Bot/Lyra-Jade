"""截图：python3 tools/check/shot.py <slug> <输出前缀> [宽屏小白版序号,逗号分隔] [手机小白版序号]
需先在 dist/ 起本地服务：cd dist && python3 -m http.server 8765
例：python3 tools/check/shot.py mixtral-of-experts /tmp/mxs 0,2,6,7 6
输出：<前缀>-wide-0.png …、<前缀>-narrow.png
"""
import sys
from playwright.sync_api import sync_playwright
slug, out = sys.argv[1], sys.argv[2]
wide = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "0,1,3,5").split(",")]
narrow = int(sys.argv[4]) if len(sys.argv) > 4 else 4
U = f"http://localhost:8765/a/{slug}.html"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": 1680, "height": 1000}); pg = ctx.new_page()
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(U); pg.wait_for_timeout(1200)
    n = pg.locator(".pl-wrap").count(); print("plain", n, "errors", errs)
    for k, idx in enumerate(wide):
        if idx >= n: break
        el = pg.locator(".pl-wrap").nth(idx); el.scroll_into_view_if_needed()
        pg.evaluate("window.scrollBy(0,-160)"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{out}-wide-{k}.png")
    ctx.close()
    ctx = b.new_context(viewport={"width": 420, "height": 900}, device_scale_factor=2); pg = ctx.new_page()
    pg.goto(U); pg.wait_for_timeout(800)
    if narrow < n:
        el = pg.locator(".pl-wrap").nth(narrow); el.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
    pg.screenshot(path=f"{out}-narrow.png")
    b.close()
