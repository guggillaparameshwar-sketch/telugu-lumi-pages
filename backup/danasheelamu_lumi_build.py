# -*- coding: utf-8 -*-
import json, base64, re, random

d = json.load(open('danasheelamu_data.json', encoding='utf-8'))
random.seed(7)

def b64(p):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

HERO = b64('hero.jpg')
ARJ = b64('potana.jpg')

secs = []

# s1: MCQ 0-9
def clean_opt(o):
    c = o.replace('\u200b', '')
    mm = re.search(r'జవాబు\s*:\s*([A-D])', c)
    letter = mm.group(1) if mm else ''
    if mm:
        c = c[:mm.start()]
    c = re.sub(r'^[A-D]\)\s*', '', c).strip()
    return c, letter

def mcq_item(m):
    opts, letters = [], []
    for o in m['opts']:
        c, letter = clean_opt(o)
        opts.append(c)
        if letter:
            letters.append(letter)
    ans = (m.get('a') or '').strip() or (letters[0] if letters else '')
    if not ans:
        return None
    ai = ord(ans[0]) - 65
    if ai < 0 or ai >= len(opts):
        return None
    correct = opts[ai]
    others = [o for i, o in enumerate(opts) if i != ai]
    random.shuffle(others)
    return {'w': m['q'], 'm': correct, 'o': [correct] + others}

secs.append({'id': 's1', 'icon': '🔤', 'name': 'ముఖ్యమైన పదాలు', 'kind': 'quiz',
             'lumi': 'Flashcards / Quiz', 'q': 'పదానికి సరైన అర్థం ఎన్నుకోండి',
             'items': [x for x in map(mcq_item, d['mcq'][0:10]) if x]})

# s2: match - పర్యాయ + ప్రకృతి-వికృతి
pairs = []
for it in d['mol']['పర్యాయ పదాలు']:
    w, ms = it.split(' = ', 1)
    first = ms.split(',')[0].strip().rstrip(',')
    if first:
        pairs.append([w, first])
for it in d['mol']['ప్రకృతి -వికృతులు']:
    a, b = re.split(r'\s*-\s*', it, 1)
    pairs.append([a.strip(), b.strip()])
secs.append({'id': 's2', 'icon': '🧩', 'name': 'పర్యాయ పదాలు & ప్రకృతి–వికృతులు', 'kind': 'match',
             'lumi': 'Memory / Matching', 'q': 'కుడి వైపు జతపరచి ఆడుకోండి', 'pairs': pairs})

# s3: qa - కవి పరిచయం & పాఠం సమాచారం
bg = ('ప్రహ్లాదుడి కుమారుడు విరోచనుడు; విరోచనుడి కుమారుడు బలిచక్రవర్తి. '
      'బలిచక్రవర్తి తన శక్తి సామర్థ్యాలతో స్వర్గలోకాన్ని ఆక్రమించాడు. '
      'స్వర్గలోక దేవతలు బలి పరిపాలనలో వివక్షకు గురై విషయాన్ని మహావిష్ణువుతో చెప్పారు. '
      'మహావిష్ణువు వామనుడిగా జన్మించి దేవతల కష్టాలు తీరుస్తానన్నాడు. '
      'వామనుడు నర్మదానదీ తీరంలో యాగం చేస్తున్న బలి చక్రవర్తిని మూడు అడుగుల నేల కావాలని అడిగాడు; '
      'బలి మూడు అడుగుల నేలను ఇస్తానని మాట ఇచ్చాడు. '
      'రాక్షస గురువైన శుక్రాచార్యుడు వామనుడి మాటల్లో మోసం ఉందని గ్రహించి దానం ఇవ్వవద్దని వారించాడు. '
      'ఇచ్చిన మాటకు కట్టుబడే తత్త్వాన్ని, దానం గొప్పదనాన్ని తెలియజేయడమే పాఠం ఉద్దేశం.')
secs.append({'id': 's3', 'icon': '📚', 'name': 'కవి పరిచయం & పాఠం సమాచారం', 'kind': 'qa',
             'lumi': 'సమాచార కార్డులు + స్పీకర్', 'q': 'కార్డును టాప్ చేస్తే వివరాలు కనిపిస్తాయి',
             'items': [
                 {'q': 'దానశీలము పాఠ్యభాగ కవి గురించి రాయండి.', 'a': d['qa'][0]['ans'][0]},
                 {'q': 'పాఠ్యభాగ వివరాలు – పురాణ ప్రక్రియ', 'a': ' '.join(d['intro']['పాఠ్యభాగ వివరాలు'])},
                 {'q': 'పాఠం నేపథ్యం – బలి చక్రవర్తి కథ', 'a': bg},
             ]})

