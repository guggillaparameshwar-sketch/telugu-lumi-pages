# -*- coding: utf-8 -*-
import json
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

d = json.load(open('danasheelamu_data.json', encoding='utf-8'))

PURPLE = RGBColor(0x6B, 0x2D, 0x87)
GREEN = RGBColor(0x1B, 0x7A, 0x43)

doc = Document()
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)

t = doc.add_heading('దానశీలము', level=0)
for r in t.runs: r.font.color.rgb = PURPLE
st = doc.add_paragraph('10వ తరగతి తెలుగు – మొదటి పాఠం · కవి: బమ్మెర పోతన (శ్రీమద్భాగవతం, అష్టమ స్కంధం – వామన చరిత్ర)\n2026-27 పాఠ్యపుస్తకం పేజీల 2–12 ఆధారంగా')
st.alignment = WD_ALIGN_PARAGRAPH.CENTER

h = doc.add_heading('కవి పరిచయం', level=1)
for r in h.runs: r.font.color.rgb = GREEN
intro_intro = [
 'పోతన 15వ శతాబ్దానికి చెందినవాడు.',
 'వరంగల్ జిల్లా బమ్మెర గ్రామంలో జన్మించాడు.',
 'తల్లిదండ్రులు – లక్కమాంబ, కేసన.',
 'భాగవత పురాణాన్ని రాసి శ్రీరామచంద్రుడికి అంకితం ఇచ్చాడు.',
 'రచనలను రాజులకు అంకితం ఇవ్వలేదు; భగవంతుడికే ఇవ్వాలని సంకల్పించిన కవి.',
 'ప్రహ్లాద చరిత్ర, గజేంద్రమోక్షం, రుక్మిణీ కల్యాణం – ఘట్టాల్లోని పద్యాలు ప్రతి తెలుగువాడికి వస్తాయి.',
 'ఇతర రచనలు: వీరభద్ర విజయం, భోగినీ దండకం, నారాయణ శతకం.',
 "'సహజ పండితుడు'గా ప్రసిద్ధి; భక్తిరస ప్రధానం, పండిత పామర జనరంజకం.",
]
for b in intro_intro:
    doc.add_paragraph(b, style='List Bullet')

h = doc.add_heading('పాఠం నేపథ్యం', level=1)
for r in h.runs: r.font.color.rgb = GREEN
bg = [
 'ప్రహ్లాదుడి కుమారుడు విరోచనుడు; విరోచనుడి కుమారుడు బలిచక్రవర్తి.',
 'బలిచక్రవర్తి తన శక్తి సామర్థ్యాలతో స్వర్గలోకాన్ని ఆక్రమిస్తాడు.',
 'స్వర్గలోక దేవతలు బలి పరిపాలనలో వివక్షకు గురవుతారు; విషయాన్ని మహావిష్ణువుతో చెబుతారు.',
 'మహావిష్ణువు వామనుడిగా జన్మించి దేవతల కష్టాలు తీరుస్తానన్నాడు.',
 'వామనుడు నర్మదానదీ తీరంలో యాగం చేస్తున్న బలి చక్రవర్తిని మూడు అడుగుల నేల కావాలని అడుగుతాడు.',
 'బలి మూడు అడుగుల నేలను ఇస్తానని మాట ఇచ్చాడు.',
 'రాక్షస గురువైన శుక్రాచార్యుడు వామనుడి మాటల్లో మోసం ఉందని గ్రహించి దానం ఇవ్వవద్దని వారించాడు.',
 'ఇచ్చిన మాటకు కట్టుబడే తత్త్వాన్ని, దానం గొప్పదనాన్ని తెలియజేయడమే పాఠం ఉద్దేశం.',
]
for b in bg:
    doc.add_paragraph(b, style='List Bullet')

h = doc.add_heading('పాఠ్యభాగ వివరాలు', level=1)
for r in h.runs: r.font.color.rgb = GREEN
for l in d['intro'].get('పాఠ్యభాగ వివరాలు', []):
    doc.add_paragraph(l, style='List Bullet')

h = doc.add_heading('ప్రవేశిక', level=1)
for r in h.runs: r.font.color.rgb = GREEN
for l in d['intro'].get('ప్రవేశిక', []):
    doc.add_paragraph(l)

doc.add_heading('పద్యాలు – ప్రతిపదార్థం, భావాలు', level=1)
for p in d['padyas']:
    head = f"{p['num']}వ పద్యం"
    if p.get('tag'): head += f" ({p['tag']})"
    h = doc.add_heading(head, level=2)
    for r in h.runs: r.font.color.rgb = PURPLE
    if p.get('meter'):
        mp = doc.add_paragraph('పద్యపాదం: ' + p['meter'])
        for r in mp.runs: r.font.italic = True
    for u in p['units']:
        for m in u['mulam']:
            para = doc.add_paragraph(m)
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in para.runs: r.font.bold = True
        if u['prati']:
            doc.add_paragraph('ప్రతిపదార్థం:', style='List Bullet')
            for w, mean in u['prati']:
                doc.add_paragraph(f"{w} = {mean}", style='List Bullet 2')
        if u['bhavam']:
            doc.add_paragraph('భావం:', style='List Bullet')
            for b in u['bhavam']:
                doc.add_paragraph(b)
        if u.get('vachana_text'):
            doc.add_paragraph('వచనం:', style='List Bullet')
            for v in u['vachana_text']:
                doc.add_paragraph(v)
        if u.get('bhavam_extra'):
            for b in u['bhavam_extra']:
                doc.add_paragraph(b)

h = doc.add_heading('ప్రశ్నలు – సమాధానాలు', level=1)
for r in h.runs: r.font.color.rgb = GREEN
for q in d['qa']:
    doc.add_paragraph(q['q'], style='List Number')
    for a in q['ans']:
        doc.add_paragraph(a)

doc.add_heading('మౌలిక సమాచారం', level=1)
for r in doc.paragraphs[-1].runs: r.font.color.rgb = GREEN
mol_titles = ['పాఠం లోని ముఖ్య అర్థాలు','పర్యాయ పదాలు','నానార్థాలు','వ్యుత్పత్యర్థాలు','ప్రకృతి -వికృతులు','సంధి పదాలు','ఛందస్సు']
for k in mol_titles:
    if k in d['mol']:
        h = doc.add_heading(k, level=2)
        for r in h.runs: r.font.color.rgb = GREEN
        for item in d['mol'][k]:
            doc.add_paragraph(item, style='List Bullet')

doc.add_heading('భాషాంశాలు – MCQ లు', level=1)
for r in doc.paragraphs[-1].runs: r.font.color.rgb = GREEN
for i, m in enumerate(d['mcq'], 1):
    doc.add_paragraph(f"{i}. {m['q']}")
    for o in m['opts']:
        doc.add_paragraph(o, style='List Bullet 2')
    doc.add_paragraph(f"జవాబు: {m['a']}")

doc.save('దానశీలము - 10వ తరగతి తెలుగు 1వ పాఠం.docx')
print('saved')
