#!/usr/bin/env python3
"""The "Recommended action" table on the answer keys (Tim, 25 Dec 2026: "you can include recommendations but call them
recommended action not requirements").

    python3 lessons/_kit/key_actions.py [--jobs N] [KEY.html ...]   add or refresh the table, and print the teacher notes again
    python3 lessons/_kit/key_actions.py --check                     1 if a key has no table, or an old one

Domain and unit keys: one row per lesson, read from the key's own answer table. Strand keys: who may go to the Intervention
pathway, and the first lesson at each grade on each path (pathways.json and catchup.json in lessons/intervention: run this again when they change).
A domain key also names the standards with only 1 question ("Look again"). Its Paced column is refreshed from the pacing calendar: run this after any
pacing change. Student pages and scores never change. render_unit_test.py and render_domain_exam.py call add() for new keys.
The table has class nx, never kt: the guided strand assessment reads table.kt.
"""
import glob, html as H, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
AT = '<div class="nxa">'
CSS = ('.nxa table { width: 100%; border-collapse: collapse; table-layout: fixed; margin-top: 2mm; } '
       '.nxa th { background: #2e7d4f; color: #fff; font: 700 8.5pt Lexend, sans-serif; text-align: left; padding: 1.2mm 1.5mm; } '
       '.nxa tr:first-child { break-after: avoid; } .nxa td { border-bottom: 0.8px solid #c9d3de; padding: 1.2mm 1.5mm; vertical-align: top; } .nxa tr { break-inside: avoid; } '
       '.nxa h2 { font: 700 11pt Lexend, sans-serif; color: #2e7d4f; margin: 4mm 0 0; break-after: avoid; } '
       '.nxa p { margin: 1mm 0 0; break-after: avoid; } .nxa p.end { margin-top: 2mm; break-after: auto; break-before: avoid; }')
SOFT = 'These are suggestions, not requirements. Use what fits your class.'
FEW = 'Small group: Short lesson, Review part.'
SAY = {  # kind: (how to count, few heading, most heading, few, most, last line)
    'post': ('Count how many students missed each question. <b>A few</b> = less than half the class. <b>Most</b> = half the class or more.',
             'A few students miss it', 'Most of the class misses it', FEW, 'Teach the lesson again to the class.', ''),
    'pre': ('This test comes before the unit, so wrong answers are expected. <b>A few</b> = less than half the class. <b>Most</b> = half the class or more.',
            'A few students miss it', 'Most of the class misses it', 'Teach the lesson. Help these students in a small group.',
            'Teach the full lesson. Plan extra time for it.', '<b>If no one misses it:</b> the Short lesson may be enough.'),
}
SAY['domain-pre'] = (SAY['post'][0] + ' Skip a question your pacing did not teach.', *SAY['post'][1:5],
                     '<b>Then:</b> give Version B to the students who missed Version A.')
SAY['domain-post'] = ('Count how many students on this retake missed each question. <b>A few</b> = less than half of them. <b>Most</b> = half of them or more. '
                      'Skip a question your pacing did not teach.', 'A few of these students miss it', 'Most of these students miss it',
                      FEW, 'Teach the lesson again to this group.', '')


def wrap(body): return f'{AT}<style>{CSS}</style><h2>Recommended action</h2>{body}</div>'


def lessons(notes, kind):
    t = [x for x in re.findall(r'<table class="kt">.*?</table>', notes, re.S) if 'class="ans"' in x][-1]
    rows = {}
    for r in re.findall(r'<tr><td class="n">.*?</tr>', t, re.S):
        n = re.search(r'class="n">\s*([^<]+?)\s*<', r)[1]
        a = re.search(r'<a href="([^"]+)">(.*?)</a>(?:<br><span[^>]*>(.*?)</span>)?', r, re.S)
        w = re.search(r'\bW\d+\b', a[3] or '')
        rows.setdefault(a[1], [a[2], w[0] if w else '', []])[2].append(n)
    how, h1, h2, few, most, end = SAY[kind]
    b = (f'<p>{SOFT} {how}</p><table class="nx"><tr><th style="width:20mm">Questions</th><th style="width:92mm">Lesson</th>'
         f'<th>{h1}</th><th>{h2}</th></tr>')
    for u, (ti, w, ns) in rows.items():
        b += (f'<tr><td><b>{", ".join(ns)}</b></td><td><a href="{u}">{ti}</a>{f" <span style=color:#555>{w}</span>" if w else ""}</td>'
              f'<td>{few}</td><td>{most}</td></tr>')
    return wrap(b + '</table>' + (f'<p class="end">{end}</p>' if end else ''))


