import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome"); pg=b.new_page(viewport={"width":1040,"height":900})
    pg.goto("file://"+sys.argv[1]); pg.wait_for_timeout(500); pg.screenshot(path=sys.argv[2],full_page=True); b.close()
