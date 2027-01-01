import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        for w,hh,name in [(1280,720,'ifp'),(412,915,'phone'),(938,1852,'phone2x')]:
            pg=await b.new_page(viewport={'width':w,'height':hh})
            await pg.goto('file:///workspace/veeralumi.html')
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'home_{name}.png')
            await pg.close()
        await b.close()
asyncio.run(main())
