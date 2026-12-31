import asyncio
from playwright.async_api import async_playwright
async def main():
    errors=[]
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox","--disable-dev-shm-usage"])
        pg = await b.new_page(viewport={"width":1366,"height":768})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        await pg.add_init_script("""
          window.__speaks = [];
          const fake = { speak(u){ window.__speaks.push({lang:u.lang, text:(u.text||'').slice(0,30)}); },
                         cancel(){}, resume(){}, getVoices(){ return []; } };
          try { Object.defineProperty(window, 'speechSynthesis', { get(){ return fake; }, configurable:true }); } catch(e){}
        """)
        await pg.goto("file:///workspace/danasheelamu-lumi-v1.html")
        await pg.wait_for_timeout(1000)
        await pg.click("#folderBtn"); await pg.wait_for_timeout(600)
        await pg.evaluate("()=>document.querySelector('.spk').click()")
        await pg.wait_for_timeout(300)
        log = await pg.evaluate("()=>window.__speaks")
        print("dana speak calls:", log, "| errors:", errors)
        await b.close()
asyncio.run(main())
