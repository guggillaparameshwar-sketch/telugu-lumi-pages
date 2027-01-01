import asyncio, pathlib
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1920,"height":1080})
        errs=[]
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(pathlib.Path("danasheelamu-lumi-v1.html").resolve().as_uri())
        await pg.wait_for_timeout(900)
        await pg.evaluate("show('s2')")
        await pg.wait_for_timeout(700)
        m = await pg.evaluate("(()=>{const b=document.querySelector('.screen.on .body');return {s:b.scrollHeight,c:b.clientHeight};})()")
        await pg.screenshot(path="shots_dana/s2_round1.png")
        # complete all 9
        await pg.evaluate("""(async()=>{
          const ps=DATA.secs.find(s=>s.id==='s2').pairs;
          for(let i=0;i<ps.length;i++){
            const L=document.querySelector('#s2-g .tile[data-side="L"][data-k="'+i+'"]');
            const Rt=[...document.querySelectorAll('#s2-g .tile[data-side="R"]')].find(t=>t.dataset.v===ps[i][1]&&!t.classList.contains('done'));
            L.click();Rt.click();await new Promise(r=>setTimeout(r,80));
          }
        })()""")
        await pg.wait_for_timeout(1200)
        c = await pg.evaluate("document.querySelector('.mcount')?document.querySelector('.mcount').textContent:''")
        m2 = await pg.evaluate("(()=>{const b=document.querySelector('.screen.on .body');return {s:b.scrollHeight,c:b.clientHeight};})()")
        await pg.screenshot(path="shots_dana/s2_final.png")
        print("before:", m, "| count:", c, "| final:", m2, "| errors:", errs[:3])
        await b.close()
asyncio.run(main())
