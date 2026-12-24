"""Printable student math books: one PDF per unit and one whole-year PDF per grade, from the built lessons.

    cd lessons/_kit && python3 build_books.py                 # all grades PK..G5
    python3 build_books.py G3 G4                               # only these grades (books/index.html keeps the others)
    python3 build_books.py --units-only G3                     # skip the whole-year book (faster)

Writes (repo root):
    books/<grade>/<grade>-U<nn>-<unit-slug>.pdf   cover, contents, each lesson's student sheet, Extra Practice
    books/<grade>/<grade>-full-year.pdf           year cover, contents, a divider before each unit, then the unit
    books/books.json                              what was built (read back by a partial re-run)
    books/index.html                              list of every book with download links and page counts

Where the lessons come from (nothing here is typed by hand, so just re-run it when more lessons are built):
  - units: the site's own unit structure, PACING.grades[g].units in index.html (the gzipped __data block), the same
    data the site's Units tab and patch_site_lessons.py use. The lessons of a unit are the grade's Standard-track rows
    (plus the "CCSS · BUILD" rows) of the unit's weeks, exactly as the Units tab lists them (stepsOf in GradeUnits):
    PK by White Rose block, K-G5 by week range a..z (the Enrichment unit takes the rows marked "e").
    Support blocks (pink lower-grade lessons) are left out. A row in a week two domain units share (the site lists it
    under both) goes to the unit whose CCSS domain matches its own code, so no lesson is printed twice.
  - order: week, then the site's order within the week; a lesson taught again in a later week is printed once.
  - lesson -> built lesson: handoff/team/year_status.json (grade + week + title -> built_id), preferring the grade's
    own Standard/CCSS-build entry over a same-title support block; a lesson built after year_status.json was made is
    still found by grade + title in lessons/*/index.html (window.LESSON).
  - a row with no built lesson (or no sheet.pdf yet) is listed in grey on the contents page as "coming soon".

Print double-sided (flip on long edge): every lesson starts on a right-hand (odd) page; a "This page is for working"
grid page fills the gap when needed. Book page numbers go in the outer bottom corner, beside the sheet's own footer.
Cover, contents, dividers and the working page are drawn with WeasyPrint; pages are joined with pypdf.
"""
import base64, datetime, glob, gzip, html, io, json, os, re, sys

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:  # pip install if missing
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', 'pypdf'])
    from pypdf import PdfReader, PdfWriter
from weasyprint import HTML

KIT = os.path.dirname(os.path.abspath(__file__))
LESSONS_DIR = os.path.dirname(KIT)
ROOT = os.path.dirname(LESSONS_DIR)
SITE = os.path.join(ROOT, 'index.html')
YEAR_STATUS = os.path.join(KIT, 'handoff', 'team', 'year_status.json')
OUT = os.path.join(ROOT, 'books')
FONTS = 'file://' + os.path.join(KIT, 'fonts') + '/'
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
OWN_PREFIX = {'PK': 'K', 'K': 'K', 'G1': '1', 'G2': '2', 'G3': '3', 'G4': '4', 'G5': '5'}

NAVY, LIGHT, ORANGE, PURPLE, GRID = '#1f4e8c', '#e8f0fa', '#d9731a', '#6a4c93', '#c5d5e6'

norm = lambda t: re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()
wnum = lambda w: int(str(w).lstrip('Ww'))
esc = lambda t: html.escape(str(t), quote=True)
slugify = lambda t: re.sub(r'[^a-z0-9]+', '-', t.lower().replace('&', ' ')).strip('-')


# ---------------------------------------------------------------- data
def load_site():
    s = open(SITE, encoding='utf-8').read()
    m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S)
    d = json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))
    return d['PACING'], {g: v.get('name', g) for g, v in d['CURRICULUM']['grades'].items()}


def scan_lessons():
    """built lessons on disk: id -> {dir, title, grade}; plus (grade, norm title) -> [ids]"""
    try:
        idx = {x['id']: x['path'].strip('/').split('/')[-1] for x in json.load(open(os.path.join(LESSONS_DIR, 'index.json')))['lessons']}
    except Exception:
        idx = {}
    by_id = {}
    for f in sorted(glob.glob(os.path.join(LESSONS_DIR, '*', 'index.html'))):
        d = os.path.dirname(f)
        if os.path.basename(d).startswith('_'):
            continue
        with open(f, encoding='utf-8') as fh:
            s = fh.read()
        i = s.find('window.LESSON')
        if i < 0:
            continue
        head = s[i:i + 3000]
        m = re.search(r'"id":\s*"([^"]+)"', head)
        if not m:
            continue
        g = re.search(r'"grade":\s*"([^"]+)"', head); t = re.search(r'"title":\s*"((?:[^"\\]|\\.)*)"', head)
        rec = {'dir': d, 'grade': g.group(1) if g else '', 'title': json.loads('"%s"' % t.group(1)) if t else ''}
        old = by_id.get(m.group(1))
        if old:  # same id in 2 folders (a renamed slug): the one index.json names, else the newer sheet
            name = os.path.basename
            if idx.get(m.group(1)) == name(old['dir']):
                continue
            if idx.get(m.group(1)) != name(d) and mtime(old['dir']) >= mtime(d):
                continue
        by_id[m.group(1)] = rec
    by_title = {}
    for i, r in by_id.items():
        by_title.setdefault((r['grade'], norm(r['title'])), []).append(i)
    return by_id, by_title


def mtime(d):
    p = os.path.join(d, 'sheet.pdf')
    return os.path.getmtime(p) if os.path.exists(p) else 0


def pdf_pages(path):
    """page count, or None when the file is missing / unreadable (e.g. being rewritten right now)"""
    if not os.path.exists(path):
        return None
    try:
        return len(PdfReader(path).pages)
    except Exception:
        return None


