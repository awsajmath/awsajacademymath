"""One class file per grade (Ana, 28 Dec 2026: "A: one file per class"): class list, scores for both pathways, standards, summary.
Blank workbooks the teacher keeps: no student data on the site or in this repository.
  python3 lessons/_kit/tracker/build_class.py G3 [out folder]   -> class-tracker-g3.xlsx   (all = every file)
IV = one file for classes that use only Intervention (Ana, 28 Dec 2026): every strand and step, PK4 to Grade 5, no grade level tab.
Every quiz and assessment, and its points, is read from the files the Assessments page uses. Notes: handoff/skills-tracker/STATUS.md."""
import collections, json, os, re, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows as R
from build_xlsx import std_link
from render_pdf import COL, OUT

T0 = f'{R.R}/lessons/tests/'
J = lambda p: json.load(open(p))
N = 30                                   # students in a file
PACE = ['standard', 'priority', 'essential']
GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GN = {'PK': 'PK4', 'K': 'Kindergarten', **{f'G{i}': f'Grade {i}' for i in range(1, 6)}}
DCOL = {'CC': 'F6C96A', 'OA': 'F2A99F', 'NBT': 'B9D2AE', 'NF': 'DDB9D6', 'MD': 'AFC4E0', 'G': 'C4BCE6'}
IV = 'IV'; NAME = {**GN, IV: 'Intervention'}
upto = lambda g: GR if g == IV else GR[:GR.index(g) + 1]
GROUPS = [('Group 1', '7A9AC2'), ('Group 2', '9AB88B'), ('Group 3', 'F2C8A0')]
INK, CREAM, TYPE = '1A1614', 'FBF6EC', 'FFFDF2'
GREEN, GOLD, RED, GREY = 'C8E6C9', 'FFE9A8', 'F9CFCB', 'E4E0D8'
HEAD = {'Q': '2F7F77', 'P': '2F7F77', 'U': '2F5E9E', 'D': 'B3261E', 'S': '6B4FBB', 'R': '6B4FBB', 'B': '2E7D32', 'A': '2E7D32', 'AB': '2E7D32'}
thin = Side(style='thin', color='D6CDBD'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
fill = lambda c: PatternFill('solid', fgColor=c.lstrip('#'), bgColor=c.lstrip('#'))
ALL = 'Whole year'


# ---------- what the site has
def points(items_path):
    d = J(items_path)
    return {(v, f): F['items'] for v, V in d['versions'].items() for f, F in V['forms'].items()}
pts = lambda items: sum(i.get('points', 1) for i in items)
top = lambda c: '.'.join(c.split('.')[:4])
wk = lambda w: int(re.search(r'\d+', str(w)).group()) if re.search(r'\d+', str(w or '')) else 0
slug = lambda t: t.lower().replace('_', '-')

def load(g):
    Q = J(T0 + 'weekly-quizzes.json')['quizzes']; T = J(T0 + 'index.json'); D = J(T0 + 'domain-exams.json')['exams']
    exams = sorted([e for e in D if e['grade'] == g], key=lambda e: wk(e['pre_week']))
    units = []
    for u in T['unit_tests']['units']:
        if u['grade'] != g: continue
        F = points(T0 + u['items']); v0 = u['versions'].get('standard') or next(iter(u['versions'].values()))
        units.append({'id': u['unit'], 'dom': u['unit'].split('.')[1], 'name': u['name'], 'strand': u['strand'], 'week': wk(v0['test_week']),
                      'out': [pts(F[(p, 'post')]) if p in u['versions'] else None for p in PACE],
                      'lessons': {slug(x) for v in u['versions'].values() for x in v['lessons']},
                      'ccss': {top(c) for (p, f), it in F.items() if f == 'post' for i in it for c in i.get('ccss', [])}})
    blocks = [{'dom': e['domain'], 'name': e['name'], 'start': wk(e['pre_week']), 'end': wk(e['post_week']), 'out': e['items'], 'cols': []} for e in exams] \
        or [{'dom': '', 'name': f'Weeks {a} to {a + 9}', 'start': a, 'end': a + 9, 'out': None, 'cols': []} for a in (1, 11, 21, 31)]
    if g == IV: blocks = []                # PK4 has no domain assessments: its year folds in 10 weeks at a time
    # a quiz called "Week 1 quiz" starts a domain, as on the Assessments page (assess-lib.js gradeData)
    weeks = collections.OrderedDict()
    for p in PACE:
        cur = None
        for q in sorted([q for q in Q if q['kind'] == 'grade' and q['grade'] == g and q['pacing'] == p], key=lambda q: q['week']):
            if cur is None or not cur['dom'] or q['title'].lower().startswith('week 1 '): cur = max([b for b in blocks if b['start'] <= q['week']] or blocks[:1], key=lambda b: b['start'])
            w = weeks.setdefault(q['week'], {'q': {}, 'block': cur}); w['q'][p] = q
    for w, x in sorted(weeks.items()):
        q0 = next(x['q'][p] for p in PACE if p in x['q']); ls = {l for q in x['q'].values() for l in q['lessons']}
        best = max(units, key=lambda u: (len(u['lessons'] & ls), u['dom'] == x['block']['dom'], -abs(u['week'] - w)))
        x['block']['cols'].append({'type': 'Q', 'week': w, 'label': f'W{w}', 'text': q0['topic'], 'out': [x['q'][p]['questions'] if p in x['q'] else None for p in PACE],
                                   'units': [best], 'ccss': {top(c) for q in x['q'].values() for c in q['ccss']}, 'lessons': ls})
    for u in units:
        b = next((b for b in blocks if b['dom'] == u['dom'] or (not b['dom'] and b['start'] <= u['week'] <= b['end'])), blocks[-1])
        b['cols'].append({'type': 'U', 'week': u['week'], 'label': 'Unit', 'text': u['name'], 'out': u['out'], 'units': [u]})
    for b in blocks:
        b['cols'].sort(key=lambda c: (c['week'], c['type'] == 'U'))
        if b['out']: b['cols'].append({'type': 'D', 'week': b['end'], 'label': 'Domain', 'text': b['name'], 'out': [b['out']] * 3, 'units': []})
    strands = []
    for s in T['strand_tests']['strands']:
        it = {k: [i for sec in f['sections'] for i in sec['items']] for k, f in J(f"{T0}strand-{s['slug']}/items.json")['forms'].items()}
        steps = []
        for gg in upto(g):
            rr = [r for r in T['rung_tests']['rungs'] if r['strand_slug'] == s['slug'] and r['grade'] == gg]
            qs = sorted([q for q in Q if q['kind'] == 'pathway' and q['strand'] == s['slug'] and q['grade'] == gg], key=lambda q: q['week'])
            cols = []
            part = lambda r: '' if len(rr) < 2 else ' ' + r['part']
            for r in rr: cols.append({'type': 'B', 'label': 'Before', 'text': 'Step check' + part(r), 'out': r['questions']})
            cols += [{'type': 'P', 'label': q['title'].replace(' quiz', ''), 'text': q['topic'], 'out': q['questions']} for q in qs]
            for r in rr: cols += [{'type': 'A', 'label': 'After A', 'text': 'Step check' + part(r), 'out': r['questions']},
                                  {'type': 'AB', 'label': 'After B', 'text': 'Missed skills only' + part(r), 'out': None}]
            if cols: steps.append({'grade': gg, 'cols': cols})
        strands.append({'slug': s['slug'], 'name': s['strand'], 'A': pts(it['A']), 'B': pts(it['B']), 'steps': steps})
    order = R.CS['order']; strands.sort(key=lambda s: order.index(s['slug']))
    return {'g': g, 'blocks': blocks, 'units': units, 'strands': strands}

def tag(units=(), doms=(), strand=None):    # strand: the Intervention file filters by strand
    return '|' + '|'.join(dict.fromkeys([ALL] + (['Strand: ' + strand] if strand else []) + ['Domain: ' + d for d in doms] + ['Unit: ' + u['name'] for u in units])) + '|'


# ---------- cells
def put(ws, r, c, v=None, bg=None, bold=False, size=11, color=INK, h=None, wrap=False, box=True, fmt=None, font='Arial', rot=None, italic=False):
    x = ws.cell(r, c)
    if v is not None: x.value = v
    x.font = Font(name=font, bold=bold, size=size, color=color, italic=italic)
    x.alignment = Alignment(horizontal=h, vertical='center', wrap_text=wrap, text_rotation=rot)
    if bg: x.fill = fill(bg)
    if box: x.border = BOX
    if fmt: x.number_format = fmt
    return x
def title(ws, t, sub):
    put(ws, 1, 1, t, bold=True, size=20, box=False); put(ws, 2, 1, sub, size=11, color='4B443C', box=False); ws.row_dimensions[1].height = 30; ws.row_dimensions[2].height = 18
def groups_cf(ws, rng, first):
    for n, c in GROUPS: ws.conditional_formatting.add(rng, FormulaRule(formula=[f'{first}="{n}"'], fill=fill(c)))
def pct_cf(ws, rng, first):
    for f, c in ((f'AND(ISNUMBER({first}),{first}>=0.795)', GREEN), (f'AND(ISNUMBER({first}),{first}>=0.595)', GOLD), (f'ISNUMBER({first})', RED)):
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f], fill=fill(c), stopIfTrue=True))
def score_cf(ws, rng, first, out, none=None, plain='FALSE'):
    if none: ws.conditional_formatting.add(rng, FormulaRule(formula=[none], fill=fill(GREY), stopIfTrue=True))
    for t, c in (('>=0.795', GREEN), ('>=0.595', GOLD), ('>=0', RED)):
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f'IF(OR(NOT(ISNUMBER({first})),{plain}),FALSE,{first}/{out}{t})'], fill=fill(c), stopIfTrue=True))
def setup(ws, tab, freeze=None, zoom=100):
    ws.sheet_view.showGridLines = False; ws.sheet_properties.tabColor = tab; ws.sheet_view.zoomScale = zoom
    if freeze: ws.freeze_panes = freeze
    ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True

