#!/usr/bin/env python3
"""The Downloads of Kindergarten to Grade 5: Year at a Glance, Weekly Pacing Guide, Teaching and Pacing Handbook (18 PDFs
in preview/docs), made from the calendar that is in index.html now (PACING). The pacing workbook is year_docs_xlsx.py.

    python3 lessons/_kit/year_docs.py            # writes the 18 PDFs and the workbook, and preview/docs/made_from.json
    python3 lessons/_kit/year_docs.py --check    # exit 1 if the calendar changed after they were made

Run it after every change to the calendar. It replaces tools/domain-sequence/gen_docs.py of the branch domain-sequence,
whose plan stopped matching the site. Printing needs node and Playwright (year_docs.js)."""
import base64, datetime, gzip, hashlib, html, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
DOCS = os.path.join(REPO, 'preview', 'docs')
H = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
D = json.loads(gzip.decompress(base64.b64decode(re.search(r'<script id="__data"[^>]*>(.*?)</script>', H, re.S).group(1).strip())))
PAC, CMAP = D['PACING'], D['CCSSMAP']
WD = PAC['weekDates']
GRADES = ['K', 'G1', 'G2', 'G3', 'G4', 'G5']
GNAME = {'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5', 'PK': 'PK4'}
YEAR = {'K': 1, 'G1': 2, 'G2': 3, 'G3': 4, 'G4': 5, 'G5': 6}
PREFIX = {'K': 'K.', 'G1': '1.', 'G2': '2.', 'G3': '3.', 'G4': '4.', 'G5': '5.'}
DOMC = {'CC': '#E8B23A', 'OA': '#E06C4F', 'NBT': '#5E9A72', 'NF': '#A866C2', 'MD': '#4A7FD0', 'G': '#7A5CCB', '': '#8C8C8C'}
DOMSHORT = {'CC': 'Counting & Cardinality', 'OA': 'Operations & Algebraic Thinking', 'NBT': 'Number & Operations in Base Ten',
            'NF': 'Number & Operations: Fractions', 'MD': 'Measurement & Data', 'G': 'Geometry'}
STRANDS = [('standard', 'Standard', '~4 new lessons a week'), ('priority', 'Priority', '~3'), ('essential', 'Essential', '~2')]
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
e = html.escape
TODAY = datetime.date.today().strftime('%B ') + f'{datetime.date.today().day}, {datetime.date.today().year}'
wn = lambda w: int(str(w)[1:])
WEEKS = [w for w in sorted(WD, key=wn)]
TEACH_DAYS = sum(WD[w].get('days', 0) for w in WEEKS)


def dshort(iso):
    y, m, d = iso.split('-')
    return f"{MON[int(m) - 1]} {int(d)}"


def wdates(w):
    x = WD[w]
    a, b = x['start'].split('-'), x['end'].split('-')
    return f"{dshort(x['start'])}–{int(b[2])}" if a[1] == b[1] else f"{dshort(x['start'])} – {dshort(x['end'])}"


def lesson_kind(x):
    if x.get('f') in ('exam', 'map', 'test'): return x['f']
    if re.match(r'Mixed review \d+$', x.get('n') or ''): return 'mixed'
    if x.get('f') == 'committee': return 'build'
    if x.get('g'): return 'copy'
    if x.get('e') is not None: return 'enrich'
    return 'core'


def block_steps(P, order, b, track):
    """One domain's rows on one pacing: the same rules as maBlockSteps in index.html (a shared week is cut at the test)."""
    u, dl, out = P['units'][b], [x for x in order if x[1]['kind'] == 'domain'], []
    k = next((i for i, x in enumerate(dl) if x[0] == b), -1)
    prev = dl[k - 1][1] if k > 0 else None
    nxt = dl[k + 1][1] if 0 <= k < len(dl) - 1 else None
    for w in P['weeks']:
        n = wn(w['wk'])
        if not wn(u['a']) <= n <= wn(u['z']): continue
        ls = (w['t'].get(track) or {}).get('st', [])
        free = u['kind'] == 'enrich' and not any(wn(x['a']) <= n <= wn(x['z']) for _, x in dl)
        ix = [i for i, x in enumerate(ls) if free or (u['kind'] == 'enrich') == (x.get('e') is not None)]

        def at(d):
            e_ = [i for i in ix if ls[i].get('f') == 'exam']
            return next((i for i in e_ if ls[i].get('d') == d), e_[0] if e_ else -1)
        if u['kind'] == 'domain':
            if prev and prev['z'] == w['wk']:
                i = at(prev['dom']); ix = [] if i < 0 else [j for j in ix if j > i]
            if nxt and nxt['a'] == w['wk']:
                i = at(u['dom']); ix = [j for j in ix if i < 0 or j < i]
        out += [{**ls[i], 'wk': w['wk'], 'si': i, 'unit': b, 'kind': lesson_kind(ls[i])} for i in ix]
    return [x for x in out if x['kind'] not in ('exam', 'map', 'test')]


def free_days(w, track):
    """Days with nothing planned: these are the support days."""
    return max(0, WD[w['wk']].get('days', 0) - len((w['t'].get(track) or {}).get('st', [])))


def grade_model(g):
    P = PAC['grades'][g]
    units = P['units']
    order = sorted(units.items(), key=lambda kv: (kv[1]['kind'] == 'enrich', wn(kv[1]['a'])))
    dom_units = [b for b, u in order if u['kind'] == 'domain']
    tests = {t['dom']: t for t in D['DOMAIN_TESTS'].get(g, [])}
    mapwk = next((w['wk'] for w in P['weeks'] for x in w['t']['standard'].get('st', []) if x.get('f') == 'map'), None)
    per = {}
    for s, _, _ in STRANDS:
        per[s] = [x for b, _ in order for x in block_steps(P, order, b, s)]
        n = sum(1 for w in P['weeks'] for x in w['t'][s]['st'] if lesson_kind(x) not in ('exam', 'map', 'test'))
        assert n == len(per[s]), f'{g} {s}: {n} lesson days in the calendar, {len(per[s])} placed in a domain'
    return P, units, order, dom_units, tests, mapwk, per