def code_dom(c):
    p = c.split('.')
    return p[1] if len(p) > 2 else ''


def grade_units(G, pg, ys, by_id, by_title, notes):
    """the grade's units in teaching order, each with its lessons in teaching order"""
    units = sorted(pg['units'].items(), key=lambda kv: (wnum(kv[1]['a']), kv[1].get('kind') == 'enrich', list(pg['units']).index(kv[0])))
    dom_units = [(b, u) for b, u in units if u.get('kind') == 'domain']
    rows = {b: [] for b, _ in units}
    for w in pg['weeks']:
        W = wnum(w['wk'])
        for pos, st in enumerate(((w.get('t') or {}).get('standard') or {}).get('st') or []):
            if 's' not in st:                                 # exam / MAP rows
                continue
            if st['s'] == 'SUP' and st.get('f') != 'committee':  # support rows; CCSS-build rows stay
                continue
            hits = []
            for b, u in units:
                if u.get('kind'):
                    if wnum(u['a']) <= W <= wnum(u['z']) and (u['kind'] == 'enrich') == (st.get('e') is not None):
                        hits.append(b)
                elif str(st.get('b')) == str(b):
                    hits.append(b)
            if len(hits) > 1:  # a week shared by two domain units: the unit of the lesson's own CCSS domain
                codes = st.get('c') or []
                own = [c for c in codes if c.split('.')[0] == OWN_PREFIX[G]] or codes
                pick = None
                for c in own + codes:
                    pick = next((b for b in hits if pg['units'][b].get('dom') == code_dom(c)), None)
                    if pick:
                        break
                hits = [pick or hits[0]]
            for b in hits:
                rows[b].append((W, pos, w['wk'], st))
    out = []
    for n, (b, u) in enumerate(units, 1):
        items, seen = [], set()
        for W, pos, wk, st in sorted(rows[b], key=lambda r: (r[0], r[1])):
            it = resolve(G, wk, st, ys, by_id, by_title)
            key = it['id'] or ('t', norm(st['n']))
            if key in seen:
                continue
            seen.add(key)
            items.append(it)
        for it in items:
            if it['id'] and not it['sheet'] and it['why']:
                notes.append(f"{G} U{n:02d}: {it['title']} ({it['id']}): {it['why']}")
        out.append({'n': n, 'key': b, 'name': u['n'], 'a': u['a'], 'z': u['z'], 'kind': u.get('kind') or 'block',
                    'pw': u.get('pw') or [], 'items': items})
    return out


def resolve(G, wk, st, ys, by_id, by_title):
    title = st['n']
    cand = ys.get((G, norm(title)), [])
    good = lambda x: x['kind'] == 'ccss_build' or 'standard' in (x.get('kinds') or [x['kind']])
    inweek = [x for x in cand if wk == x['week'] or wk in (x.get('other_weeks') or [])]
    pick = ([x for x in inweek if good(x)] or [x for x in cand if good(x)] or [None])[0]
    bid = pick and pick.get('built_id')
    if not bid:  # built after year_status.json was made: find it by grade + title on disk (only if unique)
        lg = st.get('g') or (pick and pick.get('lesson_grade')) or G
        ids = by_title.get((lg, norm(title)), [])
        if len(ids) == 1:
            bid = ids[0]
    it = {'title': title, 'week': wk, 'codes': st.get('c') or [], 'ccss_build': st.get('f') == 'committee',
          'id': bid, 'sheet': None, 'sheet_pages': 0, 'extra': None, 'extra_pages': 0, 'why': ''}
    if not bid:
        return it
    rec = by_id.get(bid)
    if not rec:
        it['why'] = 'no lesson folder found'
        return it
    it['title'] = rec['title'] or title
    sp = os.path.join(rec['dir'], 'sheet.pdf')
    n = pdf_pages(sp)
    if not n:
        it['why'] = 'sheet.pdf missing' if not os.path.exists(sp) else 'sheet.pdf unreadable'
        return it
    it['sheet'], it['sheet_pages'] = sp, n
    xp = os.path.join(rec['dir'], 'extra.pdf')
    xn = pdf_pages(xp)
    if xn:
        it['extra'], it['extra_pages'] = xp, xn
    return it


# ---------------------------------------------------------------- generated pages (WeasyPrint)
BASE_CSS = f"""
@font-face {{ font-family: Andika; src: url('{FONTS}andika-latin-400-normal.woff'); font-weight: 400; }}
@font-face {{ font-family: Andika; src: url('{FONTS}andika-latin-700-normal.woff'); font-weight: 700; }}
@font-face {{ font-family: Lexend; src: url('{FONTS}lexend-latin-400-normal.woff'); font-weight: 400; }}
@font-face {{ font-family: Lexend; src: url('{FONTS}lexend-latin-700-normal.woff'); font-weight: 700; }}
@page {{ size: A4; margin: 0; }}
html, body {{ margin: 0; padding: 0; background: #fff; color: #141414; font-family: Andika, sans-serif; }}
.page {{ width: 210mm; height: 296.5mm; box-sizing: border-box; padding: 14mm 16mm 16mm; position: relative; overflow: hidden;
  break-after: page; }}
.page:last-child {{ break-after: auto; }}
.kick {{ font: 700 9pt Lexend, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: {NAVY}; }}
.muted {{ color: #777; }}
.chip {{ display: inline-block; font: 700 8.5pt Lexend, sans-serif; color: {NAVY}; background: {LIGHT}; border: 1px solid #a0b4ce;
  border-radius: 2mm; padding: .4mm 2mm; margin: 0 1.2mm 1.6mm 0; }}
.chip.pw {{ background: {NAVY}; color: #fff; border-color: {NAVY}; }}
.chip.lo {{ color: #666; background: #f4f4f4; border-color: #ddd; font-weight: 400; }}
.shapes {{ position: absolute; right: 16mm; top: 14mm; }}
.shapes span {{ display: inline-block; vertical-align: middle; margin-left: 3mm; }}
.c {{ width: 9mm; height: 9mm; border-radius: 50%; background: {ORANGE}; }}
.s {{ width: 8mm; height: 8mm; background: {NAVY}; }}
.t {{ width: 0; height: 0; border-left: 5mm solid transparent; border-right: 5mm solid transparent; border-bottom: 9mm solid {PURPLE}; }}
"""

