
const frame = document.getElementById('frame');
const scored = {};
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}

/* ---------- AUDIO (Web Audio, offline) ---------- */
let AC=null;
function ac(){ if(!AC){ try{AC=new (window.AudioContext||window.webkitAudioContext)();}catch(e){} } if(AC&&AC.state==='suspended')AC.resume(); return AC; }
function tone(f0,f1,t0,dur,type,vol){const c=ac();if(!c)return;const o=c.createOscillator(),g=c.createGain();o.type=type;o.frequency.setValueAtTime(f0,c.currentTime+t0);o.frequency.exponentialRampToValueAtTime(Math.max(f1,1),c.currentTime+t0+dur);g.gain.setValueAtTime(0.0001,c.currentTime+t0);g.gain.exponentialRampToValueAtTime(vol,c.currentTime+t0+0.015);g.gain.exponentialRampToValueAtTime(0.0001,c.currentTime+t0+dur);o.connect(g);g.connect(c.destination);o.start(c.currentTime+t0);o.stop(c.currentTime+t0+dur+0.02);}
function sPop(){ tone(520,780,0,0.09,'sine',0.10); tone(780,660,0.05,0.08,'sine',0.07); }
function sRight(){ tone(660,660,0,0.10,'triangle',0.12); tone(880,880,0.09,0.12,'triangle',0.12); tone(1320,1320,0.20,0.22,'triangle',0.10); }
function sWrong(){ tone(300,210,0,0.16,'square',0.06); tone(240,170,0.14,0.20,'square',0.05); }
function sFanfare(){ const n=[[523,0],[659,0.12],[784,0.24],[1047,0.38]]; n.forEach(x=>tone(x[0],x[0],x[1],0.28,'triangle',0.12)); tone(1047,1047,0.55,0.5,'triangle',0.10); tone(1319,1319,0.62,0.45,'sine',0.08); }

/* ---------- TTS ---------- */
let VOICES=[];
function loadVoices(){ try{VOICES=speechSynthesis.getVoices()||[];}catch(e){VOICES=[];} }
loadVoices(); try{speechSynthesis.onvoiceschanged=loadVoices;}catch(e){}
function speak(t){ try{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='te-IN'; const v=VOICES.find(v=>v.lang&&v.lang.toLowerCase().startsWith('te'))||VOICES.find(v=>/telugu/i.test(v.name)); if(v)u.voice=v; u.rate=0.92; u.pitch=1.0; speechSynthesis.speak(u); }catch(e){} }

/* ---------- NAV ---------- */
function show(id){ document.querySelectorAll('.screen').forEach(s=>s.classList.remove('on')); const el=document.getElementById(id); if(el)el.classList.add('on'); if(id!=='results')sPop(); if(id==='results'){renderResults();sFanfare();confetti();} }
function confetti(){ for(let i=0;i<26;i++){ const c=document.createElement('div'); c.className='conf'; c.textContent=['🎉','✨','🌟','🎊'][i%4]; c.style.left=(4+Math.random()*92)+'%'; c.style.top='-30px'; c.style.animationDelay=(Math.random()*0.7)+'s'; frame.appendChild(c); setTimeout(()=>c.remove(),3400);} }

/* ---------- HOME ---------- */
const home=document.createElement('div');home.className='screen on';home.id='home';
home.innerHTML=`
<div class="homehero"><img src="${HERO}" alt="ధర్మార్జునులు"><div class="shade"></div>
<div class="cap"><h1>ధర్మార్జునులు</h1><p>${DATA.sub} • ఇంటరాక్టివ్ పాఠం</p></div></div>
<div id="homeMid" style="flex:1;display:flex;flex-direction:column"><div class="folder" id="folderBtn"><div class="tab"></div><div class="tx"><b>ధర్మార్జునులు — పాఠ బోధనా ఫోల్డర్</b><span>8 ఇంటరాక్టివ్ భాగాలు • క్విజ్‌లు, ఆడియో, ఫలితాలు</span></div><div class="go">ఓపెన్ చేయండి →</div></div>
</div><div class="hint" style="margin-top:18px">టచ్ చేసి మొదలుపెట్టండి • లాప్‌టాప్ / IFP లో సరిగ్గా 16:9 లో తెరానికి నిండుతుంది</div>`;
frame.appendChild(home);
document.getElementById('folderBtn').onclick=()=>show('secs');