# s4: qa - పద్యాలు మూలం + భావం (12)
items = []
for p in d['padyas']:
    mulam = []
    for u in p['units']:
        mulam += u['mulam']
    bh = []
    for u in p['units']:
        bh += u.get('bhavam_extra') or u.get('bhavam') or []
    q = f"{p['num']}వ పద్యం"
    if p.get('tag'):
        q += f" ({p['tag']})"
    q += ': ' + ' '.join(mulam)
    items.append({'q': q, 'a': ' '.join(bh)})
secs.append({'id': 's4', 'icon': '📖', 'name': 'పద్యాలు – మూలం & భావం', 'kind': 'qa',
             'lumi': 'పద్య కార్డులు + స్పీకర్', 'q': 'పద్యం టాప్ చేస్తే భావం కనిపిస్తుంది', 'items': items})

# s5: MCQ 10-19
secs.append({'id': 's5', 'icon': '📝', 'name': 'భాషాంశాలు – క్విజ్ 2', 'kind': 'quiz',
             'lumi': 'Flashcards / Quiz', 'q': 'సరైన జవాబు ఎన్నుకోండి',
             'items': [x for x in map(mcq_item, d['mcq'][10:20]) if x]})

# s6: dialog - సృజనాత్మక ప్రశ్నలు
secs.append({'id': 's6', 'icon': '💡', 'name': 'సృజనాత్మక ప్రశ్నలు (7 మార్కులు)', 'kind': 'dialog',
             'lumi': 'సూచనలతో రచన ప్రశ్నలు', 'q': 'సూచన చూసి మీ మాటల్లో రాయండి',
             'items': [
                 {'q': 'బలి చక్రవర్తి వ్యక్తిత్వాన్ని దానశీలము పాఠం ఆధారంగా రాయండి.',
                  'a': 'సూచన: మూడు అడుగుల నేల దానం చేయడంలో సంకోచం లేకపోవడం, ఇచ్చిన మాటకు ఎంత కష్టమొచ్చినా కట్టుబడి ఉండడం, గురువైన శుక్రాచార్యుడు వారించినా వినకపోవడం - ఇవి రాసి, దానశీలానికి బలి ఉదాహరణ అని ముగించండి.'},
                 {'q': 'దానం గొప్పదనాన్ని ఈ పాఠం ఎలా చెబుతోంది? రాయండి.',
                  'a': 'సూచన: "దానము గీనము వలదు" అనే వాక్యాన్ని, ఇచ్చిన మాట తప్పని బలి ప్రవర్తనను ఉదహరించి - దానం చేసేవాడు గొప్పవాడు, అడిగేవాడిని అడ్డుకోవడం సరికాదు అనే తత్త్వాన్ని రాయండి.'},
                 {'q': 'వామనుడి మూడు అడుగుల విశిష్టత ఏమిటి? రాయండి.',
                  'a': 'సూచన: చిన్న రూపంలో వచ్చిన వామనుడు త్రివిక్రమ రూపంలో మూడు లోకాలను కొలిచాడు అని; "కుబ్జుండు విశ్వంభరుండు" మాటల్లోని ఆంతర్యాన్ని పాఠం ఆధారంగా రాయండి.'},
             ]})

# s7: MCQ rest (skip malformed/UUU rows)
rest = [m for i, m in enumerate(d['mcq'])
        if i >= 20 and not ('UUU' in m['q'] or 'A)' in m['q'] or len(m['opts']) < 3)]
rest_items = [x for x in map(mcq_item, rest) if x]
secs.append({'id': 's7', 'icon': '🧠', 'name': 'భాషాంశాలు – క్విజ్ 3', 'kind': 'quiz',
             'lumi': 'Flashcards / Quiz', 'q': 'సరైన జవాబు ఎన్నుకోండి',
             'items': rest_items})

# s8: quiz - వ్యుత్పత్యర్థాలు
vy = []
vs = []
for it in d['mol']['వ్యుత్పత్యర్థాలు']:
    w, rest = it.split(' = ', 1)
    vs.append((w.strip(), ' '.join(rest.split())))
for i, (w, m) in enumerate(vs):
    others = [mm for j, (ww, mm) in enumerate(vs) if j != i]
    random.shuffle(others)
    vy.append({'w': w + ' – వ్యుత్పత్యర్థం?', 'm': m, 'o': [m] + [x[1] for x in others[:3]]})
secs.append({'id': 's8', 'icon': '🪔', 'name': 'వ్యుత్పత్యర్థాలు', 'kind': 'quiz',
             'lumi': 'Flashcards / Quiz', 'q': 'పదానికి సరైన వ్యుత్పత్యర్థం ఎన్నుకోండి', 'items': vy})

# s9: match - సంధి పదాలు
sp = []
for it in d['mol']['సంధి పదాలు'][:6]:
    body = re.sub(r'^\d+\.\s*', '', it)
    parts = body.split(' - ')
    word = parts[0].strip()
    right = ' '.join(p.strip() for p in parts[1:])
    right = right.replace('(', '(').replace('- (', '(')
    sp.append([word, right])
