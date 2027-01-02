"""Run after dev/patch.py with Python Playwright and Chromium (optional CHROME_BIN)."""
from os import getenv
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from title_source import apply_title_source, NOTE

index = Path(__file__).resolve().parents[1] / 'index.html'
html = index.read_text()
assert apply_title_source(html) == html and html.count(NOTE) == 1

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=getenv('CHROME_BIN') or which('chromium'))
    page = browser.new_page(viewport=dict(width=320, height=568), is_mobile=True, has_touch=True)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    # Simulate a same-origin build without touching any running preview.
    def local_asset(route):
        path = (index.parent / route.request.url.split('/', 3)[3].split('?')[0]).resolve()
        if path.is_relative_to(index.parent) and path.is_file():
            route.fulfill(path=path)
        else:
            route.abort()

    page.route('http://localhost/**', local_asset)
    page.goto('http://localhost/index.html', timeout=60000)
    note = page.locator('#dlg[data-k=start] .title-source')
    note.wait_for(timeout=60000)
    for returning in (False, True):
        if returning:
            # Exercise the Continue branch with the initial world, without writing a save.
            page.evaluate('() => {started=true; startPage()}')
        assert page.locator('#dlg [data-a=resume]').count() == int(returning)
        assert note.count() == 1
        for phrase in ('plunder and captivity', 'Chachnama', 'thirteenth-century Persian account',
                       'Umayyad conquest of Sindh', 'alternate history', 'dramatises motives and dialogue'):
            assert phrase in note.inner_text()
        for w, h in [(320, 568), (360, 640), (390, 844), (568, 320)]:
            page.set_viewport_size(dict(width=w, height=h))
            page.wait_for_function('([w,h]) => innerWidth===w && innerHeight===h', arg=[w,h])
            fits = note.evaluate("""n=>{
                const d=n.closest('dialog'), b=n.getBoundingClientRect(), r=d.getBoundingClientRect()
                const s=getComputedStyle(n)
                return b.top>=Math.max(0,r.top) && b.bottom<=Math.min(innerHeight,r.bottom)
                    && b.left>=Math.max(0,r.left) && b.right<=Math.min(innerWidth,r.right)
                    && d.scrollWidth<=d.clientWidth && d.scrollTop===0 && n.scrollHeight<=n.clientHeight
                    && parseFloat(s.fontSize)>=14 && parseFloat(s.lineHeight)>=19
            }""")
            assert fits and note.is_visible() and not errors, (returning,w,h,note.bounding_box(),errors)
            print('PASS', 'Continue' if returning else 'New', w,h,flush=True)
    browser.close()
