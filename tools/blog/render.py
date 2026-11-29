"""card_YYYYMMDD.html, thumbnail_YYYYMMDD.html 을 PNG로 변환한다.
사용: python3 tools/blog/render.py <card.html> <thumbnail.html> <출력폴더>
필요: playwright, /usr/bin/google-chrome (없으면 오류로 끝나며, 그 경우 PNG는 생략하고 보고한다)
"""
import os, sys
from playwright.sync_api import sync_playwright

card, thumb, out = [os.path.abspath(p) for p in sys.argv[1:4]]
os.makedirs(out, exist_ok=True)
name = lambda p: os.path.splitext(os.path.basename(p))[0] + ".png"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 900, "height": 1200}, device_scale_factor=2)
    pg.goto("file://" + card); pg.wait_for_timeout(2500)
    pg.locator("#card").screenshot(path=os.path.join(out, name(card)))
    pg = b.new_page(viewport={"width": 1200, "height": 1200})
    pg.goto("file://" + thumb); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{const c=document.getElementById('card');c.style.transform='none';"
                "c.parentNode.style.cssText='width:1080px;height:1080px;overflow:visible;box-shadow:none';}")
    pg.locator("#card").screenshot(path=os.path.join(out, name(thumb)))
    b.close()
print("ok", os.path.join(out, name(card)), os.path.join(out, name(thumb)))
