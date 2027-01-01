import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///workspace/sfx_veera.html",wait_until="load"); await pg.wait_for_timeout(1800)
        await pg.evaluate("location.hash='secs'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(1500)
        r=await pg.evaluate("""()=>{
          const s=document.getElementById('secs');
          s.scrollTo(0,1e6);
          return new Promise(res=>setTimeout(()=>{
            const last=[...s.querySelectorAll('.card')].pop().getBoundingClientRect();
            res({scrollTop:s.scrollTop, max:s.scrollHeight-s.clientHeight,
                 lastBottom:Math.round(last.bottom), vh:innerHeight,
                 lastVisible: last.bottom<=innerHeight+1,
                 hscroll:document.documentElement.scrollWidth>innerWidth+1});
          },400));
        }""")
        print("secs after fix:", json.dumps(r))
        # landscape sanity
        await pg.set_viewport_size({"width":844,"height":390}); await pg.wait_for_timeout(700)
        r2=await pg.evaluate("""()=>({
          mob:document.body.classList.contains('mob'),
          hs:document.documentElement.scrollWidth>innerWidth+1,
          top:getComputedStyle(document.getElementById('secs')).overflowY})""")
        print("landscape:", json.dumps(r2))
        print("errs:", errs[:3])
        await pg.screenshot(path="mob_secs_fixed.png")
        await b.close()
asyncio.run(main())
