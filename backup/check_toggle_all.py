import asyncio
from playwright.async_api import async_playwright
async def test(pg, name):
    await pg.goto(f'file:///workspace/{name}', wait_until='load'); await pg.wait_for_timeout(1200)
    await pg.evaluate("""() => {
      try{ Object.defineProperty(window,'speechSynthesis',{value:undefined,configurable:true,writable:true}); }catch(e){}
      window.speechSynthesis={speaking:false,pending:false,s:0,c:0,getVoices:function(){return[]},
        cancel:function(){this.speaking=false;this.pending=false;this.c++},speak:function(u){this.speaking=true;this.s++},pause:function(){},resume:function(){}};
      window.__ss=window.speechSynthesis;
    }""")
    r=await pg.evaluate("speak('టెస్ట్'); JSON.stringify({sp:window.__ss.speaking,s:window.__ss.s,onAir:!!document.querySelector('.spk.on-air')})")
    r2=await pg.evaluate("speak('టెస్ట్'); JSON.stringify({sp:window.__ss.speaking,s:window.__ss.s,c:window.__ss.c,onAir:!!document.querySelector('.spk.on-air')})")
    r3=await pg.evaluate("speak('వేరే'); JSON.stringify({sp:window.__ss.speaking,s:window.__ss.s,c:window.__ss.c})")
    print(name,'1st:',r,'| 2nd:',r2,'| diff:',r3)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1280,'height':720})
        for f in ['sfx_dana.html','sfx_evari.html','dharmarjunulu-final.html','sfx_veera.html']:
            try: await test(pg,f)
            except Exception as e: print(f,'ERROR',repr(e)[:200])
        await b.close()
asyncio.run(main())