/* ---------- SECTIONS ---------- */
const colors=['#0E9F86','#B45309','#7C3AED','#DC2626','#0891B2','#C026D3','#2563EB','#CA8A04'];
const secs=document.createElement('div');secs.className='screen';secs.id='secs';
let cards=DATA.secs.map((s,i)=>`<div class="card" style="--c:${colors[i%8]}" onclick="show('${s.id}')"><span class="ic">${s.icon}</span><b>${s.name}</b><span>${s.lumi}</span><span class="n">${s.items?s.items.length+' ప్రశ్నలు':s.pairs.length+' జతలు'}${scored[s.id]!==undefined?'':' • స్కోరింగ్'}</span>${scored[s.id]!==undefined?`<span class="donechip">✔ స్కోరు ${scored[s.id][0]}/${scored[s.id][1]}</span>`:''}</div>`).join('');
secs.innerHTML=`<div class="topbar"><button class="btn backbtn" onclick="show('home')">← వెనక్కి</button><div class="htitle">ధర్మార్జునులు — పాఠ ఫోల్డర్</div><button class="btn homebtn" onclick="show('results')">🏆 ఫలితాలు</button></div>
<div class="intro"><img src="${ARJ}" alt="అర్జునుడు"><div><b>పాఠం పరిచయం</b><p>${DATA.intro}</p></div></div>
<div class="grid">${cards}</div>`;
frame.appendChild(secs);

/* ---------- BUILD SECTIONS ---------- */
const praiseWords=['అద్భుతం! 🌟','చాలా బాగుంది! 👏','కొనసాగించండి! 💪','బాగా చెప్పారు! ✅'];

