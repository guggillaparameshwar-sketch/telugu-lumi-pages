import asyncio, json
from playwright.async_api import async_playwright

async def check(p, path, name):
    b = await p.chromium.launch()
    out={}
    for w,hh,tag in [(412,932,"portrait"),(896,414,"landscape")]:
        pg = await b.new_page(viewport={"width":w,"height":hh})
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file://"+path); await pg.wait_for_timeout(1200)
        r = await pg.evaluate("""() => {
  const g=document.querySelector('.secchips'); const chip=document.querySelector('.secchips .chip');
  const go=document.querySelector('.folder .go'); const pill=document.querySelector('.homehero .cap .lesson');
  const cols=g?getComputedStyle(g).gridTemplateColumns.split(' ').length:0;
  return {mob:document.body.classList.contains('mob'),
    seclabel:document.querySelectorAll('.seclabel').length,
    hintTouch:[...document.querySelectorAll('.hint')].filter(e=>e.textContent.includes('టచ్')).length,
    cols, chipW:chip?Math.round(chip.getBoundingClientRect().width):0,
    docW:document.documentElement.scrollWidth, vw:innerWidth,
    goBox:go?(b=>({w:Math.round(b.width),h:Math.round(b.height)}))(go.getBoundingClientRect()):null,
    pillH:pill?Math.round(pill.getBoundingClientRect().height):0, pillLineH:pill?Math.round(parseFloat(getComputedStyle(pill).lineHeight)):0};
}""")
        out[tag]=r; out[tag+"_errors"]=errs
        await pg.screenshot(path=f"hub_{name}_{tag}.png", full_page=False)
        await pg.close()
    await b.close(); return out

async def main():
    async with async_playwright() as p:
        for f,n in [("sfx_veera.html","veera"),("sfx_dana.html","dana"),("sfx_evari.html","evari")]:
            print(n, json.dumps(await check(p, "/workspace/"+f, n), ensure_ascii=False))
asyncio.run(main())
