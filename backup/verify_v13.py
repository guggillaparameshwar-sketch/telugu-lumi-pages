import asyncio
from playwright.async_api import async_playwright
async def main():
    errors=[]
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox","--disable-dev-shm-usage"])
        pg = await b.new_page(viewport={"width":1366,"height":768})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        await pg.goto("file:///workspace/dharmarjunulu-v13.html")
        await pg.wait_for_timeout(1200)
        tab = await pg.eval_on_selector_all("#folderBtn .tab", "els=>els.map(e=>getComputedStyle(e).display)")
        li = await pg.eval_on_selector(".fitems li", "e=>{const c=getComputedStyle(e);return [c.fontSize,c.fontWeight,c.color]}")
        cols = await pg.eval_on_selector(".fitems", "e=>getComputedStyle(e).columnCount")
        n = await pg.eval_on_selector_all(".fitems li", "els=>els.length")
        fb = await pg.evaluate("()=>document.querySelector('.folder').getBoundingClientRect().bottom")
        ht = await pg.evaluate("()=>document.querySelector('.hint').getBoundingClientRect().top")
        print("tab:", tab, "| li:", li, "| cols:", cols, "| items:", n)
        print("folder bottom:", fb, "hint top:", ht)
        await pg.screenshot(path="cmp3-dharma-home.png")
        await pg.click("#folderBtn"); await pg.wait_for_timeout(800)
        cards = await pg.eval_on_selector_all(".grid .card", "els=>els.length")
        print("sections:", cards, "ERRORS:", errors)
        await b.close()
asyncio.run(main())
