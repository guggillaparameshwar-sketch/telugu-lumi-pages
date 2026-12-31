import re
for p in ["sfx_dana.html","sfx_evari.html"]:
    h=open(p,encoding="utf-8").read(); orig=h; log=[]
    h2=h.replace(".folder .go{width:100%;text-align:center;margin-top:6px;font-size:17px;padding:10px}",
                 ".folder .go{width:auto;margin-left:auto;text-align:center;margin-top:0;font-size:13px;padding:5px 12px}")
    log.append("stacked->small "+("OK" if h2!=h else "MISS")); h=h2
    h2=h.replace(".folder .go{font-size:15px;padding:8px 14px}",".folder .go{font-size:13px;padding:5px 12px}")
    log.append("760->small "+("OK" if h2!=h else "MISS")); h=h2
    open(p,"w",encoding="utf-8").write(h)
    print(p, "changed" if h!=orig else "NOCHANGE", "|", ", ".join(log))
