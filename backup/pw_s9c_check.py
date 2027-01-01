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
        for step in range(27):
            q=await pg.eval_on_selector('#s9-stage .qtext','e=>e.textContent')
            opts=await pg.eval_on_selector_all('#s9-stage .opt','els=>els.map(e=>e.textContent)')
            idx=await pg.evaluate("(q)=>DATA.secs.find(x=>x.id==='s9').items.findIndex(it=>it.w===q)", q)
            assert idx>=0, f'qtext not found in items: {q}'
            m=await pg.evaluate(f"()=>DATA.secs.find(x=>x.id==='s9').items[{idx}].m")
            if m not in opts:
                print('FAIL: correct not in options for', q); break
            j=opts.index(m)
            await pg.click(f'.opt[data-j="{j}"]')
            await pg.wait_for_timeout(250)
            cls=await pg.eval_on_selector(f'.opt[data-j="{j}"]','e=>e.className')
            if 'correct' not in cls:
                print('FAIL: click did not mark correct for', q); break
            if step in (0,12,14,16,26):
                print(f'step {step}: OK ->', q[:40], '| m:', m)
            await pg.wait_for_timeout(1500)
        else:
            final=await pg.eval_on_selector('#s9-stage .qtext','e=>e.textContent')
            print('ALL 27 answered correctly. final screen:', final[:60])
        print('page errors:', errs)
        await b.close()

asyncio.run(main())
