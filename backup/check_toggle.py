import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1280,'height':720})
        await pg.goto('file:///workspace/sfx_veera.html', wait_until='load'); await pg.wait_for_timeout(1500)
        # stub speechSynthesis for deterministic test
        ok=await pg.evaluate("""() => {
          try{ Object.defineProperty(window,'speechSynthesis',{value:undefined,configurable:true,writable:true}); }catch(e){}
          window.speechSynthesis={speaking:false,pending:false,__speaks:0,__cancels:0,
            getVoices:function(){return[]},cancel:function(){this.speaking=false;this.pending=false;this.__cancels++;},
            speak:function(u){this.speaking=true;this.__speaks++;},pause:function(){},resume:function(){}};
          return 'stubbed';
        }""")
        print('stub:',ok)
        await pg.locator("text=భాషాంశాలు - ఇంటరాక్టివ్").first.click(); await pg.wait_for_timeout(800)
        spk=pg.locator("#s5 .qhead .spk").first
        await spk.click(); await pg.wait_for_timeout(500)
        s1=await pg.evaluate("({speaking:window.speechSynthesis.speaking,speaks:window.speechSynthesis.__speaks,cancels:window.speechSynthesis.__cancels,onAir:!!document.querySelector('.spk.on-air')})")
        print('after 1st tap:',s1)
        await spk.click(); await pg.wait_for_timeout(500)
        s2=await pg.evaluate("({speaking:window.speechSynthesis.speaking,speaks:window.speechSynthesis.__speaks,cancels:window.speechSynthesis.__cancels,onAir:!!document.querySelector('.spk.on-air')})")
        print('after 2nd tap (should be muted):',s2)
        # different speaker while one is speaking -> switches
        await spk.click(); await pg.wait_for_timeout(300)
        await pg.locator("#s5 .mb-arr#s5-nx").click(); await pg.wait_for_timeout(400)
        spk2=pg.locator("#s5 .qhead .spk").first
        await spk2.click(); await pg.wait_for_timeout(500)
        s3=await pg.evaluate("({speaking:window.speechSynthesis.speaking,speaks:window.speechSynthesis.__speaks,cancels:window.speechSynthesis.__cancels,onAir:!!document.querySelector('.spk.on-air')})")
        print('after new question speaker tap (should speak new):',s3)
        # also check a qa / match section speaker exists and toggle works there: go home, open s2
        await pg.evaluate("goBack()"); await pg.wait_for_timeout(400)
        await pg.locator("text=పర్యాయ పదాలు").first.click(); await pg.wait_for_timeout(800)
        scr=await pg.evaluate("document.querySelector('.screen.on').id")
        tspk=pg.locator(".screen.on .tspk").first
        cnt=await pg.locator(".screen.on .tspk").count()
        print('screen:',scr,'tile speakers:',cnt)
        if cnt:
            await tspk.click(); await pg.wait_for_timeout(400)
            s4=await pg.evaluate("({speaking:window.speechSynthesis.speaking,onAir:!!document.querySelector('.spk.on-air')})")
            print('match tile after 1st tap:',s4)
            await tspk.click(); await pg.wait_for_timeout(400)
            s5b=await pg.evaluate("({speaking:window.speechSynthesis.speaking,onAir:!!document.querySelector('.spk.on-air')})")
            print('match tile after 2nd tap (muted):',s5b)
        await b.close()
asyncio.run(main())
