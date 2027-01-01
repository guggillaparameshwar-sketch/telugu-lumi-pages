from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Noto Sans Telugu"
BODY = 7.5
HEAD = 7.6
POEM = 7.0
TITLE = 9.5
SB = 0.2
SA = 0.5

LSP = 7.9  # exact body line height in pt

def set_exact(p, pts):
    pPr = p._p.get_or_add_pPr()
    sp = pPr.find(qn('w:spacing'))
    if sp is None:
        sp = OxmlElement('w:spacing'); pPr.insert(0, sp)
    sp.set(qn('w:line'), str(int(pts*20)))
    sp.set(qn('w:lineRule'), 'exact')

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
sec.top_margin = Cm(0.3); sec.bottom_margin = Cm(0.2)
sec.left_margin = Cm(0.7); sec.right_margin = Cm(0.7)

normal = doc.styles['Normal']
normal.font.name = FONT
normal.font.size = Pt(BODY)
normal.paragraph_format.space_after = Pt(0)
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.line_spacing = 1.0

def set_font(run, name=FONT):
    run.font.name = name
    rPr = run._element.get_or_add_rPr()
    rf = rPr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rPr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), name)

def para(text="", bold=False, size=BODY, align=None, sb=0, sa=0, li=None, hang=None, ls=1.0, container=None):
    p = (container or doc).add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(sb); pf.space_after = Pt(sa)
    set_exact(p, LSP)
    if align: p.alignment = align
    if li is not None: pf.left_indent = Cm(li)
    if hang is not None: pf.first_line_indent = Cm(-hang)
    if text:
        r = p.add_run(text)
        r.bold = bold; r.font.size = Pt(size)
        set_font(r)
    return p

def heading(text, sb=SB, container=None):
    return para(text, bold=True, size=HEAD, sb=sb, sa=SA, container=container)

def cell_para(cell, text, first=False, size=BODY, container=None):
    p = cell.paragraphs[0] if first else cell.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(0)
    set_exact(p, 7.9)
    r = p.add_run(text)
    r.font.size = Pt(size)
    set_font(r)

