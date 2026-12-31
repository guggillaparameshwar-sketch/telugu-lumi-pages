# -*- coding: utf-8 -*-
import json, re, base64, io, copy
from PIL import Image

s = open('danasheelamu-lumi-v1.html', encoding='utf-8').read()

i0 = s.find('const DATA = ')
H = s.find('\nconst HERO = "', i0)
dstart = i0+len('const DATA = ')
dend = H
while s[dend-1] in ';\n \t': dend -= 1
old = json.loads(s[dstart:dend])
i1 = dend
new_secs = []
SRC = {'s3':('S3',"కవి పరిచయం & పాఠం సమాచారం"),'s13':('S13',"పాఠం సారాంశం - ఆడియో"),
 's4':('S4',"పాఠం భాగాలు & భావాలు"),'s1':('S1',"ప్రత్యేక & కీలక పదాలు"),
 's12':('S12',"చిన్న ప్రశ్నలు (3 మార్కులు)"),'s7':('S7',"పెద్ద ప్రశ్నలు (7 మార్కులు)"),
 's6':('S6',"సృజనాత్మక ప్రశ్నలు (7 మార్కులు)"),'s9':('S9',"పాఠం MCQలు - పూర్తి క్విజ్"),
 's2':('S2',"పదం - అర్థం జతపరచండి"),'s10':('S10',"నానార్థాలు"),
 's8':('S8',"వ్యుత్పత్యర్థాలు"),'s11':('S11',"పాఠం అవగాహన - క్విజ్"),
 's5':('S5',"భాషాంశాలు - ఇంటరాక్టివ్")}
import lesson2_data as D
for sec in old['secs']:
    sec = copy.deepcopy(sec)
    key, name = SRC[sec['id']]
    sec['name'] = name
    if sec['kind'] == 'match':
        sec['pairs'] = getattr(D, key)
    else:
        sec['items'] = getattr(D, key)
    if sec['id'] == 's4': sec['lumi'] = "పాఠభాగ కార్డులు + స్పీకర్"
    if sec['id'] == 's2': sec['q'] = "కుడి వైపు జతపరచి ఆడుకోండి"
    new_secs.append(sec)

nd = dict(old)
nd['title'] = D.TITLE; nd['sub'] = D.SUB; nd['intro'] = D.INTRO; nd['secs'] = new_secs
data = json.dumps(nd, ensure_ascii=False, separators=(',',':'))
s = s[:i0+len('const DATA = ')] + data + s[i1:]

# HERO + ARJ base64
img = Image.open('lesson2-hero.png').convert('RGB')
w = 880; h = int(img.height*w/img.width)
img = img.resize((w,h), Image.LANCZOS)
buf = io.BytesIO(); img.save(buf, 'JPEG', quality=62, optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
newimg = 'data:image/jpeg;base64,' + b64
h0 = s.find('const HERO = "') + len('const HERO = "')
j0 = s.find('", ARJ = "', h0); s = s[:h0] + newimg + s[j0:]
a0 = s.find('ARJ = "') + len('ARJ = "')
a1 = s.find('"', a0); s = s[:a0] + newimg + s[a1:]

rep = [("దానశీలము — ఇంటరాక్టివ్ పాఠం","ఎవరి భాష వాళ్లకు వినసొంపు — ఇంటరాక్టివ్ పాఠం"),
 ('alt="దానశీలము"','alt="ఎవరి భాష వాళ్లకు వినసొంపు"'),
 ("1. దానశీలము - ఇంటరాక్టివ్","2. ఎవరి భాష వాళ్లకు వినసొంపు - ఇంటరాక్టివ్"),
 ("1. దానశీలము - 10వ తరగతి","2. ఎవరి భాష వాళ్లకు వినసొంపు - 10వ తరగతి")]
for a,b in rep: s = s.replace(a,b)

open('lesson2-lumi-v1.html','w',encoding='utf-8').write(s)
import sys
tail = s[i1:]
print('written', len(s))
for k,(v,_) in SRC.items(): print(k, v, len(getattr(D,v)))
# sanity: old lesson-1 words only inside DATA? check outside data span
before = s[:i0]; after = s[i1:]
for word in ['దానశీలము','బలి','వామన','పోతన']:
    print(word, 'outside-DATA:', before.count(word)+after.count(word))
