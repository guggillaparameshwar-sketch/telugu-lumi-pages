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
        # go to s9
        await pg.evaluate("show('s9')")
        await pg.wait_for_timeout(600)
        r = await pg.evaluate("""() => {
          const pv=document.getElementById('s9-pv'), nx=document.getElementById('s9-nx');
          const pvB=pv?pv.getBoundingClientRect():null, nxB=nx?nx.getBoundingClientRect():null;
          return {pvText:pv?pv.textContent:null, nxText:nx?nx.textContent:null,
                  pvBox:pvB?{x:pvB.x,y:pvB.y,w:pvB.width,h:pvB.height}:null,
                  nxBox:nxB?{x:nxB.x,y:nxB.y,w:nxB.width,h:nxB.height}:null,
                  counter:document.querySelector('#s9-nav .mnav-c')?.textContent,
                  qnum:document.querySelector('#s9-stage .qnum')?.textContent};
        }""")
        print('nav state:', r)
        # 1) tap next without answering -> hint, stay on Q1
        await pg.click('#s9-nx')
        await pg.wait_for_timeout(300)
        r2 = await pg.evaluate("""() => ({hint:document.querySelector('#s9-stage .navhint')?.textContent||null,
                                          toast:document.querySelector('.navtoast')?.textContent||null,
                                          qnum:document.querySelector('#s9-stage .qnum')?.textContent})""")
        print('after tap next unanswered:', r2)
        await pg.wait_for_timeout(1800)
        # 2) answer Q1 -> auto advance to Q2
        await pg.click('#s9-stage .opt')  # first option (may be wrong; fine)
        await pg.wait_for_timeout(4200)
        r3 = await pg.evaluate("""() => ({qnum:document.querySelector('#s9-stage .qnum')?.textContent,
                                          counter:document.querySelector('#s9-nav .mnav-c')?.textContent})""")
        print('after answering:', r3)
        # 3) tap back arrow -> toast + back to Q1
        await pg.click('#s9-pv')
        await pg.wait_for_timeout(350)
        r4 = await pg.evaluate("""() => ({toast:document.querySelector('.navtoast')?.textContent||null,
                                          qnum:document.querySelector('#s9-stage .qnum')?.textContent,
                                          counter:document.querySelector('#s9-nav .mnav-c')?.textContent})""")
        print('after tap back:', r4)
        await pg.screenshot(path='arrow_s9.png')
        # 4) forward again via arrow
        await pg.wait_for_timeout(1000)
        await pg.click('#s9-nx')
        await pg.wait_for_timeout(350)
        r5 = await pg.evaluate("""() => ({qnum:document.querySelector('#s9-stage .qnum')?.textContent})""")
        print('after tap fwd:', r5)
        # quick check other sections' nav also arrows: s1
        await pg.evaluate("show('s1')")
        await pg.wait_for_timeout(500)
        r6 = await pg.evaluate("() => ({pv:document.getElementById('s1-pv')?.textContent, nx:document.getElementById('s1-nx')?.textContent})")
        print('s1 nav:', r6)
        print('page errors:', errs)
        await b.close()

asyncio.run(main())