CL, SG, SI, SM = "'Class list'!", "'Scores Grade level'!", "'Scores Intervention'!", 'Summary!'
S0 = 14                                  # first student row of the Class list
F0 = 12                                  # first student row of both Scores tabs


def class_list(wb, d):
    ws = wb.create_sheet('Class list'); setup(ws, 'F6C96A', f'C{S0}')
    title(ws, f"Class list, {NAME[d['g']]}", 'Type in the cream boxes only. The other tabs read the names from here.')
    for i, w in enumerate((5, 26, 14, 16, 36, 36, 18, 20), 1): ws.column_dimensions[L(i)].width = w
    put(ws, 4, 1, '1. Pick a pathway. No groups? Fill in the Whole class line only.', bold=True, size=13, box=False)
    for c, t in enumerate(('', 'Who', 'Pathway', 'Pacing', 'Intervention: strand now', 'Step now'), 2):
        if t: put(ws, 5, c - 1 if c > 2 else 2, t, INK, True, color='FBF7EF', wrap=True)
    for i, (n, col) in enumerate([('Whole class', 'FFFFFF')] + GROUPS):
        r = 6 + i; put(ws, r, 2, n, col, True, 12)
        for c in range(3, 7): put(ws, r, c, None, TYPE)
        ws.row_dimensions[r].height = 20
    iv = d['g'] == IV
    if iv:
        for r in range(6, 10): put(ws, r, 3, 'Intervention', CREAM); put(ws, r, 4, 'not used', CREAM, color='4B443C')
        ws['A4'] = '1. Pick the strand and step you are on now. No groups? Fill in the Whole class line only.'
        for c in 'GH': ws.column_dimensions[c].hidden = True
    else: ws['C6'] = 'Grade level'; ws['D6'] = 'Standard'
    dv = lambda f, rng, msg=None: (lambda v: (ws.add_data_validation(v), v.add(rng)))(DataValidation(type='list', formula1=f, allow_blank=True, showErrorMessage=True, errorTitle='Pick from the list', error=msg or 'Please pick from the list.'))
    if not iv: dv('"Grade level,Intervention"', 'C6:C9'); dv('"Standard,Priority,Essential"', 'D6:D9')
    dv(f"Lists!$B$2:$B${1 + len(d['strands'])}", 'E6:E9'); dv(f"Lists!$C$2:$C${2 + len(upto(d['g'])) - 1}", 'F6:F9')
    put(ws, 11, 1, '2. Type the students. Group is only for classes with groups.', bold=True, size=13, box=False)
    put(ws, 12, 7, 'Only if the pacing changed this year', '4B443C', True, 10, 'FBF7EF', wrap=True); put(ws, 12, 8, None, '4B443C')
    ws.merge_cells('G12:H12')
    for c, t in enumerate(('#', 'Student', 'Group', 'Standards', 'Pathway (fills in)', 'Pacing or step (fills in)', 'Changed in week', 'Pacing before that'), 1):
        put(ws, 13, c, t, INK, True, color='FBF7EF', wrap=True)
    ws.row_dimensions[13].height = 32
    for i in range(N):
        r = S0 + i; put(ws, r, 1, i + 1, h='center'); put(ws, r, 2, None, TYPE, True); put(ws, r, 3, None, TYPE); put(ws, r, 4, None, TYPE)
        look = lambda c: f'INDEX(${c}$6:${c}$9,IF(C{r}="",1,MATCH(C{r},$B$6:$B$9,0)))'
        put(ws, r, 5, f'=IF(B{r}="","",IF({look("C")}="","Pick a pathway above",{look("C")}))', CREAM)
        put(ws, r, 6, f'=IF(B{r}="","",IF({look("C")}="Intervention",{look("E")}&", "&{look("F")},{look("D")}&""))', CREAM, wrap=True)
        put(ws, r, 7, None, TYPE); put(ws, r, 8, None, TYPE)
    e = S0 + N - 1
    dv('"Group 1,Group 2,Group 3"', f'C{S0}:C{e}'); dv('"CCSS"' if d['g'] == 'PK' else '"CCSS,EE"', f'D{S0}:D{e}'); dv('"Standard,Priority,Essential"', f'H{S0}:H{e}')
    v = DataValidation(type='whole', operator='between', formula1='1', formula2='45', allow_blank=True, showErrorMessage=True, error='Type the week number, like 12.'); ws.add_data_validation(v); v.add(f'G{S0}:G{e}')
    groups_cf(ws, f'C{S0}:C{e}', f'C{S0}')


