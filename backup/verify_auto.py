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
            info = await pg.evaluate("""() => {
              const s = DATA.secs.find(x => (x.kind==='quiz'||x.kind==='dual') && x.items && x.items.length>2);
              return {id:s.id, kind:s.kind, ans0: s.items[0].o.indexOf(s.items[0].m), ans1: s.items[1].o.indexOf(s.items[1].m), wrong1: s.items[1].o.findIndex((o,j)=>o!==s.items[1].m)};
            }""")
            await pg.evaluate(f"show('{info['id']}')"); await pg.wait_for_timeout(700)
            q0 = await pg.evaluate(f"document.getElementById('{info['id']}-stage').querySelector('.qnum').textContent")
            await pg.evaluate(f"pick_{info['id']}({info['ans0']})")
            await pg.wait_for_timeout(2100)
            q1 = await pg.evaluate(f"document.getElementById('{info['id']}-stage').querySelector('.qnum').textContent")
            await pg.evaluate(f"pick_{info['id']}({info['wrong1']})")
            await pg.wait_for_timeout(4300)
            q2 = await pg.evaluate(f"document.getElementById('{info['id']}-stage').querySelector('.qnum').textContent")
            print(tag, info['id'], '| before:', q0, '| after correct(2.1s):', q1, '| after wrong(4.3s):', q2, '| errors:', errs)
            await pg.close()
        await b.close()
asyncio.run(main())