SHAPES = '<div class="shapes"><span class="c"></span><span class="s"></span><span class="t"></span></div>'


def week_span(PAC, a, z):
    wd = PAC.get('weekDates', {})
    def f(d, year):
        x = datetime.date.fromisoformat(d)
        return f"{x.day} {x.strftime('%b')}" + (f" {x.year}" if year else '')
    try:
        s, e = wd[a]['start'], wd[z]['end']
        dates = f"{f(s, s[:4] != e[:4])} – {f(e, True)}"
    except Exception:
        dates = ''
    wk = f"Week {wnum(a)}" if a == z else f"Weeks {wnum(a)}–{wnum(z)}"
    return wk, dates


def unit_codes(G, unit):
    pre = OWN_PREFIX[G]
    codes = []
    for it in unit['items']:
        for c in it['codes']:
            if c not in codes:
                codes.append(c)
    key = lambda c: [(0, int(x), '') if x.isdigit() else (1, 0, x) for x in c.split('.')]
    own = sorted([c for c in codes if c.split('.')[0] == pre], key=key)
    other = sorted([c for c in codes if c.split('.')[0] != pre], key=key)
    return own, other


def chips(G, unit, limit=None):
    own, other = unit_codes(G, unit)
    pw = set(unit['pw'])
    h = ''.join(f'<span class="chip{" pw" if c in pw else ""}">{esc(c)}</span>' for c in own)
    if other:
        h += '<div style="margin-top:1.5mm;font-size:8.5pt;color:#777">Also revisits: ' + ' '.join(
            f'<span class="chip lo">{esc(c)}</span>' for c in other) + '</div>'
    return h


def cover_html(PAC, G, gname, unit=None, units=None):
    if unit:
        wk, dates = week_span(PAC, unit['a'], unit['z'])
        label = 'Enrichment' if unit['kind'] == 'enrich' else f"Unit {unit['n']}"
        title = unit['name']
        ready = sum(1 for it in unit['items'] if it['sheet']); total = len(unit['items'])
        codes = chips(G, unit)
        pw = '<div style="font-size:8.5pt;color:#777;margin-top:1mm">Dark chips are power standards.</div>' if set(unit['pw']) & set(unit_codes(G, unit)[0]) else ''
        sub = f'{esc(wk)}{" · " + esc(dates) if dates else ""}'
    else:
        wk, dates = week_span(PAC, units[0]['a'], units[-1]['z'])
        label, title = 'The whole year', 'Math'
        ready = sum(1 for u in units for it in u['items'] if it['sheet']); total = sum(len(u['items']) for u in units)
        codes = '<ol class="ulist">' + ''.join(f'<li><b>{"Enrichment" if u["kind"] == "enrich" else "Unit " + str(u["n"])}</b> · {esc(u["name"])}</li>' for u in units) + '</ol>'
        pw = ''
        sub = f'{esc(wk)}{" · " + esc(dates) if dates else ""} · {len(units)} units'
    soon = total - ready
    return f"""<html><head><style>{BASE_CSS}
.band {{ position: absolute; left: 0; right: 0; top: 0; height: 9mm; background: {NAVY}; }}
.band2 {{ position: absolute; left: 0; right: 0; top: 9mm; height: 2mm; background: {ORANGE}; }}
.wrap {{ padding-top: 22mm; }}
.grade {{ font: 700 30pt Lexend, sans-serif; color: {NAVY}; margin: 6mm 0 0; letter-spacing: -.01em; }}
.lab {{ font: 700 13pt Lexend, sans-serif; color: {ORANGE}; margin-top: 22mm; text-transform: uppercase; letter-spacing: .08em; }}
.title {{ font: 700 34pt/1.08 Lexend, sans-serif; color: #141414; margin: 2mm 0 4mm; letter-spacing: -.015em; }}
.sub {{ font-size: 13pt; color: #444; }}
.ican {{ margin-top: 10mm; background: {LIGHT}; border: 2px solid {NAVY}; padding: 4mm 5mm 3mm; }}
.ican .kick {{ margin-bottom: 2.5mm; }}
.ulist {{ margin: 0; padding-left: 6mm; font-size: 11.5pt; line-height: 1.55; columns: 1; }}
.owner {{ position: absolute; left: 16mm; right: 16mm; bottom: 34mm; border: 2px solid {NAVY}; padding: 6mm 6mm 5mm; font-size: 13pt; }}
.owner div {{ display: flex; gap: 3mm; align-items: flex-end; margin-bottom: 5mm; }} .owner div:last-child {{ margin-bottom: 0; }}
.owner span.l {{ flex: 1; border-bottom: 1.2px solid #111; height: 7mm; }}
.foot {{ position: absolute; left: 16mm; right: 16mm; bottom: 14mm; display: flex; justify-content: space-between; font-size: 9pt; color: #777; }}
.shapes {{ top: 24mm; }}
</style></head><body><div class="page"><div class="band"></div><div class="band2"></div>{SHAPES}
<div class="wrap"><div class="kick">Elementary Math · Math</div><div class="grade">{esc(gname)}</div>
<div class="lab">{esc(label)}</div><div class="title">{esc(title)}</div><div class="sub">{sub}</div>
<div class="ican"><div class="kick">{"Common Core standards" if unit else "Units"}</div>{codes}{pw}</div></div>
<div class="owner"><div><b>Name:</b><span class="l"></span></div><div><b>Class:</b><span class="l" style="flex:.6"></span><b>Teacher:</b><span class="l"></span></div></div>
<div class="foot"><span>{ready} lesson{"s" if ready != 1 else ""} in this book{f" · {soon} coming soon" if soon else ""}</span><span>Elementary Math · {esc(gname)} Math</span></div>
</div></body></html>"""


