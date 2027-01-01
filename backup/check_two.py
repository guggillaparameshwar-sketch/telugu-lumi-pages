import asyncio, json
from playwright.async_api import async_playwright
CHECK="""()=>{
  const s=document.querySelector('.screen.on');
  const b=s.querySelector('.body')||s;
  b.scrollTo(0,1e6);
  return new Promise(res=>setTimeout(()=>{
    const cards=[...s.querySelectorAll('.card')];
    const last=cards.length?cards[cards.length-1].getBoundingClientRect():null;
    const r={mob:document.body.classList.contains('mob'),
      hs:document.documentElement.scrollWidth>innerWidth+1,
      cards:cards.length, sh:b.scrollHeight, ch:b.clientHeight, st:Math.round(b.scrollTop),
      lastBottom:last?Math.round(last.bottom):null, vh:innerHeight,
      lastVisible:last?last.bottom<=innerHeight+1:null};
    res(r);
  },400));
}"""
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--no-sandbox"])
        for f,name in [("sfx_dana.html","dana"),("sfx_evari.html","evari")]:
            pg=await b.new_page(viewport={"width":390,"height":844})
            errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto("file:///workspace/"+f,wait_until="load"); await pg.wait_for_timeout(1800)
            # secs list
            await pg.evaluate("location.hash='secs'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(1500)
            r=await pg.evaluate(CHECK)
            print(name,"portrait secs:",json.dumps(r,ensure_ascii=False))
            # one content section
            ids=await pg.evaluate("[...document.querySelectorAll('.screen')].map(s=>s.id).slice(2,6)")
            await pg.evaluate("location.hash='"+ids[0]+"'"); await pg.reload(wait_until="load"); await pg.wait_for_timeout(1200)
            r2=await pg.evaluate(CHECK)
            print(name,"portrait s-section:",json.dumps(r2,ensure_ascii=False))
            await pg.screenshot(path=name+"_port.png")
            # landscape
            await pg.set_viewport_size({"width":844,"height":390}); await pg.wait_for_timeout(800)
            r3=await pg.evaluate("()=>({mob:document.body.classList.contains('mob'),hs:document.documentElement.scrollWidth>innerWidth+1})")
            # laptop
            await pg.set_viewport_size({"width":1366,"height":768}); await pg.wait_for_timeout(800)
            r4=await pg.evaluate("()=>({mob:document.body.classList.contains('mob'),hs:document.documentElement.scrollWidth>innerWidth+1})")
            print(name,"landscape:",json.dumps(r3),"laptop:",json.dumps(r4),"errs:",errs[:3])
            await pg.close()
        await b.close()
asyncio.run(main())
