import asyncio, pathlib
from playwright.async_api import async_playwright

HTML = pathlib.Path("veeralumi.html").resolve()
OUT = pathlib.Path("ifp_shots"); OUT.mkdir(exist_ok=True)

async def main():
    errors = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1920,"height":1080})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("console", lambda m: errors.append(f"console-{m.type}: {m.text}") if m.type=="error" else None)
        await pg.goto(HTML.as_uri())
        await pg.wait_for_timeout(800)
        await pg.screenshot(path=str(OUT/"00_home.png"))
        # s2 round 1
        await pg.evaluate("show('s2')")
        await pg.wait_for_timeout(700)
        await pg.screenshot(path=str(OUT/"s2_round1.png"))
        print("r1 count text:", await pg.evaluate("document.getElementById('s2-c').textContent"))
        # complete round 1
        await pg.evaluate("""(async()=>{
          const ps = DATA.secs.find(s=>s.id==='s2').items;
          for (let i=0;i<ps.length;i++){
            const L=document.querySelector('#s2-g .tile[data-side="L"][data-k="'+i+'"]');
            const Rt=[...document.querySelectorAll('#s2-g .tile[data-side="R"]')].find(t=>t.dataset.v===ps[i][1]&&!t.classList.contains('done'));
            L.click(); Rt.click();
            await new Promise(r=>setTimeout(r,60));
          }
        })""")
        await pg.wait_for_timeout(1700)
        await pg.screenshot(path=str(OUT/"s2_round2.png"))
        print("r2 count text:", await pg.evaluate("document.getElementById('s2-c').textContent"))
        print("r2 tiles:", await pg.evaluate("document.querySelectorAll('#s2-g .tile').length"))
        # complete round 2
        await pg.evaluate("""(async()=>{
          const ps = DATA.secs.find(s=>s.id==='s2').pairs;
          for (let i=0;i<ps.length;i++){
            const L=document.querySelector('#s2-g .tile[data-side="L"][data-k="'+i+'"]');
            const Rt=[...document.querySelectorAll('#s2-g .tile[data-side="R"]')].find(t=>t.dataset.v===ps[i][1]&&!t.classList.contains('done'));
            L.click(); Rt.click();
            await new Promise(r=>setTimeout(r,60));
          }
        })""")
        await pg.wait_for_timeout(700)
        await pg.screenshot(path=str(OUT/"s2_done.png"))
        print("done count text:", await pg.evaluate("document.getElementById('s2-c').textContent"))
        # walk all sections like before
        ids = await pg.evaluate("DATA.secs.map(s=>s.id)")
        for sid in ids:
            await pg.evaluate(f"show('{sid}')")
            await pg.wait_for_timeout(500)
            ok = await pg.evaluate(f"document.getElementById('{sid}-stage')?document.getElementById('{sid}-stage').innerHTML.length:-1")
            print(sid, "stage html len:", ok)
        await pg.evaluate("show('results')")
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=str(OUT/"99_results.png"))
        await b.close()
    print("PAGE ERRORS:")
    for e in errors: print("  ", e[:300])
    if not errors: print("  none")

asyncio.run(main())
