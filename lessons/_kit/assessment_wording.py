"""Assessment wording only (Tim, 5 Dec evening): "assessment", never "test", on the built assessment papers, with every
item unchanged (pre and post stay parallel; Google Forms unchanged). No re-render: safe to run again after any in-place
change to the assessments (hops_swap_straight.py, answer_boxes.py --nodec, ...). Run it from anywhere:

    python3 lessons/_kit/assessment_wording.py            wording on every page in lessons/tests, then re-print the PDFs
                                                          of the pages it changed
    python3 lessons/_kit/assessment_wording.py --no-pdf   wording only
    python3 lessons/_kit/assessment_wording.py --names    only the names (Tim, 19 and 22 Dec): "Strand assessment" and "Domain
                                                          assessment" on every strand and domain page, Measurement too,
                                                          and when to give it (Tim, 22 Dec: before the strand is first taught)
    python3 lessons/_kit/assessment_wording.py --pdf files...   re-print only (lessons/tests/<folder>/<page>.html)

Wording: text between tags and <title> (file names, ids, classes and links are left alone): Pre-test, Post-test,
Unit test, Rung test, Strand test (any case), "the 8-minute test", "is on the test", "The test samples", "a test item",
"Lesson-focused tests", "Units / Rungs with no test". items.json: only the "name", "about" and gate "msg" strings; every
other field (all items) is compared before and after and the run stops if anything else would change. An item that
says "test" ("Test 4 for 4, 6 and 8") is not touched.
Not touched: lessons/tests/strand-measurement (rule), the old place value pilot (tests/pilot.html and the pre/post
pages of render_test.py), lessons/tests/index.json and the .md notes.

PDFs: the answer pages with the sheet builder's WeasyPrint set-up (answer_boxes.reprint's, pixel for pixel), a key's
teacher notes with render_test.render_notes, so the notes' wording changes too. If the notes would gain a page (one
table row alone on it), they are printed with table rows 0.8 mm padded instead of 1.2 mm. Prints each PDF whose page
count still changed.
"""
import glob, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
TESTS = os.path.join(KIT, '..', 'tests')
PILOT = {'pre.html', 'post.html', 'pre-key.html', 'post-key.html'}
R = [(r'\b([Pp]re|[Pp]ost)-test(s?)\b', lambda m: m.group(1) + '-assessment' + m.group(2)),
     (r'\b([Uu]nit|[Ss]trand|[Rr]ung) test(s?)\b', lambda m: m.group(1) + ' assessment' + m.group(2)),
     (r'\bthe (\d+)-minute test\b', lambda m: f'the {m.group(1)}-minute assessment'),
     (r'\bis on the test\b', lambda m: 'is on the assessment'),
     (r'\bThe test samples\b', lambda m: 'The assessment samples'),
     (r'\bmakes a test item\b', lambda m: 'makes an assessment item'),
     (r'\bLesson-focused tests\b', lambda m: 'Lesson-focused assessments'),
     (r'\b(Units|Rungs) with no test\b', lambda m: m.group(1) + ' with no assessment')]
NAMES = [(r'\b([Ss])trand placement test(s?)\b', lambda m: m.group(1) + 'trand assessment' + m.group(2)),
         (r'\b([Ss])trand test(s?)\b', lambda m: m.group(1) + 'trand assessment' + m.group(2)),
         (r'\b([Dd])omain exam(s?)\b', lambda m: m.group(1) + 'omain assessment' + m.group(2)),
         (r'\bOne exam for all pacings\b', lambda m: 'One assessment for all pacings'),
         (r'\bon this exam\b', lambda m: 'on this assessment'),
         (r'\bGive the strand assessment on Day 1 of each unit;', lambda m: 'Give the strand assessment before the strand is first taught;')]
JS = re.compile(r'("(?:name|about|msg)": ")((?:[^"\\\n]|\\.)*)(")')
RULES = R
TIGHT = '<style>table.kt td { padding-top: .8mm; padding-bottom: .8mm; } p.lead { margin-bottom: 1mm; }</style>'


def fix(t):
    for a, b in RULES: t = re.sub(a, b, t)
    return t


def skip(rel):
    return rel.startswith('strand-measurement') or rel == 'pilot.html' or os.path.basename(rel) in PILOT


def html_wording(h):
    h = re.sub(r'>([^<>]*)<', lambda m: '>' + fix(m.group(1)) + '<', h)
    return re.sub(r'(<title>)([^<]*)', lambda m: m.group(1) + fix(m.group(2)), h)