def unit_no(order, b):
    return str([x for x, _ in order].index(b) + 1)


def lessons_of(rows):
    """Second days and reviews are days, not more lessons."""
    seen, out = set(), []
    for x in rows:
        k = (x['n'], x.get('g'))
        if x['kind'] != 'mixed' and k not in seen: seen.add(k); out.append(x)
    return out


def tag_html(x, g):
    k = lesson_kind(x)
    out = []
    if x.get('d2'): out.append('<span class="tg day">DAY 2</span>')
    if x.get('rv') or k == 'mixed': out.append('<span class="tg enr">REVIEW</span>')
    if k == 'build': out.append('<span class="tg build">AWSAJ LESSON</span>')
    if x.get('g'): out.append(f'<span class="tg copy">FROM {e(GNAME.get(x["g"], x["g"]).upper())}</span>')
    if k == 'enrich': out.append('<span class="tg enr">ENRICHMENT</span>')
    return ''.join(out)


def lesson_html(x, g):
    k = lesson_kind(x)
    if k == 'exam':
        return f'<div class="ls exam">■ DOMAIN ASSESSMENT · {e(DOMSHORT.get(x.get("d"), x.get("d", "")))}</div>'
    if k == 'map':
        return '<div class="ls map">■ MAP GROWTH WINDOW (SPRING)</div>'
    if k == 'test':
        return f'<div class="ls test">{e(x["n"])}</div>'
    cls = 'ls' + (' pw' if x.get('p') else '')
    codes = ' '.join(x.get('c') or [])
    return f'<div class="{cls}">{e(x["n"])} <span class="cc">{e(codes)}</span>{tag_html(x, g)}</div>'


CSS_BASE = """
@page{margin:9mm 9mm 11mm}
*{box-sizing:border-box}
body{font-family:'Liberation Sans','DejaVu Sans',Arial,sans-serif;color:#1C1916;margin:0;font-size:9pt;line-height:1.35}
.mono{font-family:'DejaVu Sans Mono','Liberation Mono',monospace;letter-spacing:.04em}
.tg{display:inline-block;font:700 6.2pt 'DejaVu Sans Mono',monospace;letter-spacing:.04em;border-radius:3px;padding:0 3px;margin-left:4px;vertical-align:1px;white-space:nowrap}
.tg.build{background:#E8720C;color:#fff}.tg.copy{background:#DDE8FA;color:#1D4E9E;border:1px solid #A8C1EC}
.tg.day{background:#1C1916;color:#fff}.tg.enr{background:#EEE3F7;color:#6A3A8C;border:1px solid #CDB2E3}
.cc{font:6.6pt 'DejaVu Sans Mono',monospace;color:#8A8077}
"""

# ---------------------------------------------------------------- weekly pacing guide
PG_CSS = CSS_BASE + """
@page{size:A4 landscape}
h1{font-size:17pt;margin:0;display:flex;align-items:center;gap:10px}
.gchip{font-size:9pt;color:#fff;border-radius:4px;padding:2px 8px}
.note{border:1px solid #9CC9A8;background:#EEF6F0;border-radius:6px;padding:6px 9px;font-size:7.6pt;margin:6px 0 4px}
.key{font-size:7.4pt;color:#5A524A;margin:3px 0 6px}
table{width:100%;border-collapse:collapse;table-layout:fixed}
thead th{background:#1C1916;color:#fff;font:700 7.4pt 'DejaVu Sans Mono',monospace;letter-spacing:.05em;text-align:left;padding:4px 6px}
thead{display:table-header-group}
tr{page-break-inside:avoid;break-inside:avoid}
td{vertical-align:top;border-bottom:1px solid #E4DCCF;padding:3px 5px}
td.wk{width:74px;font-size:7pt;color:#5A524A}td.wk b{font-size:9pt;color:#1C1916;display:block}
.ls{font-size:7.9pt;padding:1px 3px;margin:1px 0;border-radius:2px}
.ls.pw{background:#FFF1B8}.ls.test{color:#1D4E9E;font-weight:700}
.ls.exam{background:#B71C1C;color:#fff;font:700 7pt 'DejaVu Sans Mono',monospace;letter-spacing:.04em}
.ls.map{background:#5B2A86;color:#fff;font:700 7pt 'DejaVu Sans Mono',monospace;letter-spacing:.04em}
.ev{font-size:7pt;color:#7A7066;font-style:italic;margin-top:2px}
.sup{font-size:6.6pt;color:#7A7066;margin-top:3px}
tr.band td{font:700 8.4pt 'Liberation Sans',sans-serif;color:#fff;padding:4px 7px}
tr.band .sub{font:400 7pt 'DejaVu Sans Mono',monospace;opacity:.92;margin-left:8px}
tr.pills td{background:#FDEDF5;border-bottom:1px solid #E7B5CF;padding:3px 6px}
.ph{font:700 6.8pt 'DejaVu Sans Mono',monospace;color:#C2185B;margin-right:6px}
.pill{display:inline-block;font-size:6.6pt;border:1px solid #D9B3C7;background:#fff;border-radius:8px;padding:0 5px;margin:1px 2px}
.pill i{font-style:normal;font-weight:700;margin-right:3px}
tr.examrow td{background:#FFF6F5;border:1px solid #E9B8B3;font-size:7.8pt;padding:4px 7px}
tr.examrow b{color:#B71C1C}
a{color:#B71C1C}
.foot{font-size:7pt;color:#8A8077;margin-top:8px}
"""


