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
        await pg.screenshot(path='shot_s9_v3.png')
        # answer Q1 correctly then screenshot to see nx active
        corr=await pg.evaluate("()=>DATA.secs.find(s=>s.id==='s9').items[0].m")
        await pg.evaluate("a=>{[...document.querySelectorAll('#s9-stage .opt')].find(o=>o.textContent.trim()===a).click();}", corr)
        await pg.wait_for_timeout(500)
        await pg.screenshot(path='shot_s9_v3b.png')
        await b.close()
asyncio.run(main())