def rows_html(unit, pages, start_no=1):
    """contents rows for one unit: lessons then extra practice. pages: id -> (sheet page, extra page) or None"""
    h = ''
    for i, it in enumerate(unit['items'], start_no):
        tag = ' <span class="cc">CCSS</span>' if it['ccss_build'] else ''
        if it['sheet']:
            p = pages.get(('s', it['id']), '000') if pages is not None else '000'
            h += f'<tr><td class="no">{i}</td><td class="tt">{esc(it["title"])}{tag}</td><td class="wk">{esc(it["week"])}</td><td class="pg">{p}</td></tr>'
        else:
            h += f'<tr class="soon"><td class="no">{i}</td><td class="tt">{esc(it["title"])}{tag}</td><td class="wk">{esc(it["week"])}</td><td class="pg">coming soon</td></tr>'
    xs = [it for it in unit['items'] if it['extra']]
    if xs:
        p0 = pages.get(('x', unit['n']), '000') if pages is not None else '000'
        h += f'<tr class="xh"><td></td><td class="tt" colspan="2">Extra Practice</td><td class="pg">{p0}</td></tr>'
        for it in xs:
            p = pages.get(('e', it['id']), '000') if pages is not None else '000'
            h += f'<tr class="xr"><td class="no"></td><td class="tt">{esc(it["title"])}</td><td class="wk"></td><td class="pg">{p}</td></tr>'
    return h


TOC_CSS = f"""
h1 {{ font: 700 22pt Lexend, sans-serif; color: {NAVY}; margin: 2mm 0 1mm; }}
.sub {{ font-size: 11pt; color: #555; margin-bottom: 5mm; }}
table {{ width: 100%; border-collapse: collapse; font-size: 11pt; }}
td {{ padding: 1.4mm 1.5mm; border-bottom: 1px solid #e2e8f0; vertical-align: baseline; }}
td.no {{ width: 8mm; font: 700 9.5pt Lexend, sans-serif; color: {NAVY}; text-align: right; padding-right: 3mm; }}
td.wk {{ width: 12mm; font-size: 9pt; color: #777; white-space: nowrap; }}
td.pg {{ width: 22mm; text-align: right; font: 700 10.5pt Lexend, sans-serif; color: {NAVY}; white-space: nowrap; }}
tr.soon td {{ color: #a3a3a3; }} tr.soon td.no {{ color: #b8c4d4; }}
tr.soon td.pg {{ font: italic 400 9.5pt Andika, sans-serif; color: #a3a3a3; }}
.cc {{ font: 700 7pt Lexend, sans-serif; color: #fff; background: #E8720C; border-radius: 1mm; padding: .2mm 1.2mm; vertical-align: 1px; }}
tr.soon .cc {{ background: #f2c79f; }}
tr.xh td {{ padding-top: 5mm; border-bottom: 2px solid {PURPLE}; }} tr.xh td.tt {{ font: 700 11.5pt Lexend, sans-serif; color: {PURPLE}; }}
tr.xh td.pg {{ color: {PURPLE}; }}
tr.xr td {{ font-size: 10.5pt; }} tr.xr td.pg {{ color: {PURPLE}; font-size: 9.5pt; }}
tr.uh td {{ padding-top: 6mm; border-bottom: 2px solid {NAVY}; font: 700 12.5pt Lexend, sans-serif; color: {NAVY}; }}
tr.uh td.pg {{ font-size: 11pt; }} tr.uh {{ break-after: avoid; }}
.note {{ margin-top: 7mm; font-size: 9pt; color: #888; }}
.page.toc {{ height: auto; min-height: 0; overflow: visible; }}
@page {{ size: A4; margin: 14mm 16mm 18mm; }}
.tocwrap {{ padding: 0; }}
"""


def toc_html(PAC, G, gname, units, pages, year):
    if year:
        body = ''
        for u in units:
            lab = 'Enrichment' if u['kind'] == 'enrich' else f"Unit {u['n']}"
            p = pages.get(('u', u['n']), '000') if pages is not None else '000'
            body += f'<tr class="uh"><td></td><td colspan="2">{esc(lab)} · {esc(u["name"])}</td><td class="pg">{p}</td></tr>' + rows_html(u, pages)
        head = f'<div class="kick">Elementary Math · {esc(gname)} · The whole year</div><h1>Contents</h1>'
    else:
        u = units[0]
        wk, dates = week_span(PAC, u['a'], u['z'])
        lab = 'Enrichment' if u['kind'] == 'enrich' else f"Unit {u['n']}"
        head = (f'<div class="kick">Elementary Math · {esc(gname)} · {esc(lab)}</div><h1>Contents</h1>'
                f'<div class="sub">{esc(u["name"])} · {esc(wk)}{" · " + esc(dates) if dates else ""}</div>')
        body = rows_html(u, pages)
    return f"""<html><head><style>{BASE_CSS}{TOC_CSS}</style></head><body><div class="tocwrap">{head}
<table>{body}</table><div class="note">Gray lessons are coming soon: they will be added when they are ready.
Lessons start on a right-hand page; print double-sided (flip on long edge).</div></div></body></html>"""


