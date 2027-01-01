import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1280,'height':720})
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(800)
        await pg.evaluate("window.show('s9')")
        await pg.wait_for_timeout(400)
        box=await pg.locator('#s9-nav').bounding_box()
        print('nav box:',box)
        await pg.screenshot(path='shot_s9_v2.png')
        await pg.evaluate("next_s9()")
        await pg.wait_for_timeout(300)
        await pg.screenshot(path='shot_s9_q2.png')
        await b.close()
asyncio.run(main())