def stu_cols(ws, r, i, extra):
    c = S0 + i
    put(ws, r, 1, f'=IF({CL}B{c}="","",{CL}B{c})', bold=True); put(ws, r, 2, f'=IF({CL}C{c}="","",{CL}C{c})', size=10)
    for k, f in extra: put(ws, r, k, f)

def scores_grade(wb, d):
    ws = wb.create_sheet('Scores Grade level'); setup(ws, '2F7F77', f'G{F0}')
    title(ws, 'Scores: Grade level', 'Type each score. Type A for absent. Press + above a ' + ('domain' if d['blocks'][0]['dom'] else 'part of the year') + ' to open it, and - to fold it away.')
    ws.sheet_properties.outlinePr.summaryRight = False
    for c, w in ((1, 20), (2, 10), (3, 3), (4, 3), (5, 3), (6, 9)): ws.column_dimensions[L(c)].width = w
    for c in 'CDE': ws.column_dimensions[c].hidden = True
    for r, t in ((3, 'Domain'), (4, 'Student'), (5, ''), (6, 'Out of: Standard'), (7, 'Out of: Priority'), (8, 'Out of: Essential')):
        for c in range(1, 7): put(ws, r, c, None, INK, True, 10, 'FBF7EF', h='right' if r > 5 else None)
        ws.cell(r, 1).value = t
    ws['B4'] = 'Group'; ws['F4'] = 'All'
    for r, h in ((3, 44), (4, 20), (5, 78), (6, 16), (7, 16), (8, 16)): ws.row_dimensions[r].height = h
    for r in (9, 10, 11): ws.row_dimensions[r].hidden = True
    c = 7; first = True; spans = []
    for b in d['blocks']:
        bc = DCOL.get(b['dom'], 'F2C8A0'); hc = c
        for r in range(3, 9): put(ws, r, c, None, bc, True, 10, h='center', wrap=True)
        ws.cell(3, c).value = b['name']; ws.cell(4, c).value = 'Total'; ws.cell(5, c).value = 'W{} to W{}'.format(*(f(x['week'] for x in b['cols'] if x['type'] == 'Q') for f in (min, max)))
        ws.column_dimensions[L(c)].width = 19; c += 1
        for x in b['cols']:
            put(ws, 3, c, None, bc, box=False); put(ws, 4, c, x['label'], HEAD[x['type']], True, 11, 'FFFFFF', 'center'); put(ws, 5, c, x['text'], 'FFFFFF', size=9, h='center', wrap=True)
            for k in range(3): put(ws, 6 + k, c, x['out'][k], CREAM, size=10, h='center')
            ws.cell(9, c).value = x['type']; ws.cell(10, c).value = x['week']; ws.cell(11, c).value = tag(x['units'], [b['name']])
            ws.column_dimensions[L(c)].width = 13; ws.column_dimensions[L(c)].outlineLevel = 1; ws.column_dimensions[L(c)].hidden = not first; c += 1
        spans.append((hc, c - 1)); first = False
    last = L(c - 1); d['gl'] = last
    e = F0 + N - 1
    for i in range(N):
        r = F0 + i; k = S0 + i
        pac = lambda ref: f'IFERROR(MATCH({ref},{{"Standard","Priority","Essential"}},0),1)'
        look = f'INDEX({CL}$D$6:$D$9,IF({CL}C{k}="",1,MATCH({CL}C{k},{CL}$B$6:$B$9,0)))'
        stu_cols(ws, r, i, ((3, '=' + pac(look)), (4, f'=IF({CL}H{k}="",C{r},{pac(f"{CL}H{k}")})'), (5, f'=N({CL}G{k})'), (6, f'=IFERROR({got(r, "G", last)}/{outof(r, "G", last)},"")')))
        put(ws, r, 6, None, CREAM, True, h='center', fmt='0%')
        for a, z in spans:
            put(ws, r, a, f'=IFERROR({got(r, L(a + 1), L(z))}/{outof(r, L(a + 1), L(z))},"")', CREAM, True, h='center', fmt='0%')
            for q in range(a + 1, z + 1): put(ws, r, q, None, TYPE, h='center')
    groups_cf(ws, f'B{F0}:B{e}', f'B{F0}'); pct_cf(ws, f'F{F0}:F{e}', f'F{F0}')
    for a, z in spans:
        pct_cf(ws, f'{L(a)}{F0}:{L(a)}{e}', f'{L(a)}{F0}'); s = L(a + 1); rng = f'{s}{F0}:{L(z)}{e}'
        o = f'INDEX({s}$6:{s}$8,IF({s}$10<$E{F0},$D{F0},$C{F0}))'
        score_cf(ws, rng, f'{s}{F0}', o, f'AND($A{F0}<>"",N({o})=0)')
        v = DataValidation(type='custom', formula1=f'OR({s}{F0}="A",AND(ISNUMBER({s}{F0}),{s}{F0}>=0,{s}{F0}<=N({o})))', allow_blank=True, showErrorMessage=True, errorTitle='Check the score',
                           error='The score is more than the points for this one, or this pacing has no quiz here. Type A for absent.'); ws.add_data_validation(v); v.add(rng)