def strand(sid):
    """who may go to the Intervention pathway, and the first lesson at each grade on each path (Audit 4, AF-16: the key named the Full
    path's lesson only, and a group mostly starts on the Catch-up or the Short path)."""
    J = lambda *p: json.load(open(os.path.join(ROOT, 'lessons', *p), encoding='utf-8'))
    by = {l['id']: l for l in J('index.json')['lessons']}; slug = {l['path'].strip('/').split('/')[-1]: l for l in by.values()}
    s = next(x for x in J('intervention', 'pathways.json')['strands'] if x['id'] == sid); cu = J('intervention', 'catchup.json')['strands'].get(sid, {}); first = {}
    for r in s['rungs']:
        L = lambda key: next((by[i] for t in r['steps'] if key(t) for i in t['lessons'] if i in by), None)
        sh = L(lambda t: t.get('short')); first[r['grade']] = (slug.get((cu.get(r['grade']) or [''])[0]), sh, L(lambda t: True))
    b = f'<p>{SOFT} You know the student best.</p><table class="nx"><tr><th style="width:104mm">The student starts at</th><th>Recommended action</th></tr>'
    for a, c in (('Their own grade, or 1 or 2 grades below', 'Stay on the grade level pathway. Help in a small group before the lesson: Short lesson, Review part.'),
                 ('More than 2 grades below, and <b>can</b> access grade level work', 'Stay on the grade level pathway with the supports.'),
                 ('More than 2 grades below, and <b>cannot</b> access grade level work', 'Use the Intervention pathway. Begin at the lesson below, on the path the group follows.')):
        b += f'<tr><td>{a}</td><td>{c}</td></tr>'
    b += ('</table><table class="nx" style="break-inside: avoid"><tr><th style="width:24mm">Start at</th><th>Catch-up path: first lesson<br>(1 or 2 grades behind)</th>'
          '<th>Short path: first lesson<br>(3 or more grades behind)</th><th>Full path: first lesson<br>(every lesson)</th></tr>')
    for g, name in (('PK', 'PK4'), ('K', 'Kindergarten'), *((f'G{i}', f'Grade {i}') for i in range(1, 6))):
        a = lambda l: f'<a href="../../../{l["path"]}">{H.escape(l["title"])}</a>' if l else ''
        if g not in first: b += f'<tr><td><b>{name}</b></td><td colspan="3">No Intervention lessons at {name}. Use the {name} lessons.</td></tr>'; continue
        c, sh, fu = first[g]
        b += f'<tr><td><b>{name}</b></td><td>{a(c) or "No Catch-up lessons here. Use the Short path."}</td><td>{a(sh)}</td><td>{a(fu)}</td></tr>'
    return wrap(b + '</table>')


def paced(notes, folder):
    """a domain key's Paced column from the pacing calendar: a pacing is named when it teaches the lesson by its domain test week."""
    import tests.tracks as T
    g, dom = folder.split('-')[1].upper(), folder.split('-')[2].upper(); when = {}
    for tr, l in (('standard', 'S'), ('priority', 'P'), ('essential', 'E')):
        E = T._week_entries(g, tr); end = max([w for w, s in E if s.get('f') == 'exam' and s.get('d') == dom] or [99])
        for w, s in E:
            if w <= end and s.get('f') not in ('exam', 'map', 'test'): when.setdefault(T.norm(s['n']), {})[l] = 1

    def row(m):
        a = re.search(r'<a href="[^"]+">(.*?)</a>', m[0], re.S); t = when.get(T.norm(H.unescape(a[1])), {}) if a else {}
        return re.sub(r'<td><b>[SPE ]*</b></td>', f"<td><b>{' '.join(x for x in 'SPE' if x in t)}</b></td>", m[0], count=1)
    return re.sub(r'<tr><td class="n">.*?</tr>', row, notes, flags=re.S)


