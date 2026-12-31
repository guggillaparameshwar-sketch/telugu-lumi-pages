import asyncio, json, sys
from playwright.async_api import async_playwright
HTML="file:///workspace/sfx_veera.html"
SIZES=[(390,844,"portrait-phone"),(844,390,"landscape-phone"),(1366,768,"laptop"),(1920,1080,"ifp")]
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--no-sandbox","--autoplay-policy=no-user-gesture-required"])
        for w,h,name in SIZES:
            pg=await b.new_page(viewport={"width":w,"height":h})
            errs=[]
            pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(HTML,wait_until="load"); await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{
              const f=document.getElementById('frame'), rot=document.getElementById('rot');
              const st=getComputedStyle(f), tr=st.transform;
              let sc=1; if(tr&&tr!=='none'){const m=tr.match(/matrix\\(([^,]+),/); sc=m?parseFloat(m[1]):1;}
              const rct=f.getBoundingClientRect();
              return {scale:sc, fw:Math.round(rct.width), fh:Math.round(rct.height),
                      rotOn: rot?rot.classList.contains('on'):null,
                      vw:innerWidth, vh:innerHeight};
            }""")
            # scroll through all sections to check overflow at this size
            ov=await pg.evaluate("""()=>{
              const secs=[...document.querySelectorAll('.sec')].filter(s=>s.style.display!=='none'&&getComputedStyle(s).display!=='none');
              const all=[...document.querySelectorAll('.sec')];
              let bad=[];
              for(const s of all){
                const st=getComputedStyle(s);
                if(st.display==='none') continue;
                if(s.scrollHeight>s.clientHeight+2 && st.overflowY!=='auto' && st.overflow!=='auto') bad.push({id:s.id||s.className, sh:s.scrollHeight, ch:s.clientHeight});
              }
              return {bad:bad.slice(0,6), n:all.length};
            }""")
            await pg.screenshot(path=f"fit_{name}.png")
            print(name, w, "x", h, json.dumps(r), "overflowSecs:", json.dumps(ov["bad"]), "errs:", len(errs))
            await pg.close()
        await b.close()
asyncio.run(main())