def divider_html(PAC, G, gname, u, pages):
    wk, dates = week_span(PAC, u['a'], u['z'])
    lab = 'Enrichment' if u['kind'] == 'enrich' else f"Unit {u['n']}"
    li = ''
    for i, it in enumerate(u['items'], 1):
        if it['sheet']:
            p = pages.get(('s', it['id']), '000') if pages is not None else '000'
            li += f'<div class="li"><b>{i}</b><span>{esc(it["title"])}</span><i>{p}</i></div>'
        else:
            li += f'<div class="li soon"><b>{i}</b><span>{esc(it["title"])}</span><i>soon</i></div>'
    n = len(u['items'])
    cols = 2 if n > 14 else 1
    fs = '10pt' if n <= 30 else ('9pt' if n <= 44 else '8pt')
    return f"""<html><head><style>{BASE_CSS}
.big {{ position: absolute; left: 0; top: 0; bottom: 0; width: 14mm; background: {NAVY}; }}
.page {{ padding-left: 26mm; }}
.lab {{ font: 700 13pt Lexend, sans-serif; color: {ORANGE}; margin-top: 16mm; text-transform: uppercase; letter-spacing: .08em; }}
.title {{ font: 700 30pt/1.1 Lexend, sans-serif; margin: 2mm 0 3mm; letter-spacing: -.015em; }}
.sub {{ font-size: 12pt; color: #444; margin-bottom: 6mm; }}
.lessons {{ columns: {cols}; column-gap: 8mm; font-size: {fs}; margin-top: 6mm; border-top: 2px solid {NAVY}; padding-top: 3mm; }}
.li {{ display: flex; gap: 2mm; padding: .7mm 0; break-inside: avoid; border-bottom: 1px solid #edf1f6; }}
.li b {{ font: 700 .85em Lexend, sans-serif; color: {NAVY}; width: 6mm; text-align: right; flex: none; }}
.li span {{ flex: 1; }} .li i {{ font: 700 .9em Lexend, sans-serif; font-style: normal; color: {NAVY}; }}
.li.soon {{ color: #a3a3a3; }} .li.soon i {{ font: italic 400 .85em Andika, sans-serif; color: #a3a3a3; }} .li.soon b {{ color: #b8c4d4; }}
</style></head><body><div class="page"><div class="big"></div>{SHAPES}
<div class="kick">Elementary Math · {esc(gname)}</div><div class="lab">{esc(lab)}</div><div class="title">{esc(u["name"])}</div>
<div class="sub">{esc(wk)}{" · " + esc(dates) if dates else ""}</div>{chips(G, u)}
<div class="lessons">{li}</div></div></body></html>"""


def section_html(gname, u, pages):
    xs = [it for it in u['items'] if it['extra']]
    li = ''.join(f'<div class="li"><span>{esc(it["title"])}</span><i>{pages.get(("e", it["id"]), "000") if pages is not None else "000"}</i></div>' for it in xs)
    lab = 'Enrichment' if u['kind'] == 'enrich' else f"Unit {u['n']}"
    return f"""<html><head><style>{BASE_CSS}
.big {{ position: absolute; left: 0; top: 0; bottom: 0; width: 14mm; background: {PURPLE}; }}
.page {{ padding-left: 26mm; }}
.title {{ font: 700 32pt Lexend, sans-serif; color: {PURPLE}; margin: 16mm 0 3mm; }}
.sub {{ font-size: 12pt; color: #444; margin-bottom: 8mm; }}
.li {{ display: flex; gap: 3mm; padding: 1.4mm 0; border-bottom: 1px solid #ece6f3; font-size: 11pt; }}
.li span {{ flex: 1; }} .li i {{ font: 700 10.5pt Lexend, sans-serif; font-style: normal; color: {PURPLE}; }}
</style></head><body><div class="page"><div class="big"></div>
<div class="kick" style="color:{PURPLE}">Elementary Math · {esc(gname)} · {esc(lab)}</div><div class="title">Extra Practice</div>
<div class="sub">{esc(u["name"])}: more problems for each lesson, for early finishers or another day.</div>{li}</div></body></html>"""


def working_html():
    return f"""<html><head><style>{BASE_CSS}
.page {{ padding: 9mm 11mm 16mm; display: flex; flex-direction: column; }}
.h {{ font: 700 10pt Lexend, sans-serif; color: {NAVY}; margin-bottom: 2.5mm; }}
.g {{ flex: 1; border: .3mm solid #9fb6cf; background-color: #fff;
  background-image: linear-gradient({GRID} .3mm, transparent .3mm), linear-gradient(90deg, {GRID} .3mm, transparent .3mm);
  background-size: 6mm 6mm; background-position: -.15mm -.15mm; }}
</style></head><body><div class="page"><div class="h">This page is for working</div><div class="g"></div></div></body></html>"""


def blank_html():
    return f'<html><head><style>{BASE_CSS}</style></head><body><div class="page"></div></body></html>'


def stamp_html(nums):
    """one page per book page: the book page number in the outer bottom corner (None = no number)"""
    pg = []
    for i, n in enumerate(nums, 1):
        if n is None:
            pg.append('<div class="p"></div>')
        else:
            side = 'r' if i % 2 else 'l'
            pg.append(f'<div class="p"><span class="n {side}">{n}</span></div>')
    return f"""<html><head><style>{BASE_CSS}
html, body {{ background: transparent; }}
.p {{ width: 210mm; height: 296.5mm; position: relative; break-after: page; }} .p:last-child {{ break-after: auto; }}
.n {{ position: absolute; bottom: 4.6mm; min-width: 5.8mm; height: 4.4mm; line-height: 4.4mm; padding: 0 .7mm; box-sizing: border-box;
  text-align: center; font: 700 7.5pt Lexend, sans-serif; color: #fff; background: {NAVY}; border-radius: 2.2mm; }}
.n.r {{ right: 2mm; }} .n.l {{ left: 2mm; }}
</style></head><body>{''.join(pg)}</body></html>"""


