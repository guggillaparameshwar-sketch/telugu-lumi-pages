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

        # nav test on Q1/Q2 with an intentional wrong answer then back+correct
        opts=pg.locator('#s9-stage .opt')
        # find wrong option index for Q1
        wrong=None
        for j in range(4):
            if (await opts.nth(j).inner_text()).strip()!=key[0]: wrong=j; break
        await opts.nth(wrong).click()
        await pg.wait_for_timeout(200)
        print('after wrong: nx visible?', await pg.locator('#s9-nx').evaluate("e=>getComputedStyle(e).visibility"))
        await pg.evaluate("window['prev_s9']()")
        await pg.wait_for_timeout(200)
        print('back on Q1, note hidden again?', await pg.locator('#s9-note').evaluate("e=>getComputedStyle(e).display"))
        # answer Q1 correct now
        for j in range(4):
            if (await opts.nth(j).inner_text()).strip()==key[0]: await opts.nth(j).click(); break
        await pg.wait_for_timeout(1450)  # auto-advance -> Q2
        print('Q2 text:',(await pg.locator('#s9-stage .qtext').inner_text())[:70])

        # Q2: answer wrong, go back, answer correct -> must still count right at end
        for j in range(4):
            if (await opts.nth(j).inner_text()).strip()!=key[1]: await opts.nth(j).click(); break
        await pg.wait_for_timeout(200)
        await pg.evaluate("window['prev_s9']()")
        await pg.wait_for_timeout(200)
        print('back on Q2?', (await pg.locator('#s9-stage .qtext').inner_text())[:40])
        for j in range(4):
            if (await opts.nth(j).inner_text()).strip()==key[1]: await opts.nth(j).click(); break
        await pg.wait_for_timeout(1450)

        # remaining 64 questions: exact-match clicks
        for i in range(2,66):
            for j in range(4):
                if (await opts.nth(j).inner_text()).strip()==key[i]: await opts.nth(j).click(); break
            await pg.wait_for_timeout(1450)
        final=await pg.locator('#s9-stage .qtext').inner_text()
        print('FINAL:',final.strip())
        # sample question texts across the 5 types for the report
        await pg.evaluate("window['start_s9']()")
        await pg.wait_for_timeout(200)
        for i in [15,30,42,54]:
            txt=await pg.evaluate(f"DATA.secs.find(s=>s.id==='s9').items[{i}].w")
            print(f'Q{i+1}:',txt)
        print('pageerrors:',len(errs))
        await b.close()

asyncio.run(main())