DATA.secs.forEach(sec=>{
 const sc=document.createElement('div');sc.className='screen';sc.id=sec.id;
 let head=`<div class="topbar"><button class="btn backbtn" onclick="show('secs')">← వెనక్కి</button><div class="htitle">${sec.icon} ${sec.name}</div><button class="btn homebtn" onclick="show('home')">🏠</button></div><div class="pbar"><i style="width:0%"></i></div>`;
 if(sec.kind==='quiz'){
  sc.innerHTML=head+`<div class="body"><div id="${sec.id}-stage"></div></div>`;
  let qi=0, ok=0;
  window['start_'+sec.id]=function(){ qi=0; ok=0; renderQ(); };
  function renderQ(){
   const st=sc.querySelector('#'+sec.id+'-stage'); const it=sec.items[qi];
   sc.querySelector('.pbar i').style.width=(qi/sec.items.length*100)+'%';
   let opts=sec.items[qi].o.map((o,j)=>`<button class="opt" data-j="${j}" onclick="pick_${sec.id}(${j})">${esc(o)}</button>`).join('');
   st.innerHTML=`<div class="qhead"><div class="qnum">${qi+1}</div><div class="qtext">${esc(it.q||it.w)}</div></div><div class="opts">${opts}</div><div class="praise" id="${sec.id}-pr"></div><div class="note" id="${sec.id}-note">${it.m?'<b>సమాధానం:</b> '+esc(it.m):''}</div><button class="btn nextbtn" id="${sec.id}-nx" onclick="next_${sec.id}()">తర్వాతి ప్రశ్న →</button>`;
  }
  window['pick_'+sec.id]=function(j){
   const it=sec.items[qi]; const btns=sc.querySelectorAll('.opt');
   btns.forEach(b=>b.disabled=true);
   if(it.o[j]===it.m){ btns[j].classList.add('correct'); ok++; sc.querySelector('#'+sec.id+'-pr').textContent=praiseWords[Math.floor(Math.random()*praiseWords.length)]; sRight(); }
   else{ btns[j].classList.add('wrong'); const k=it.o.indexOf(it.m); btns[k].classList.add('correct'); sc.querySelector('#'+sec.id+'-pr').textContent='మరోసారి ప్రయత్నించండి — జవాబు పైన చూపించాను'; sWrong(); }
   if(it.m){ const n=sc.querySelector('#'+sec.id+'-note'); n.style.display='block'; }
   sc.querySelector('#'+sec.id+'-nx').style.visibility='visible';
  };
  window['next_'+sec.id]=function(){
   qi++;
   if(qi>=sec.items.length){ scored[sec.id]=[ok,sec.items.length]; const st=sc.querySelector('#'+sec.id+'-stage'); st.innerHTML=`<div class="qhead"><div class="qnum">🏁</div><div class="qtext">ఈ భాగం పూర్తి! మీ స్కోరు: ${ok} / ${sec.items.length}</div></div><div class="praise">${ok===sec.items.length?'పర్ఫెక్ట్! మీరు చాలా చక్కగా చేశారు! 🎉':'బాగా ప్రయత్నించారు! మళ్ళీ చేయాలనుకుంటే దిగువ బటన్'}</div><button class="btn nextbtn" style="visibility:visible;background:#F2C14E;color:#5C3A00" onclick="start_${sec.id}()">🔄 మళ్ళీ ఆడండి</button> <button class="btn nextbtn" style="visibility:visible;display:inline-block;margin-left:10px" onclick="show('secs')">← భాగాలకు</button>`; sc.querySelector('.pbar i').style.width='100%'; sFanfare(); confetti(); refreshSecs(); }
   else renderQ();
  };
  sc.addEventListener('show',()=>window['start_'+sec.id]());
 }
 else if(sec.kind==='match'){
  sc.innerHTML=head+`<div class="body"><div class="mgrid" id="${sec.id}-g"></div><div class="mcount" id="${sec.id}-c">జతపరిచినవి: 0 / ${sec.pairs.length}</div></div>`;
  window['start_'+sec.id]=function(){
   const g=sc.querySelector('#'+sec.id+'-g'); g.innerHTML='';
   const left=sec.pairs.map(p=>p[0]), right=sec.pairs.map(p=>p[1]);
   const R=right.slice().sort(()=>Math.random()-0.5);
   const els=[];
   left.forEach((L,i)=>{const b=document.createElement('div');b.className='tile';b.textContent=L;b.dataset.k=i;b.dataset.side='L';g.appendChild(b);els.push(b);});
   R.forEach((r,i)=>{const b=document.createElement('div');b.className='tile';b.textContent=r;b.dataset.v=r;b.dataset.side='R';g.appendChild(b);els.push(b);});
   let selL=null,selR=null,matched=0;
   els.forEach(b=>b.onclick=()=>{
    if(b.classList.contains('done'))return;
    sPop();
    if(b.dataset.side==='L'){ if(selL)selL.classList.remove('sel'); selL=b;b.classList.add('sel'); }
    else{ if(selR)selR.classList.remove('sel'); selR=b;b.classList.add('sel'); }
    if(selL&&selR){
     const want=sec.pairs[+selL.dataset.k][1];
     if(selR.dataset.v===want){ selL.classList.remove('sel');selR.classList.remove('sel'); selL.classList.add('done');selR.classList.add('done'); matched++; sc.querySelector('#'+sec.id+'-c').textContent='జతపరిచినవి: '+matched+' / '+sec.pairs.length; sRight(); selL=null;selR=null;
      if(matched===sec.pairs.length){ scored[sec.id]=[sec.pairs.length,sec.pairs.length]; sFanfare(); confetti(); refreshSecs(); sc.querySelector('#'+sec.id+'-c').textContent='🎉 అన్ని జతలు సరిగ్గా జతపరిచారు!'; }
     } else { const L=selL,Rt=selR; L.classList.add('bad');Rt.classList.add('bad'); sWrong(); setTimeout(()=>{L.classList.remove('sel','bad');Rt.classList.remove('sel','bad');},480); selL=null;selR=null; }
    }
   });
  };
  sc.addEventListener('show',()=>window['start_'+sec.id]());
 }
 else {
  sc.innerHTML=head+`<div class="body">`+sec.items.map((it,i)=>`
   <div class="acc" onclick="this.classList.toggle('open');sPop()">
    <div class="qt"><div class="qq">${esc(it.q)}</div><button class="spk" onclick="event.stopPropagation();speak(this.closest('.acc').querySelector('.aa').textContent)">🔊</button><span class="chev">▾</span></div>
    <div class="aa">${esc(it.a)}</div>
   </div>`).join('')+`</div>`;
  sc.addEventListener('show',()=>sPop());
 }
 frame.appendChild(sc);
});

