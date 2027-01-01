import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1600,'height':900})
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(1200)
        # s9 match section screenshot
        el = await pg.query_selector_all('section, .sec, .sec-card, [data-sec]')
        await pg.screenshot(path='dana_v14_top.png')
        # scroll to సంధి section area
        n = await pg.evaluate('document.body.scrollHeight')
        await pg.evaluate(f'window.scrollTo(0, {n}*0.55)')
        await pg.wait_for_timeout(500)
        await pg.screenshot(path='dana_v14_mid.png')
        await b.close()
asyncio.run(main())
