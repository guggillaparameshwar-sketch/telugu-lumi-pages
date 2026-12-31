import asyncio, json
from playwright.async_api import async_playwright

URL="https://telugulovelugu-lumi.surge.sh/veera-telangana.html"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1280,'height':720})
        await pg.goto(URL, wait_until='load'); await pg.wait_for_timeout(2500)
        # patch sound + speak counters
        await pg.evaluate("""() => {
          window.__c={pop:0,right:0,wrong:0,speak:[]};
          if(window.sPop){const o=window.sPop; window.sPop=function(){window.__c.pop++;return o.apply(this,arguments);};}
          if(window.sRight){const o=window.sRight; window.sRight=function(){window.__c.right++;return o.apply(this,arguments);};}
          if(window.sWrong){const o=window.sWrong; window.sWrong=function(){window.__c.wrong++;return o.apply(this,arguments);};}
          if(window.speak){const o=window.speak; window.speak=function(t){window.__c.speak.push(String(t).slice(0,80));return o.apply(this,arguments);};}
        }""")
        # find s5 card on home
        card = pg.locator("text=భాషాంశాలు - ఇంటరాక్టివ్").first
        await card.click(); await pg.wait_for_timeout(1200)
        c1=await pg.evaluate("window.__c.pop")
        print('pop after opening s5 section:', c1)
        # visible section should now be s5
        onscreen=await pg.evaluate("document.querySelector('.screen.on') && document.querySelector('.screen.on').id")
        print('open screen:', onscreen)
        spk=pg.locator("#s5 .qhead .spk")
        print('question speaker buttons on screen:', await spk.count())
        qtext=await pg.locator("#s5 .qtext").first.inner_text()
        print('Q1 text:', qtext)
        await spk.first.click(); await pg.wait_for_timeout(600)
        spoke=await pg.evaluate("window.__c.speak")
        print('speak called after speaker tap:', spoke)
        # answer the question correctly: correct answer text is in .note after "సమాధానం:"
        note=await pg.locator("#s5 .note").first.inner_text()
        ans=note.split('సమాధానం:')[1].strip()
        opts=await pg.locator("#s5 .opt").all_inner_texts()
        print('options:',opts[:4],'| correct:',ans)
        idx=opts.index(ans) if ans in opts else -1
        if idx>=0:
            await pg.locator("#s5 .opt").nth(idx).click(); await pg.wait_for_timeout(700)
            c2=await pg.evaluate("window.__c")
            print('after correct click:', c2)
            await pg.wait_for_timeout(1800)
            qn=await pg.locator("#s5 .mnav-c").first.inner_text()
            print('question counter after auto-advance:', qn)
        # wrong answer test
        opts2=await pg.locator("#s5 .opt").all_inner_texts()
        note2=await pg.locator("#s5 .note").first.inner_text()
        ans2=note2.split('సమాధానం:')[1].strip()
        wrong=[t for t in opts2 if t!=ans2]
        if wrong:
            wi=opts2.index(wrong[0])
            await pg.locator("#s5 .opt").nth(wi).click(); await pg.wait_for_timeout(700)
            c3=await pg.evaluate("window.__c")
            print('after wrong click:', {k:(v if k!='speak' else len(v)) for k,v in c3.items()})
        await b.close()
asyncio.run(main())