def got(r, a, z):                         # row 9 names the scored columns; the Total columns have none
    return f'SUMIFS({a}{r}:{z}{r},{a}$9:{z}$9,"?*")'
def outof(r, a, z):                       # points of the scores typed, with the pacing the student had that week
    return f'SUMPRODUCT(ISNUMBER({a}{r}:{z}{r})*(({a}$10:{z}$10<$E{r})*INDEX({a}$6:{z}$8,$D{r},0)+({a}$10:{z}$10>=$E{r})*INDEX({a}$6:{z}$8,$C{r},0)))'


def scores_int(wb, d):
    ws = wb.create_sheet('Scores Intervention'); setup(ws, '2E7D32', f'C{F0}')
    title(ws, 'Scores: Intervention', 'Type each score. Type A for absent. Press + above a strand, then + above a step, to open it.')
    ws.sheet_properties.outlinePr.summaryRight = False
    ws.column_dimensions['A'].width = 20; ws.column_dimensions['B'].width = 10
    for r, t in ((3, 'Strand'), (4, 'Step'), (5, 'Student'), (6, ''), (7, 'Out of')):
        for c in (1, 2): put(ws, r, c, None, INK, True, 10, 'FBF7EF', h='right' if r == 7 else None)
        ws.cell(r, 1).value = t
    ws['B5'] = 'Group'
    for r, h in ((3, 44), (4, 20), (5, 20), (6, 66), (7, 16)): ws.row_dimensions[r].height = h
    for r in (8, 9, 10, 11): ws.row_dimensions[r].hidden = True
    c = 3; heads, typed = [], []; e = F0 + N - 1
    def col(x, sc, lvl, key='', tg=''):
        nonlocal c
        put(ws, 3, c, None, sc, box=False); put(ws, 4, c, None, sc, box=False); put(ws, 5, c, x['label'], HEAD[x['type']], True, 11, 'FFFFFF', 'center'); put(ws, 6, c, x['text'], 'FFFFFF', size=9, h='center', wrap=True)
        put(ws, 7, c, x['out'], CREAM, size=10, h='center'); ws.cell(9, c).value = x['type']; ws.cell(10, c).value = key; ws.cell(11, c).value = tg
        D = ws.column_dimensions[L(c)]; D.width = 13; D.outlineLevel = lvl; D.hidden = True; typed.append(c); c += 1
        return c - 1
    def head(txt, sub, sc, lvl):
        nonlocal c
        for r in range(3, 8): put(ws, r, c, None, sc, True, 10 if r > 3 else 11, h='center', wrap=True)
        ws.cell(3 if lvl == 0 else 4, c).value = txt; ws.cell(6, c).value = sub
        D = ws.column_dimensions[L(c)]; D.width = 19; D.outlineLevel = lvl; D.hidden = lvl > 0; c += 1
        return c - 1
    for s in d['strands']:
        us = [u for u in d['units'] if u['strand'] == s['name']]; tg = tag(us, [b['name'] for b in d['blocks'] if b['dom'] in {u['dom'] for u in us} and b['dom']])
        tg = tag(strand=s['name']) if d['g'] == IV else tg; sc = COL[s['slug']]; hc = head(s['name'], 'All quizzes', sc, 0); ps = []
        col({'type': 'S', 'label': 'Form A', 'text': 'Strand assessment', 'out': s['A']}, sc, 1, s['name'], tg)
        for st in s['steps']:
            hs = head(GN[st['grade']] + ' step', 'Quizzes of this step', sc, 1); a = c
            for x in st['cols']: col(x, sc, 2, s['name'] + ', ' + GN[st['grade']], tg)
            heads.append((hs, a, c - 1))
        col({'type': 'R', 'label': 'Form B', 'text': 'Strand retest, end of the domain', 'out': s['B']}, sc, 1, s['name'], tg)
        heads.append((hc, hc + 1, c - 1))
    d['il'] = last = L(c - 1)
    for i in range(N):
        r = F0 + i; stu_cols(ws, r, i, ())
        for q in typed: put(ws, r, q, None, TYPE, h='center')
        for hc, a, z in heads:
            a, z = L(a), L(z)
            put(ws, r, hc, f'=IFERROR(SUMIFS({a}{r}:{z}{r},{a}$9:{z}$9,"P")/SUMPRODUCT(({a}$9:{z}$9="P")*ISNUMBER({a}{r}:{z}{r})*{a}$7:{z}$7),"")', CREAM, True, h='center', fmt='0%')
    groups_cf(ws, f'B{F0}:B{e}', f'B{F0}')
    for hc, *_ in heads: pct_cf(ws, f'{L(hc)}{F0}:{L(hc)}{e}', f'{L(hc)}{F0}')
    runs = []
    for q in typed:
        if runs and runs[-1][1] == q - 1: runs[-1][1] = q
        else: runs.append([q, q])
    v = None
    for a, z in runs:
        s = L(a); rng = f'{s}{F0}:{L(z)}{e}'
        # a strand assessment covers every grade, so its total gets no color
        score_cf(ws, rng, f'{s}{F0}', f'{s}$7', None, f'OR({s}$9="S",{s}$9="R",{s}$7="")')
        v = DataValidation(type='custom', formula1=f'OR({s}{F0}="A",AND(ISNUMBER({s}{F0}),{s}{F0}>=0,OR({s}$7="",{s}{F0}<={s}$7)))', allow_blank=True, showErrorMessage=True, errorTitle='Check the score', error='The score is more than the points for this one. Type A for absent.')
        ws.add_data_validation(v); v.add(rng)


