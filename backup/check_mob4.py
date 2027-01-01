import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844})
        await pg.goto("file:///workspace/sfx_veera.html",wait_until="load"); await pg.wait_for_timeout(1800)
        await pg.evaluate("location.hash='secs'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(1500)
        r=await pg.evaluate("""()=>{
          const s=document.getElementById('secs');
          s.scrollTo(0,1e6);
          return new Promise(res=>setTimeout(()=>{
            const last=[...s.querySelectorAll('.card')].pop().getBoundingClientRect();
            res({scrollTop:s.scrollTop, max:s.scrollHeight-s.clientHeight,
                 lastBottom:Math.round(last.bottom), lastTop:Math.round(last.top), vh:innerHeight,
                 lastVisible: last.bottom<=innerHeight+1});
          },400));
        }""")
        print("secs scroll:", json.dumps(r))
        await pg.screenshot(path="mob_secs_final.png")
        await b.close()
asyncio.run(main())
