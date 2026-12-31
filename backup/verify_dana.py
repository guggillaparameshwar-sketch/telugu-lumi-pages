import asyncio, json, re
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1600,'height':900})
        errors = []
        pg.on('pageerror', lambda e: errors.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(1500)
        data = await pg.evaluate('DATA')
        byid = {s['id']: s for s in data['secs']}
        print('sections:', len(data['secs']))
        print('s2 pairs:', len(byid['s2']['pairs']), '| s9 pairs:', len(byid['s9']['pairs']))
        print('s5 items:', len(byid['s5']['items']), '| s10 items:', len(byid['s10']['items']))
        print('s12 items:', len(byid['s12']['items']))
        bad = [ (it['w'], it['o'][1:]) for it in byid['s8']['items'] if any(len(x)<=2 for x in it['o'][1:]) ]
        print('s8 junk options:', len(bad))
        # screenshot a match section (s9) and qa section (s12)
        await pg.evaluate("document.querySelectorAll('.sec-card, section, .sec')[0] && 1")
        await pg.screenshot(path='dana_v14_top.png')
        await pg.evaluate("window.scrollTo(0, document.body.scrollHeight*0.35)")
        await pg.wait_for_timeout(400)
        await pg.screenshot(path='dana_v14_mid.png')
        print('errors:', errors)
        await b.close()

asyncio.run(main())
