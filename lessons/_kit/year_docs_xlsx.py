"""The pacing workbook of K to Grade 5 (preview/docs), from the calendar in index.html. year_docs.py calls write()."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import year_docs as G   # the same data model as the PDFs

F = 'Arial'; NAVY = '1F3864'
HDR = PatternFill('solid', fgColor=NAVY); HF = Font(name=F, bold=True, color='FFFFFF', size=10)
TH = Side(style='thin', color='D0D0D0'); BOX = Border(left=TH, right=TH, top=TH, bottom=TH)
DCOL = {'CC': 'FFF2CC', 'OA': 'FCE4D6', 'NBT': 'E2EFDA', 'NF': 'EDE1F5', 'MD': 'DDEBF7', 'G': 'E4DFF5', '': 'EDEDED'}
EXAMF = PatternFill('solid', fgColor='F4CCCC'); MAPF = PatternFill('solid', fgColor='D9C8EC')
KIND = {'core': 'White Rose', 'copy': 'From another grade', 'build': 'Awsaj lesson', 'enrich': 'Enrichment', 'mixed': 'Review', 'test': 'Unit or strand assessment'}


def hdr(ws, cols, widths):
    for j, (h, w) in enumerate(zip(cols, widths), 1):
        c = ws.cell(1, j, h); c.fill = HDR; c.font = HF; c.alignment = Alignment(wrap_text=True, vertical='center')
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.row_dimensions[1].height = 30; ws.freeze_panes = 'A2'


def write(out):
    wb = Workbook()
    ws = wb.active; ws.title = 'READ ME'; ws.column_dimensions['A'].width = 120
    L = [('Awsaj Math · K to Grade 5 one Common Core domain at a time · 2026-27', 16, True),
         (f'Made from the calendar on the site on {G.TODAY}. If the site shows a different week, follow the site.', 10, False), ('', 10, False),
         ('Each Common Core domain is taught as one unit. Each domain has one domain assessment (red rows).', 10, False),
         ('S, P and E are the pacings: Standard (about 4 lessons a week), Priority (about 3) and Essential (about 2). x = this pacing teaches the lesson in that week.', 10, False),
         ('From another grade = a lesson from another grade. The From column names the grade.', 10, False),
         ('Awsaj lesson = our own lesson for a Common Core standard. All are on the site.', 10, False),
         ('(Day 2) = the second day of a lesson. (Review) = a lesson taught before.', 10, False),
         ('Support = the lower-grade lessons (Pre-K up to the grade below) listed for that week\'s support days.', 10, False),
         ('Domain assessments up to W14 count for the Semester 1 report. The rest count for Semester 2.', 10, False)]
    for i, (t, sz, b) in enumerate(L, 1):
        c = ws.cell(i, 1, t); c.font = Font(name=F, size=sz, bold=b, color=NAVY if b else '000000'); c.alignment = Alignment(wrap_text=True)

    # summary
    ws = wb.create_sheet('Summary')
    hdr(ws, ['Grade', 'Unit', 'Domain', 'Weeks', 'Lessons S', 'Lessons P', 'Lessons E', 'Assessed', 'Report', 'Power standards', 'Test'],
        [14, 6, 34, 11, 9, 9, 9, 9, 10, 44, 50])
    r = 2
    for g in G.GRADES:
        P, units, order, dom_units, tests, mapwk, per = G.grade_model(g)
        for b, u in order:
            t = tests.get(u['dom']) if u['kind'] == 'domain' else None
            vals = [G.GNAME[g], 'D' + G.unit_no(order, b) if u['kind'] == 'domain' else 'E', u['n'] if u['kind'] == 'domain' else 'Last weeks: review and enrichment', f"{u['a']}–{u['z']}",
                    *[len(G.lessons_of([x for x in per[s] if x['unit'] == b])) for s, _, _ in G.STRANDS],
                    t['wk'] if t else '', ('Semester 1' if t['sem'] == 'S1' else 'Semester 2') if t else '', ', '.join(u['pw']), t['t'][0] if t and t.get('t') else '']
            for j, v in enumerate(vals, 1):
                c = ws.cell(r, j, v); c.font = Font(name=F, size=10); c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical='top')
                c.fill = PatternFill('solid', fgColor=DCOL.get(u['dom'], 'FFFFFF'))
            if t and t.get('t'): ws.cell(r, 11).hyperlink = f"https://drive.google.com/file/d/{t['t'][1]}/view"
            r += 1
        if mapwk:
            c = ws.cell(r, 3, f'MAP Growth window {mapwk}'); c.font = Font(name=F, size=10, bold=True); c.fill = MAPF
        r += 2

    # grade tabs
    COLS = ['Week', 'Qtr', 'Week of', 'Days', 'Unit', 'Domain', 'Lesson', 'CCSS', 'Power', 'Type', 'From', 'S', 'P', 'E', 'Support days this week (pick one)']
    for g in G.GRADES:
        P, units, order, dom_units, tests, mapwk, per = G.grade_model(g)
        ws = wb.create_sheet(G.GNAME[g])
        hdr(ws, COLS, [6, 5, 16, 5, 6, 30, 50, 22, 8, 24, 13, 4, 4, 4, 80])
        unit = {(x['wk'], G.lesson_kind(x), x['n'], x.get('d2')): x['unit'] for s, _, _ in reversed(G.STRANDS) for x in per[s]}
        r = 2
        for w in P['weeks']:
            wk = w['wk']; first = True
            pl = '; '.join(f"{p.get('tag', '')} {p['name']}" for p in (w['t'].get('standard') or {}).get('pl') or [])
            key = lambda x: (wk, G.lesson_kind(x), x['n'], x.get('d2'))
            on = {s: {key(x) for x in w['t'][s]['st']} for s, _, _ in G.STRANDS}
            items, seen = [], set()
            for s, _, _ in G.STRANDS:                       # Standard's days first, then what only a slower pacing does this week
                for x in w['t'][s]['st']:
                    if key(x) not in seen: seen.add(key(x)); items.append(x)
            for x in items:
                k = G.lesson_kind(x); marks = ['x' if key(x) in on[s] else '' for s, _, _ in G.STRANDS]
                head = [wk, G.WD[wk]['q'], G.wdates(wk), G.WD[wk].get('days', 0)]
                if k in ('exam', 'map'):
                    t = tests.get(x.get('d')) if k == 'exam' else None
                    vals = head + ['', G.DOMSHORT.get(x.get('d'), '') if k == 'exam' else '', ('DOMAIN ASSESSMENT · ' + G.DOMSHORT.get(x.get('d'), '')) if k == 'exam' else 'MAP GROWTH WINDOW (SPRING)',
                                   '', '', 'Domain assessment' if k == 'exam' else 'MAP', '', *marks, t['t'][0] if t and t.get('t') else '']
                    fill = EXAMF if k == 'exam' else MAPF
                elif k == 'test':
                    vals = head + ['', G.DOMSHORT.get(x.get('d'), ''), x['n'], '', '', KIND[k], '', *marks, '']
                    fill = PatternFill('solid', fgColor='FFFFFF')
                else:
                    ub = unit[key(x)]; u = units[ub]
                    vals = head + [('D' + G.unit_no(order, ub)) if ub in dom_units else 'E', u['n'] if ub in dom_units else 'Last weeks', x['n'] + (' (Day 2)' if x.get('d2') else '') + (' (Review)' if x.get('rv') else ''),
                                   ', '.join(x.get('c') or []), 'POWER' if x.get('p') else '', KIND[k], G.GNAME.get(x.get('g'), '') if x.get('g') else '', *marks, pl if first else '']
                    fill = PatternFill('solid', fgColor=DCOL.get(u.get('dom', ''), 'FFFFFF'))
                    first = False
                for j, v in enumerate(vals, 1):
                    c = ws.cell(r, j, v); c.font = Font(name=F, size=10, bold=k in ('exam', 'map')); c.border = BOX
                    c.alignment = Alignment(wrap_text=j in (6, 7, 8, 15), vertical='top'); c.fill = fill
                r += 1
        ws.auto_filter.ref = f'A1:{get_column_letter(len(COLS))}{ws.max_row}'

    # coverage
    ws = wb.create_sheet('CCSS coverage', 2)
    hdr(ws, ['Grade', 'Standard', 'Power', 'First taught (Standard)', 'Lessons that teach it (site)'], [14, 14, 8, 16, 90])
    r = 2
    for g in G.GRADES:
        P, units, order, dom_units, tests, mapwk, per = G.grade_model(g)
        first = {}
        for x in per['standard']:
            for c in x.get('c') or []: first.setdefault(c, x['wk'])
        for d in G.CMAP['grades'][g]['domains']:
            for row in d['rows']:
                if not row['c'].startswith(G.PREFIX[g]): continue
                fw = min((k for c, k in first.items() if c == row['c'] or c.startswith(row['c'] + '.') or row['c'].startswith(c + '.')), key=G.wn, default='')
                vals = [G.GNAME[g], row['c'], 'POWER' if row.get('pw') else '', fw or 'not on Standard',
                        '; '.join(f"{l['t']} ({l['g']})" for l in row.get('ls', []))]
                for j, v in enumerate(vals, 1):
                    c = ws.cell(r, j, v); c.font = Font(name=F, size=10, bold=(j == 3 and v == 'POWER')); c.border = BOX
                    c.alignment = Alignment(wrap_text=j == 5, vertical='top'); c.fill = PatternFill('solid', fgColor=DCOL.get(d['d'], 'FFFFFF'))
                r += 1
    ws.auto_filter.ref = f'A1:E{r - 1}'
    wb.save(out)
    print('saved', out)
