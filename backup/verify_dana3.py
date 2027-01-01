import asyncio
from playwright.async_api import async_playwright

async def main():
    errors = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox","--disable-dev-shm-usage"])
        pg = await b.new_page(viewport={"width":1366,"height":768})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        await pg.goto("file:///workspace/danasheelamu-lumi-v1.html")
        await pg.wait_for_timeout(1200)
        tab = await pg.eval_on_selector_all("#folderBtn .tab", "els=>els.map(e=>getComputedStyle(e).display)")
        li = await pg.eval_on_selector(".fitems li", "e=>{const c=getComputedStyle(e);return [c.fontSize,c.fontWeight,c.color,c.lineHeight]}")
        cols = await pg.eval_on_selector(".fitems", "e=>getComputedStyle(e).columnCount")
        fb = await pg.evaluate("()=>document.querySelector('.folder').getBoundingClientRect().bottom")
        ht = await pg.evaluate("()=>document.querySelector('.hint').getBoundingClientRect().top")
        print("tab display:", tab, "| li:", li, "| columns:", cols)
        print("folder bottom:", fb, "hint top:", ht)
        await pg.screenshot(path="cmp3-home.png")
        # narrow (phone-like) check
        await pg.set_viewport_size({"width":420,"height":900})
        await pg.wait_for_timeout(400)
        li2 = await pg.eval_on_selector(".fitems li", "e=>getComputedStyle(e).fontSize")
        cols2 = await pg.eval_on_selector(".fitems", "e=>getComputedStyle(e).columnCount")
        print("narrow li:", li2, "cols:", cols2)
        await pg.screenshot(path="cmp3-home-narrow.png")
        await pg.set_viewport_size({"width":1366,"height":768})
        await pg.click("#folderBtn"); await pg.wait_for_timeout(800)
        n = await pg.eval_on_selector_all(".grid .card", "els=>els.length")
        print("sections:", n, "ERRORS:", errors)
        await b.close()
asyncio.run(main())
