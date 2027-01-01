import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1280,'height':720})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(600)
        await pg.evaluate("window.show('s9')")
        await pg.wait_for_timeout(300)
        key=await pg.evaluate("DATA.secs.find(s=>s.id==='s9').items.map(it=>it.m)")
        opts=pg.locator('#s9-stage .opt')

        async def click_exact(m):
            for j in range(4):
                if (await opts.nth(j).inner_text()).strip()==m:
                    await opts.nth(j).click(); return True
            return False

        # Q1 correct -> auto to Q2
        assert await click_exact(key[0]); await pg.wait_for_timeout(1450)
        q2=(await pg.locator('#s9-stage .qtext').inner_text())
        print('on Q2:',q2[:60])
        print('pv visible on Q2:', await pg.locator('#s9-pv').evaluate("e=>getComputedStyle(e).visibility"))
        # back to Q1
        await pg.evaluate("window['prev_s9']()")
        await pg.wait_for_timeout(250)
        print('back on Q1:',(await pg.locator('#s9-stage .qtext').inner_text())[:60])
        print('note display after back:', await pg.locator('#s9-note').evaluate("e=>getComputedStyle(e).display"))
        print('pv hidden on Q1:', await pg.locator('#s9-pv').evaluate("e=>getComputedStyle(e).visibility"))
        print('opt enabled:', await opts.first.evaluate("e=>!e.disabled"))
        # Q1 correct again -> auto to Q2
        assert await click_exact(key[0]); await pg.wait_for_timeout(1450)
        # Q2 wrong -> back -> Q2 fresh -> correct -> auto to Q3
        for j in range(4):
            if (await opts.nth(j).inner_text()).strip()!=key[1]: await opts.nth(j).click(); break
        await pg.wait_for_timeout(150)
        await pg.evaluate("window['prev_s9']()")
        await pg.wait_for_timeout(250)
        print('back on Q2:',(await pg.locator('#s9-stage .qtext').inner_text())[:60])
        assert await click_exact(key[1]); await pg.wait_for_timeout(1450)
        print('on Q3:',(await pg.locator('#s9-stage .qtext').inner_text())[:60])
        # remaining 64: exact correct
        for i in range(2,66):
            assert await click_exact(key[i]), i
            await pg.wait_for_timeout(1450)
        print('FINAL:',(await pg.locator('#s9-stage .qtext').inner_text()).strip())
        for i in [15,30,42,54,65]:
            print(f'Q{i+1}:',(await pg.evaluate(f"DATA.secs.find(s=>s.id==='s9').items[{i}].w"))[:70])
        print('pageerrors:',len(errs))
        await b.close()

asyncio.run(main())
