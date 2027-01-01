# -*- coding: utf-8 -*-
import re, json

def fix(s):
    s = s.replace('\u0C46\u0C56', '\u0C48').replace('\u0C4A\u0C56', '\u0C4C').replace('\u0C4B\u0C56', '\u0C4C')
    s = s.replace('\u0C3F\u0C56', '\u0C40').replace('\u0C41\u0C56', '\u0C42').replace('\u200c','').replace('\u00a0',' ')
    return s

L2 = [fix(l.rstrip()) for l in open('danapage2.txt', encoding='utf-8').read().split('\n')]
L1 = [fix(l.rstrip()) for l in open('danapage.txt', encoding='utf-8').read().split('\n')]

# ---- intro sections from page2 (lines 128..165 in 1-based => idx 127..164)
intro = {}
secmap = [('కవి పరిచయం','పాఠం నేపథ్యం'),('పాఠం నేపథ్యం','పాఠ్యభాగ వివరాలు'),('పాఠ్యభాగ వివరాలు','ప్రవేశిక'),('ప్రవేశిక','పద్యాలు ప్రతిపదార్థ భావాలు')]
for i in range(120, 170):
    l = L2[i].strip()
    for h, e in secmap:
        if l == h:
            intro[h] = []
            j = i + 1
            while j < 170 and L2[j].strip() != e:
                t = L2[j].strip()
                if t: intro[h].append(t)
                j += 1

# ---- padyas
METER = {'మ.':'మత్తేభం','సీ.':'సీస','క.':'కంద','ఆ.':'ఆటవెలది','శా.':'శార్ధూలవిక్రీడితం','తే.':'తేటగీతి','ఉ.':'ఉత్పలమాల'}
def is_junk(l):
    return (not l) or l in METER or l in ('-->',) or l.startswith('views:') or l.startswith('Posted') or l.startswith('Tags') or l == 'ముఖ్యమైన పద్యాలు, ప్రతిపదార్థం' or l == 'రచయిత: జి. అంజాగౌడ్' or l.startswith('గమనిక')

cut2 = next(i for i, l in enumerate(L2) if l.strip() == 'గమనిక :')
L2p = L2[:cut2]
starts = [i for i, l in enumerate(L2p) if re.match(r'^\s*\d{1,2}వ పద్యం', l.strip())]
starts.append(None)
padyas = []
for k in range(len(starts) - 1):
    a, b = starts[k], starts[k + 1] if starts[k + 1] is not None else len(L2p)
    head = L2p[a].strip()
    num = int(re.match(r'^\s*(\d{1,2})వ పద్యం', head).group(1))
    tag = ''
    for t in ('కంఠస్థం చేయాల్సింది', 'నేర్చుకోవాల్సిన పద్యం', 'పరీక్షలో రాదగిన పద్యం'):
        if t in head: tag = t
    block = [l.strip() for l in L2p[a + 1:b] if not is_junk(l.strip())]
    meter = None
    if block and block[0] in METER:
        meter = METER[block[0]]; block = block[1:]
    parts, cur = [], {'mode':'mulam','mulam':[],'prati':[],'bhavam':[],'vachana':False}
    def close():
        global cur
        if cur['mulam'] or cur['prati'] or cur['bhavam']: parts.append(dict(cur))
        cur = {'mode':'mulam','mulam':[],'prati':[],'bhavam':[],'vachana':False}
    i = 0
    while i < len(block):
        l = block[i]
        if l in ('ప్రతిపదార్థం:', 'ప్రతిపదార్ధం', 'ప్రతిపదార్ధం:', 'ప్రతి పదార్థం'):
            close(); cur['mode'] = 'prati'; i += 1; continue
        if l == 'భావం:':
            close(); cur['mode'] = 'bhavam'; i += 1; continue
        if l == 'వచనం:':
            close(); cur['mode'] = 'mulam'; cur['vachana'] = True; i += 1; continue
        if cur['mode'] == 'prati':
            if i + 1 < len(block) and block[i + 1].startswith('='):
                cur['prati'].append([l, block[i + 1].lstrip('=').strip()]); i += 2; continue
            i += 1; continue
        cur[cur['mode']].append(l); i += 1
    close()
    # merge bhavam-only trailing parts and mulam-only vachana into units
    units = []
    for p in parts:
        if not p['mulam'] and not p['prati'] and p['bhavam'] and units:
            units[-1]['bhavam_extra'] = (units[-1].get('bhavam_extra') or []) + p['bhavam']
        elif p['mulam'] and not p['prati'] and not p['bhavam'] and p['vachana'] and units and not units[-1].get('vachana'):
            units[-1]['vachana_text'] = p['mulam']
        elif p['vachana'] and p['mulam'] and not p['prati'] and not p['bhavam'] and units:
            units[-1]['vachana_text'] = p['mulam']
        else:
            units.append(p)
    padyas.append({'num': num, 'tag': tag, 'meter': meter, 'units': units})

