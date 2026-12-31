import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':1024,'height':576})
        errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(800)
        # s3 qa section
        await pg.evaluate("show('s3')")
        await pg.wait_for_timeout(500)
        r=await pg.evaluate("""()=>({pv:document.getElementById('s3-pv')?.textContent,nx:document.getElementById('s3-nx')?.textContent,c:document.querySelector('#s3-nav .mnav-c')?.textContent})""")
        print('s3:',r)
        await pg.click('#s3-nx'); await pg.wait_for_timeout(250)
        r=await pg.evaluate("""()=>({t:document.querySelector('.navtoast')?.textContent||null,q:document.querySelector('#s3-stage .qnum')?.textContent||document.querySelector('#s3-stage .qtext')?.textContent?.slice(0,20)})""")
        print('s3 fwd:',r)
        await pg.click('#s3-pv'); await pg.wait_for_timeout(250)
        r=await pg.evaluate("""()=>({t:document.querySelector('.navtoast')?.textContent||null})""")
        print('s3 back:',r)
        # s13 prose
        await pg.evaluate("show('s13')"); await pg.wait_for_timeout(500)
        r=await pg.evaluate("""()=>({pv:document.getElementById('s13-pv')?.textContent,nx:document.getElementById('s13-nx')?.textContent})""")
        print('s13:',r)
        # s6 dialog
        await pg.evaluate("show('s6')"); await pg.wait_for_timeout(500)
        r=await pg.evaluate("""()=>({pv:document.getElementById('s6-pv')?.textContent,nx:document.getElementById('s6-nx')?.textContent})""")
        print('s6:',r)
        # s9 quiz gate again
        await pg.evaluate("show('s9')"); await pg.wait_for_timeout(500)
        await pg.click('#s9-nx'); await pg.wait_for_timeout(250)
        r=await pg.evaluate("""()=>({hint:document.querySelector('#s9-stage .navhint')?.textContent||null,toast:document.querySelector('.navtoast')?.textContent||null,q:document.querySelector('#s9-stage .qnum')?.textContent})""")
        print('s9 gate:',r)
        await pg.screenshot(path='arrow_s9.png')
        await pg.evaluate("show('s3')"); await pg.wait_for_timeout(400)
        await pg.click('#s3-nx'); await pg.wait_for_timeout(250)
        await pg.screenshot(path='arrow_s3.png')
        print('errors:',errs)
        await b.close()

asyncio.run(main())