def _strip(o):
    if isinstance(o, dict): return {k: (None if k in ('name', 'about', 'msg') else _strip(v)) for k, v in o.items()}
    if isinstance(o, list): return [_strip(x) for x in o]
    return o


def items_wording(s, name=''):
    s2 = JS.sub(lambda m: m.group(1) + fix(m.group(2)) + m.group(3), s)
    if s2 != s and _strip(json.loads(s)) != _strip(json.loads(s2)):
        raise SystemExit(f'{name}: more than the wording would change')
    return s2


def names():
    """the names only, on the strand and domain pages; returns the HTML pages changed (paths)."""
    global RULES
    RULES, changed = NAMES, []
    for f in sorted(glob.glob(os.path.join(TESTS, 'domain-*', '*.html')) + glob.glob(os.path.join(TESTS, 'strand-*', '*.html'))):
        h = open(f, encoding='utf-8', newline='').read()
        h2 = html_wording(h)
        if h2 != h: open(f, 'w', encoding='utf-8', newline='').write(h2); changed.append(f)
    for f in sorted(glob.glob(os.path.join(TESTS, 'domain-*', 'items.json')) + glob.glob(os.path.join(TESTS, 'strand-*', 'items.json'))):
        s = open(f, encoding='utf-8', newline='').read()
        s2 = items_wording(s, f)
        if s2 != s: open(f, 'w', encoding='utf-8', newline='').write(s2)
    RULES = R
    print(f'names: {len(changed)} pages', flush=True)
    return changed


def wording():
    """returns the HTML pages changed (paths)."""
    changed, nj = [], 0
    for f in sorted(glob.glob(os.path.join(TESTS, '**', '*.html'), recursive=True)):
        if skip(os.path.relpath(f, TESTS)): continue
        h = open(f, encoding='utf-8', newline='').read()
        h2 = html_wording(h)
        if h2 != h: open(f, 'w', encoding='utf-8', newline='').write(h2); changed.append(f)
    for f in sorted(glob.glob(os.path.join(TESTS, '*', 'items.json'))):
        if skip(os.path.relpath(f, TESTS)): continue
        s = open(f, encoding='utf-8', newline='').read()
        s2 = items_wording(s, f)
        if s2 != s: open(f, 'w', encoding='utf-8', newline='').write(s2); nj += 1
    print(f'wording: {len(changed)} pages, {nj} items.json', flush=True)
    return changed


def reprint(files):
    sys.path.insert(0, KIT)
    import answer_boxes as AB, render_sheet_weasy as RW, render_test as RT
    from weasyprint import HTML
    from weasyprint.text.fonts import FontConfiguration
    from pypdf import PdfReader, PdfWriter
    fc, n, bad = FontConfiguration(), 0, 0
    for f in files:
        pdf = f[:-5] + '.pdf'
        if not os.path.exists(pdf): continue
        h = re.sub(r'<script src="[^"]*sitefb\.js" defer></script>(?=</body>)', '', open(f, encoding='utf-8').read())   # the feedback button is screen only
        old = len(PdfReader(pdf).pages)
        notes = AB.NOTES_AT in h
        page = h[:h.index(AB.NOTES_AT)] + h[h.rindex('</body>'):] if notes else h
        with RW._patched():
            doc = HTML(string=page, base_url=os.path.dirname(os.path.abspath(f)) + '/').render(font_config=fc)
        if not notes:
            doc.write_pdf(pdf); new = len(doc.pages)
        else:
            body = h[h.index('<div class="knotes">') + len('<div class="knotes">'):h.rindex('</div></body>')]
            doc.write_pdf(pdf + '.a.tmp')
            for pre in ('', TIGHT):
                RT.render_notes(pre + body, pdf + '.n.tmp', fc)
                w = PdfWriter(); w.append(pdf + '.a.tmp'); w.append(pdf + '.n.tmp')
                with open(pdf + '.tmp', 'wb') as o: w.write(o)
                new = len(PdfReader(pdf + '.tmp').pages)
                if new <= old: break
            os.replace(pdf + '.tmp', pdf); os.remove(pdf + '.a.tmp'); os.remove(pdf + '.n.tmp')
        n += 1
        if new != old: bad += 1; print('pages', os.path.relpath(pdf, TESTS), old, '->', new, flush=True)
    print(f'reprinted {n} PDFs, page count changed {bad}', flush=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--pdf']:
        reprint([os.path.abspath(f) for f in a[1:]])
    else:
        ch = names() if '--names' in a else wording()
        if '--no-pdf' not in a: reprint(ch)
