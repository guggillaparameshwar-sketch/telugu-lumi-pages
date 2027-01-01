import asyncio
from playwright.async_api import async_playwright
async def main():
    errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1280,'height':720})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(800)
        await pg.evaluate("window.show('s2')")
        await pg.wait_for_timeout(400)
        m=await pg.evaluate("""()=>{const sec=DATA.secs.find(s=>s.id==='s2');
          const L=document.querySelector('#s2-g .tile[data-side="L"][data-k="0"]');
          const R=[...document.querySelectorAll('#s2-g .tile')].find(t=>t.dataset.side==='R'&&t.dataset.v===sec.pairs[0][1]);
          L.click();R.click();
          return {c:document.getElementById('s2-c').textContent, hasNav:!!document.getElementById('s2-nav')};}""")
        print('s2 match:',m,'| errors:',errs)
        await b.close()
asyncio.run(main())