def exam_week(P, track, dom):
    return next((w['wk'] for w in P['weeks'] for x in w['t'][track]['st'] if x.get('f') == 'exam' and x.get('d') == dom), None)


def pacing_guide(g):
    P, units, order, dom_units, tests, mapwk, per = grade_model(g)
    starts = {}
    for b, u in order:
        starts.setdefault(u['a'], []).append((b, u))
    rows = []
    for w in P['weeks']:
        wk = w['wk']
        for b, u in starts.get(wk, []):
            col = DOMC.get(u['dom'], '#8C8C8C')
            if u['kind'] == 'domain':
                t = tests.get(u['dom'])
                sub = f"{u['a']}–{u['z']} · domain assessment {t['wk'] if t else u['z']}" + (f" · power standards {', '.join(u['pw'])}" if u['pw'] else '')
                label = f"D{unit_no(order, b)} · {u['n']}"
            else:
                sub = f"{u['a']}–{u['z']}"
                label = 'LAST WEEKS · review and enrichment'
            rows.append(f'<tr class="band"><td colspan="4" style="background:{col}">{e(label)}<span class="sub">{e(sub)}</span></td></tr>')
        x = WD[wk]
        cells = [f'<td class="wk"><b>{wk}</b>{x["q"]} · {wdates(wk)}<br>{x.get("days", 0)} teaching day{"s" if x.get("days", 0) != 1 else ""}</td>']
        for s, _, _ in STRANDS:
            t = w['t'].get(s) or {}
            inner = ''.join(lesson_html(y, g) for y in t.get('st', []))
            if t.get('ev'): inner += ''.join(f'<div class="ev">{e(v)}</div>' for v in t['ev'])
            fd = free_days(w, s)
            if fd: inner += f'<div class="sup">+ {fd} support day{"s" if fd > 1 else ""}</div>'
            if not inner: inner = '<div class="sup">no lessons this week</div>'
            cells.append(f'<td>{inner}</td>')
        rows.append('<tr>' + ''.join(cells) + '</tr>')
        pl = (w['t'].get('standard') or {}).get('pl') or []
        if pl:
            ps = ''.join(f'<span class="pill" style="border-color:{p.get("color", "#D9B3C7")}"><i style="color:{p.get("color", "#C2185B")}">{e(p.get("tag", ""))}</i>{e(p["name"])}</span>' for p in pl)
            rows.append(f'<tr class="pills"><td colspan="4"><span class="ph">SUPPORT DAY · PICK ONE</span>{ps}</td></tr>')
        for y in (w['t'].get('standard') or {}).get('st', []):
            if y.get('f') == 'exam':
                t = tests.get(y.get('d'))
                link = f' · <a href="https://drive.google.com/file/d/{t["t"][1]}/view">{e(t["t"][0])}</a>' if t and t.get('t') else ''
                late = [f"{n} {o}" for s, n, _ in STRANDS for o in [exam_week(P, s, y.get('d'))] if o and o != wk]
                sem = (' (' + ', '.join(late) + ')' if late else '') + (' · counts for the ' + ('Semester 1' if t['sem'] == 'S1' else 'Semester 2') + ' report') if t else ''
                rows.append(f'<tr class="examrow"><td colspan="4"><b>DOMAIN ASSESSMENT · {e(DOMSHORT.get(y.get("d"), ""))}</b> · {wk} on every pacing{sem}{link}</td></tr>')
            if y.get('f') == 'map':
                rows.append(f'<tr class="examrow" style="background:#F3ECF9"><td colspan="4" style="background:#F3ECF9;border-color:#C9B3E0"><b style="color:#5B2A86">MAP GROWTH WINDOW · {wk}</b> · spring window</td></tr>')
    col = DOMC.get(units[dom_units[0]]['dom'], '#555')
    body = f"""
<h1><span class="gchip" style="background:{col}">{GNAME[g]}</span>Weekly Pacing Guide · 2026–27 <span style="font-size:9pt;color:#8A8077;font-weight:400">White Rose Year {YEAR[g]} and Common Core</span></h1>
<div class="note"><b>ONE DOMAIN AT A TIME.</b> Each unit teaches one Common Core domain. Each domain has one domain assessment (red rows). <b>YOU CAN CHANGE THE PACING IN ANY WEEK.</b> Move up to Standard when students are secure. Move down to Priority or Essential when they need more time. All three pacings teach the same domain at the same time. A slower pacing can be a few lessons behind: teach those lessons on a support day when a student moves up.</div>
<div class="key"><span class="ls pw" style="display:inline">Yellow</span> = power standard. <span class="tg build">AWSAJ LESSON</span> = our own lesson for a Common Core standard. <span class="tg copy">FROM GRADE 2</span> = a lesson from another grade. <span class="tg day">DAY 2</span> = the second day of a lesson. <span class="tg enr">REVIEW</span> = a lesson taught before. <span class="ls test" style="display:inline">Blue words</span> = a unit or strand assessment. Pink = lessons for a support day (pick one). Every lesson opens on the site.</div>
<table><thead><tr><th style="width:74px">WEEK</th>{''.join(f'<th>{n.upper()} · {d}</th>' for _, n, d in STRANDS)}</tr></thead><tbody>
{''.join(rows)}
</tbody></table>
<div class="foot">Made from the calendar on the site on {TODAY}. If the site shows a different week, follow the site.</div>"""
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{GNAME[g]} Weekly Pacing Guide 2026-27</title><style>{PG_CSS}</style></head><body>{body}</body></html>'


