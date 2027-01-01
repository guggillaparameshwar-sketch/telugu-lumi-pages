# -*- coding: utf-8 -*-
import json, copy, base64, io
from PIL import Image
sec={}
sec.update(json.load(open('kotha_final_data.json',encoding='utf-8'))['sec'])
for f in ['kotha_p2.json','kotha_p3.json','kotha_p4.json']:
    sec.update(json.load(open(f,encoding='utf-8')))
h=open('danasheelamu-lumi-v1.html',encoding='utf-8').read()
st=h.index('const DATA =');depth=0;end=None
for i in range(st+13,len(h)):
    c=h[i]
    if c=='{':depth+=1
    elif c=='}':
        depth-=1
        if depth==0:end=i+1;break
base=json.loads(h[st+13:end])
D=copy.deepcopy(base)
img=Image.open('kotha_hero.jpg').convert('RGB')
if img.width>1600:
    r=1600/img.width;img=img.resize((1600,int(img.height*r)),Image.LANCZOS)
b=io.BytesIO();img.save(b,'JPEG',quality=80)
hero64=base64.b64encode(b.getvalue()).decode()
D['title']='కొత్తబాట'
D['sub']='10వ తరగతి తెలుగు • పాఠం 4'
D['intro']=('అక్కాతమ్ముళ్ళు తమ ఊరికి ప్రయాణమవుతూ వచ్చేవారు. ఎద్దుల బండిలో ఆ ప్రయాణం సాగుతూండగా ఊరిలో రాజేసిన మార్పులను తమ్ముడు చెవివారిచ్చి వినిపించాడు. '
'ఈ మధ్య కాలంలో ఊళ్లో చాలా మార్పులు చోటు చేసుకున్నాయి. ఎంత బాగా బతికినా ఇంకా మెరుగైన ఆసరాలు తోడవ్వాలని, మంది భుజాలెక్కి నడవకుండా తన కాళ్ల మీద తాను నడవాలని కథ ముఖ్య సందేశం. వెనుకబాటుతనాన్ని అధిగమించి సాధించిన విజయాలే ఈ కథా వస్తువు.')
byid={e.get('id'):e for e in D['secs']}
for k,v in sec.items():
    e=byid[k];e['name']=v['name']
    if 'q' in v:e['q']=v['q']
    e['items']=v['items']
out=h[:st]+'const DATA = '+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[end:]
swaps=[('దానశీలము — ఇంటరాక్టివ్ పాఠం','కొత్తబాట — ఇంటరాక్టివ్ పాఠం'),
('1. దానశీలము - 10వ తరగతి (పాఠం ఇంటరాక్టివ్ విధానం)','4. కొత్తబాట - 10వ తరగతి (పాఠం ఇంటరాక్టివ్ విధానం)'),
('1. దానశీలము - ఇంటరాక్టివ్','4. కొత్తబాట - ఇంటరాక్టివ్'),
('దానశీలము','కొత్తబాట'),('పాఠం 1','పాఠం 4')]
for a,bb in swaps:out=out.replace(a,bb)
open('kothalumi.html','w',encoding='utf-8').write(out)
o=open('kothalumi.html',encoding='utf-8').read()
st2=o.index('const DATA =');depth=0;en=None
for i in range(st2+13,len(o)):
    c=o[i]
    if c=='{':depth+=1
    elif c=='}':
        depth-=1
        if depth==0:en=i+1;break
D2=json.loads(o[st2+13:en])
print('title:',D2['title'],'| sub:',D2['sub'],'| intro len:',len(D2['intro']))
for e in D2['secs']:
    print(e['id'], e['name'][:30], len(e['items']))
print('dana leftover:',o.count('దానశీలము'),'| పాఠం 1 leftover:',o.count('పాఠం 1'))
print('bytes:',len(o))