def render(h):
    return HTML(string=h, base_url=KIT).write_pdf()


# ---------------------------------------------------------------- book layout + assembly
def layout(blocks):
    """blocks: dicts with kind, pages, odd (must start on an odd page). Inserts 'working' fillers. Returns blocks with start."""
    out, p = [], 1
    for b in blocks:
        if b.get('odd') and p % 2 == 0:
            out.append({'kind': 'working', 'pages': 1, 'start': p}); p += 1
        b = dict(b, start=p); out.append(b); p += b['pages']
    return out, p - 1


def page_map(laid):
    m = {}
    for b in laid:
        if b['kind'] == 'lesson':
            m[('s', b['item']['id'])] = b['start']
        elif b['kind'] == 'extra':
            m.setdefault(('e', b['item']['id']), b['start'])
        elif b['kind'] == 'xsection':
            m[('x', b['unit']['n'])] = b['start']
        elif b['kind'] == 'divider':
            m[('u', b['unit']['n'])] = b['start']
    return m


def unit_blocks(u, year):
    bl = []
    if year:
        bl.append({'kind': 'divider', 'unit': u, 'odd': True, 'gen': True})
    for it in u['items']:
        if it['sheet']:
            bl.append({'kind': 'lesson', 'item': it, 'pages': it['sheet_pages'], 'odd': True, 'title': it['title']})
    xs = [it for it in u['items'] if it['extra']]
    if xs:
        bl.append({'kind': 'xsection', 'unit': u, 'odd': True, 'gen': True})
        for it in xs:
            bl.append({'kind': 'extra', 'item': it, 'pages': it['extra_pages'], 'odd': False, 'title': it['title']})
    return bl


def read_pdf(path, tries=6):
    """the file's bytes and page count, or (None, 0): other builds may be rewriting a lesson right now, so wait a little"""
    import time
    for t in range(tries):
        try:
            with open(path, 'rb') as f:
                data = f.read()
            return data, len(PdfReader(io.BytesIO(data)).pages)
        except Exception:
            if t < tries - 1:
                time.sleep(2)
    return None, 0


def snapshot(units, notes):
    """read every sheet / extra of the book once, so the book is made from one consistent copy"""
    for u in units:
        for it in u['items']:
            if it['sheet']:
                it['_sb'], n = read_pdf(it['sheet'])
                if it['_sb'] is None:
                    notes.append(f"{it['id']}: {it['sheet']} vanished or broke during the build: listed as coming soon")
                    it['sheet'], it['sheet_pages'], it['extra'] = None, 0, None
                else:
                    it['sheet_pages'] = n
            if it['extra']:
                it['_xb'], n = read_pdf(it['extra'])
                if it['_xb'] is None:
                    it['extra'], it['extra_pages'] = None, 0
                else:
                    it['extra_pages'] = n


def release(units):
    for u in units:
        for it in u['items']:
            it.pop('_sb', None); it.pop('_xb', None)


def make_book(path, PAC, G, gname, units, year, notes):
    snapshot(units, notes)
    try:
        return _make_book(path, PAC, G, gname, units, year)
    finally:
        release(units)


def _make_book(path, PAC, G, gname, units, year):
    head = [{'kind': 'cover', 'gen': True}, {'kind': 'blank', 'pages': 1}, {'kind': 'toc', 'gen': True, 'odd': True}]
    body = [b for u in units for b in unit_blocks(u, year)]
    gen_cache = {}

    def gen(b, pages):
        k = b['kind']
        if k == 'cover':
            h = cover_html(PAC, G, gname, None if year else units[0], units if year else None)
        elif k == 'toc':
            h = toc_html(PAC, G, gname, units, pages, year)
        elif k == 'divider':
            h = divider_html(PAC, G, gname, b['unit'], pages)
        elif k == 'xsection':
            h = section_html(gname, b['unit'], pages)
        return render(h)

    # pass 1 with placeholder numbers to count pages, then with real numbers (repeat if a count changed)
    pages = None
    for _ in range(4):
        blocks = []
        changed = False
        for b in head + body:
            b = dict(b)
            if b.get('gen'):
                pdf = gen(b, pages)
                n = len(PdfReader(io.BytesIO(pdf)).pages)
                b['pdf'], b['pages'] = pdf, n
            blocks.append(b)
        laid, total = layout(blocks)
        new = page_map(laid)
        if pages is not None and new == pages:
            break
        pages = new
    # fixed pages
    wpdf, bpdf = render(working_html()), render(blank_html())
    fresh = lambda pdf: PdfReader(io.BytesIO(pdf)).pages[0]   # a new copy each time: a stamp must not land on a shared page
    nums = []
    for b in laid:
        for j in range(b['pages']):
            nums.append(None if b['kind'] in ('cover', 'blank') else b['start'] + j)
    stamps = PdfReader(io.BytesIO(render(stamp_html(nums))))

    w = PdfWriter()
    outline_units = {}
    for b in laid:
        k = b['kind']
        if k == 'working':
            srcs = [fresh(wpdf)]
        elif k == 'blank':
            srcs = [fresh(bpdf)]
        elif b.get('pdf'):
            srcs = list(PdfReader(io.BytesIO(b['pdf'])).pages)
        else:
            srcs = list(PdfReader(io.BytesIO(b['item']['_sb'] if k == 'lesson' else b['item']['_xb'])).pages)
        for j, sp in enumerate(srcs):
            i = b['start'] - 1 + j
            wp = w.add_page(sp)
            if nums[i] is not None:
                wp.merge_page(stamps.pages[i])
        # bookmarks
        if k == 'toc':
            w.add_outline_item('Contents', b['start'] - 1)
        elif k == 'divider':
            outline_units[b['unit']['n']] = w.add_outline_item(('Enrichment' if b['unit']['kind'] == 'enrich' else f"Unit {b['unit']['n']}") + ' · ' + b['unit']['name'], b['start'] - 1)
        elif k == 'lesson':
            par = outline_units.get(b['item'].get('_u')) if year else None
            w.add_outline_item(b['title'], b['start'] - 1, parent=par)
        elif k == 'xsection':
            par = outline_units.get(b['unit']['n']) if year else None
            outline_units[('x', b['unit']['n'])] = w.add_outline_item('Extra Practice', b['start'] - 1, parent=par)
        elif k == 'extra':
            par = outline_units.get(('x', b['item'].get('_u')))
            w.add_outline_item(b['title'], b['start'] - 1, parent=par)
    lab = 'The whole year' if year else ('Enrichment' if units[0]['kind'] == 'enrich' else f"Unit {units[0]['n']}") + ' · ' + units[0]['name']
    w.add_metadata({'/Title': f'Elementary Math · {gname} Math · {lab}', '/Author': 'Elementary Math'})
    w.page_mode = '/UseOutlines'
    try:
        w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    except Exception:
        pass
    tmp = path + '.part'
    with open(tmp, 'wb') as f:
        w.write(f)
    os.replace(tmp, path)
    del w
    working_pages = sum(1 for b in laid if b['kind'] == 'working')
    return total, working_pages