# ---------------------------------------------------------------- handbook
HB_CSS = CSS_BASE + """
@page{size:A4 portrait;margin:14mm 14mm 16mm}
body{font-size:9.4pt}
.cover h1{font-size:12pt;letter-spacing:.18em;margin:0 0 4px;color:#5A524A}
.cover h2{font-size:22pt;margin:0;line-height:1.1}
.cover .sub{color:#5A524A;margin:6px 0 16px}
table{width:100%;border-collapse:collapse}
.facts td{padding:5px 6px;border-bottom:1px solid #E4DCCF;vertical-align:top}
.facts td:first-child{width:118px;font:700 7.6pt 'DejaVu Sans Mono',monospace;letter-spacing:.06em;color:#5A524A}
.box{border:1px solid #E4DCCF;border-left:4px solid #1565C0;border-radius:6px;padding:8px 11px;margin:10px 0;break-inside:avoid}
.box h3{font:700 8pt 'DejaVu Sans Mono',monospace;letter-spacing:.08em;margin:0 0 5px;color:#1565C0}
.box.green{border-left-color:#2E7D32;background:#F1F8F2}.box.green h3{color:#2E7D32}
.box.red{border-left-color:#B71C1C;background:#FFF8F7}.box.red h3{color:#B71C1C}
.box.orange{border-left-color:#E8720C;background:#FFF7EF}.box.orange h3{color:#B4530A}
.box p{margin:4px 0}.box.long{break-inside:auto}.box tr{break-inside:avoid}.box.long h3,.box.long>p,.box.long tr:nth-child(-n+3){break-after:avoid}
.sec{background:#1565C0;color:#fff;border-radius:5px;padding:6px 11px;font-size:13pt;font-weight:700;margin:0 0 10px}
.pb{break-before:page}
.qt td,.qt th{border-bottom:1px solid #E4DCCF;padding:5px 6px;text-align:left;vertical-align:top}
.qt th{font:700 7.4pt 'DejaVu Sans Mono',monospace;letter-spacing:.06em;color:#5A524A}
.dchip{display:inline-block;color:#fff;border-radius:3px;padding:1px 6px;font-size:8pt;font-weight:700;margin:1px 3px 1px 0}
.bars{margin:6px 0 2px}
.qrow{display:flex;align-items:flex-start;margin:14px 0 4px}
.qlab{width:86px;font-weight:700;font-size:10pt}.qlab small{display:block;font-weight:400;font-size:7.4pt;color:#8A8077}
.strip{flex:1;display:flex;height:38px;border-radius:3px;overflow:hidden}
.wcol{flex:1;display:flex;flex-direction:column;border-right:1px solid rgba(255,255,255,.6)}
.wcol div{flex:1}
.marks{display:flex;margin-left:86px;font:6.4pt 'DejaVu Sans Mono',monospace;color:#5A524A}
.marks div{flex:1;text-align:center;overflow:visible;white-space:nowrap}
.legend span{display:inline-block;margin:2px 8px 2px 0;font-size:7.6pt}
.legend i{display:inline-block;width:12px;height:9px;border-radius:2px;margin-right:4px;vertical-align:-1px}
ul{margin:4px 0 4px 16px;padding:0}li{margin:2px 0}
.small{font-size:8pt;color:#5A524A}
"""


def fluency_text(g):
    if g in ('G4', 'G5'):
        return ("The Fluency Bee books stop at Grade 3. The 10 to 15 minutes still happen every day: use the facts your students "
                "do not know by heart yet.")
    return f"{GNAME[g]} uses the Fluency Bee Year {YEAR[g]} book, one step a day. A class below level uses an earlier book."


