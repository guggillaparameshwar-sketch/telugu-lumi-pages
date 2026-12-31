import re
MOB_ADD = """body.mob .homehero{height:216px}
body.mob .homehero .cap{left:14px;right:14px;bottom:8px}
body.mob .homehero .cap h1{font-size:16px}
body.mob .homehero .cap .lesson{font-size:16.5px;padding:6px 13px;line-height:1.3;white-space:normal;max-width:100%;box-sizing:border-box}
body.mob .seclabel{display:none}
body.mob .secchips{width:100%;max-width:100%;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:10px}
body.mob .secchips .chip{padding:8px 9px;gap:7px;min-width:0}
body.mob .secchips .chip .cn{flex:0 0 20px;width:20px;height:20px;font-size:11px}
body.mob .secchips .chip .ci{font-size:13px}
body.mob .secchips .chip b{font-size:13.5px;line-height:1.25;overflow-wrap:anywhere}
body.mob .folder .go{font-size:12.5px;padding:4px 11px}
"""
for p in ["sfx_veera.html","sfx_dana.html","sfx_evari.html"]:
    h=open(p,encoding="utf-8").read(); orig=len(h); ok=[]
    # 1. remove touch-instruction seclabel + hint divs in home markup
    n1=len(re.findall(r'<div class="seclabel">[^<]*టచ్[^<]*</div>',h))
    h=re.sub(r'<div class="seclabel">[^<]*టచ్[^<]*</div>','',h); ok.append(f"seclabel x{n1}")
    n2=len(re.findall(r'<div class="hint"[^>]*>[^<]*టచ్ చేసి మొదలుపెట్టండి[^<]*</div>',h))
    h=re.sub(r'<div class="hint"[^>]*>[^<]*టచ్ చేసి మొదలుపెట్టండి[^<]*</div>','',h); ok.append(f"hint x{n2}")
    # 2. shrink open button (base + override)
    h2=h.replace(".folder .go{margin-left:auto;flex:0 0 auto;white-space:nowrap;background:#0E9F86;color:#fff;font-size:22px;font-weight:700;padding:12px 26px;border-radius:999px;align-self:center}",
                 ".folder .go{margin-left:auto;flex:0 0 auto;white-space:nowrap;background:#0E9F86;color:#fff;font-size:14px;font-weight:700;padding:6px 16px;border-radius:999px;align-self:center}")
    ok.append("go base"+("✓" if h2!=h else "✗")); h=h2
    h2=h.replace(".folder .go{font-size:18px;padding:9px 20px}",".folder .go{font-size:13px;padding:5px 12px}")
    ok.append("go ovrd"+("✓" if h2!=h else "✗")); h=h2
    # 3. append mob rules inside mobcss block
    anchor="body.mob .body img{max-width:100%;height:auto}"
    if anchor in h and MOB_ADD not in h:
        h=h.replace(anchor,anchor+"\n"+MOB_ADD.rstrip("\n")); ok.append("mob rules✓")
    else: ok.append("mob rules✗")
    open(p,"w",encoding="utf-8").write(h)
    print(p,orig,"->",len(h)," | ".join(ok))
