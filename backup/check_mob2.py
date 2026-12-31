import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///workspace/sfx_veera.html",wait_until="load"); await pg.wait_for_timeout(900)
        # secs card list
        await pg.evaluate("document.querySelector('#secs .go, #secs .card, #secs [data-go]')&&0")
        await pg.evaluate("location.hash='secs'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(700)
        r=await pg.evaluate("""()=>{
          const s=document.querySelector('.screen.on'); const b=s.querySelector('.body')||s;
          const grid=s.querySelector('.grid'); const cards=[...s.querySelectorAll('.card')];
          const r0=cards[0]?cards[0].getBoundingClientRect():null;
          b.scrollTop=b.scrollHeight;
          return {id:s.id, cards:cards.length, sh:b.scrollHeight, ch:b.clientHeight,
                  bottomReachable:b.scrollTop>=b.scrollHeight-b.clientHeight-2,
                  cardW:r0?Math.round(r0.width):0, hscroll:document.documentElement.scrollWidth>innerWidth+1};
        }""")
        print("secs:", json.dumps(r, ensure_ascii=False))
        # quiz interaction on s11
        await pg.evaluate("location.hash='s11'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(700)
        c=await pg.evaluate("""()=>{
          const o=document.querySelector('.screen.on .opt'); if(!o) return {noopt:1};
          const t=o.textContent.trim().slice(0,16); o.click();
          return {clicked:t, cls:o.className, w:Math.round(o.getBoundingClientRect().width)};
        }""")
        print("quiz:", json.dumps(c, ensure_ascii=False))
        await pg.screenshot(path="mob_secs.png")
        print("errs:", errs[:3])
        await b.close()
asyncio.run(main())