def handbook(g):
    P, units, order, dom_units, tests, mapwk, per = grade_model(g)
    cm = CMAP['grades'][g]
    std = per['standard']
    cnt = {s: len(lessons_of(per[s])) for s, _, _ in STRANDS}
    kinds = {}
    for x in lessons_of(std): kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
    builds = [x for x in lessons_of(std) if x['kind'] == 'build']
    copies = [x for x in lessons_of(std) if x['kind'] == 'copy']
    pw = sorted({c for b in dom_units for c in units[b]['pw']})
    first = {}
    for x in std:
        for c in x.get('c') or []:
            first.setdefault(c, x['wk'])
    rowsg = [r for d in cm['domains'] for r in d['rows'] if r['c'].startswith(PREFIX[g])]
    named = lambda c: any(x == c or x.startswith(c + '.') or c.startswith(x + '.') for x in first)   # 3.NF.A.3 is named by 3.NF.A.3.D
    taught = [r for r in rowsg if named(r['c'])]
    missing = [r['c'] for r in rowsg if not named(r['c'])]
    s1 = [t for t in tests.values() if t['sem'] == 'S1']
    s2 = [t for t in tests.values() if t['sem'] == 'S2']
    supdays = {s: sum(free_days(w, s) for w in P['weeks']) for s, _, _ in STRANDS}

    def dchip(dom, text=None):
        return f'<span class="dchip" style="background:{DOMC.get(dom, "#8C8C8C")}">{e(text or dom or "E")}</span>'

    # quarters
    QS = ['Q1', 'Q2', 'Q3', 'Q4']
    QL = {'Q1': 'Sep–Oct', 'Q2': 'Nov–Dec', 'Q3': 'Jan–Mar', 'Q4': 'Apr–Jun'}
    qweeks = {q: [w for w in WEEKS if WD[w]['q'] == q] for q in QS}
    qrows = []
    for q in QS:
        ws = qweeks[q]
        items = []
        for b, u in order:
            qa, qz = WD[u['a']]['q'], WD[u['z']]['q']
            if QS.index(qa) <= QS.index(q) <= QS.index(qz):
                lab = f"D{unit_no(order, b)} {u['n']}" if u['kind'] == 'domain' else 'Last weeks · review and enrichment'
                if QS.index(q) > QS.index(qa): lab += f' (continues from {qa})'
                items.append(dchip(u['dom'], lab) + f'<span class="small">{u["a"]}–{u["z"]}</span>')
        ev = [f"{t['n']} assessment {t['wk']}" for t in tests.values() if WD[t['wk']]['q'] == q]
        if mapwk and WD[mapwk]['q'] == q: ev.append(f'MAP Growth {mapwk}')
        qrows.append(f'<tr><td><b>{q}</b><br><span class="small">{ws[0]}–{ws[-1]} · {QL[q]}</span></td><td>{"<br>".join(items)}<div class="small" style="margin-top:4px">{" · ".join(e(x) for x in ev)}</div></td></tr>')

    # bars: one column per week, colored by the domain(s) taught that week on Standard
    def week_doms(wk):
        ds = []
        for x in std:
            if x['wk'] == wk:
                d = units[x['unit']]['dom'] if x['unit'] in units else ''
                if d not in ds: ds.append(d)
        return ds
    bars = []
    examwk = {t['wk']: t['dom'] for t in tests.values()}
    for q in QS:
        ws = [w for w in qweeks[q] if w != 'W39']
        cols = []
        for w in ws:
            ds = week_doms(w) or [u['dom'] for _, u in order if u['kind'] == 'domain' and wn(u['a']) <= wn(w) <= wn(u['z'])][:1] or ['']
            cols.append('<div class="wcol">' + ''.join(f'<div style="background:{DOMC.get(d, "#8C8C8C")}"></div>' for d in ds) + '</div>')
        marks = []
        for w in ws:
            m = ''
            if w in examwk: m = f'▲ {examwk[w]} test'
            if w == mapwk: m = (m + ' · ' if m else '▲ ') + 'MAP'
            marks.append(f'<div>{e(m)}</div>')
        nls = len(lessons_of([x for x in std if WD[x['wk']]['q'] == q]))
        bars.append(f'<div class="qrow"><div class="qlab">{q} · {QL[q]}<small>{ws[0]}–{ws[-1]} · {nls} lessons</small></div><div class="strip">{"".join(cols)}</div></div><div class="marks">{"".join(marks)}</div>')
    legend = ''.join(f'<span><i style="background:{DOMC[units[b]["dom"]]}"></i>{e(units[b]["n"])}</span>' for b in dom_units) + f'<span><i style="background:{DOMC[""]}"></i>Review and enrichment</span>'

    # domain table
    drows = []
    for b, u in order:
        if u['kind'] == 'domain':
            t = tests.get(u['dom'])
            nl = {s: len(lessons_of([x for x in per[s] if x['unit'] == b])) for s, _, _ in STRANDS}
            bl = [x['n'] for x in builds if x['unit'] == b]
            cp = [f"{x['n']} ({GNAME.get(x['g'], x['g'])})" for x in copies if x['unit'] == b]
            notes = ''
            if bl: notes += '<div class="small"><b>Awsaj lessons:</b> ' + e('; '.join(bl)) + '</div>'
            if cp: notes += '<div class="small"><b>From another grade:</b> ' + e('; '.join(cp)) + '</div>'
            drows.append(f'<tr><td>{dchip(u["dom"], "D" + unit_no(order, b))}</td><td><b>{e(u["n"])}</b>{notes}</td><td>{u["a"]}–{u["z"]}</td><td>{nl["standard"]} / {nl["priority"]} / {nl["essential"]}</td><td class="small">{e(", ".join(u["pw"])) or "·"}</td><td>{t["wk"] if t else ""}<div class="small">{"S1" if t and t["sem"] == "S1" else "S2"} report</div></td></tr>')
        else:
            nl = {s: len(lessons_of([x for x in per[s] if x['unit'] == 'E'])) for s, _, _ in STRANDS}
            drows.append(f'<tr><td>{dchip("", "E")}</td><td><b>Last weeks</b><div class="small">Review and enrichment.</div></td><td>{u["a"]}–{u["z"]}</td><td>{nl["standard"]} / {nl["priority"]} / {nl["essential"]}</td><td>·</td><td>·</td></tr>')

    brow = ''.join(f'<tr><td>{x["wk"]}</td><td><b>{e(x["n"])}</b></td><td class="small">{e(", ".join(x.get("c") or []))}</td><td>{e(units[x["unit"]]["n"] if x["unit"] in units else "")}</td></tr>' for x in builds)
    crow = ''.join(f'<tr><td>{x["wk"]}</td><td><b>{e(x["n"])}</b></td><td>{e(GNAME.get(x["g"], x["g"]))}</td><td class="small">{e(", ".join(x.get("c") or []))}</td></tr>' for x in copies)
    trow = ''.join(f'<tr><td>{t["wk"]}</td><td><b>{e(t["n"])}</b></td><td>{"Semester 1" if t["sem"] == "S1" else "Semester 2"}</td><td class="small"><a href="https://drive.google.com/file/d/{t["t"][1]}/view">{e(t["t"][0])}</a></td></tr>' for t in sorted(tests.values(), key=lambda t: wn(t['wk'])) if t.get('t'))

    title = f'{GNAME[g]} (Year {YEAR[g]}) Math Teaching & Pacing Handbook · 2026–27'
    late = [f"{n}: {DOMSHORT[d]} in {o}" for d, t in tests.items() for s, n, _ in STRANDS for o in [exam_week(P, s, d)] if o and o != t['wk']]
    late_li = '<li>The domain assessment is in the same week on every pacing' + (' (but ' + '; '.join(late) + ')' if late else '') + '.</li>'
    body = f"""
<div class="cover">
<h1>AWSAJ {GNAME[g].upper()} MATHEMATICS</h1>
<h2>White Rose (Year {YEAR[g]}) mapped to the Common Core<br>Teaching &amp; Pacing Handbook</h2>
<div class="sub">2026–2027 · one Common Core domain at a time · three pacings · for teachers and instructional assistants</div>
<table class="facts">
<tr><td>LESSONS</td><td>{cnt['standard']} on Standard: {kinds.get('core', 0) + kinds.get('enrich', 0)} White Rose lessons, {kinds.get('copy', 0)} from other grades, {kinds.get('build', 0)} Awsaj lessons. All are on the site.</td></tr>
<tr><td>CALENDAR</td><td>2026–2027 · W01 starts {dshort(WD['W01']['start'])}, 2026 · Sunday to Thursday · {TEACH_DAYS} teaching days · Semester 1 is W01–W14</td></tr>
<tr><td>STRUCTURE</td><td>{len(dom_units)} domains, one after the other{f' · MAP Growth window {mapwk}' if mapwk else ''} · last weeks {units['E']['a']}–{units['E']['z']}</td></tr>
<tr><td>STANDARDS</td><td>Common Core {GNAME[g]} · {len(taught)} of {len(rowsg)} grade-level standards named on a Standard lesson · {len(pw)} power standards</td></tr>
<tr><td>PACINGS</td><td>Standard {cnt['standard']} lessons (about 4 a week) · Priority {cnt['priority']} (about 3) · Essential {cnt['essential']} (about 2) · the free days are support days</td></tr>
<tr><td>ASSESSMENT</td><td>{len(tests)} domain assessments ({len(s1)} for Semester 1, {len(s2)} for Semester 2), and unit and strand assessments</td></tr>
<tr><td>GO WITH IT</td><td>Weekly Pacing Guide (every week) · pacing workbook (spreadsheet) · the site, where every lesson opens</td></tr>
</table>
<div class="box"><h3>CHOOSE A PACING · AND CHANGE IT WHEN YOUR STUDENTS NEED IT</h3>
<p><b>Standard</b> · every lesson, about 4 a week. <b>Priority</b> · the important lessons, about 3 a week. <b>Essential</b> · only the most important lessons, about 2 a week.</p>
<p><b>You can change it in any week.</b> Move a student, a group or the class up to Standard when the work is secure. Move down to Priority or Essential when they need more time. All three pacings teach the same domain at the same time. A slower pacing can be a few lessons behind: teach those lessons on a support day when a student moves up.</p></div>
<div class="box green"><h3>DAILY FLUENCY · 10–15 MINUTES, EVERY DAY</h3><p>{e(fluency_text(g))}</p>
<p><b>Do it every day,</b> also in a short week. <b>Start where your students are:</b> find the first facts they do not know by heart, and begin there.</p></div>
</div>

<div class="pb"></div>
<div class="sec">◎ {GNAME[g]} on one page</div>
<table class="qt"><tr><th style="width:110px">QUARTER</th><th>DOMAINS IN TEACHING ORDER · ASSESSMENTS{' · MAP' if mapwk else ''}</th></tr>{''.join(qrows)}</table>
<div class="box red"><h3>THE RULES OF THE YEAR</h3><ul>
<li>Teach one domain, then the next. Each domain has one <b>domain assessment</b>.</li>
{late_li}<li>Give each unit pre-assessment before the unit, and the post-assessment after it. Give the strand assessment before the strand is first taught.</li>
<li>Use the support days for what an assessment shows. Keep earlier domains alive with Flashback 4 and daily fluency.</li>
<li>Domain assessments up to W14 count for the Semester 1 report. The rest count for Semester 2.</li></ul></div>
<div class="sec" style="margin-top:14px">❖ The year at a glance</div>
<div class="small">One column is one teaching week, colored by the domain that Standard teaches that week (a split column is a week where one domain ends and the next begins). ▲ marks a domain assessment{' or the MAP window' if mapwk else ''}.</div>
<div class="legend" style="margin-top:6px">{legend}</div>
<div class="bars">{''.join(bars)}</div>

<div class="pb"></div>
<div class="sec">1 · The domains · lessons, power standards and assessments</div>
<table class="qt"><tr><th style="width:34px">#</th><th>DOMAIN</th><th style="width:66px">WEEKS</th><th style="width:76px">LESSONS S / P / E</th><th style="width:110px">POWER STANDARDS</th><th style="width:76px">ASSESSED</th></tr>{''.join(drows)}</table>
<div class="box red"><h3>THE DOMAIN ASSESSMENTS</h3>
<table class="qt"><tr><th style="width:44px">WEEK</th><th>ASSESSMENT</th><th style="width:76px">REPORT</th><th>BOOKLET</th></tr>{trow}</table>
</div>
{f'<div class="box orange long"><h3>AWSAJ LESSONS · {len(builds)}</h3><p class="small">Our own lessons for Common Core standards that White Rose does not teach in this grade. All are on the site.</p><table class="qt"><tr><th style="width:44px">WEEK</th><th>LESSON</th><th style="width:120px">CCSS</th><th style="width:150px">DOMAIN</th></tr>{brow}</table></div>' if builds else ''}
{f'<div class="box long"><h3>LESSONS FROM ANOTHER GRADE · {len(copies)}</h3><p class="small">Each one teaches something this grade needs. Open it from the lesson on the site.</p><table class="qt"><tr><th style="width:44px">WEEK</th><th>LESSON</th><th style="width:86px">FROM</th><th style="width:140px">CCSS</th></tr>{crow}</table></div>' if copies else ''}

<div class="pb"></div>
<div class="sec">2 · How to read the Weekly Pacing Guide</div>
<p>One row is one school week. The three pacings are side by side. A colored band starts each domain. A red row is a domain assessment.{' A purple row is the spring MAP window.' if mapwk else ''} The pink row has lessons from lower grades for a support day. Pick one.</p>
<p><b>Marks.</b> Yellow = power standard. AWSAJ LESSON = our own lesson. FROM GRADE 2 = a lesson from another grade. DAY 2 = the second day of a lesson. REVIEW = a lesson taught before. Blue words = a unit or strand assessment.</p>
<div class="box"><h3>ON A SUPPORT DAY, YOU CAN</h3><ul>
<li>Split a hard lesson across two days: concept first, then method.</li>
<li>Re-teach or review content that is still shaky, including gaps from the last assessment.</li>
<li>Run the pre-teach pack (teacher or instructional assistant) for an upcoming lesson, or teach from it if the class is really struggling.</li>
<li>Teach one of the lower-grade prerequisite lessons listed for that week.</li></ul></div>
<div class="box green"><h3>PRE-TEACH PACKS · 15 TO 20 MINUTES</h3>
<p>A pre-teach pack teaches what students need before the lesson. Use it for a small group that will find the lesson hard. It fits on any support day.</p></div>
<div class="box"><h3>THE GUIDE · IN EVERY LESSON</h3>
<p>Open the Guide beside the slides. It says what to do and what to say on each slide.</p></div>

<div class="sec" style="margin-top:14px">3 · The year in numbers</div>
<table class="qt"><tr><th>PACING</th><th>LESSONS</th><th>DOMAIN ASSESSMENTS</th><th>SUPPORT DAYS</th><th>AWSAJ LESSONS</th></tr>
{''.join(f'<tr><td><b>{n}</b></td><td>{cnt[s]}</td><td>{len(tests)}</td><td>{supdays[s]}</td><td>{len([x for x in lessons_of(per[s]) if x["kind"] == "build"])}</td></tr>' for s, n, _ in STRANDS)}</table>
<ul style="margin-top:10px">
<li>Grade-level standards named on a Standard lesson: {len(taught)} of {len(rowsg)}{('. Not named: ' + ', '.join(missing)) if missing else ''}.</li>
<li>Domain assessments: {', '.join(f"{t['dom']} {t['wk']}" for t in sorted(tests.values(), key=lambda t: wn(t['wk'])))}.</li>
<li>Made from the calendar on the site on {TODAY}. If the site shows a different week, follow the site.</li></ul>
"""
    foot = title
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{e(title)}</title><style>{HB_CSS}</style></head><body>{body}</body></html>', foot


