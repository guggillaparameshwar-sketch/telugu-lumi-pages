import json, time
from playwright.sync_api import sync_playwright

URL = "file:///workspace/lesson2-lumi-v1.html"
errors = []
report = {"sections": {}, "errors": []}

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":415,"height":896})
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("console", lambda m: errors.append(m.text) if m.type=="error" else None)
    pg.goto(URL); pg.wait_for_timeout(1200)
    data = json.loads(pg.evaluate("JSON.stringify(DATA)"))
    secs = data["secs"]
    pg.screenshot(path="shots/01-home.png")
    hero = pg.evaluate("(()=>{const i=document.querySelector('img');return i? i.naturalWidth: -1})()")
    print("hero naturalWidth:", hero)

    def open_sec(sid):
        pg.evaluate(f"show('secs')"); pg.wait_for_timeout(120)
        pg.evaluate(f"show('{sid}')"); pg.wait_for_timeout(300)

    def qtext_of(sid):
        return pg.evaluate(f"(()=>{{const e=document.querySelector('#{sid} .qtext');return e?e.textContent.trim():null}})()")

    def click_opt(sid, idx):
        pg.evaluate(f"document.querySelectorAll('#{sid} .opt')[{idx}].click()")

    def quiz_play(sid, n_items, wrong_test=False):
        info = {"played":0, "right":0, "wrong":None, "auto_ok":0}
        qi = 0
        wdone = not wrong_test
        while qi < n_items:
            qtext = qtext_of(sid)
            if not qtext: break
            mtext = pg.evaluate("(a)=>{const sec=DATA.secs.find(s=>s.id===a.sid);const it=sec.items.find(x=>((x.q||x.w)===a.qtext));return it?it.m:null}", {"sid":sid,"qtext":qtext})
            if mtext is None:
                print(f"  !! {sid} q{qi}: question text not found in DATA: {qtext[:50]}")
                break
            texts = pg.evaluate(f"Array.from(document.querySelectorAll('#{sid} .opt')).map(e=>e.textContent.trim())")
            if mtext not in texts:
                print(f"  !! {sid} q{qi}: m not in options"); break
            idx = texts.index(mtext)
            if not wdone:
                widx = 0 if idx != 0 else 1
                click_opt(sid, widx)
                pg.wait_for_timeout(300)
                w = pg.evaluate(f"document.querySelector('#{sid} .opt.wrong')?1:0")
                c = pg.evaluate(f"document.querySelector('#{sid} .opt.correct')?1:0")
                info["wrong"] = (w, c)
                if not (w and c): pg.screenshot(path=f"shots/wrongfail-{sid}.png")
                wdone = True
                ok = False
                for _ in range(24):
                    pg.wait_for_timeout(250)
                    t = qtext_of(sid)
                    if t != qtext or t is None: ok=True; break
                info["auto_ok"] += 1 if ok else 0
                if not ok: pg.screenshot(path=f"shots/noauto-{sid}.png"); print(f"  !! {sid}: no auto-advance after wrong")
                qi += 1; info["played"] += 1
                continue
            click_opt(sid, idx)
            pg.wait_for_timeout(250)
            cls = pg.evaluate(f"document.querySelector('#{sid} .opt.correct')?1:0")
            if cls != 1:
                print(f"  !! {sid} q{qi}: no .correct after right click"); break
            info["right"] += 1
            ok = False
            for _ in range(16):
                pg.wait_for_timeout(250)
                t = qtext_of(sid)
                if t != qtext or t is None: ok=True; break
            if not ok:
                pg.screenshot(path=f"shots/noauto-{sid}.png"); print(f"  !! {sid} q{qi}: no auto-advance"); break
            info["auto_ok"] += 1
            qi += 1; info["played"] += 1
            if qi % 5 == 0: print(f"  {sid} {qi}/{n_items}")
        end = pg.evaluate(f"(()=>{{const e=document.querySelector('#{sid}-stage');return e?e.textContent.replace(/\\s+/g,' ').slice(0,80):''}})()")
        info["end"] = end
        return info

    def match_play(sid, pairs):
        info = {"matched":0}
        for i, pr in enumerate(pairs):
            res = pg.evaluate("(a)=>{const sec=document.getElementById(a.sid);const L=sec.querySelector(`.tile[data-k='${a.i}'][data-side='L']`);const R=Array.from(sec.querySelectorAll('.tile[data-side=R]')).find(t=>t.dataset.v===a.v);if(!L||!R)return 0;L.click();R.click();return 1}", {"sid":sid,"i":str(i),"v":pr[1]})
            pg.wait_for_timeout(100)
            info["matched"] += res
        info["counter"] = pg.inner_text(f"#{sid}-c").strip()
        return info

    def walk_read(sid, n, expects, spk_min=1):
        info = {"cards_ok":0, "speakers_ok":0}
        for i in range(n):
            pg.wait_for_timeout(120)
            aa = pg.evaluate(f"(()=>{{const e=document.querySelector('#{sid} .aa');return e?e.textContent.trim():''}})()")
            if aa == expects[i].strip(): info["cards_ok"] += 1
            else:
                print(f"  !! {sid} card{i} mismatch"); print("   got:", aa[:60]); print("   exp:", expects[i][:60])
            nspk = pg.evaluate(f"document.querySelectorAll('#{sid} .spk').length")
            if nspk >= spk_min: info["speakers_ok"] += 1
            else: print(f"  !! {sid} card{i}: speakers={nspk}")
            if i < n-1:
                pg.evaluate(f"document.querySelector('#{sid}-nx').click()"); pg.wait_for_timeout(150)
        return info

    WRONG_DONE = False
    for s in secs:
        sid, kind = s["id"], s["kind"]
        t0 = time.time(); open_sec(sid)
        if kind == "quiz":
            info = quiz_play(sid, len(s["items"]), wrong_test=(not WRONG_DONE))
            if info["wrong"] is not None: WRONG_DONE = True
        elif kind == "match": info = match_play(sid, s["pairs"])
        elif kind == "prose": info = walk_read(sid, len(s["items"]), [it["a"] for it in s["items"]], 1)
        elif kind in ("qa","dialog"): info = walk_read(sid, len(s["items"]), [it["a"] for it in s["items"]], 1)
        else: info = {"skipped": kind}
        info["secs"] = round(time.time()-t0,1)
        report["sections"][sid] = info
        print(sid, kind, info)

    leftover = pg.evaluate("document.body.innerText.includes('దానశీలము')")
    print("lesson1 leftover in DOM:", leftover)

    pg.evaluate("show('secs')"); pg.wait_for_timeout(400)
    banner = pg.evaluate("(()=>{const b=document.getElementById('alldone-banner');return b?getComputedStyle(b).display:'none'})()")
    fin = pg.evaluate("(()=>{const f=document.getElementById('finishbtn');return f?getComputedStyle(f).display:'none'})()")
    print("alldone banner:", banner, "| finishbtn:", fin)
    pg.screenshot(path="shots/02-secs-done.png")
    if fin != "none":
        pg.evaluate("document.getElementById('finishbtn').click()"); pg.wait_for_timeout(700)
        res = pg.evaluate("(()=>{const e=document.querySelector('.rtotal');return e?e.textContent.replace(/\\s+/g,' '):''})()")
        print("results:", res[:160])
        pg.screenshot(path="shots/03-results.png")

    b.close()

report["page_errors"] = errors
print("PAGE ERRORS:", errors if errors else "none")
json.dump(report, open("pw_report.json","w"), ensure_ascii=False, indent=1)
print("DONE")
