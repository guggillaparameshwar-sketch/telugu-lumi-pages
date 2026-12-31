import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for f, tag in [('danasheelamu-lumi-v1.html','dana'), ('dharmarjunulu-v13.html','dharma')]:
            pg = await b.new_page(viewport={'width':1600,'height':900})
            errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(f'file:///workspace/{f}')
            await pg.wait_for_timeout(1200)
            fb0 = await pg.evaluate("document.getElementById('finishbtn') && getComputedStyle(document.getElementById('finishbtn')).display")
            r = await pg.evaluate("""() => {
              DATA.secs.forEach(s=>{ if(['quiz','match','dual'].includes(s.kind)){
                const ni = s.items? s.items.length : 0, np = s.pairs? s.pairs.length : 0;
                scored[s.id]=[Math.ceil((ni+np)*0.85), ni+np]; } });
              refreshSecs();
              const fb=getComputedStyle(document.getElementById('finishbtn')).display;
              const bn=document.getElementById('alldone-banner');
              return {fb, banner: !!bn, bannerText: bn? bn.textContent.slice(0,60):null};
            }""")
            await pg.screenshot(path=f'{tag}_banner.png')
            await pg.evaluate("show('results')"); await pg.wait_for_timeout(900)
            txt = await pg.evaluate("document.getElementById('resbox').textContent.replace(/\\s+/g,' ').slice(0,220)")
            await pg.screenshot(path=f'{tag}_results.png')
            print(tag, '| finish before:', fb0, '| after:', r)
            print(tag, '| results:', txt, '| errors:', errs)
            await pg.close()
        await b.close()
asyncio.run(main())