# ---------------------------------------------------------------- year at a glance (one page)
YG_CSS = CSS_BASE + """
@page{size:A4 landscape;margin:7mm 8mm}
html{font-size:10px}
body{font-size:1rem;line-height:1.28}
.top{display:flex;align-items:baseline;gap:1.2rem;border-bottom:2px solid #1C1916;padding-bottom:.35rem}
.top h1{font-size:2.1rem;margin:0}.top .gchip{font-size:1.2rem;color:#fff;border-radius:4px;padding:.15rem .7rem;font-weight:700}
.top .sub{color:#5A524A;font-size:1.05rem}
.strip{display:flex;gap:.4rem;flex-wrap:wrap;margin:.45rem 0 .35rem}
.dm{border-radius:4px;padding:.25rem .55rem;color:#fff;font-size:1rem;line-height:1.2}
.dm b{font-size:1.05rem}.dm span{display:block;font:.85rem 'DejaVu Sans Mono',monospace;opacity:.95}
.cols{display:grid;grid-template-columns:repeat(4,1fr);gap:.55rem}
.q{border:1px solid #E4DCCF;border-radius:5px;overflow:hidden}
.qh{background:#1C1916;color:#fff;font:700 .95rem 'DejaVu Sans Mono',monospace;letter-spacing:.05em;padding:.25rem .5rem;display:flex;justify-content:space-between}
.wk{padding:.22rem .45rem;border-bottom:1px solid #EFE8DC;break-inside:avoid}
.wk .h{font:700 .82rem 'DejaVu Sans Mono',monospace;color:#5A524A;margin-bottom:.05rem}
.wk .h i{font-style:normal;font-weight:400;color:#8A8077}
.l{display:block;font-size:.98rem;padding-left:.55rem;border-left:3px solid #ccc;margin:.06rem 0}
.l.pw{background:#FFF1B8}.l.test{color:#1D4E9E;font-weight:700}
.t{font:700 .72rem 'DejaVu Sans Mono',monospace;border-radius:2px;padding:0 .2rem;margin-left:.25rem;white-space:nowrap}
  .t.d{background:#1C1916;color:#fff}.t.b{background:#E8720C;color:#fff}.t.c{background:#DDE8FA;color:#1D4E9E}.t.e{background:#EEE3F7;color:#6A3A8C}
.x{display:block;font:700 .82rem 'DejaVu Sans Mono',monospace;color:#fff;background:#B71C1C;border-radius:2px;padding:.08rem .35rem;margin:.1rem 0}
.x.map{background:#5B2A86}
.foot{display:flex;gap:1.2rem;justify-content:space-between;margin-top:.4rem;font-size:.9rem;color:#5A524A}
.foot b{color:#1C1916}
"""


