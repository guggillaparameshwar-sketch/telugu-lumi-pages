import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1280,'height':720})
        errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(600)
        await pg.evaluate("window.show('s9')")
        await pg.wait_for_timeout(300)

        async def answer_correct():
            note=await pg.locator('#s9-note').inner_text()
            for j in range(4):
                btn=pg.locator('#s9-stage .opt').nth(j)
                t=(await btn.inner_text()).strip()
                if t and t in note:
                    await btn.click(); return t
            await pg.locator('#s9-stage .opt').first.click()
            return None

        pv=pg.locator('#s9-pv'); nx=pg.locator('#s9-nx')
        print('Q1 pv:',await pv.evaluate("e=>getComputedStyle(e).visibility"),'nx:',await nx.evaluate("e=>getComputedStyle(e).visibility"))
        await answer_correct()
        await pg.wait_for_timeout(200)
        await pg.evaluate("window['prev_s9']()")
        await pg.wait_for_timeout(200)
        print('after prev:',(await pg.locator('#s9-stage .qtext').inner_text())[:60])
        print('pv now:',await pv.evaluate("e=>getComputedStyle(e).visibility"))
        await pg.evaluate("window['next_s9']()")
        await pg.wait_for_timeout(200)
        print('after next:',(await pg.locator('#s9-stage .qtext').inner_text())[:60])
        await pg.evaluate("window['prev_s9']()")
        await pg.wait_for_timeout(150)
        c=await answer_correct()
        print('Q1 re-answered correct:', c is not None)
        await pg.wait_for_timeout(1400)

        for i in range(1,66):
            c=await answer_correct()
            if c is None: await pg.wait_for_timeout(3700)
            else: await pg.wait_for_timeout(1400)
        print('FINAL:',(await pg.locator('#s9-stage .qtext').inner_text()))
        print('pageerrors:',len(errs), errs[:3])
        await b.close()

asyncio.run(main())
