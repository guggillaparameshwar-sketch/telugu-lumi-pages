import asyncio, pathlib, json
from playwright.async_api import async_playwright
HTMLS = [("dana","danasheelamu-lumi-v1.html"),
         ("evari","2. ఎవరి భాష వాళ్లకు వినసొంపు - LUMI ఇంటరాక్టివ్.html"),
         ("veera","veeralumi.html")]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1920,"height":1080})
        errs=[]
        pg.on("pageerror", lambda e: errs.append(str(e)))
        for tag,f in HTMLS:
            errs.clear()
            await pg.goto(pathlib.Path("/workspace/"+f).as_uri())
            await pg.wait_for_timeout(700)
            r = await pg.evaluate("""() => {
              const out = {};
              out.engine = window.__foSpk===1;
              // simulate a user click anywhere (unlock)
              document.body.dispatchEvent(new MouseEvent('click',{bubbles:true}));
              out.warmSet = !!window.__foW;
              out.warmVol = window.__foW ? window.__foW.volume : null;
              // click a speaker button (even hidden) and confirm utterance built
              const el = document.querySelector('.spk');
              if(el){ el.click(); }
              out.spkFound = !!el;
              out.uSet = !!window.__foU;
              out.uText = window.__foU ? String(window.__foU.text).slice(0,40) : null;
              out.uLang = window.__foU ? window.__foU.lang : null;
              out.speakingOrPending = (window.speechSynthesis && (window.speechSynthesis.speaking||window.speechSynthesis.pending))||false;
              out.sections = document.querySelectorAll('.screen').length;
              return out;
            }""")
            await pg.wait_for_timeout(400)
            r2 = await pg.evaluate("() => ({sp: !!(window.speechSynthesis&&(window.speechSynthesis.speaking||window.speechSynthesis.pending)), u: !!window.__foU})")
            await pg.screenshot(path=f"shots_spk_{tag}.png")
            print(tag, json.dumps(r, ensure_ascii=False), "after:", json.dumps(r2), "errs:", errs[:3])
        await b.close()
asyncio.run(main())
