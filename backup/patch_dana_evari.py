MOBCSS='''<style id="mobcss">
/* Fo mobile mode: portrait reflows, landscape keeps 16:9 stage */
body.mob #frame{width:100vw;height:100vh;height:100dvh;transform:none!important;border-radius:0;box-shadow:none}
body.mob .screen{padding:12px 12px 18px}
body.mob .screen.on{overflow-y:auto;overflow-x:hidden;padding-bottom:34px}
body.mob .topbar{gap:8px}
body.mob .backbtn{padding:7px 12px;font-size:14px}
body.mob .homebtn{padding:7px 12px;font-size:16px}
body.mob .htitle{white-space:normal;font-size:18px}
body.mob #secs .htitle{font-size:21px}
body.mob .homehero .cap h1{font-size:20px}
body.mob .homehero .cap .lesson{font-size:24px}
body.mob .homehero .cap p{font-size:13px}
body.mob .folder{width:auto;max-width:100%;padding:14px;gap:12px;border-radius:18px}
body.mob .folder .tx b{font-size:19px}
body.mob .folder .tx span{font-size:13.5px}
body.mob .grid{grid-template-columns:repeat(2,1fr);gap:10px}
body.mob .card{padding:12px 10px;border-radius:14px}
body.mob .card b{font-size:17px}
body.mob .card span{font-size:12.5px;padding:2px 10px}
body.mob .mgrid{max-width:100%;gap:7px}
body.mob .rtotal b{font-size:26px}
body.mob .body img{max-width:100%;height:auto}
</style>
'''
FIT_NEW='function fit(){ const s=Math.min(innerWidth/1280,innerHeight/720); if(innerHeight>innerWidth&&innerWidth<640){document.body.classList.add("mob");frame.style.transform="none";} else {document.body.classList.remove("mob");frame.style.transform="scale("+s+")";} clearTimeout(window.__fitT); window.__fitT=setTimeout(function(){ try{fitSecs(true);}catch(e){} },150); }'
OLD_FIT="function fit(){ if(innerWidth<=700){frame.style.transform='none';return;} const s=Math.min(innerWidth/1288,innerHeight/728); frame.style.transform='scale('+s+')'; }"

for p in ["sfx_dana.html","sfx_evari.html"]:
    h=open(p,encoding="utf-8").read()
    assert OLD_FIT in h, p+": old fit not found"
    h=h.replace(OLD_FIT, FIT_NEW, 1)
    assert 'id="mobcss"' not in h and h.count("</head>")==1
    h=h.replace("</head>", MOBCSS+"</head>", 1)
    open(p,"w",encoding="utf-8").write(h)
    assert "innerWidth/1288" not in h and "screen.on{overflow-y:auto" in h
    print(p, "patched OK, size", len(h))
