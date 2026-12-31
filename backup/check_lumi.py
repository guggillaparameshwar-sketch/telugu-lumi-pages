import asyncio, json, pathlib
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
        # read section ids from DATA
        ids = await pg.evaluate("DATA.secs.map(s=>s.id)")
        await pg.screenshot(path=str(OUT/"00_home.png"))
        for sid in ids:
            try:
                await pg.evaluate(f"show('{sid}')")
                await pg.wait_for_timeout(600)
                ok = await pg.evaluate(f"""(()=>{{
                  const sc=document.getElementById('{sid}-stage');
                  return sc? sc.innerHTML.length : -1;
                }})()""")
                await pg.screenshot(path=str(OUT/f"{sid}.png"))
                print(sid, "stage html len:", ok)
            except Exception as e:
                print(sid, "ERROR:", e)
        # results screen
        await pg.evaluate("show('results')")
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=str(OUT/"99_results.png"))
        await b.close()
    print("PAGE ERRORS:")
    for e in errors: print("  ", e[:300])
    if not errors: print("  none")

asyncio.run(main())