def glance(g):
    P, units, order, dom_units, tests, mapwk, per = grade_model(g)
    byw = {}
    for x in per['standard']: byw.setdefault(x['wk'], []).append(x)
    QS = ['Q1', 'Q2', 'Q3', 'Q4']
    QL = {'Q1': 'SEP–OCT', 'Q2': 'NOV–DEC', 'Q3': 'JAN–MAR', 'Q4': 'APR–JUN'}
    strip = []
    for b, u in order:
        t = tests.get(u['dom']) if u['kind'] == 'domain' else None
        lab = f"D{unit_no(order, b)} · {u['n']}" if u['kind'] == 'domain' else 'Last weeks · review and enrichment'
        sub = f"{u['a']}–{u['z']}" + (f" · assessed {t['wk']}" if t else '')
        strip.append(f'<div class="dm" style="background:{DOMC.get(u["dom"], "#8C8C8C")}"><b>{e(lab)}</b><span>{e(sub)}</span></div>')
    if mapwk: strip.append(f'<div class="dm" style="background:#5B2A86"><b>MAP Growth (spring)</b><span>{mapwk}</span></div>')
    cols = []
    for q in QS:
        ws = [w for w in P['weeks'] if WD[w['wk']]['q'] == q and w['wk'] != 'W39']
        items = []
        for w in ws:
            wk = w['wk']; it = iter(byw.get(wk, []))
            body = []
            for y in (w['t'].get('standard') or {}).get('st', []):
                k = lesson_kind(y)
                if k == 'exam':
                    body.append(f'<span class="x">■ {e(DOMSHORT.get(y.get("d"), ""))} ASSESSMENT</span>'); continue
                if k == 'map':
                    body.append('<span class="x map">■ MAP GROWTH WINDOW</span>'); continue
                if k == 'test':
                    body.append(f'<span class="l test">{e(y["n"])}</span>'); continue
                x = next(it)
                assert x['n'] == y['n'], (g, wk, x['n'], y['n'])
                col = DOMC.get(units[x['unit']]['dom'] if x['unit'] in units else '', '#8C8C8C')
                tg = ('<span class="t d">DAY 2</span>' if x.get('d2') else '') + ('<span class="t e">REVIEW</span>' if x.get('rv') or k == 'mixed' else '') + ('<span class="t b">AWSAJ</span>' if k == 'build' else f'<span class="t c">{e(x["g"])}</span>' if x.get('g') else '<span class="t e">ENR</span>' if k == 'enrich' else '')
                cls = 'l' + (' pw' if x.get('p') else '')
                body.append(f'<span class="{cls}" style="border-left-color:{col}">{e(x["n"])}{tg}</span>')
            if not body: body.append('<span class="l" style="color:#8A8077">support days</span>')
            items.append(f'<div class="wk"><div class="h">{wk} <i>{wdates(wk)}</i></div>{"".join(body)}</div>')
        cols.append(f'<div class="q"><div class="qh"><span>{q} · {QL[q]}</span><span>{ws[0]["wk"]}–{ws[-1]["wk"]}</span></div>{"".join(items)}</div>')
    pw = sorted({c for b in dom_units for c in units[b]['pw']})
    col = DOMC.get(units[dom_units[0]]['dom'], '#555')
    body = f"""<div class="top"><span class="gchip" style="background:{col}">{GNAME[g]}</span><h1>The year at a glance · 2026–27</h1>
<span class="sub">What we teach, week by week · one Common Core domain at a time · Standard pacing</span></div>
<div class="strip">{''.join(strip)}</div>
<div class="cols">{''.join(cols)}</div>
<div class="foot"><span><b>Key</b> · colored edge = domain · <span style="background:#FFF1B8;padding:0 .2rem">yellow</span> = power standard · <span class="t b">AWSAJ</span> our own lesson · <span class="t c">G2</span> a lesson from that grade · <span class="t d">DAY 2</span> second day of a lesson · <span class="t e">REVIEW</span> taught before · blue words = unit or strand assessment · red = domain assessment<br>Made from the calendar on the site on {TODAY}. If the site shows a different week, follow the site.</span>
<span><b>Power standards</b> · {e(', '.join(pw))}</span></div>"""
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{GNAME[g]} Year at a Glance 2026-27</title><style>{YG_CSS}</style></head><body>{body}</body></html>'