def spans_txt(ws_):
    out = []
    for w in sorted(ws_):
        if out and out[-1][1] == w - 1: out[-1][1] = w
        else: out.append([w, w])
    t = [f'W{a}' if a == b else f'W{a} to W{b}' for a, b in out]
    return ', '.join(t[:4]) + (', and later' if len(t) > 4 else '')

def standards(wb, d, kind, name):
    ws = wb.create_sheet('Standards ' + name); setup(ws, '7A9AC2' if kind == 'cc' else '8B7FC0', 'F5')
    title(ws, 'Standards ' + name, 'Pick ✓ (on their own), H (with help) or – (not yet). Press + beside a grade to open it.')
    ws.sheet_properties.outlinePr.summaryBelow = False
    for c, w in ((1, 17), (2, 46), (3, 40), (4, 9), (5, 3)): ws.column_dimensions[L(c)].width = w
    ws.column_dimensions['E'].hidden = True
    for c, t in enumerate(('Standard', 'I can...', 'Where to check it', 'On their own'), 1): put(ws, 4, c, t, INK, True, color='FBF7EF', wrap=True); put(ws, 3, c, 'Group' if c == 4 else None, INK, True, 9, 'FBF7EF', h='right')
    ws.row_dimensions[3].height = 16; ws.row_dimensions[4].height = 86
    for i in range(N):
        put(ws, 3, 6 + i, f'=IF({CL}C{S0+i}="","",SUBSTITUTE({CL}C{S0+i},"Group ",""))', bold=True, size=9, h='center')
        put(ws, 4, 6 + i, f'=IF({CL}B{S0+i}="","",{CL}B{S0+i})', INK, True, color='FBF7EF', rot=90, h='center'); ws.column_dimensions[L(6 + i)].width = 4.6
    for n, c in GROUPS: ws.conditional_formatting.add(f'F3:{L(5+N)}3', FormulaRule(formula=[f'F$3="{n[-1]}"'], fill=fill(c)))
    rows = R.build(kind); r = 5; a = L(6); z = L(5 + N); iv = d['g'] == IV; g0 = d['g'].lstrip('G')
    dn = {b['dom']: b['name'] for b in d['blocks'] if b['dom']}; qs = [c for b in d['blocks'] for c in b['cols'] if c['type'] == 'Q']
    for g in R.GORD if iv else reversed(R.GORD[:R.GORD.index(g0) + 1]):
        rs = [x for x in rows if x['grade'] == g]
        if not rs: continue
        for c in range(1, 6 + N): put(ws, r, c, None, 'F6C96A' if g == g0 else 'E5DED1', True, 13)
        ws.cell(r, 1).value = R.GNAME[g]; ws.cell(r, 2).value = 'the grade of this class' if g == g0 else 'for students working on this step'; ws.row_dimensions[r].height = 22
        r += 1
        for x in rs:
            ls = {l['slug'] for l in x['lessons']}; dom = x['code'].split('.')[3 if x['code'].startswith('M.') else 1]
            if g == g0:
                hit = (lambda q: x['code'] in q['ccss']) if kind == 'cc' else (lambda q: len(q['lessons'] & ls) > 0)
                us = [u for u in d['units'] if hit(u)]; w = {q['week'] for q in qs if hit(q)}
                txt = ' · '.join(([f'Quiz {spans_txt(w)}'] if w else []) + (['Unit: ' + ', '.join(u['name'] for u in us[:2])] if us else [])) or 'In the lessons'
                tg = tag(us, [dn[dom]] if dom in dn else [])
            else:
                nm = R.CS['names'][x['strand']]; us = [u for u in d['units'] if u['strand'] == nm]
                txt = f'{nm}, {R.GNAME[g]} step'; tg = tag(strand=nm) if iv else tag(us, [dn[k] for k in dict.fromkeys(u['dom'] for u in us) if k in dn])
            q = put(ws, r, 1, x['code'], bold=True, color='1F4E8C'); q.hyperlink = std_link(x); q.font = Font(name='Arial', bold=True, underline='single', color='1F4E8C')
            put(ws, r, 2, x['ican'], wrap=True); put(ws, r, 3, txt, size=9, color='4B443C', wrap=True)
            put(ws, r, 4, f'=IF(COUNTA({a}{r}:{z}{r})=0,"",COUNTIF({a}{r}:{z}{r},"✓"))', CREAM, True, h='center'); ws.cell(r, 5).value = tg
            for i in range(N): put(ws, r, 6 + i, None, TYPE, True, h='center')
            ws.row_dimensions[r].height = 31; ws.row_dimensions[r].outlineLevel = 1; ws.row_dimensions[r].hidden = g != g0; r += 1
    d[kind + '_last'] = r - 1; rng = f'{a}5:{z}{r-1}'
    v = DataValidation(type='list', formula1='"✓,H,–"', allow_blank=True, showErrorMessage=True, error='Pick ✓, H or –.'); ws.add_data_validation(v); v.add(rng)
    for m, c in (('✓', GREEN), ('H', GOLD), ('–', GREY)): ws.conditional_formatting.add(rng, FormulaRule(formula=[f'{a}5="{m}"'], fill=fill(c)))


