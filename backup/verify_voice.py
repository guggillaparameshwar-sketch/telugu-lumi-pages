import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1280,'height':720})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/dana-voice-final.html')
        await pg.wait_for_timeout(1200)
        # home cards
        cards = await pg.eval_on_selector_all('#secs .card b', 'els=>els.map(e=>e.textContent)')
        print('sections:', len(cards))
        print('first:', cards[0], '| last:', cards[-1])
        # s13 సారాంశం
        await pg.evaluate("show('s13')")
        await pg.wait_for_timeout(700)
        n = await pg.eval_on_selector_all('#s13 .spk', 'e=>e.length')
        items = await pg.eval_on_selector_all('#s13 .aa', 'e=>e.length')
        print('s13 spk:', n, 'cards:', items)
        txt = await pg.eval_on_selector('#s13 .aa', 'e=>e.textContent.slice(0,60)')
        print('s13 first card head:', txt)
        await pg.eval_on_selector_all('#s13 .spk', 'els=>els[0].click()')
        await pg.wait_for_timeout(400)
        await pg.screenshot(path='shot_s13.png')
        # quiz s1
        await pg.evaluate("show('s1')")
        await pg.wait_for_timeout(800)
        qh = await pg.eval_on_selector_all('#s1 .qhead', 'e=>e.length')
        qspk = await pg.eval_on_selector_all('#s1 .qhead .spk', 'e=>e.length')
        say = await pg.eval_on_selector('#s1 .qhead .spk', 'e=>e.dataset.say.slice(0,120)')
        print('s1 quiz heads:', qh, 'qspk:', qspk, '| say:', say)
        await pg.screenshot(path='shot_s1.png')
        # match s2
        await pg.evaluate("show('s2')")
        await pg.wait_for_timeout(900)
        tiles = await pg.eval_on_selector_all('#s2 .tile', 'e=>e.length')
        tspk = await pg.eval_on_selector_all('#s2 .tile .tspk', 'e=>e.length')
        print('s2 tiles:', tiles, 'tspk:', tspk)
        await pg.screenshot(path='shot_s2.png')
        # qa s12 + s3 + s4
        for sid in ['s12','s3','s4']:
            await pg.evaluate(f"show('{sid}')")
            await pg.wait_for_timeout(700)
            spk = await pg.eval_on_selector_all(f'#{sid} .acc .qt .spk', 'e=>e.length')
            print(sid, 'qt spk:', spk)
        # dialog s6
        await pg.evaluate("show('s6')")
        await pg.wait_for_timeout(700)
        spk6 = await pg.eval_on_selector_all('#s6 .acc .qt .spk', 'e=>e.length')
        print('s6 qt spk:', spk6)
        await pg.screenshot(path='shot_s6.png')
        # click a qa question speaker
        await pg.evaluate("show('s3')")
        await pg.wait_for_timeout(500)
        await pg.eval_on_selector_all('#s3 .qt .spk', 'els=>els[0].click()')
        await pg.wait_for_timeout(400)
        print('errors:', errs if errs else 'none')
        await b.close()

asyncio.run(main())
