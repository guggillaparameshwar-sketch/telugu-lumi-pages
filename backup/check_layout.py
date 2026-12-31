import asyncio, pathlib, json, sys
from playwright.async_api import async_playwright

FNAME = sys.argv[1]
OUT = pathlib.Path("ifp_shots2"); OUT.mkdir(exist_ok=True)
HTML = pathlib.Path(FNAME).resolve()

async def main():
    errors = []
    report = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1920,"height":1080})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("console", lambda m: errors.append("console-"+m.type+": "+m.text) if m.type=="error" else None)
        await pg.goto(HTML.as_uri())
        await pg.wait_for_timeout(900)
        await pg.screenshot(path=str(OUT/"00_home.png"))
        report["home"] = True
        ids = await pg.evaluate("DATA.secs.map(s=>s.id)")
        kinds = await pg.evaluate("DATA.secs.map(s=>s.kind)")
        for sid, kind in zip(ids, kinds):
            await pg.evaluate(f"show('{sid}')")
            await pg.wait_for_timeout(650)
            m = await pg.evaluate("""(() => {
                const scr = document.querySelector('.screen.on');
                const body = scr && scr.querySelector('.body');
                if (!body) return {noBody: true};
                const r = body.getBoundingClientRect();
                let maxBottom = 0, maxEl = '';
                body.querySelectorAll('*').forEach(el => {
                    const rr = el.getBoundingClientRect();
                    if (rr.height > 0 && rr.bottom > maxBottom) { maxBottom = rr.bottom; maxEl = (el.className||el.tagName)+':'+(el.textContent||'').slice(0,20); }
                });
                const winH = window.innerHeight;
                return {scroll: body.scrollHeight, client: body.clientHeight, clipped: body.scrollHeight > body.clientHeight + 2, maxBottom: Math.round(maxBottom), winH, past: Math.round(maxBottom - winH), worst: maxEl};
            })()""")
            await pg.screenshot(path=str(OUT/f"{sid}.png"))
            report[sid] = {"kind": kind, **m}
            if kind == "match":
                # count tiles
                tiles = await pg.evaluate("document.querySelectorAll('.screen.on .tile').length")
                report[sid]["tiles"] = tiles
        print(json.dumps(report, ensure_ascii=False, indent=1))
        print("PAGE ERRORS:", errors[:5])
        await b.close()

asyncio.run(main())
