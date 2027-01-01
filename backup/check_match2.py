import asyncio, pathlib, json, sys
from playwright.async_api import async_playwright

JOBS = [("danasheelamu-lumi-v1.html", "shots_dana"), ("2. ఎవరి భాష వాళ్లకు వినసొంపు - LUMI ఇంటరాక్టివ్.html", "shots_evari")]

async def run(pg, fname, out):
    OUT = pathlib.Path(out); OUT.mkdir(exist_ok=True)
    HTML = pathlib.Path(fname).resolve()
    await pg.goto(HTML.as_uri())
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=str(OUT/"00_home.png"))
    ids = await pg.evaluate("DATA.secs.map(s=>s.id)")
    kinds = await pg.evaluate("DATA.secs.map(s=>s.kind)")
    rep = {}
    for sid, kind in zip(ids, kinds):
        await pg.evaluate(f"show('{sid}')")
        await pg.wait_for_timeout(600)
        m = await pg.evaluate("""(() => {
            const body = document.querySelector('.screen.on .body');
            if (!body) return {noBody: true};
            return {scroll: body.scrollHeight, client: body.clientHeight};
        })()""")
        rep[sid] = {"kind": kind, **m}
        if kind == "match":
            c = await pg.evaluate("document.querySelector('.screen.on .mcount') ? document.querySelector('.screen.on .mcount').textContent : ''")
            tiles = await pg.evaluate("document.querySelectorAll('.screen.on .tile').length")
            await pg.screenshot(path=str(OUT/f"{sid}_round1.png"))
            # complete all pairs by clicking correct matches
            done = await pg.evaluate("""(async () => {
              const sec = DATA.secs.find(s=>s.id==='%s');
              const rounds = sec.pairs.length>8 ? Math.ceil(sec.pairs.length/6) : 1;
              for (let r=0;r<rounds;r++){
                if(r>0){ await new Promise(res=>setTimeout(res,1600)); }
                const startIdx = r*6;
                const ps = sec.pairs.slice(startIdx, startIdx+6);
                for (let i=0;i<ps.length;i++){
                  const L=document.querySelector('#s2-g .tile[data-side="L"][data-k="'+i+'"]');
                  if(!L) return 'missing tile at r'+r+' i'+i;
                  const Rt=[...document.querySelectorAll('#s2-g .tile[data-side="R"]')].find(t=>t.dataset.v===ps[i][1]&&!t.classList.contains('done'));
                  if(!Rt) return 'missing right for '+ps[i][1];
                  L.click(); Rt.click();
                  await new Promise(res=>setTimeout(res,80));
                }
                await new Promise(res=>setTimeout(res,200));
              }
              return 'ok';
            })()""" % sid)
            await pg.wait_for_timeout(1500)
            c2 = await pg.evaluate("document.querySelector('.screen.on .mcount') ? document.querySelector('.screen.on .mcount').textContent : ''")
            m2 = await pg.evaluate("""(() => {
              const body = document.querySelector('.screen.on .body');
              return {scroll: body.scrollHeight, client: body.clientHeight};
            })()""")
            await pg.screenshot(path=str(OUT/f"{sid}_final.png"))
            rep[sid].update({"count1": c, "tiles1": tiles, "clicks": done, "count2": c2, "final": m2})
    return rep

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1920,"height":1080})
        errors = []
        pg.on("pageerror", lambda e: errors.append(sys.argv.__len__() and str(e)))
        pg.on("console", lambda m: errors.append("console-"+m.type+": "+m.text) if m.type=="error" else None)
        allrep = {}
        for fname, out in JOBS:
            errs_before = len(errors)
            rep = await run(pg, fname, out)
            allrep[fname] = rep
            print("===", fname, "errors this file:", errors[errs_before:][:3])
        print(json.dumps(allrep, ensure_ascii=False, indent=1))
        print("PAGE ERRORS:", errors[:6])
        await b.close()

asyncio.run(main())
