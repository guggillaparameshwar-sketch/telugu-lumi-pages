import asyncio, json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":415,"height":896}, device_scale_factor=2)
        await pg.goto("file:///workspace/danasheelamu-lumi-v1.html")
        await pg.wait_for_timeout(2500)
        await pg.click(".folder .go")
        await pg.wait_for_timeout(1600)
        r = await pg.evaluate("""() => {
            const g=document.querySelector('#secs .grid');
            const cs=getComputedStyle(g);
            const cards=[...g.children];
            const last=cards[cards.length-1].getBoundingClientRect();
            return {
                on: document.getElementById('secs').classList.contains('on'),
                n: cards.length,
                autoRows: g.style.gridAutoRows, gap: cs.rowGap,
                gridTop: Math.round(g.getBoundingClientRect().top),
                lastBottom: Math.round(last.bottom),
                innerH: window.innerHeight,
                gz: getComputedStyle(document.documentElement).getPropertyValue('--gz'),
                firstH: Math.round(cards[0].getBoundingClientRect().height)
            };
        }""")
        print(json.dumps(r, ensure_ascii=False))
        await pg.screenshot(path="secs-mobile-after.png")
        await b.close()

asyncio.run(main())
