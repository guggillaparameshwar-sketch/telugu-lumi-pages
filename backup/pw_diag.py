import asyncio
from playwright.async_api import async_playwright
async def main():
    errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1280,'height':720})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console:'+m.type+':'+m.text) if m.type=='error' else None)
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(1200)
        has=await pg.evaluate("()=>typeof window.show")
        data=await pg.evaluate("()=>typeof DATA")
        print('window.show:',has,'| DATA:',data)
        print('errors:',errs[:5])
        await b.close()
asyncio.run(main())
