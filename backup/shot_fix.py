import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        for name,w,h in [('ifp',1280,720),('phone',412,915),('phoneL',915,412)]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.goto('file:///workspace/veeralumi.html')
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'fix_{name}.png')
            await pg.close()
        await b.close()
asyncio.run(main())
