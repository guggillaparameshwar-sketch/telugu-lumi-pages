import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1200,'height':800})
        errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(800)
        await pg.evaluate("show('s9')")
        await pg.wait_for_timeout(500)
        for qi in [0, 12, 14, 16]:  # sandhi, samasa, new sandhi, samasa near-miss
            q=await pg.eval_on_selector('#s9-stage .qtext','e=>e.textContent')
            opts=await pg.eval_on_selector_all('#s9-stage .opt','els=>els.map(e=>e.textContent)')
            print(f'--- Q{qi+1}:', q)
            for o in opts: print('   ', o)
            # click correct
            res=await pg.evaluate(f"()=>DATA.secs.find(x=>x.id==='s9').items[{qi}].m")
            j=opts.index(res)
            await pg.click(f'.opt[data-j="{j}"]')
            await pg.wait_for_timeout(250)
            cls=await pg.eval_on_selector(f'.opt[data-j="{j}"]','e=>e.className')
            note=await pg.eval_on_selector('#s9-note','e=>e.textContent')
            print('    correct class:', cls, '| note:', note)
            await pg.wait_for_timeout(1600)
        print('page errors:', errs)
        await b.close()

asyncio.run(main())