def stamp():
    return hashlib.sha256(json.dumps([PAC['weekDates'], {g: PAC['grades'][g] for g in GRADES}, D['DOMAIN_TESTS']], sort_keys=True).encode()).hexdigest()[:16]


def main():
    made = os.path.join(DOCS, 'made_from.json')
    if '--check' in sys.argv:
        ok = os.path.exists(made) and json.load(open(made))['calendar'] == stamp()
        print('The Downloads match the calendar.' if ok else 'THE DOWNLOADS ARE OLD: the calendar changed. Run python3 lessons/_kit/year_docs.py')
        return 0 if ok else 1
    out = tempfile.mkdtemp()
    files = {}
    for g in GRADES:
        base = GNAME[g].replace(' ', '-')
        hb, foot = handbook(g)
        for k, name, text in (('pg', 'Weekly-Pacing-Guide', pacing_guide(g)), ('hb', 'Teaching-and-Pacing-Handbook', hb), ('yg', 'Year-at-a-Glance', glance(g))):
            files.setdefault(g, {})[k] = f'{base}-{name}-2026-27'
            open(f'{out}/{files[g][k]}.html', 'w', encoding='utf-8').write(text)
        files[g].update(hbfoot=foot, pgfoot=f'{GNAME[g]} Weekly Pacing Guide · 2026–27')
    json.dump(files, open(f'{out}/files.json', 'w'), indent=1)
    subprocess.run(['node', os.path.join(HERE, 'year_docs.js'), out, DOCS], check=True)
    import year_docs_xlsx
    year_docs_xlsx.write(os.path.join(DOCS, 'Awsaj-Domain-Sequence-K-5-2026-27.xlsx'))
    json.dump({'about': 'The calendar these Downloads were made from (lessons/_kit/year_docs.py --check)', 'date': str(datetime.date.today()), 'calendar': stamp()}, open(made, 'w'), indent=1)
    return 0


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    sys.exit(main())