T1 = 15                                   # first student row of the Summary
def summary(wb, d):
    ws = wb['Summary']; setup(ws, INK, f'A{T1}')
    title(ws, f"Summary, {NAME[d['g']]}", 'Fills in by itself. Pick a domain or a unit in the cream box to see only that part.')
    for c, w in enumerate((24, 15, 16, 13, 15, 15, 14, 14, 14, 13), 1): ws.column_dimensions[L(c)].width = w
    put(ws, 4, 1, 'Show', INK, True, 13, 'FBF7EF'); put(ws, 4, 2, ALL, TYPE, True, 13); put(ws, 4, 3, None, TYPE); put(ws, 4, 4, None, TYPE); ws.merge_cells('B4:D4'); ws.row_dimensions[4].height = 26
    iv = d['g'] == IV; n = 1 + (len(d['strands']) if iv else len([b for b in d['blocks'] if b['dom']]) + len(d['units']))
    v = DataValidation(type='list', formula1=f'Lists!$A$2:$A${n+1}', allow_blank=False, showErrorMessage=True, error='Pick from the list.'); ws.add_data_validation(v); v.add('B4')
    for c, (t, bg) in enumerate((('80% or more', GREEN), ('60% to 79%', GOLD), ('59% or less', RED)), 6): put(ws, 4, c + (d['g'] == IV), t, bg, True, 10, h='center')
    lab = ('Pathway', 'Quizzes', 'Unit assessments', 'Domain assessment', 'Step check: Before', 'Step check: After', 'Standards on their own')
    for r, a in ((6, ('Class and groups', 'Students')), (T1 - 1, ('Student', 'Group'))):
        for c, t in enumerate(a + lab, 1): put(ws, r, c, t, INK, True, color='FBF7EF', wrap=True, h='center' if c > 3 else None)
        ws.row_dimensions[r].height = 34
    put(ws, T1 - 1, 10, 'On their own, of marked', INK, True, 10, 'FBF7EF', wrap=True, h='center')
    e = T1 + N - 1
    for i, (nme, col) in enumerate([('Whole class', 'F6C96A')] + GROUPS):
        r = 7 + i; ws.row_dimensions[r].height = 30; put(ws, r, 1, nme, col, True, 16)
        put(ws, r, 2, f'=COUNTIF($A${T1}:$A${e},"?*")' if i == 0 else f'=COUNTIF($B${T1}:$B${e},A{r})', bold=True, size=14, h='center')
        put(ws, r, 3, (f'=IF({CL}C{6+i}="","",{CL}C{6+i})' if i else f'=IF(COUNTIF($B${T1}:$B${e},"Group*")=0,{CL}C6&"","All pathways")'), wrap=True)
        for c in range(4, 10):
            k = L(c); rng = f'{k}${T1}:{k}${e}'
            put(ws, r, c, f'=IFERROR(AVERAGE({rng}),"")' if i == 0 else f'=IFERROR(AVERAGEIFS({rng},$B${T1}:$B${e},$A{r}),"")', bold=True, size=14, h='center', fmt='0%')
    put(ws, 12, 1, 'Each student', bold=True, size=15, box=False); ws.row_dimensions[12].height = 24; ws.row_dimensions[13].height = 4
    gl, il = d.get('gl'), d['il']
    for i in range(N):
        r = T1 + i; k = S0 + i; f = F0 + i; sc = L(6 + i)
        put(ws, r, 1, f'=IF({CL}B{k}="","",{CL}B{k})', bold=True, size=12); put(ws, r, 2, f'=IF({CL}C{k}="","",{CL}C{k})', bold=True); put(ws, r, 3, f'={CL}E{k}')
        gs, gt, gg = f'{SG}$G{f}:${gl}{f}', f'{SG}$G$9:${gl}$9', f'{SG}$G$11:${gl}$11'; gw = f'{SG}$G$10:${gl}$10'
        is_, it, ig, ik = f'{SI}$C{f}:${il}{f}', f'{SI}$C$9:${il}$9', f'{SI}$C$11:${il}$11', f'{SI}$C$10:${il}$10'; io = f'{SI}$C$7:${il}$7'
        sel = '"*|"&$B$4&"|*"'; srch = lambda x: f'ISNUMBER(SEARCH("|"&$B$4&"|",{x}))'
        go = lambda t: f'SUMPRODUCT(({gt}="{t}")*{srch(gg)}*ISNUMBER({gs})*(({gw}<{SG}$E{f})*INDEX({SG}$G$6:${gl}$8,{SG}$D{f},0)+({gw}>={SG}$E{f})*INDEX({SG}$G$6:${gl}$8,{SG}$C{f},0)))'
        gg_ = lambda t: f'SUMIFS({gs},{gt},"{t}",{gg},{sel})'
        put(ws, r, 4, f'=IFERROR(({gg_("Q")}+SUMIFS({is_},{it},"P",{ig},{sel}))/({go("Q")}+SUMPRODUCT(({it}="P")*{srch(ig)}*ISNUMBER({is_})*{io})),"")')
        if iv: put(ws, r, 3, f'={CL}F{k}', size=10); put(ws, r, 4, f'=IFERROR(SUMIFS({is_},{it},"P",{ig},{sel})/SUMPRODUCT(({it}="P")*{srch(ig)}*ISNUMBER({is_})*{io}),"")')
        else: put(ws, r, 5, f'=IFERROR({gg_("U")}/{go("U")},"")'); put(ws, r, 6, f'=IFERROR({gg_("D")}/{go("D")},"")')
        for c, t in ((7, 'B'), (8, 'A')):   # the step the student's group is on now
            put(ws, r, c, f'=IF({CL}E{k}<>"Intervention","",IFERROR(SUMIFS({is_},{it},"{t}",{ik},{CL}F{k})/SUMPRODUCT(({it}="{t}")*({ik}={CL}F{k})*ISNUMBER({is_})*{io}),""))')
        cnt = lambda m, s, kd: f"COUNTIFS('Standards {s}'!{sc}$5:{sc}${d[kd+'_last']},\"{m}\",'Standards {s}'!$E$5:$E${d[kd+'_last']},{sel})"
        both = lambda m: f'IF({CL}D{k}="EE",{cnt(m, "EE", "ee")},{cnt(m, "CCSS", "cc")})' if 'ee_last' in d else cnt(m, 'CCSS', 'cc')
        put(ws, r, 9, f'=IFERROR({both("✓")}/{both("?*")},"")'); put(ws, r, 10, f'=IF(I{r}="","",{both("✓")}&" of "&{both("?*")})', h='center')
        for c in range(4, 10): put(ws, r, c, None, bold=True, h='center', fmt='0%')
    if iv:                                # no unit or domain assessments here; the Pathway column shows the strand and step
        ws['A2'] = 'Fills in by itself. Pick a strand in the cream box to see only that part.'; ws.column_dimensions['C'].width = 48
        for r in (6, T1 - 1): ws.cell(r, 3).value = 'Strand and step now'
        for i in range(4): ws.cell(7 + i, 3).value = f'=IF({CL}E{6+i}="","",{CL}E{6+i}&", "&{CL}F{6+i})'
        ws['C7'] = f'=IF(COUNTIF($B${T1}:$B${e},"Group*")>0,"All groups",IF({CL}E6="","",{CL}E6&", "&{CL}F6))'
        for c in 'EF': ws.column_dimensions[c].hidden = True
    if d['g'] == 'PK': ws['A2'] = 'Fills in by itself. Pick a unit in the cream box to see only that part.'; ws.column_dimensions['F'].hidden = True
    pct_cf(ws, f'D{T1}:I{e}', f'D{T1}'); pct_cf(ws, 'D7:I10', 'D7'); groups_cf(ws, f'B{T1}:B{e}', f'B{T1}')
    ws.protection.sheet = True; ws['B4'].protection = Protection(locked=False)


