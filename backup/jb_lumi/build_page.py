# -*- coding: utf-8 -*-
import importlib, json, html

data = {}
for i in (1,2,3,4,5):
    m = importlib.import_module(f'data{i}')
    for k in dir(m):
        if k.startswith('S') and k[1:].isdigit(): data[k] = getattr(m, k)
    if k == 'APARICHITA_GEYAM': pass
import data3 as d3
AG = d3.APARICHITA_GEYAM
TITLE = data1_title = None
import data1 as d1
TITLE, SUBTITLE = d1.TITLE, d1.SUBTITLE

secs = []
def push(sid, icon, s):
    s2 = dict(s); s2['id'] = sid; s2['icon'] = icon
    for f in ('title','intro','introSay'): s2.setdefault(f, '')
    secs.append(s2)

push('s1','🎵', data['S1']); push('s2','📖', data['S2']); push('s3','👤', data['S3'])
push('s4','🎶', data['S4']); push('s5','🎯', data['S5']); push('s6','📜', data['S6'])
push('s7','📜', data['S7']); push('s8','💬', data['S8']); push('s9','✏️', data['S9'])
# AG section
push('s9b','✒️', {"kind":"ag","title":"అపరిచిత గేయం","intro":"అపరిచిత గేయం - పంక్తులు, ప్రశ్నలు జవాబులు.","introSay":"అపరిచిత గేయం. పంక్తులు, ప్రశ్నలు, జవాబులు ఇక్కడ ఉన్నాయి."})
push('s10','🧠', data['S10']); push('s11','🔤', data['S11']); push('s12','📝', data['S12'])
push('s13','✨', data['S13']); push('s14','📌', data['S14']); push('s15','🌟', data['S15'])

DATA = {"title": TITLE, "sub": SUBTITLE, "secs": secs, "ag": AG}

def esc(s): return json.dumps(s, ensure_ascii=False)