def once(notes):
    """a domain key names the standards that have only 1 question: one missed question is too little to give a level."""
    notes = re.sub(r'<li class="one">.*?</li>', '', notes, flags=re.S)
    ccss = [re.findall(r'[A-Z\d]+\.[A-Z]+\.[A-Z]\.\d+', re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)[3])
            for r in re.findall(r'<tr><td class="n">.*?</tr>', notes, re.S) if 'class="ans"' in r]
    every = re.findall(r'[A-Z\d]+\.[A-Z]+\.[A-Z]\.\d+', re.search(r'<b>Standards on this assessment:</b>(.*?)</li>', notes, re.S)[1])
    one = [c for c in every if sum(c in q for q in ccss) == 1]
    if not one: return notes
    return notes.replace('Emerging 59% or less.</li>', f'Emerging 59% or less.</li><li class="one"><b>Only 1 question:</b> {", ".join(one)}. If a student misses '
                         f'{"it" if len(one) == 1 else "one of these"}, write “Look again” and ask one more like it before you decide.</li>', 1)


def add(notes, kind, folder=''):
    """the teacher notes (the inside of div.knotes) with the table after the last answer table; safe to run again."""
    if kind.startswith('domain-') and folder: notes = once(paced(notes, folder))
    notes = re.sub(re.escape(AT) + r'.*?</div>', '', notes, flags=re.S)
    new = strand(kind[7:]) if kind.startswith('strand-') else lessons(notes, kind)
    k = [m for m in re.finditer(r'<table class="kt">.*?</table>', notes, re.S) if 'class="ans"' in m[0]][-1].end()
    return notes[:k] + new + notes[k:]


def kind_of(path):
    d, f = path.replace(os.sep, '/').split('/')[-2:]
    if d.startswith('strand-'): return d
    return ('domain-' if d.startswith('domain-') else '') + ('pre' if 'pre-key' in f else 'post')


def keys():
    T = os.path.join(ROOT, 'lessons', 'tests')
    return sorted(p for p in glob.glob(T + '/*/*-key.html')
                  if re.match(r'(domain|strand|pk|k|g\d)-', os.path.basename(os.path.dirname(p))))


NOTES = re.compile(r'(<div class="knotes">)(.*)(</div>\s*(?:<script[^>]*></script>\s*)*</body>)', re.S)


def build(p):
    import render_test as RT
    from pypdf import PdfReader, PdfWriter
    from weasyprint.text.fonts import FontConfiguration
    h = open(p, encoding='utf-8').read(); m = NOTES.search(h); body = add(m[2], kind_of(p), os.path.basename(os.path.dirname(p))); pdf = p[:-5] + '.pdf'
    n = len(PdfReader(p.replace('-key.html', '.pdf')).pages); old = PdfReader(pdf)
    title = re.sub(r'\W+', '', H.unescape(re.sub(r'<small.*?</small>|<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', body, re.S)[1])))
    if title[:30] not in re.sub(r'\W+', '', old.pages[n].extract_text()): return p, 'STOP: the notes do not start after the answer pages'
    tmp = pdf + '.n.tmp'; RT.render_notes(body, tmp, FontConfiguration()); k = len(PdfReader(tmp).pages)
    w = PdfWriter(); w.append(pdf, pages=(0, n)); w.append(tmp); w.write(pdf + '.tmp'); os.replace(pdf + '.tmp', pdf); os.remove(tmp)
    open(p, 'w', encoding='utf-8').write(h[:m.start(2)] + body + h[m.end(2):])
    return p, f'notes pages {len(old.pages) - n} -> {k}'


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--check']:
        bad = [p for p in keys() for m in [NOTES.search(open(p, encoding='utf-8').read())] if not m or add(m[2], kind_of(p), os.path.basename(os.path.dirname(p))) != m[2]]
        for p in bad: print(os.path.relpath(p, ROOT))
        print(len(bad), 'of', len(keys()), 'keys need key_actions.py'); sys.exit(1 if bad else 0)
    jobs = 4
    if a[:1] == ['--jobs']: jobs = int(a[1]); a = a[2:]
    from multiprocessing import Pool
    bad = 0
    with Pool(jobs) as P:
        for p, msg in P.imap_unordered(build, [os.path.abspath(x) for x in a] or keys()):
            bad += msg.startswith('STOP'); print(os.path.relpath(p, ROOT), msg, flush=True)
    sys.exit(1 if bad else 0)
