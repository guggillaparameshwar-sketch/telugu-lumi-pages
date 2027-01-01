import asyncio, json
from playwright.async_api import async_playwright

async def main():
    errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1280,'height':720})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///workspace/danasheelamu-lumi-v1.html')
        await pg.wait_for_timeout(800)

        # ---- s9 quiz corner nav ----
        await pg.evaluate("window.show('s9')")
        await pg.wait_for_timeout(300)
        nav=pg.locator('#s9-nav')
        box=await nav.bounding_box()
        cnt=await nav.locator('.mnav-c').inner_text()
        pv=pg.locator('#s9-pv'); nx=pg.locator('#s9-nx')
        pvv=await pv.evaluate("el=>getComputedStyle(el).visibility")
        print('s9 nav box:',box,'counter:',cnt,'pv:',pvv)
        await pg.screenshot(path='shot_s9_quiz.png')
        # answer Q1 correctly
        for qi in range(66):
            corr=await pg.evaluate("""()=>{
              const sec=DATA.secs.find(s=>s.id==='s9');
              const stage=document.getElementById('s9-stage');
              return {a:sec.items[qi].a, qs:stage?document.querySelectorAll('#s9-stage .opt').length:0};}""")
            if corr is None: break
            clicked=await pg.evaluate("""(a)=>{
              const opts=[...document.querySelectorAll('#s9-stage .opt')];
              const hit=opts.find(o=>o.textContent.trim()===a);
              if(hit){hit.click();return true;} return false;}""", corr['a'])
            if not clicked:
                print('Q%d: no matching option for'%qi, corr['a']); break
            await pg.wait_for_timeout(1700)
        res=await pg.evaluate("""()=>{
          const st=document.getElementById('s9-stage');
          const nv=document.getElementById('s9-nav');
          return {txt:(st?st.textContent:'').slice(0,160), navHidden:nv?getComputedStyle(nv).display==='none':null};}""")
        print('s9 end:',res)

        # ---- s12 qa ----
        await pg.evaluate("window.show('s12')")
        await pg.wait_for_timeout(300)
        c1=await pg.evaluate("()=>{const n=document.getElementById('s12-nav');return n?n.textContent:'';}")
        nq=await pg.evaluate("()=>document.querySelectorAll('#s12-stage .acc').length")
        await pg.evaluate("next_s12();next_s12()")
        await pg.wait_for_timeout(200)
        c3=await pg.evaluate("()=>document.getElementById('s12-nav').textContent")
        await pg.evaluate("prev_s12()")
        await pg.wait_for_timeout(200)
        c2=await pg.evaluate("()=>document.getElementById('s12-nav').textContent")
        for _ in range(12): await pg.evaluate("next_s12()")
        await pg.wait_for_timeout(200)
        end=await pg.evaluate("()=>{const st=document.getElementById('s12-stage');return (st?st.textContent:'').slice(0,120);}")
        navhidden=await pg.evaluate("()=>getComputedStyle(document.getElementById('s12-nav')).display==='none'")
        print('s12 qa: start',c1,'| acc count',nq,'| after 2 next',c3,'| after prev',c2,'| end:',end,'| nav hidden:',navhidden)
        await pg.screenshot(path='shot_s12_qa.png')

        # ---- s13 prose ----
        await pg.evaluate("window.show('s13')")
        await pg.wait_for_timeout(300)
        pc1=await pg.evaluate("()=>document.getElementById('s13-nav').textContent")
        await pg.evaluate("next_s13();next_s13()")
        await pg.wait_for_timeout(200)
        pc3=await pg.evaluate("()=>document.getElementById('s13-nav').textContent")
        for _ in range(7): await pg.evaluate("next_s13()")
        await pg.wait_for_timeout(200)
        pend=await pg.evaluate("()=>{const st=document.getElementById('s13-stage');return (st?st.textContent:'').slice(0,120);}")
        print('s13 prose: start',pc1,'| +2',pc3,'| end:',pend)

        # ---- s6 dialog ----
        await pg.evaluate("window.show('s6')")
        await pg.wait_for_timeout(300)
        dc1=await pg.evaluate("()=>document.getElementById('s6-nav').textContent")
        openstate=await pg.evaluate("()=>{const a=document.querySelector('#s6-stage .acc');a.click();return a.classList.contains('open');}")
        await pg.evaluate("next_s6()")
        await pg.wait_for_timeout(200)
        dc2=await pg.evaluate("()=>document.getElementById('s6-nav').textContent")
        print('s6 dialog: start',dc1,'| acc opens:',openstate,'| after next',dc2)

        # ---- s2 match unchanged ----
        await pg.evaluate("window.show('s2')")
        await pg.wait_for_timeout(300)
        m=await pg.evaluate("""()=>{
          const sec=DATA.secs.find(s=>s.id==='s2');
          const tiles=[...document.querySelectorAll('#s2-g .tile')];
          const L=tiles.find(t=>t.dataset.side==='L'&&t.textContent===sec.pairs[0][0]);
          const R=tiles.find(t=>t.dataset.side==='R'&&t.textContent===sec.pairs[0][1]);
          L.click();R.click();
          return document.getElementById('s2-c').textContent;}""")
        print('s2 match:',m)
        print('page errors:',errs)
        await b.close()
asyncio.run(main())
