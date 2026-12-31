import asyncio, json
from playwright.async_api import async_playwright
HTML="file:///workspace/sfx_veera.html"
SIZES=[(390,844,"portrait"),(844,390,"landscape"),(1366,768,"laptop"),(1920,1080,"ifp")]
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--no-sandbox","--autoplay-policy=no-user-gesture-required"])
        # discover screen ids first
        pg=await b.new_page(viewport={"width":1366,"height":768})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(HTML,wait_until="load"); await pg.wait_for_timeout(1000)
        ids=await pg.evaluate("[...document.querySelectorAll('.screen')].map(s=>s.id)")
        print("screens:", ids)
        await pg.close()
        for w,hh,name in SIZES:
            pg=await b.new_page(viewport={"width":w,"height":hh})
            errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(HTML,wait_until="load"); await pg.wait_for_timeout(900)
            base=await pg.evaluate("""()=>{
              const f=document.getElementById('frame'), r=f.getBoundingClientRect();
              return {mob:document.body.classList.contains('mob'),
                      fw:Math.round(r.width), fh:Math.round(r.height),
                      hscroll:document.documentElement.scrollWidth>innerWidth+1};
            }""")
            print(name, json.dumps(base))
            if name=="portrait":
                for sid in ids:
                    if sid in ("secs",): continue
                    await pg.evaluate(f"location.hash='{sid}'")
                    await pg.reload(wait_until="load"); await pg.wait_for_timeout(500)
                    r=await pg.evaluate("""()=>{
                      const s=document.querySelector('.screen.on'); if(!s) return {noscreen:1};
                      const b=s.querySelector('.body')||s;
                      const before=b.scrollTop; b.scrollTop=b.scrollHeight;
                      const st=b.scrollTop, sh=b.scrollHeight, ch=b.clientHeight;
                      b.scrollTop=before;
                      const hscroll=document.documentElement.scrollWidth>innerWidth+1;
                      const title=(s.querySelector('.htitle')||{}).textContent||'';
                      return {id:s.id, scrollable: sh>ch+2, bottomReachable: st>=sh-ch-2, hscroll,
                              sh:sh, ch:ch, t:title.trim().slice(0,24)};
                    }""")
                    print("  ", json.dumps(r, ensure_ascii=False))
                # interactivity check on a qa screen
                await pg.evaluate("location.hash='s3'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(600)
                click=await pg.evaluate("""()=>{
                  const o=document.querySelector('.screen.on .opt'); if(!o) return {noopt:1};
                  o.click(); return {clicked:o.textContent.trim().slice(0,20), cls:o.className};
                }""")
                print("  opt click:", json.dumps(click, ensure_ascii=False))
            await pg.screenshot(path=f"mob_{name}.png")
            print("  errs:", errs[:2])
            await pg.close()
        await b.close()
asyncio.run(main())