secs.append({'id': 's9', 'icon': '🔗', 'name': 'సంధి పదాలు', 'kind': 'match',
             'lumi': 'Memory / Matching', 'q': 'సంధి పదాన్ని దాని విడదీసిన రూపంతో జతపరచండి', 'pairs': sp})

# s10: quiz - నానార్థాలు
nn = []
nana = []
for it in d['mol']['నానార్థాలు']:
    w, ms = it.split(' = ', 1)
    nana.append((w.strip(), ' '.join(x.strip() for x in ms.split(','))))
wrong_sets = [['వంశం, నది, పుస్తకం', 'జాతి, గుర్రం, ఇల్లు', 'వంశం, దొంగ, ఇల్లు'],
              ['విష్ణువు, గుర్రం, పులి', 'ఇంద్రుడు, నది, సింహం', 'దొంగ, చోటు, సింహం'],
              ['చోటు, పొలం, గుర్రం', 'పుణ్య స్థానం, నది, ఇల్లు', 'భూమి, వంశం, దొంగ']]
for i, (w, m) in enumerate(nana):
    nn.append({'w': w + ' — ఈ జత నానార్థాలు అవుతుందా?', 'm': m, 'o': [m] + wrong_sets[i][:3]})
secs.append({'id': 's10', 'icon': '❓', 'name': 'నానార్థాలు', 'kind': 'quiz',
             'lumi': 'Flashcards / Quiz', 'q': 'సరైన నానార్థాల జత ఎన్నుకోండి', 'items': nn})

# s11: quiz - త్వరిత క్విజ్ (పాఠం గుర్తుకు)
secs.append({'id': 's11', 'icon': '⭐', 'name': 'పాఠం గుర్తుకు – త్వరిత క్విజ్', 'kind': 'quiz',
             'lumi': 'Flashcards / Quiz', 'q': 'పాఠం నుంచి సరైన జవాబు ఎన్నుకోండి',
             'items': [
                 {'w': 'దానశీలము పాఠ్యభాగం ఏ ప్రక్రియకు చెందింది?', 'm': 'పురాణం', 'o': ['పురాణం', 'శతకం', 'దండకం']},
                 {'w': 'పోతన తన భాగవతాన్ని ఎవరికి అంకితం ఇచ్చాడు?', 'm': 'శ్రీరామచంద్రుడికి', 'o': ['శ్రీకృష్ణుడికి', 'శ్రీరామచంద్రుడికి', 'బలి చక్రవర్తికి']},
                 {'w': 'పోతన తల్లిదండ్రులు ఎవరు?', 'm': 'లక్కమాంబ, కేసన', 'o': ['లక్కమాంబ, కేసన', 'సీతమ్మ, కేసన', 'కామాంబ, కేశన']},
                 {'w': 'బలి చక్రవర్తి వామనుడికి ఏమి దానం చేస్తానన్నాడు?', 'm': 'మూడు అడుగుల నేల', 'o': ['మూడు అడుగుల నేల', 'మూడు గ్రామాలు', 'మూడు కోట్ల ధనం']},
                 {'w': 'ప్రహ్లాదుడి కుమారుడు, బలి చక్రవర్తి తండ్రి ఎవరు?', 'm': 'విరోచనుడు', 'o': ['విరోచనుడు', 'విరాటుడు', 'విభీషణుడు']},
                 {'w': 'బలి చక్రవర్తి భార్య పేరు ఏమిటి?', 'm': 'వింధ్యావళి', 'o': ['వింధ్యావళి', 'విశాలాక్షి', 'వసుంధర']},
             ]})

# s12: qa - ప్రశ్నలు సమాధానాలు (మూడు మార్కులు + 7 మార్కులు)
qa_items = [{'q': d['qa'][0]['q'], 'a': d['qa'][0]['ans'][0]}]
cur = None
buf = []
def flush(cur, buf):
    if cur:
        qa_items.append({'q': cur, 'a': ' '.join(buf).strip()})
for a in d['qa'][0]['ans'][1:]:
    if re.match(r'^\d+\.\s', a):
        flush(cur, buf)
        cur = a
        buf = []
    else:
        buf.append(a)
flush(cur, buf)
for i in (1, 2):
    row = d['qa'][i]
    if row['ans']:
        qa_items.append({'q': row['q'], 'a': ' '.join(row['ans'])})
secs.append({'id': 's12', 'icon': '✍️', 'name': 'ప్రశ్నలు – సమాధానాలు', 'kind': 'qa',
             'lumi': 'ప్రశ్నోత్తర కార్డులు + స్పీకర్', 'q': 'ప్రశ్న టాప్ చేస్తే సమాధానం కనిపిస్తుంది', 'items': qa_items})

