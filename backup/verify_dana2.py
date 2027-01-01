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
        # home checks
        h1 = await pg.eval_on_selector(".homehero h1", "e=>e.textContent")
        chip = await pg.eval_on_selector(".homehero .lesson", "e=>e.textContent")
        ftitle = await pg.eval_on_selector(".folder b", "e=>e.textContent.replace(/\\n/g,' ')")
        nf = await pg.eval_on_selector_all(".fitems li", "els=>els.map(e=>e.textContent)")
        fdesc = await pg.eval_on_selector(".fdesc", "e=>e.textContent")
        print("H1:", h1); print("CHIP:", chip); print("FOLDER:", ftitle)
        print("FDESC:", fdesc[:60], "...", len(fdesc))
        print("FITEMS", len(nf), nf)
        # overflow check
        of = await pg.evaluate("()=>({card:document.querySelector('.folder').getBoundingClientRect(), hint:document.querySelector('.hint').getBoundingClientRect()})")
        print("folder bottom:", of['card']['bottom'], "hint top:", of['hint']['top'])
        await pg.screenshot(path="cmp2-home.png")
        # sections
        await pg.click("#folderBtn"); await pg.wait_for_timeout(900)
        cards = await pg.eval_on_selector_all(".grid .card", "els=>els.map(e=>e.textContent.slice(0,28))")
        print("SECTIONS:", len(cards)); [print(" -", c) for c in cards]
        await pg.screenshot(path="cmp2-secs.png")
        # open a quiz section
        await pg.evaluate("()=>document.querySelector('.grid .card').click()"); await pg.wait_for_timeout(700)
        st = await pg.eval_on_selector_all("#s1-stage *", "els=>els.length")
        opts = await pg.eval_on_selector_all("#s1-stage button", "els=>els.map(e=>e.textContent.slice(0,14))")
        print("s1 stage nodes:", st, "opts:", opts)
        await pg.screenshot(path="cmp2-quiz.png")
        print("ERRORS:", errors)
        await b.close()
asyncio.run(main())
