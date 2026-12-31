import asyncio
from playwright.async_api import async_playwright
async def main():
    errors=[]
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox","--disable-dev-shm-usage"])
        for f in ['dharmarjunulu-v13.html','danasheelamu-lumi-v1.html']:
            pg = await b.new_page(viewport={"width":1366,"height":768})
            pg.on("pageerror", lambda e: errors.append(f+':'+str(e)))
            await pg.add_init_script("""
              window.__speaks=0;
              const fake={speak(u){window.__speaks++},cancel(){},resume(){},getVoices(){return[]}};
              try{Object.defineProperty(window,'speechSynthesis',{get(){return fake},configurable:true})}catch(e){}
            """)
            await pg.goto("file:///workspace/"+f)
            await pg.wait_for_timeout(900)
            fb = await pg.evaluate("()=>document.querySelector('.folder').getBoundingClientRect().bottom")
            await pg.click("#folderBtn"); await pg.wait_for_timeout(600)
            await pg.evaluate("()=>document.querySelector('.spk').click()")
            await pg.wait_for_timeout(250)
            n = await pg.evaluate("()=>window.__speaks")
            cards = await pg.eval_on_selector_all(".grid .card", "els=>els.length")
            print(f, "| folder bottom:", round(fb,1), "| speak calls:", n, "| sections:", cards)
            await pg.close()
        print("errors:", errors)
        await b.close()
asyncio.run(main())