def build(g, out):
    d = load(g); wb = Workbook(); ws = wb.active; ws.title = 'Start here'; setup(ws, 'E86A5C')
    ws.column_dimensions['A'].width = 6; ws.column_dimensions['B'].width = 105
    title(ws, f'Class tracker, {NAME[g]}', 'One file for one class, for the whole year. Keep it on your computer or in the school Drive. Nothing goes to the website.')
    for i, (t, s) in enumerate((('Class list, once', ('Pick the strand and step' if g == IV else 'Pick the pathway and pacing') + ' for the class, then type the names. Use Group 1, 2 or 3 only if you have groups.'),
            ('Scores, after each quiz or assessment', 'Type the points each student got. The points it is out of are already there. Weekly quizzes are your choice.'),
            ('Standards, at the end of a unit', 'Pick ✓ when the student shows the skill on their own, H with help, – not yet. ' + ('' if g == 'PK' else 'CCSS and EE each have a tab.')),
            ('Summary, any time', 'See the class, each group and each student. Pick ' + ('a strand' if g == IV else 'a unit' if g == 'PK' else 'a domain or a unit') + ' at the top to see only that part.'))):
        r = 4 + i * 2; put(ws, r, 1, i + 1, 'F6C96A', True, 18, h='center', box=False); put(ws, r, 2, t, bold=True, size=15, box=False); put(ws, r + 1, 2, s, size=12, box=False, wrap=True); ws.row_dimensions[r].height = 28; ws.row_dimensions[r + 1].height = 34
    for i, t in enumerate(('Excel shows a yellow bar at the top? Press Enable Editing first.', 'Cream boxes are for typing. White and grey boxes fill in by themselves.', 'A student changes group? Change it in the Class list. The scores already typed stay with the student.',
            'The group starts a new strand or step? Change it at the top of the Class list. The scores stay.' if g == IV else 'The pacing changes during the year? Type the week it changed and the pacing before it, in the last two boxes of the Class list.', 'After B is only for students who missed skills. The Summary uses After A.' if g == IV else f"A student retakes a {'unit' if g == 'PK' else 'domain'} assessment? Type the new score over the old one.")):
        put(ws, 13 + i, 2, '• ' + t, size=11, box=False)
    li = wb.create_sheet('Lists'); wb.create_sheet('Summary')
    li['A1'], li['B1'], li['C1'] = 'Show', 'Strands', 'Steps'
    for i, t in enumerate([ALL] + ['Strand: ' + s['name'] for s in d['strands'] if g == IV] + ['Domain: ' + b['name'] for b in d['blocks'] if b['dom']] + ['Unit: ' + u['name'] for u in sorted(d['units'], key=lambda u: u['week'])], 2): li.cell(i, 1, t)
    for i, s in enumerate(d['strands'], 2): li.cell(i, 2, s['name'])
    for i, x in enumerate(upto(g), 2): li.cell(i, 3, GN[x])
    li.sheet_state = 'hidden'
    class_list(wb, d)
    if g != IV: scores_grade(wb, d)
    scores_int(wb, d); standards(wb, d, 'cc', 'CCSS')
    if g != 'PK': standards(wb, d, 'ee', 'EE')   # the Essential Elements start in Kindergarten
    summary(wb, d)
    wb._sheets = [wb[n] for n in ('Start here', 'Class list', 'Scores Grade level', 'Scores Intervention', 'Standards CCSS', 'Standards EE', 'Summary', 'Lists') if n in wb.sheetnames]
    p = f'{out}/class-tracker-{"intervention" if g == IV else g.lower()}.xlsx'; wb.save(p); print(p, 'weeks', sum(c['type'] == 'Q' for b in d['blocks'] for c in b['cols']), 'units', len(d['units']), 'strands', len(d['strands'])); return p, d

if __name__ == '__main__':
    for g in GR + [IV] if sys.argv[1] == 'all' else [sys.argv[1]]: build(g, sys.argv[2] if len(sys.argv) > 2 else OUT)