def two_col(items):
    t = doc.add_table(rows=(len(items)+1)//2, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, item in enumerate(items):
        c = t.cell(i//2, i%2)
        cell_para(c, item, first=(i%2==0))
    tbl = t._tbl
    tblPr = tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for side, w in (('left', 28), ('right', 28), ('top', 0), ('bottom', 0)):
        e = OxmlElement('w:'+side)
        e.set(qn('w:w'), str(w)); e.set(qn('w:type'), 'dxa')
        mar.append(e)
    tblPr.append(mar)
    return t

def inline_items(items, sep="    ", container=None):
    para(sep.join(items), li=0.4, sa=1, container=container)

# ---------- Title ----------
pt_ = para("ఇంటర్ ద్వితీయ సంవత్సరం – TELUGU – CPT", bold=True, size=TITLE, align=WD_ALIGN_PARAGRAPH.CENTER, sa=1.5)
set_exact(pt_, 11.5)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(1)
set_exact(p, 8.2)
p.paragraph_format.tab_stops.add_tab_stop(Cm(18.4), WD_TAB_ALIGNMENT.RIGHT)
r1 = p.add_run("సమయం: 3 గం."); r1.bold = True; set_font(r1)
r2 = p.add_run("\tమార్కులు: 100"); r2.bold = True; set_font(r2)

pin_ = para("సూచనలు: 1. ప్రశ్నపత్రం ప్రకారం వరుసక్రమంలో సమాధానాలు రాయాలి.  2. ఒక్క మార్కు ప్రశ్నల జవాబులను కేటాయించిన ప్రశ్న క్రింద వరుస క్రమంలో రాయాలి.", sa=1)
set_exact(pin_, 8.2)

# ---------- I ----------
heading("I. ఈ క్రింది పద్యాలలో ఒక పద్యానికి ప్రతిపదార్థ తాత్పర్యాలు రాయండి. (1 × 8 = 8)")
padyam1 = [
"1. అద్దమువంటి నీజలము లందు స్వరూపము దిద్దుచున్న యా",
"నిద్దపు చందమామ యొడి నిద్దుర నొందగ కీచురాళ్ళతో",
"దద్దయు జోలబాడిన విధమ్మున, నూగు తరంగడోలికన్",
"ముద్దుగ నిద్రబుచ్చెదు ప్రపుల్లశరత్తుల మాతృమూర్తివై.",
]
padyam2 = [
"2. పట్టినరాయి శిల్పమయి, పాతిన బండలు శాసనమ్ములై,",
"కట్టిన దేవళమ్ముల వికాసము జాతికి జీవగఱ్ఱయై,",
"పుట్టువు సార్థతం బొరయ పొల్పుమిగిల్చిన శ్రీచళుక్య స",
"మ్రాట్టులు నీదు తీరమున రాచరికమ్ముల నోచి రెందరో.",
]
def poem_cell(cell, lines):
    p = cell.paragraphs[0]
    pf = p.paragraph_format
    pf.space_after = Pt(1)
    set_exact(p, 7.0)
    for i, line in enumerate(lines):
        r = p.add_run(line)
        r.font.size = Pt(POEM)
        set_font(r)
        if i < len(lines) - 1:
            r.add_break()

pt = doc.add_table(rows=1, cols=2)
pt.autofit = False
poem_cell(pt.cell(0, 0), padyam1)
poem_cell(pt.cell(0, 1), padyam2)
tblPr = pt._tbl.tblPr
mar = OxmlElement('w:tblCellMar')
for side, w in (('left', 28), ('right', 28), ('top', 0), ('bottom', 0)):
    e = OxmlElement('w:'+side)
    e.set(qn('w:w'), str(w)); e.set(qn('w:type'), 'dxa')
    mar.append(e)
tblPr.append(mar)

# ---------- II ----------
heading("II. క్రింది వానిలో ఒక ప్రశ్నకు 20 పంక్తులలో సమాధానం రాయండి. (1 × 6 = 6)")
para("1. 'దుందుభి' ప్రవాహ దృశ్యాలను వివరించండి.", li=0.4, sa=0.5)
para("2. 'ఆడపిల్లలంటెనే' పాఠ్యభాగం ద్వారా కవి అందించిన సందేశం తెలియజేయండి.", li=0.4)

heading("III. క్రింది వానిలో ఒక ప్రశ్నకు 20 పంక్తులలో సమాధానం రాయండి. (1 × 6 = 6)")
para("1. గోల్కొండ కోట ప్రత్యేకతలను వర్ణించండి.", li=0.4, sa=0.5)
para("2. 'సృజనాత్మకత' గురించి రచయిత అభిప్రాయం తెలుపండి.", li=0.4)

heading("IV. క్రింది వానిలో ఏవైనా రెండు ప్రశ్నలకు 15 పంక్తులలో సమాధానాలు రాయండి. (2 × 4 = 8)")
two_col([
"1. ముద్దు రామకృష్ణయ్యకు విదేశాల్లో ఉన్నత విద్యాభ్యాసం కోసం డబ్బు సమస్య ఎలా తీరింది?",
"2. ముద్దు రామకృష్ణయ్య సముద్ర ప్రయాణ అనుభవాలు వివరించండి.",
"3. ఇంగ్లండులో ముద్దు రామకృష్ణయ్య విద్యాభ్యాసం ఎలా ప్రారంభమయ్యింది?",
"4. ఇంగ్లండులో ముద్దు రామకృష్ణయ్య విద్యాభ్యాసం ఎలా సాగింది?",
])

heading("V. క్రింది వానిలో ఏవైనా రెండింటికి సందర్భసహిత వ్యాఖ్యలు రాయండి. (2 × 3 = 6)")
two_col([
"1. నీదు తీరమున రాచరికమ్ముల నోచిరెందరో.",
"2. ఎవరికుందే నీ పాట వినే తీరిక.",
"3. కట్న కానుకల పంటవయి నిండాలె.",
"4. కష్టాల కొలిమిలో ఇంకెంత కాలమేడుస్తవమ్మా.",
])

heading("VI. క్రింది వానిలో ఏవైనా రెండింటికి సందర్భసహిత వ్యాఖ్యలు రాయండి. (2 × 3 = 6)")
two_col([
"1. పాల ముంచినా నీట ముంచినా నీదే భారం.",
"2. వారి పాదాలపైన నెత్తిపెట్టి వారికి మొక్కితిని.",
"3. నా జాతికి నా వలన పాడుమాట రానివ్వను.",
"4. తన సజెషన్స్ ప్రేమతో ఇచ్చేవారు.",
])

heading("VII. క్రింది వానిలో ఏవైనా రెండింటికి సంగ్రహ సమాధానాలు రాయండి. (2 × 2 = 4)")
two_col([
"1. దుందుభితో కవులకున్న సంబంధాన్ని తెలుపండి.",
"2. కోకిల మార్గము, సంస్కారము ఎలాంటిది?",
"3. సమాజంలో స్త్రీలు ఎదుర్కొంటున్న వివక్షను తెలియజేయండి.",
"4. స్త్రీ త్యాగనిరతిని తెలియజేయండి.",
])

heading("VIII. క్రింది వానిలో ఏవైనా రెండింటికి సంగ్రహ సమాధానాలు రాయండి. (2 × 2 = 4)")
two_col([
"1. 'పురానపుల్' నిర్మించుటకు గల కారణాలు ఏవి?",
"2. భుజకీర్తులు, కిరీటాల తయారీ ఎలా జరిగేది?",
"3. చిందుల ఎల్లమ్మ ప్రదర్శనలు, పురస్కారాలు తెలుపండి.",
"4. సృజనాత్మకతకు ఉన్న పార్శ్వాలను వివరించండి.",
])

heading("IX. క్రింది ప్రశ్నలలో ఆరింటికి ఒక వాక్యంలో సమాధానం రాయండి. (6 × 1 = 6)")
two_col([
"1. దుందుభి అద్దాన్ని చూసి రూపము దిద్దుకొనేదెవరు?",
"5. 'నిసార్' జన్మస్థలం ఏది?",
"2. తొలి పంటగా దుందుభి ఏ ఫలాలనిస్తుంది?",
"6. 'ఆడపిల్లలంటెనే' పాఠ్యభాగం ఏ సంపుటిలోనిది?",
"3. కనపర్తికి ఉన్న బిరుదు ఏమిటి?",
"7. బ్రతుకు పండేది ఎప్పుడు?",
"4. కోకిలకు వేదిక ఏది?",
"8. ఆకు రాల్చినట్లు కష్టాలు మరిచేది ఎవరు?",
])

heading("X. క్రింది ప్రశ్నలలో ఆరింటికి ఒక వాక్యంలో సమాధానం రాయండి. (6 × 1 = 6)")
two_col([
"1. 'గోల్కొండ మధురస్మృతులు' పాఠం ఏ పుస్తకంలోనిది?",
"5. భుజకీర్తులు, కిరీటాలు ఏ కట్టెతో తయారు చేస్తారు?",
"2. 'డబుల్ డోల పద్ధతి'లో ఎవరి సమాధి నిర్మించారు?",
"6. భారతదేశపు 'మిస్సైల్ మ్యాన్' అని ఎవరికి పేరు?",
"3. భాగ్యనగర నిర్మాత ఎవరు?",
"7. 'సృజనాత్మకత' ఎక్కడి నుండి ప్రభవిస్తుంది?",
"4. ఎల్లమ్మ ఏ వయసులో రంగస్థలం ప్రవేశం చేసింది?",
"8. 'వింగ్స్ ఆఫ్ ఫైర్' పుస్తక రచయిత పేరు?",
])

para("XI. క్రింది వానిలో ఒక దానికి లక్షణాలు తెలిపి ఉదాహరణతో సమన్వయించండి. (1 × 6 = 6)    1. చంపకమాల    2. మత్తేభం    3. ఆటవెలది", bold=True, size=HEAD, sb=SB, sa=0.2)

heading("XII. క్రింది ప్రశ్నలలో ఆరింటికి ఒక వాక్యంలో సమాధానం రాయండి. (6 × 1 = 6)")
two_col([
"1. 'లఘువు' అనగా నేమి?",
"5. శార్దూలంలో వచ్చే గణాలు ఏవి?",
"2. 'ప్రాస' అనగా నేమి?",
"6. మత్తేభంలో ఎన్నవ అక్షరం యతిస్థానం?",
"3. ఉత్పలమాలలో ఎన్నవ అక్షరం యతిస్థానం?",
"7. కంద పద్యంలో ఆరవ గణంలో వచ్చే గణాలు ఏవి?",
"4. చంపకమాల పద్యంలో ప్రతి పాదానికీ ఎన్ని అక్షరాలు ఉంటాయి?",
"8. సూర్యగణాలు ఎన్ని?",
])

para("XIII. క్రింది వానిలో ఒక దానికి లక్షణాలు తెలిపి ఉదాహరణతో సమన్వయించండి. (1 × 6 = 6)    1. వృత్త్యనుప్రాస    2. ఉపమాలంకారం    3. అతిశయోక్తి అలంకారం", bold=True, size=HEAD, sb=SB, sa=0.2)

heading("XIV. క్రింది ప్రశ్నలలో ఆరింటికి ఒక వాక్యంలో సమాధానం రాయండి. (6 × 1 = 6)")
two_col([
"1. 'పాప సంహరుడు హరుడు' ఏ అలంకారం?",
"5. 'ఉత్ప్రేక్ష' అనగా అర్థం ఏమిటి?",
"2. ఒకే పదం ప్రతి పాదం అంత్యంలో వస్తే ఏ అలంకారం?",
"6. 'ఆ నగరమందలి మేడలు ఆకాశాన్ని అంటుచున్నవి' ఏ అలంకారం?",
"3. 'యమకం' అనగానేమి?",
"7. 'స్వభావోక్తి' అలంకారం అనగా నేమి?",
"4. 'ఉపమేయం' అనగా నేమి?",
"8. సామాన్య వాక్యాన్ని విశేష వాక్యంతో సమర్థించడం ఏ అలంకారం?",
])

heading("XV. ఈ క్రింది విషయాన్ని 1/3 వంతు సంక్షిప్తీకరించండి. (1 × 6 = 6)")
para("ప్రకృతిసిద్ధమైన పరిణామక్రమాన్ని చార్లెస్ డార్విన్ మనం విభిన్నంగా ఆలోచించేటట్టు చేశాడు. విద్యుచ్ఛక్తిని కనుగొని థామస్ ఆల్వా ఎడిసన్ సైన్స్ అండ్ టెక్నాలజీని మొత్తం మార్చేశాడు. అహింసా ఉద్యమాన్ని మహాత్మా గాంధీ ఉపయోగించి బ్రిటీషువారిని భారతదేశం నుండి పంపించేశాడు. ఇవన్నీ 20వ శతాబ్దపు సృజనాత్మక ఆలోచనల ఫలితాలు.", li=0.4, sa=0.5)

# ---------- XVI ----------
para("XVI. (అ) క్రింద పేర్కొన్న పదాల ఆధారంగా చేసుకుని సంభాషణను రాయండి. (1 × 5 = 5)", bold=True, size=HEAD, sb=SB, sa=SA)
para("ఆదాయ పత్రం జారీ కొరకు అధికారితో సంభాషణ. (ఆదాయపత్రం – దరఖాస్తు జతపరుచు – తహశీల్దార్ – ఉపకారవేతనం)", li=0.2, sa=0.5)
para("(ఆ) క్రింది ప్రశ్నలకు ఒక్క వాక్యంలో సమాధానాలు రాయండి. (5 × 1 = 5)", bold=True, size=HEAD, sb=0.5, sa=SA)
two_col([
"1. 'ఎప్పుడు' అన్నది ఏ భాషాభాగం?",
"4. 'రాముడు రావణుని సంహరించాడు' – 'సంహరించాడు' ఏ భాషాభాగం?",
"2. 'శ్రీజ మంచి తెలివి గల పిల్ల' – ఇందులో విశేషణం ఏమిటి?",
"5. 'సర్వనామం' అనగా నేమి?",
"3. 'వీడు అబద్ధాల కోరు' – 'వీడు' ఏ భాషాభాగం?",
])

doc.save("Inter_2nd_Year_Telugu_CPT_QP.docx")
print("saved")