TEMPLATE = r'''<!DOCTYPE html>
<html lang="te">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>జీవనభాష్యం — ఇంటరాక్టివ్ పాఠం</title>
<link href="https://fonts.googleapis.com/css2?family=Anek+Telugu:wght@500;600;700;800&family=Hind+Guntur:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{width:100%;height:100%;overflow:hidden;background:#eef3ee;font-family:'Hind Guntur','Anek Telugu','Noto Sans Telugu','Nirmala UI',sans-serif}
#wrap{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;background:linear-gradient(160deg,#F3F8F6 0%,#FDF6EC 60%,#FBEFE0 100%)}
#frame{width:1280px;height:720px;transform-origin:center center;background:#FDFBF4;border-radius:28px;box-shadow:0 24px 60px rgba(90,60,20,.18);overflow:hidden;position:relative}
.screen{position:absolute;inset:0;display:none;flex-direction:column;padding:24px 32px 18px;background:linear-gradient(175deg,#FEFDF8 0%,#FBF4E6 55%,#F8EFE2 100%)}
.screen.on{display:flex}
.topbar{display:flex;align-items:center;gap:14px;margin-bottom:10px}
.back{border:none;background:#e8f1ea;color:#2c5f43;font-size:22px;width:46px;height:46px;border-radius:14px;cursor:pointer;font-family:inherit}
.stitle{font-family:'Anek Telugu';font-size:26px;font-weight:800;color:#1e4d36}
.sgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;flex:1;align-content:start;overflow:auto;padding:6px 2px}
.scard{background:#fff;border:2px solid #e5ece6;border-radius:18px;padding:16px 14px;cursor:pointer;display:flex;flex-direction:column;gap:6px;min-height:118px}
.scard:active{transform:scale(.98)}
.scard .ic{font-size:30px}
.scard .nm{font-family:'Anek Telugu';font-size:19px;font-weight:700;color:#1e4d36;line-height:1.25}
.scard .ds{font-size:13.5px;color:#6b7a6e;line-height:1.3}
.home .cap{text-align:center;margin:6px 0 14px}
.home .cap h1{font-family:'Anek Telugu';font-size:40px;font-weight:800;color:#1e4d36}
.home .cap p{font-size:17px;color:#6b7a6e;margin-top:2px}
.body{flex:1;overflow:auto;padding:4px 2px 14px}
.introbox{background:#eef6ef;border:1px solid #d8e8dc;border-radius:14px;padding:12px 16px;margin:4px 0 14px;display:flex;gap:10px;align-items:flex-start}
.introbox p{font-size:17px;color:#274d37;line-height:1.5;flex:1}
.spk{border:none;background:#dcebdd;color:#1e4d36;font-size:19px;width:40px;height:40px;border-radius:50%;cursor:pointer;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-family:inherit}
.spk.sm{width:34px;height:34px;font-size:16px}
.spk.playing{background:#1e4d36;color:#fff}
.card{background:#fff;border:2px solid #e7eee8;border-radius:16px;padding:14px 16px;margin-bottom:12px;cursor:pointer}
.card .hd{display:flex;align-items:center;gap:10px;margin-bottom:6px}
.card .hd b{font-family:'Anek Telugu';font-size:20px;color:#1e4d36;flex:1}
.card .tx{font-size:18px;color:#333;line-height:1.65;white-space:pre-line}
.qhead{display:flex;align-items:flex-start;gap:10px;margin-bottom:10px}
.qnum{background:#1e4d36;color:#fff;font-size:16px;font-weight:700;width:34px;height:34px;border-radius:10px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.qtext{font-size:19px;font-weight:600;color:#222;line-height:1.45;flex:1}
.opts{display:flex;flex-direction:column;gap:9px}
.opt{background:#f7faf7;border:2px solid #dfe8e0;border-radius:12px;padding:11px 16px;font-size:17.5px;color:#333;cursor:pointer;text-align:right}
.opt.right{background:#e2f3e5;border-color:#5cb374;color:#1e4d36;font-weight:700}
.opt.wrong{background:#fbeaea;border-color:#e28b8b;color:#a33}
.praise{text-align:center;font-size:18px;font-weight:700;color:#2c7a4b;margin:10px 0 4px;min-height:24px}
.note{background:#f4f8ee;border-radius:12px;padding:10px 14px;font-size:16.5px;color:#444;line-height:1.5;margin-top:8px}
.nextbtn{margin:12px auto 0;display:block;background:#1e4d36;color:#fff;border:none;border-radius:12px;padding:11px 26px;font-size:17px;font-family:inherit;cursor:pointer}
.verse{background:#fff;border:2px solid #e7eee8;border-radius:16px;padding:12px 16px;margin-bottom:10px}
.verse .vl{font-size:20px;color:#222;line-height:1.6;display:flex;gap:10px;align-items:flex-start}
.verse .vl .tx{flex:1}
.qa{background:#fff;border:2px solid #e7eee8;border-radius:16px;padding:14px 16px;margin-bottom:12px}
.qa .ans{display:none;background:#f2f8f2;border-radius:12px;padding:12px 15px;font-size:17.5px;color:#333;line-height:1.6;margin-top:10px;white-space:pre-line}
.qa.open .ans{display:block}
.chev{color:#8aa;font-size:18px;margin-left:auto}
.result{text-align:center;padding:30px 20px}
.result .pct{font-family:'Anek Telugu';font-size:64px;font-weight:800;color:#1e4d36}
.result .gr{font-size:26px;font-weight:700;color:#2c7a4b;margin-top:6px}
.navmini{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;padding:8px 0 2px}
.nmb{border:1px solid #cfdccf;background:#fff;border-radius:10px;padding:6px 12px;font-size:14px;color:#1e4d36;cursor:pointer;font-family:inherit}
.nmb.cur{background:#1e4d36;color:#fff}
@media(max-width:900px){.sgrid{grid-template-columns:repeat(2,1fr)}}
</style>
</head>
<body>
<div id="wrap"><div id="frame">
  <!-- HOME -->
  <div class="screen home on" id="home">
    <div class="cap"><h1>${TITLE}</h1><p>${SUB}</p></div>
    <div class="sgrid" id="sgrid"></div>
  </div>
  <!-- SECTION -->
  <div class="screen" id="secscr">
    <div class="topbar"><button class="back" onclick="goHome()">←</button><div class="stitle" id="secTitle"></div></div>
    <div class="body" id="secBody"></div>
    <div class="navmini" id="secNav"></div>
  </div>
</div></div>
<script>
const DATA=__DATA__;
const AG=__AG__;
let __a=null,__k=null,__btn=null;
function aStop(){try{if(__a){__a.pause();__a=null;__k=null;if(__btn){__btn.textContent='🔊';__btn.classList.remove('playing');__btn=null;}}}catch(e){}}
function playKey(k,btn){
  try{
    var u='audio/'+k+'.mp3';
    if(__a&&__k===k){
      if(__a.paused){try{__a.play()}catch(e){} if(btn){btn.textContent='⏸';btn.classList.add('playing')}}
      else{try{__a.pause()}catch(e){} if(btn){btn.textContent='▶';btn.classList.remove('playing')}}
      return;
    }
    if('speechSynthesis' in window){try{speechSynthesis.cancel()}catch(e){}}
    aStop();
    var a=new Audio(u);__a=a;__k=k;__btn=btn;
    if(btn){btn.textContent='⏸';btn.classList.add('playing')}
    a.onended=function(){if(__btn){__btn.textContent='🔊';__btn.classList.remove('playing')}};
    a.onerror=function(){if(__btn){__btn.textContent='🔊';__btn.classList.remove('playing')}};
    try{a.play()}catch(e){}
  }catch(e){}
}
function esc(s){return (s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
let curSec=null;
function goHome(){aStop();document.querySelectorAll('.screen').forEach(s=>s.classList.remove('on'));document.getElementById('home').classList.add('on');curSec=null}
function openSec(id){
  aStop();curSec=DATA.secs.find(s=>s.id===id)||null;
  const scr=document.getElementById('secscr');
  document.querySelectorAll('.screen').forEach(s=>s.classList.remove('on'));scr.classList.add('on');
  document.getElementById('secTitle').textContent=(curSec.icon||'')+' '+curSec.title;
  const b=document.getElementById('secBody');b.innerHTML='';b.scrollTop=0;
  render(curSec,b);
  const nv=document.getElementById('secNav');nv.innerHTML=DATA.secs.map(s=>'<button class="nmb'+(s.id===id?' cur':'')+'" onclick="openSec(\''+s.id+'\')">'+s.icon+' '+(s.title.length>14?s.title.slice(0,14)+'…':s.title)+'</button>').join('');
}
function introBox(s){return s.intro?'<div class="introbox"><p>'+esc(s.intro)+'</p><button class="spk" data-k="'+s.id+'_00_intro" onclick="playKey(this.dataset.k,this)">🔊</button></div>':''}
function render(s,b){
  b.innerHTML=introBox(s);
  if(s.kind==='summary'||s.kind==='info'){
    s.cards.forEach((c,i)=>{
      const d=document.createElement('div');d.className='card';
      d.innerHTML=(c.head?'<div class="hd"><b>'+esc(c.head)+'</b></div>':'')+'<div class="tx">'+esc(c.text)+'</div>';
      const sp=document.createElement('button');sp.className='spk';sp.textContent='🔊';sp.dataset.k=s.id+'_c'+String(i).padStart(2,'0');sp.onclick=function(){playKey(this.dataset.k,this)};
      (c.head?d.querySelector('.hd'):d).appendChild(sp);
      if(c.head){sp.style.marginLeft='auto'}
      b.appendChild(d);
    });
  } else if(s.kind==='verse'){
    s.lines.forEach((l,i)=>{
      const d=document.createElement('div');d.className='verse';
      d.innerHTML='<div class="vl"><div class="tx">'+esc(l.text)+'</div><button class="spk sm" data-k="'+s.id+'_l'+String(i).padStart(2,'0')+'" onclick="playKey(this.dataset.k,this)">🔊</button></div>';
      b.appendChild(d);
    });
    (s.questions||[]).forEach((qq,i)=>{
      const it={q:qq.text, qsay:qq.say, a:(s.answers&&s.answers[i])?s.answers[i].text:'', asay:(s.answers&&s.answers[i])?s.answers[i].say:''};
      const d=document.createElement('div');d.className='qa';
      d.innerHTML='<div class="qhead"><div class="qnum">'+(i+1)+'</div><div class="qtext">'+esc(it.q)+'</div>'+
      '<button class="spk sm" data-k="'+s.id+'_q'+String(i).padStart(2,'0')+'" onclick="playKey(this.dataset.k,this)">🔊</button>'+
      (it.asay?'<button class="spk" data-k="'+s.id+'_a'+String(i).padStart(2,'0')+'" onclick="playKey(this.dataset.k,this)">🔊</button>':'')+
      '<span class="chev">▾</span></div><div class="ans">'+esc(it.a)+'</div>';
      d.onclick=function(){d.classList.toggle('open')};
      d.querySelectorAll('.spk').forEach(sp=>sp.onclick=function(ev){ev.stopPropagation();playKey(this.dataset.k,this)});
      b.appendChild(d);
    });
  } else if(s.kind==='qa'){
    s.items.forEach((it,i)=>{
      const d=document.createElement('div');d.className='qa';
      d.innerHTML='<div class="qhead"><div class="qnum">'+(i+1)+'</div><div class="qtext">'+esc(it.q)+'</div>'+
      '<button class="spk sm" data-k="'+s.id+'_i'+String(i).padStart(2,'0')+'q" onclick="playKey(this.dataset.k,this)">🔊</button>'+
      '<button class="spk" data-k="'+s.id+'_i'+String(i).padStart(2,'0')+'a" onclick="playKey(this.dataset.k,this)">🔊</button>'+
      '<span class="chev">▾</span></div><div class="ans">'+esc(it.a)+'</div>';
      d.onclick=function(){d.classList.toggle('open')};
      d.querySelectorAll('.spk').forEach(sp=>sp.onclick=function(ev){ev.stopPropagation();playKey(this.dataset.k,this)});
      b.appendChild(d);
    });
  } else if(s.kind==='quiz'){
    const st=document.createElement('div');st.id=s.id+'-stage';b.appendChild(st);
    quizState[s.id]={i:0,score:0,total:s.questions.length,sec:s};
    quizShow(s.id);
  } else if(s.kind==='ag'){
    AG.lines.forEach((l,i)=>{
      const d=document.createElement('div');d.className='verse';
      d.innerHTML='<div class="vl"><div class="tx">'+esc(l.text)+'</div><button class="spk sm" data-k="AG_l'+String(i).padStart(2,'0')+'" onclick="playKey(this.dataset.k,this)">🔊</button></div>';
      b.appendChild(d);
    });
    b.insertAdjacentHTML('beforeend','<div class="stitle" style="font-size:20px;margin:14px 0 8px">ప్రశ్నలు - జవాబులు</div>');
    AG.qa.forEach((it,i)=>{
      const d=document.createElement('div');d.className='qa';
      d.innerHTML='<div class="qhead"><div class="qtext">'+esc(it.q)+'</div>'+
      '<button class="spk sm" data-k="AG_j'+String(i).padStart(2,'0')+'q" onclick="playKey(this.dataset.k,this)">🔊</button>'+
      '<button class="spk" data-k="AG_j'+String(i).padStart(2,'0')+'a" onclick="playKey(this.dataset.k,this)">🔊</button>'+
      '<span class="chev">▾</span></div><div class="ans">'+esc(it.a)+'</div>';
      d.onclick=function(){d.classList.toggle('open')};
      d.querySelectorAll('.spk').forEach(sp=>sp.onclick=function(ev){ev.stopPropagation();playKey(this.dataset.k,this)});
      b.appendChild(d);
    });
  }
}
let quizState={};
function quizShow(sid){
  const st=quizState[sid],s=st.sec,el=document.getElementById(sid+'-stage'),qi=st.i;
  if(qi>=st.total){
    const pct=Math.round(st.score*100/st.total);
    const gr=pct>=90?'అద్భుతం! A గ్రేడు':pct>=70?'చాలా బాగుంది! B గ్రేడు':pct>=50?'బాగుంది! C గ్రేడు':'మరోసారి ప్రయత్నించండి';
    el.innerHTML='<div class="result"><div class="pct">'+pct+'%</div><div class="gr">'+gr+'</div><p style="margin-top:8px;color:#666">'+st.score+' / '+st.total+' సరైన జవాబులు</p><button class="nextbtn" onclick="quizReset(\''+sid+'\')">మళ్లీ ప్రయత్నించండి</button></div>';
    return;
  }
  const it=s.questions[qi];
  el.innerHTML='<div class="qhead"><div class="qnum">'+(qi+1)+'</div><div class="qtext">'+esc(it.q)+'</div>'+
  '<button class="spk sm" id="'+sid+'-qspk" data-k="'+sid+'_q'+String(qi).padStart(2,'0')+'" onclick="playKey(this.dataset.k,this)">🔊</button></div><div class="opts">'+it.opts.map((o,oi)=>'<div class="opt" data-oi="'+oi+'">'+esc(o)+'</div>').join('')+'</div><div class="praise" id="'+sid+'-pr"></div><div class="note" id="'+sid+'-note"></div><button class="nextbtn" id="'+sid+'-nx" style="display:none" onclick="quizNext(\''+sid+'\')">తర్వాతి ప్రశ్న →</button>';
  el.querySelectorAll('.opt').forEach(o=>o.onclick=function(){quizPick(sid,+this.dataset.oi)});
}
function quizPick(sid,oi){
  const st=quizState[sid],s=st.sec,it=s.questions[st.i],el=document.getElementById(sid+'-stage');
  el.querySelectorAll('.opt').forEach(o2=>{o2.style.pointerEvents='none';
    if(+o2.dataset.oi===it.ans)o2.classList.add('right');
    else if(+o2.dataset.oi===oi)o2.classList.add('wrong');
  });
  const ok=oi===it.ans;
  if(ok)st.score++;
  document.getElementById(sid+'-pr').textContent=ok?'బాగుంది! 👏':'సరైన జవాబు గుర్తించబడింది';
  document.getElementById(sid+'-note').innerHTML='<b>వివరణ:</b> '+esc(it.why||'');
  const nx=document.getElementById(sid+'-nx');nx.style.display='block';
  setTimeout(function(){quizNext(sid)},2200);
}
function quizNext(sid){quizState[sid].i++;quizShow(sid)}
function quizReset(sid){quizState[sid].i=0;quizState[sid].score=0;quizShow(sid)}
/* home grid */
const g=document.getElementById('sgrid');
DATA.secs.forEach(s=>{const d=document.createElement('div');d.className='scard';d.innerHTML='<div class="ic">'+s.icon+'</div><div class="nm">'+esc(s.title)+'</div><div class="ds">'+esc(s.intro).slice(0,46)+'…</div>';d.onclick=function(){openSec(s.id)};g.appendChild(d)});
/* fit 16:9 */
function fit(){const w=window.innerWidth,h=window.innerHeight;const s=Math.min(w/1280,h/720);const f=document.getElementById('frame');f.style.transform='scale('+s+')';document.getElementById('wrap').style.height=h+'px'}
window.addEventListener('resize',fit);fit();
</script>
</body>
</html>'''

out = TEMPLATE.replace('__DATA__', esc(DATA)).replace('__AG__', esc(AG)).replace('${TITLE}', html.escape(TITLE)).replace('${SUB}', html.escape(SUBTITLE))
open('/workspace/tlp/jeevanabhashyam.html','w',encoding='utf-8').write(out)
print("wrote", len(out), "bytes")
