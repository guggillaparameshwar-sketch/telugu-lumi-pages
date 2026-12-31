import asyncio, json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1200,'height':800})
        errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(800)
        # open sections screen and tap s9 chip
        await pg.evaluate("show('s9')")
        await pg.wait_for_timeout(600)
        qtext=await pg.eval_on_selector('#s9-stage .qtext','e=>e.textContent')
        opts=await pg.eval_on_selector_all('#s9-stage .opt','els=>els.map(e=>e.textContent)')
        print('Q1:', qtext)
        for o in opts: print('  opt:', o)
        # tap a wrong option
        wrong_clicked=False
        for j,o in enumerate(opts):
            if 'గుణ సంధి)' not in o or 'వదాన్య + ఉత్తముడు' not in o:
                await pg.click(f'#s9-stage .opt:nth-of-type({j+1})' if False else f'.opt[data-j="{j}"]')
                wrong_clicked=True; break
        await pg.wait_for_timeout(300)
        note=await pg.eval_on_selector('#s9-note','e=>e.textContent')
        correct_cls=await pg.eval_on_selector_all('#s9-stage .opt','els=>els.map(e=>e.className)')
        praise=await pg.eval_on_selector('#s9-pr','e=>e.textContent')
        print('praise:', praise, '| note:', note)
        print('opt classes:', correct_cls)
        # tap the correct one: after wrong, options disabled; wait for auto-advance then answer next correctly
        await pg.wait_for_timeout(3800)
        q2=await pg.eval_on_selector('#s9-stage .qtext','e=>e.textContent')
        print('Q2:', q2)
        opts2=await pg.eval_on_selector_all('#s9-stage .opt','els=>els.map(e=>e.textContent)')
        # find correct: m is in DATA; evaluate in page
        res=await pg.evaluate("()=>{const d=DATA;const s=d.secs.find(x=>x.id==='s9');return s.items[1].m;}")
        j2=opts2.index(res)
        await pg.click(f'.opt[data-j="{j2}"]')
        await pg.wait_for_timeout(200)
        classes2=await pg.eval_on_selector_all('#s9-stage .opt','els=>els.map(e=>e.className)')
        print('Q2 opt classes:', classes2)
        print('page errors:', errs)
        await b.close()

asyncio.run(main())