# ---------------------------------------------------------------- index page
def index_html(manifest):
    gen = manifest.get('generated', '')
    secs = ''
    for G in GRADES:
        g = manifest['grades'].get(G)
        if not g:
            continue
        cards = ''
        for b in g['books']:
            full = b.get('year')
            if b.get('none'):
                cards += (f'<div class="book none"><span class="lab">{esc(b["label"])}</span><span class="nm">{esc(b["name"])}</span>'
                          f'<span class="wk">{esc(b["weeks"])}</span><span class="pr">No lessons built yet ({b["total"]} coming soon)</span></div>')
                continue
            cls = 'book year' if full else 'book'
            meta = f"{b['pages']} pages · {b['mb']:.1f} MB"
            prog = f"{b['ready']} of {b['total']} lessons ready" + (f" · {b['total'] - b['ready']} coming soon" if b['total'] > b['ready'] else '')
            pct = round(100 * b['ready'] / b['total']) if b['total'] else 0
            cards += (f'<a class="{cls}" href="{esc(b["href"])}" target="_blank" rel="noopener">'
                      f'<span class="lab">{esc(b["label"])}</span><span class="nm">{esc(b["name"])}</span>'
                      f'<span class="wk">{esc(b["weeks"])}</span><span class="bar"><i style="width:{pct}%"></i></span>'
                      f'<span class="pr">{esc(prog)}</span><span class="meta">↓ PDF · {esc(meta)}</span></a>')
        secs += f'<section id="{G}"><h2>{esc(g["name"])}</h2><div class="grid">{cards}</div></section>'
    nav = ''.join(f'<a href="#{G}">{esc(G)}</a>' for G in GRADES if G in manifest['grades'])
    tot = sum(b['mb'] for g in manifest['grades'].values() for b in g['books'])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Math Books</title><style>