data = {
    'title': 'దానశీలము',
    'sub': '10వ తరగతి తెలుగు • పాఠం 1',
    'intro': ' '.join(d['intro']['ప్రవేశిక']),
    'secs': secs,
}

s = open('dharma-delivered.html', encoding='utf-8').read()
i = s.find('const DATA = ')
j = s.find('};', i)
head, tail = s[:i], s[j+2:]

newdata = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
tail = tail.replace('HERO = "data:image/jpeg;base64,', 'HERO = "' + HERO + '"/*OLD*/', 1)
tail = tail.replace('ARJ = "data:image/jpeg;base64,', 'ARJ = "' + ARJ + '"/*OLD*/', 1)
# strip old base64 payloads between markers
def strip_old(m):
    return m.group(1)
tail = re.sub(r'/\*OLD\*/[^"]*"', '', tail)
tail = tail.replace('alt="ధర్మార్జునులు"', 'alt="దానశీలము"')
tail = tail.replace('alt="అర్జునుడు"', 'alt="పోతన"')
tail = tail.replace('<h1>ధర్మార్జునులు</h1>', '<h1>దానశీలము</h1>')
head = head.replace('ధర్మార్జునులు', 'దానశీలము')
tail = tail.replace('ధర్మార్జునులు', 'దానశీలము')
# delivered template home texts (9th -> 10th class, dana-sheelamu)
tail = tail.replace('<h1>9వ తరగతి - తెలుగు పాఠాలు</h1>', '<h1>10వ తరగతి - తెలుగు పాఠాలు</h1>')
tail = tail.replace('దానశీలము - 9వ తరగతి', 'దానశీలము - 10వ తరగతి')
# folder card item list: our own 12 sections
fitems = ''.join('<li>' + x['name'] + '</li>' for x in secs)
tail = re.sub(r'<ol class="fitems">.*?</ol>', lambda m: '<ol class="fitems">' + fitems + '</ol>', tail, count=1, flags=re.S)
# FIX: quiz/match sections only render when a 'show' event fires on the section;
# switchScreen never dispatched it, so quiz/match screens opened empty. Dispatch
# it on open (qa sections already render statically; their sPop listener is redundant
# because switchScreen plays sPop itself).
tail = tail.replace("if(el)el.classList.add('on'); if(id!=='results')sPop();",
                    "if(el){el.classList.add('on'); if(id!=='results')el.dispatchEvent(new Event('show'));} if(id!=='results')sPop();")
tail = tail.replace("sc.addEventListener('show',()=>sPop());", "")

# footer credit (delivered template already has its own #creditbar; inject only if missing)
credit_css = ('#focredit{position:fixed;left:0;right:0;bottom:0;height:24px;overflow:hidden;'
              'background:rgba(240,231,248,.95);border-top:1px solid #d9c4ec;z-index:90;}'
              '#focredit span{display:inline-block;white-space:nowrap;color:#6B2D87;'
              'font-size:13px;font-weight:600;line-height:24px;padding-left:100%;'
              'animation:fomove 22s linear infinite;}'
              '@keyframes fomove{0%{transform:translateX(0)}100%{transform:translateX(-100%)}}'
              'body{padding-bottom:24px;}')
credit_html = '<div id="focredit"><span>డిజైన్: పరమేశ్వరాచార్య గుగ్గిళ్ళ, PGT - తెలుగు &nbsp;&nbsp;•&nbsp;&nbsp; దానశీలము – 10వ తరగతి తెలుగు, పాఠం 1</span></div>'
if '#creditbar' not in head and '#creditbar' not in tail:
    if '</style>' in head:
        head = head.replace('</style>', credit_css + '</style>', 1)
    if '</body>' in tail:
        tail = tail.replace('</body>', credit_html + '</body>', 1)

# Param Sir Dec 21: remove the folder icon, bigger bold dark list items
extra_css = ('#folderBtn .tab{display:none!important}'
             '.folder .tx ol.fitems{columns:2;column-gap:30px;margin-top:8px}'
             '.folder .tx ol.fitems li{font-size:20px;line-height:1.5;font-weight:800;color:#111}'
             '@media(max-width:760px){.folder .tx ol.fitems{columns:1;margin-top:4px}'
             '.folder .tx ol.fitems li{font-size:16.5px;line-height:1.5}}')
head = head.replace('</head>', '<style>' + extra_css + '</style></head>', 1)

out = head + 'const DATA = ' + newdata + ';' + tail
open('danasheelamu-lumi-v1.html', 'w', encoding='utf-8').write(out)
print('written', len(out))
print('old base64 leftovers:', tail.count('data:image/jpeg;base64,/9j'))
print('sections:', [(x['id'], x['kind'], len(x.get('items', x.get('pairs', [])))) for x in secs])
