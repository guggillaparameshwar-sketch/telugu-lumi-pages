import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        for w,hh in [(412,915),(1280,720)]:
            pg=await b.new_page(viewport={'width':w,'height':hh})
            await pg.goto('file:///workspace/veeralumi.html')
            await pg.wait_for_timeout(900)
            r=await pg.evaluate("""() => {
              const sels=['.screen.on','#frame','.homehero','.cap','.folder','#homeMid','.seclabel','.secchips','.hint','.scrollfoot'];
              const out={};
              for(const s of sels){const el=document.querySelector(s); if(el){const b=el.getBoundingClientRect(); out[s]={t:Math.round(b.top),h:Math.round(b.height),bottom:Math.round(b.bottom),mt:getComputedStyle(el).marginTop,mb:getComputedStyle(el).marginBottom}}}
              const hero=document.querySelector('.homehero'); const cs=hero?getComputedStyle(hero):null;
              out._mediaq = matchMedia('(max-width:700px)').matches;
              out._vw=innerWidth; out._vh=innerHeight;
              const img=document.querySelector('.homehero img'); if(img){const b=img.getBoundingClientRect(); out.img={h:Math.round(b.height),top:Math.round(b.top)}}
              return out;
            }""")
            print(w,hh,json.dumps(r,ensure_ascii=False,indent=1))
            await pg.close()
        await b.close()
asyncio.run(main())