function refreshSecs(){
 const cards=DATA.secs.map((s,i)=>`<div class="card" style="--c:${colors[i%8]}" onclick="show('${s.id}')"><span class="ic">${s.icon}</span><b>${s.name}</b><span>${s.lumi}</span><span class="n">${s.items?s.items.length+' ప్రశ్నలు':s.pairs.length+' జతలు'}</span>${scored[s.id]!==undefined?`<span class="donechip">✔ స్కోరు ${scored[s.id][0]}/${scored[s.id][1]}</span>`:''}</div>`).join('');
 document.querySelector('#secs .grid').innerHTML=cards;
}

/* ---------- RESULTS ---------- */
const res=document.createElement('div');res.className='screen';res.id='results';
res.innerHTML=`<div class="topbar"><button class="btn backbtn" onclick="show('secs')">← వెనక్కి</button><div class="htitle">🏆 మీ ఫలితాలు</div><button class="btn homebtn" onclick="show('home')">🏠</button></div><div class="body"><div class="res" id="resbox"></div></div>`;
frame.appendChild(res);
function renderResults(){
 const box=document.getElementById('resbox');
 let tot=0,max=0,rows='';
 DATA.secs.forEach(s=>{
  if(s.kind==='quiz'){ if(scored[s.id]){tot+=scored[s.id][0];max+=scored[s.id][1];rows+=rbar(s.icon+' '+s.name,scored[s.id][0]+'/'+scored[s.id][1],scored[s.id][0]/scored[s.id][1]*100);} else rows+=rbar(s.icon+' '+s.name,'ఇంకా చేయలేదు',0,true); }
  else if(s.kind==='match'){ if(scored[s.id]){tot+=scored[s.id][0];max+=scored[s.id][1];rows+=rbar(s.icon+' '+s.name,scored[s.id][0]+'/'+scored[s.id][1],100);} else rows+=rbar(s.icon+' '+s.name,'ఇంకా చేయలేదు',0,true); }
  else rows+=`<div class="rbar"><div class="lbl"><span>${s.icon} ${s.name}</span><span>📖 చదివే భాగం</span></div></div>`;
 });
 const pct=max?Math.round(tot/max*100):0;
 const msg=pct>=90?'అద్భుతం! మీరు పాఠం పూర్తిగా నేర్చుకున్నారు! 🌟':pct>=60?'బాగా చేశారు! ఇంకొంచెం ప్రయత్నిస్తే పర్ఫెక్ట్! 👏':'మంచి మొదలు! మళ్ళీ ఆడితే మరింత మెరుగవుతారు 💪';
 box.innerHTML=`<div class="rtotal"><b>${tot} / ${max||'–'}</b><p>${msg}</p></div>${rows}<div style="text-align:center;margin-top:14px"><button class="btn" style="background:#F2C14E;color:#5C3A00;font-size:20px;padding:12px 30px" onclick="resetAll()">🔄 అన్ని క్విజ్‌లు మళ్ళీ</button></div>`;
 setTimeout(()=>box.querySelectorAll('.fill').forEach(f=>f.style.width=f.dataset.w+'%'),60);
}
function rbar(l,t,p,dim){return `<div class="rbar" ${dim?'style="opacity:.65"':''}><div class="lbl"><span>${l}</span><span>${t}</span></div><div class="track"><div class="fill" data-w="${p}%" style="width:0%"></div></div></div>`;}
function resetAll(){ Object.keys(scored).forEach(k=>delete scored[k]); refreshSecs(); show('secs'); }


/* ---------- 16:9 fit ---------- */
function fit(){ if(innerWidth<=700){frame.style.transform='none';return;} const s=Math.min(innerWidth/1288,innerHeight/728); frame.style.transform='scale('+s+')'; }
addEventListener('resize',fit); fit();

/* hash deep-link for testing */
const h=location.hash.slice(1);
if(h&&document.getElementById(h)){ document.getElementById(h).dispatchEvent(new Event('show')); show(h); }
</script>
</body>
</html>