# ---- Q&A from page1 (Telangana): lines 143..165 (0-based 142..164)
qa = []
qas = L1[142:165]
cur = None
mode = None
for l in qas:
    t = l.strip()
    if not t: continue
    if t in ('ప్రశ్నలు -సమాధానాలు', 'ముఖ్యమైన పద్యాలు, ప్రతిపదార్థం', 'లఘు సమాధాన ప్రశ్నలు (3 మార్కులు)', '7 మార్కులు'):
        if cur: qa.append(cur); cur = None
        if t == '7 మార్కులు': cur = {'q': '7 మార్కుల ప్రశ్న', 'marks': '7 మార్కులు', 'ans': []}; mode = None
        else: mode = t
        continue
    m = re.match(r'^(\d)\.\s*(.*)', t)
    if m and cur is None or (m and cur and not cur.get('ans')):
        if cur: qa.append(cur)
        cur = {'q': m.group(2).strip(), 'ans': []}; continue
    if t == 'జ:':
        mode = 'ans'; continue
    if cur is not None:
        if mode == 'ans': cur['ans'].append(t)
    elif m and cur is None:
        pass
    elif cur:
        pass
if cur: qa.append(cur)

# ---- molika sections from page1 lines 193..245 (0-based 192..244)
mol = {}
mh = [('పాఠం లోని ముఖ్య అర్థాలు','పర్యాయ పదాలు'),('పర్యాయ పదాలు','నానార్థాలు'),('నానార్థాలు','వ్యుత్పత్యర్థాలు'),('వ్యుత్పత్యర్థాలు','ప్రకృతి -వికృతులు'),('ప్రకృతి -వికృతులు','సంధి పదాలు'),('సంధి పదాలు','ఛందస్సు'),('ఛందస్సు','భాషాంశాలు')]
i = 192
while i < 249:
    l = L1[i].strip()
    for h, e in mh:
        if l == h:
            arr = []; j = i + 1
            while j < 249 and L1[j].strip() != e:
                t = L1[j].strip()
                if t: arr.append(t)
                j += 1
            mol[h] = arr; i = j; break
    else:
        i += 1
# MCQs
mcq = []; cur = None
i = 249
while i < 446:
    t = L1[i].strip()
    i += 1
    if not t or t == 'భాషాంశాలు': continue
    if t == 'గమనిక :': break
    m = re.match(r'^(\d{1,2})\.\s*(.*)', t)
    if m:
        if cur: mcq.append(cur)
        cur = {'q': m.group(2).strip(), 'opts': [], 'a': ''}
        continue
    if cur is None: continue
    mo = re.match(r'^([A-D])\)\s*(.*)', t)
    if mo: cur['opts'].append(mo.group(1) + ') ' + mo.group(2).strip()); continue
    if t.startswith('జవాబు'): cur['a'] = t.replace('జవాబు:','').strip(); continue
    if cur['opts']: cur['opts'][-1] += ' ' + t
    else: cur['q'] += ' ' + t
if cur: mcq.append(cur)

json.dump({'intro': intro, 'padyas': padyas, 'qa': qa, 'mol': mol, 'mcq': mcq}, open('danasheelamu_data.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('intro keys:', list(intro.keys()))
for p in padyas:
    print('padya', p['num'], p['meter'], p['tag'], '| units', len(p['units']), '| mulam', sum(len(u['mulam']) for u in p['units']), '| prati', sum(len(u['prati']) for u in p['units']), '| bhav', sum(len(u['bhavam']) for u in p['units']))
print('qa:', len(qa), [q['q'][:28] for q in qa])
print('mol keys:', list(mol.keys()), {k: len(v) for k, v in mol.items()})
print('mcq:', len(mcq))
