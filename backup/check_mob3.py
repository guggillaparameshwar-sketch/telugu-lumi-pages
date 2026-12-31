import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///workspace/sfx_veera.html",wait_until="load"); await pg.wait_for_timeout(1800)
        await pg.evaluate("location.hash='secs'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(1800)
        r=await pg.evaluate("""()=>{
          const s=document.querySelector('.screen.on');
          // find real scrollable ancestor chain
          let el=s; const scrollers=[];
          while(el){ if(el.scrollHeight>el.clientHeight+2) scrollers.push(el.id||el.className); el=el.parentElement; }
          const last=[...s.querySelectorAll('.card')].pop();
          // scroll the deepest scroller to bottom
          const sc=document.querySelector('.screen.on .body')||s;
          sc.scrollTo(0,1e6);
          return new Promise(res=>setTimeout(()=>{
            const lr=last.getBoundingClientRect();
            res({scrollers, scrollTop:sc.scrollTop, sh:sc.scrollHeight, ch:sc.clientHeight,
                 lastBottom:Math.round(lr.bottom), vh:innerHeight,
                 lastVisible: lr.bottom<=innerHeight+1 && lr.top<innerHeight,
                 hscroll:document.documentElement.scrollWidth>innerWidth+1});
          },400));
        }""")
        print("secs deep:", json.dumps(r, ensure_ascii=False))
        print("errs:", errs[:3])
        await pg.screenshot(path="mob_secs2.png")
        await b.close()
asyncio.run(main())