:root {{ --navy: {NAVY}; --light: {LIGHT}; --orange: {ORANGE}; --ink: #141414; --ink2: #555; --line: #dfe5ee; --bg: #f6f8fb; --card: #fff; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--ink); font: 16px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
header {{ background: var(--navy); color: #fff; padding: 22px 16px 18px; border-bottom: 5px solid var(--orange); }}
header .in, main {{ max-width: 1040px; margin: 0 auto; }}
.kick {{ font-size: 12px; letter-spacing: .14em; text-transform: uppercase; opacity: .85; font-weight: 700; }}
h1 {{ margin: 4px 0 6px; font-size: 28px; letter-spacing: -.01em; }}
header p {{ margin: 0; opacity: .9; font-size: 14.5px; max-width: 680px; }}
nav {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 14px; }}
nav a {{ color: #fff; text-decoration: none; border: 1px solid rgba(255,255,255,.5); border-radius: 999px; padding: 4px 12px; font-size: 14px; font-weight: 600; }}
main {{ padding: 8px 16px 40px; }}
h2 {{ font-size: 21px; margin: 26px 0 10px; color: var(--navy); }}
.grid {{ display: flex; flex-wrap: wrap; gap: 10px; }}
.book {{ display: flex; flex-direction: column; gap: 3px; background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 12px 14px;
  text-decoration: none; color: inherit; min-width: 0; flex: 1 1 230px; max-width: 100%; }}
.book:hover {{ border-color: var(--navy); box-shadow: 0 2px 10px rgba(31,78,140,.12); }}
.book.none {{ background: transparent; border-style: dashed; color: #888; }} .book.none .lab {{ color: #aaa; }}
.book.year {{ background: var(--light); border-color: #a0b4ce; flex-basis: 100%; }}
.lab {{ font-size: 11.5px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: var(--orange); }}
.nm {{ font-weight: 700; font-size: 16.5px; line-height: 1.25; }}
.wk, .pr {{ font-size: 13px; color: var(--ink2); }}
.bar {{ display: block; height: 5px; background: #e6ebf2; border-radius: 3px; overflow: hidden; margin: 5px 0 1px; }}
.bar i {{ display: block; height: 100%; background: #2E7D32; }}
.meta {{ margin-top: 4px; font-size: 13.5px; font-weight: 700; color: var(--navy); }}
.foot {{ margin-top: 30px; font-size: 13px; color: var(--ink2); }}
</style></head><body><header><div class="in"><div class="kick">Elementary Math · Math</div><h1>Printable math books</h1>
<p>One student book per unit, and one for the whole year, made from the lessons built so far. Print double-sided
(flip on long edge): every lesson starts on a right-hand page. Lessons not built yet are listed as “coming soon”.</p>
<nav>{nav}</nav></div></header><main>{secs}
<p class="foot">Made {esc(gen)} · {tot:.0f} MB in all · rebuild with <code>python3 lessons/_kit/build_books.py</code></p></main></body></html>"""


# ---------------------------------------------------------------- main
def main(argv):
    units_only = '--units-only' in argv
    want = [a for a in argv if not a.startswith('--')] or GRADES
    bad = [g for g in want if g not in GRADES]
    if bad:
        sys.exit(f'unknown grade(s): {bad}; use {GRADES}')
    PAC, gnames = load_site()
    YS = json.load(open(YEAR_STATUS, encoding='utf-8'))['lessons']
    ys = {}
    for x in YS:
        ys.setdefault((x['grade'], norm(x['title'])), []).append(x)
    by_id, by_title = scan_lessons()
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(OUT, 'books.json')
    try:
        manifest = json.load(open(mpath, encoding='utf-8'))
    except Exception:
        manifest = {'grades': {}}
    notes = []
    for G in want:
        pg = PAC['grades'].get(G)
        if not pg:
            continue
        gname = gnames.get(G, G)
        units = grade_units(G, pg, ys, by_id, by_title, notes)
        for u in units:
            for it in u['items']:
                it['_u'] = u['n']
        gdir = os.path.join(OUT, G)
        os.makedirs(gdir, exist_ok=True)
        keep, books = set(), []
        for u in units:
            ready = sum(1 for it in u['items'] if it['sheet'])
            lab = 'Enrichment' if u['kind'] == 'enrich' else f"Unit {u['n']}"
            wk, dates = week_span(PAC, u['a'], u['z'])
            if not ready:
                print(f'  {G} U{u["n"]:02d} {u["name"]}: no lessons built yet, no book')
                books.append({'label': lab, 'name': u['name'], 'weeks': f'{wk} · {dates}', 'ready': 0, 'total': len(u['items']),
                              'pages': 0, 'mb': 0, 'href': '', 'none': True})
                continue
            fn = f"{G}-U{u['n']:02d}-{slugify(u['name'])}.pdf"
            p = os.path.join(gdir, fn)
            pages, fill = make_book(p, PAC, G, gname, [u], False, notes)
            ready = sum(1 for it in u['items'] if it['sheet'])
            if not ready:  # its only lessons vanished while we read them (another build is rewriting them)
                os.remove(p)
                books.append({'label': lab, 'name': u['name'], 'weeks': f'{wk} · {dates}', 'ready': 0, 'total': len(u['items']),
                              'pages': 0, 'mb': 0, 'href': '', 'none': True})
                continue
            keep.add(fn)
            mb = os.path.getsize(p) / 1e6
            books.append({'label': lab, 'name': u['name'], 'weeks': f'{wk} · {dates}', 'ready': ready, 'total': len(u['items']),
                          'pages': pages, 'mb': mb, 'href': f'{G}/{fn}', 'working': fill})
            print(f'  {G} {fn}: {pages} pages ({ready}/{len(u["items"])} lessons, {fill} working pages), {mb:.1f} MB', flush=True)
        if not units_only and any(it['sheet'] for u in units for it in u['items']):
            fn = f'{G}-full-year.pdf'
            p = os.path.join(gdir, fn)
            pages, fill = make_book(p, PAC, G, gname, units, True, notes)
            keep.add(fn)
            mb = os.path.getsize(p) / 1e6
            wk, dates = week_span(PAC, units[0]['a'], units[-1]['z'])
            ready = sum(1 for u in units for it in u['items'] if it['sheet']); total = sum(len(u['items']) for u in units)
            books.insert(0, {'label': 'The whole year', 'name': f'{gname} · all {len(units)} units', 'weeks': f'{wk} · {dates}',
                             'ready': ready, 'total': total, 'pages': pages, 'mb': mb, 'href': f'{G}/{fn}', 'year': True, 'working': fill})
            print(f'  {G} {fn}: {pages} pages ({ready}/{total} lessons, {fill} working pages), {mb:.1f} MB', flush=True)
        elif units_only:
            old = (manifest['grades'].get(G) or {}).get('books', [])
            yb = [b for b in old if b.get('year')]
            if yb and os.path.exists(os.path.join(OUT, yb[0]['href'])):
                books.insert(0, yb[0]); keep.add(os.path.basename(yb[0]['href']))
        for f in glob.glob(os.path.join(gdir, '*.pdf')):  # books of units that no longer exist
            if os.path.basename(f) not in keep:
                os.remove(f)
        manifest['grades'][G] = {'name': gname, 'books': books}
    manifest['generated'] = datetime.datetime.now().strftime('%d %b %Y, %H:%M')
    with open(mpath, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(index_html(manifest))
    if notes:
        print('\nNotes (built lessons that could not go in):')
        for n in notes:
            print('  ' + n)
    tot = sum(os.path.getsize(f) for f in glob.glob(os.path.join(OUT, '*', '*.pdf')))
    print(f'\nbooks/: {tot / 1e6:.1f} MB of PDFs')


if __name__ == '__main__':
    main(sys.argv[1:])
