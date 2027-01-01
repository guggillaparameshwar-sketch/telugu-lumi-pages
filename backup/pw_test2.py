import json, time, re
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
    print("sections:", [(s["id"], s["kind"], len(s.get("items") or s.get("pairs") or [])) for s in secs])

    # home screen visible?
    pg.screenshot(path="shots/01-home.png")
    hero = pg.evaluate("(()=>{const i=document.querySelector('img');return i? i.naturalWidth: -1})()")
    print("hero naturalWidth:", hero)

    def open_sec(sid):
        pg.evaluate(f"show('secs')"); pg.wait_for_timeout(150)
        pg.evaluate(f"show('{sid}')"); pg.wait_for_timeout(250)

    def quiz_play(sid, n_items, wrong_once=False):
        info = {"played":0, "correct_clicks_ok":0, "wrong_test":None}
        for qi in range(n_items):
            pg.wait_for_timeout(120)
            qtext = pg.inner_text("#%s .qtext" % sid).strip()
            m = pg.evaluate("""(sid)=>{const it=DATA.secs.find(s=>s.id===sid).items[%d];return it.m}""" % qi)(sid) if False else None
            # find correct answer text by matching visible question in (possibly shuffled) DATA
            mtext = pg.evaluate("""(a)=>{const sec=DATA.secs.find(s=>s.id===a.sid);const it=sec.items.find(x=>((x.q||x.w)===a.qtext));return it?it.m:null}""", {"sid":sid,"qtext":qtext})
            opts = pg.query_selector_all("#%s .opt" % sid)
            texts = [o.inner_text().strip() for o in opts]
            if mtext not in texts:
                info["correct_clicks_ok"] = -1
                print(f"  !! {sid} q{qi}: correct answer not among options: {qtext[:40]} -> {texts}")
                break
            idx = texts.index(mtext)
            opts[idx].click()
            pg.wait_for_timeout(250)
            cls = pg.evaluate(f"document.querySelector('#{sid} .opt.correct') ? 1 : 0")
            if cls != 1:
                info["correct_clicks_ok"] = -2
                print(f"  !! {sid} q{qi}: no .correct after right click")
                break
            info["correct_clicks_ok"] += 1
            # wrong-answer test once
            if wrong_once and qi == 1:
                wrong_idx = 0 if idx != 0 else 1
                pg.query_selector_all("#%s .opt" % sid)[wrong_idx].click()
                pg.wait_for_timeout(300)
                w = pg.evaluate(f"document.querySelector('#{sid} .opt.wrong') ? 1 : 0")
                c = pg.evaluate(f"document.querySelector('#{sid} .opt.correct') ? 1 : 0")
                info["wrong_test"] = (w, c)
                if not (w and c):
                    pg.screenshot(path=f"shots/wrongfail-{sid}.png")
                pg.wait_for_timeout(4000)
            # wait for auto-advance
            ok = False
            for _ in range(16):
                pg.wait_for_timeout(250)
                t = pg.evaluate(f"(()=>{{const e=document.querySelector('#{sid} .qtext');return e?e.textContent:''}})()")
                if t.strip() != qtext:
                    ok = True; break
                if "పూర్తి" in pg.evaluate(f"(()=>{{const e=document.querySelector('#{sid}-stage');return e?e.textContent:''}})()"):
                    ok = True; break
            if not ok:
                info["auto_advance"] = False
                pg.screenshot(path=f"shots/noauto-{sid}.png")
                print(f"  !! {sid} q{qi}: no auto-advance"); break
            info["played"] = qi+1
            if qi % 5 == 0: print(f"  {sid} q{qi+1}/{n_items} ok")
        # end state?
        end = pg.evaluate(f"(()=>{{const e=document.querySelector('#{sid}-stage');return e?e.textContent.slice(0,60):''}})()")
        info["end"] = end
        return info

    def walk_read(sid, n, texts_key, qs_key=None, spk_expected=None):
        info = {"cards_ok":0, "speakers_ok":0}
        for i in range(n):
            pg.wait_for_timeout(120)
            aa = pg.evaluate(f"(()=>{{const e=document.querySelector('#{sid} .aa');return e?e.textContent.trim():''}})()")
            expect = texts_key(i)
            if aa == expect.strip():
                info["cards_ok"] += 1
            else:
                print(f"  !! {sid} card{i}: text mismatch")
                print("   got:", aa[:60]); print("   exp:", str(expect)[:60])
            nspk = pg.evaluate(f"document.querySelectorAll('#{sid} .spk').length")
            if spk_expected is None or nspk >= spk_expected:
                info["speakers_ok"] += 1
            else:
                print(f"  !! {sid} card{i}: speakers={nspk}")
            if i < n-1:
                pg.click("#%s-nx" % sid); pg.wait_for_timeout(150)
        return info

    def match_play(sid, pairs):
        info = {"matched":0}
        for i, pr in enumerate(pairs):
            L = pg.query_selector(f"#{sid} .tile[data-k='{i}'][data-side='L']")
            R = pg.query_selector(f"#{sid} .tile[data-side='R'][data-v='{css_esc(pr[1])}']")
            if not L or not R:
                print(f"  !! {sid} pair{i}: tile missing"); break
            L.click(); pg.wait_for_timeout(80)
            R.click(); pg.wait_for_timeout(120)
            info["matched"] += 1
        c = pg.inner_text("#%s-c" % sid)
        info["counter"] = c.strip()
        return info

    def css_esc(s):
        return s.replace('"','\\"')

    WRONG_DONE = False
    for s in secs:
        sid, kind = s["id"], s["kind"]
        t0 = time.time()
        open_sec(sid)
        if kind == "quiz":
            n = len(s["items"])
            info = quiz_play(sid, n, wrong_once=(not WRONG_DONE))
            if info.get("wrong_test"): WRONG_DONE = True
        elif kind == "match":
            info = match_play(sid, s["pairs"])
        elif kind == "prose":
            info = walk_read(sid, len(s["items"]), lambda i: s["items"][i]["a"], spk_expected=1)
        elif kind == "qa":
            info = walk_read(sid, len(s["items"]), lambda i: s["items"][i]["a"], spk_expected=1)
        elif kind == "dialog":
            info = walk_read(sid, len(s["items"]), lambda i: s["items"][i]["a"], spk_expected=1)
        else:
            info = {"skipped": kind}
        info["secs"] = round(time.time()-t0, 1)
        report["sections"][sid] = info
        print(sid, kind, info)

    # lesson-1 leftover check in DOM
    leftover = pg.evaluate("document.body.innerText.includes('దానశీలము')")
    print("lesson1 leftover in DOM:", leftover)

    # results
    pg.evaluate("show('secs')"); pg.wait_for_timeout(300)
    banner = pg.evaluate("(()=>{const b=document.getElementById('alldone-banner');return b? getComputedStyle(b).display:'none'})()")
    fin = pg.evaluate("(()=>{const f=document.getElementById('finishbtn');return f? getComputedStyle(f).display:'none'})()")
    print("alldone banner display:", banner, "| finishbtn:", fin)
    pg.screenshot(path="shots/02-secs-done.png")
    if fin != "none":
        pg.click("#finishbtn"); pg.wait_for_timeout(600)
        res = pg.evaluate("(()=>{const e=document.querySelector('.rtotal');return e?e.textContent:''})()")
        print("results:", res.replace("\\n"," | ")[:200])
        pg.screenshot(path="shots/03-results.png")
    pg.screenshot(path="shots/04-saramsam.png") if False else None

    b.close()

report["page_errors"] = errors
print("PAGE ERRORS:", errors if errors else "none")
json.dump(report, open("pw_report.json","w"), ensure_ascii=False, indent=1)
print("DONE")
