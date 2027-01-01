# -*- coding: utf-8 -*-
import json, re, base64, os

shell = open('nagarageetham.html', encoding='utf-8').read()
ext = json.load(open('l6_docx_extract.json', encoding='utf-8'))
import bhagy_data as d

i = shell.find('const DATA'); j = shell.find('=', i); k = j+1
while shell[k] in ' \n\r\t': k += 1
depth=0; e=k
while e < len(shell):
    c=shell[e]
    if c=='{': depth+=1
    elif c=='}':
        depth-=1
        if depth==0: e+=1; break
    e+=1
old = json.loads(shell[k:e])

molam = ext['molam']; misc = ext.get('misc', {})
def mol(n): return molam[str(n)].strip()

s13_items = [{"a": mol(n)} for n in range(1, 10)]
s4_items = [{"q": x['label'], "a": mol(n+1) + "\n\nభావం: " + x['bhavam']} for n, x in enumerate(d.S4_QA)]
s3 = []
for it in d.S3_QA:
    a = it['a'].replace('_RACHAYITA_', misc.get('rachayita','')).replace('_RACHANA_', misc.get('rachana',''))
    a = a.replace('_MOLAMSRC_', misc.get('molam_src','')).replace('_UDDESAM_', misc.get('uddesam',''))
    s3.append({"q": it['q'], "a": a})

ITEMS = {
 's3': s3, 's13': s13_items, 's4': s4_items, 's1': d.S1_QUIZ, 's12': d.S12_QA,
 's7': d.S7_QA, 's6': d.S6_QA, 's9': d.S9_QUIZ, 's2': [[l, r] for l, r in zip(d.S2_MATCH['left'], d.S2_MATCH['right'])],
 's10': d.S10_QUIZ, 's8': d.S8_QUIZ, 's11': d.S11_QUIZ, 's5': d.S5_QUIZ,
}
NAMES = {'s4':'ఘట్టాలు & భావాలు', 's9':'ఘట్టాల గుర్తింపు', 's2':'పదాలు - అర్థాలు (జతపరచండి)'}

new_secs = []
for s in old['secs']:
    sid = s.get('id')
    ns = dict(s)
    if sid in NAMES: ns['name'] = NAMES[sid]
    ns['items'] = ITEMS[sid]
    new_secs.append(ns)
new = {'title':'భాగ్యోదయం','sub':'10వ తరగతి తెలుగు • పాఠం 6','intro':d.INTRO,'secs':new_secs}

hero_b64 = base64.b64encode(open('l6_banner.jpg','rb').read()).decode()
out = shell[:i] + 'const DATA = ' + json.dumps(new, ensure_ascii=False) + shell[e:]
out = re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+', 'data:image/jpeg;base64,' + hero_b64, out, count=1)
for a, b in [('నగరగీతం','భాగ్యోదయం'), ('అలిశెట్టి ప్రభాకర్','కొరవి కృష్ణస్వామి ముదిరాజ్'), ('పాఠం 5','పాఠం 6')]:
    out = out.replace(a, b)

fn = '6. భాగ్యోదయం - LUMI ఇంటరాక్టివ్ పేజీ (13 విభాగాలు).html'
open(fn, 'w', encoding='utf-8').write(out)
print('written:', fn, os.path.getsize(fn))

# verify
chk = open(fn, encoding='utf-8').read()
i2 = chk.find('const DATA'); j2 = chk.find('=', i2); k2 = j2+1
while chk[k2] in ' \n\r\t': k2 += 1
depth=0; e2=k2
while e2 < len(chk):
    c=chk[e2]
    if c=='{': depth+=1
    elif c=='}':
        depth-=1
        if depth==0: e2+=1; break
    e2+=1
nd = json.loads(chk[k2:e2])
print('verify: title=', nd['title'])
for s in nd['secs']:
    its = s.get('items') or []
    it0 = its[0] if its else {}
    print(' ', s['id'], s['kind'], '|', s.get('name'), '| n:', len(its), '| k0:', sorted(it0.keys()) if isinstance(it0, dict) else 'pair')
# shape checks per kind
bad = 0
for s in nd['secs']:
    kind = s['kind']
    for it in s.get('items') or []:
        if kind in ('quiz',) and not (isinstance(it, dict) and 'w' in it and 'm' in it and 'o' in it): bad += 1
        elif kind == 'qa' and not (isinstance(it, dict) and 'q' in it and 'a' in it): bad += 1
        elif kind == 'prose' and not (isinstance(it, dict) and 'a' in it): bad += 1
        elif kind == 'match' and not (isinstance(it, list) and len(it) == 2): bad += 1
        elif kind == 'dialog' and not (isinstance(it, dict) and 'q' in it and 'a' in it): bad += 1
print('shape mismatches:', bad)
for badw in ['నగారా','మినీ కవిత','ఎర్ర పావురాలు','అలిశెట్టి']:
    print('leftover', badw, chk.count(badw))
print('banner:', chk.count('data:image/jpeg;base64,'))
