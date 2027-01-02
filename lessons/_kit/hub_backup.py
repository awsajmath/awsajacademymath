#!/usr/bin/env python3
"""Plan (and stage) the curriculum hub backup of the NEW pathways, in teaching order.

    python3 lessons/_kit/hub_backup.py --plan out.csv          # one row per file: source, Drive path
    python3 lessons/_kit/hub_backup.py --stage DIR --made MADE # copy the PDFs into the folder tree (outside the repo)

A lesson is four PDFs (slides, teacher guide, student papers, answer keys), so it can be taught with the site down.
hub_render.js and hub_merge.py make them in MADE/<lesson folder>/; the plan calls them made:<lesson folder>/<file>.

Reads home/sequence.json (grade-level Standard / Priority / Essential) and
home/sequence-intervention.json (8 strands). Numbers every step 001, 002 ... so
Drive's name sort keeps the lesson order. Unit folders are numbered too. Unit tests, strand tests,
domain tests (lessons/tests/domain-exams.json) and quizzes (weekly-quizzes.json) sit where they are taught.
Lessons on no pathway, Number Fluency, materials, trackers and guides are the parts after the pathways.
Prints every gap: do not send a zip while it lists any.
"""
import csv, html, json, os, re, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOP = 'Elementary Math Pathways 2026-27'
GRADES = {'PK': '00 PK4', 'K': '01 Kindergarten', 'G1': '02 Grade 1', 'G2': '03 Grade 2',
          'G3': '04 Grade 3', 'G4': '05 Grade 4', 'G5': '06 Grade 5'}
SITE = 'https://awsajmath.github.io/awsajacademymath/'
PACES = ['Standard', 'Priority', 'Essential']
LESSON_FILES = [('slides.pdf', '1 Slides'), ('guide.pdf', '2 Teacher guide'), ('papers.pdf', '3 Student papers'), ('keys.pdf', '4 Answer keys')]
MADE_KB = {'slides.pdf': 1300, 'guide.pdf': 310, 'papers.pdf': 480, 'keys.pdf': 500, 'steps.pdf': 2270, 'fluency': 440}   # averages of sample lessons, for the size before they are made
KIND = {'pre': 'Pre-assessment', 'post': 'Post-assessment', 's': 'Strand placement test'}


def safe(t):
    t = t.replace('&', 'and').replace(':', ' -').replace('?', '').replace(' / ', ', ')
    t = re.sub(r'(\d)/(\d)', '\\1\u2044\\2', t).replace('/', '-')
    return re.sub(r'\s+', ' ', re.sub(r'[<>"|*\\]', '', t)).strip()


def short(t, n):
    """Cut a title at a word, so a full Windows path stays under its 260 letter limit when the zip is opened."""
    t = safe(t)
    return t if len(t) <= n else t[:n + 1].rsplit(' ', 1)[0].rstrip(' ,-(') + '\u2026'


def load(p):
    return json.load(open(os.path.join(ROOT, p), encoding='utf-8'))


def page_titles():
    """'G3|add two 3-digit numbers - one exchange' -> lesson folder, from each lesson page's own title."""
    out = {}
    for d in sorted(os.listdir(os.path.join(ROOT, 'lessons'))):
        f = os.path.join(ROOT, 'lessons', d, 'index.html')
        if re.match(r'(pk|k|g[1-5])-', d) and os.path.exists(f):
            with open(f, encoding='utf-8') as fh:
                m = re.search(r'<title>(.*?)</title>', fh.read(20000), re.S)
            if m:
                t = html.unescape(m.group(1)).split(' \u00b7 ')[0].strip().lower()
                out.setdefault(d.split('-')[0].upper() + '|' + t, f'lessons/{d}/')
    return out


def fill_paths(seq, titles, missing):
    """Some pacing titles do not match lessons/index.json, so the site's list has no folder for them: find it by page title."""
    use = {}
    for group in list(seq.get('paces', {}).values()) + list(seq.get('strands', {}).values()):
        for it in group['items']:
            if it['k'] == 'l':
                use[it['l']] = it.get('g')
    for i, g in use.items():
        L = seq['L'][i]
        if not L[0]:
            L[0] = titles.get(f'{g}|{L[1].strip().lower()}', '')
            if not L[0]:
                missing.append(f'{g} lesson with no folder: {L[1]}')


def wk(w):
    return int(w[1:]) if w else 0


def add_exams(items, exams):
    """The sequence's end-of-domain step links to an old Drive file: use the site's domain tests (Versions A and B)."""
    out, seen = [], set()
    key = lambda n: re.sub(r'[^a-z]', '', n.lower().replace('&', 'and'))
    by = {key(e['name']): e for e in exams}
    last = {key(it['dn']): i for i, it in enumerate(items) if it['k'] == 'x'}
    for i, it in enumerate(items):
        if it['k'] == 'x':
            if last[key(it['dn'])] != i:
                continue   # a domain taught in two blocks is listed twice: its test goes after the second block
            e = by[key(it['dn'])]
            seen.add(e['slug']); it = dict(it, exam=e)
        out.append(it)
    for e in exams:   # a domain test the sequence does not list: at the end of its last week
        if e['slug'] not in seen:
            same = [i for i, x in enumerate(out) if x['k'] == 'x' and x['w'] == e['post_week']]   # beside that week's other test
            at = (same or [i for i, x in enumerate(out) if wk(x.get('w')) <= wk(e['post_week'])])[-1] + 1
            out.insert(at, {'k': 'x', 'p': out[at - 1]['p'], 'g': e['grade'], 'w': e['post_week'], 'dn': e['name'], 'exam': e})
    return out


def add_quizzes(items, quizzes, L, interv):
    """Weekly quizzes after the week's last lesson; pathway quizzes after the last lesson they ask about."""
    after = {}
    for q in quizzes:
        if interv:
            idx = [i for i, x in enumerate(items) if x['k'] == 'l' and x.get('g') == q['grade']
                   and L[x['l']][0].strip('/').split('/')[-1] in q['lessons']]
        else:
            idx = [i for i, x in enumerate(items) if x['k'] == 'l' and wk(x.get('w')) <= q['week']]
        if not idx:
            raise SystemExit(f"no place in the order for {q['files']['paper']}")
        after.setdefault(max(idx), []).append(q)
    out = []
    for i, it in enumerate(items):
        out.append(it)
        for q in sorted(after.get(i, []), key=lambda q: q['week']):
            out.append({'k': 'q', 'p': it['p'], 'g': it.get('g'), 'w': '' if interv else f"W{q['week']:02d}", 'quiz': q})
    return out


def add_part2(items):
    """Grades 4 and 5 fractions have a second assessment, Decimals and Percents: beside the first, as on the site (assess.js PART2)."""
    out = []
    for it in items:
        out.append(it)
        h = it.get('h', '').replace('rung-fractions-decimals-percentages-', 'rung-decimals-percents-')
        if it['k'] in ('pre', 'post') and h != it['h'] and os.path.exists(os.path.join(ROOT, h)):
            out[-1] = dict(it, part='Fractions')
            out.append(dict(it, h=h, part='Decimals and percents'))
    return out


def test_files(it):
    """[(source PDF, label)] of a test step, each with its key."""
    if it['k'] == 'x':
        f = it['exam']['files']
        t = f"Domain test - {short(it['dn'], 40)}"
        return [(f"lessons/tests/{f['pre']}", t + ' - Version A'), (f"lessons/tests/{f['pre_key']}", t + ' - Version A - Key'),
                (f"lessons/tests/{f['post']}", t + ' - Version B'), (f"lessons/tests/{f['post_key']}", t + ' - Version B - Key')]
    if it['k'] == 'q':
        f = it['quiz']['files']
        t = safe(it['quiz']['title']) if not it['w'] else 'Weekly quiz'
        return [(f['paper'], t), (f['key'], t + ' - Key')]
    t = KIND[it['k']] + (' - ' + short(it.get('sn', ''), 32) if it['k'] == 's' else '')
    t += ' - ' + it['part'] if it.get('part') else ''
    hb = it.get('hb')
    if not hb and it['h'].endswith('rung-post.pdf') and os.path.exists(os.path.join(ROOT, it['h'][:-4] + 'b.pdf')):
        hb = it['h'][:-4] + 'b.pdf'   # the Intervention retake form
    forms = [(it['h'], ' - Form A' if hb else '')] + ([(hb, ' - Form B')] if hb else [])
    return [x for h, f in forms for x in ((h, t + f), (h[:-4] + '-key.pdf', t + f + ' - Key'))]


def rows_for(items, L, units, base, missing, interv=False, steps=None, core=()):
    """items in teaching order -> (source, drive path) rows."""
    exists = lambda src: os.path.exists(os.path.join(ROOT, src))
    plabel = {}   # a unit's name: the unit of its pre-assessment, else of its first lesson, else its tag (Review ...)
    for it in items:
        if it.get('u') and it['k'] == 'pre':
            plabel[it['p']] = units.get(it['u'], '')
    for it in items:
        if it.get('p') not in plabel and (it.get('u') or it.get('y')) and it.get('y') != 'Not in a unit yet':
            plabel[it['p']] = units.get(it.get('u'), '') or it.get('y', '')
    out, n, unit_dirs, udir = [], 0, {}, None
    for it in items:
        if interv:
            ukey = (it.get('p'), it.get('g'))
            label = f"{GRADES[it['g']][3:]} Intervention" if it.get('g') else 'Strand placement test'
        else:
            ukey, label = it.get('p'), plabel.get(it.get('p'))
        if ukey in unit_dirs:
            udir = unit_dirs[ukey]
        elif label or not udir:   # a lesson in no unit yet stays in the folder of the unit before it
            udir = unit_dirs[ukey] = f"{len(unit_dirs) + 1:02d} {short(label or 'Start', 34)}"
        n += 1
        num, w = f'{n:03d}', it.get('w', '')
        if it['k'] == 'l':
            path, title, code = (L[it['l']] + [''])[:3]
            slug = path.strip('/').split('/')[-1]
            files = [(f'made:{slug}/{f}', f'{short(title, 40)} - {lab}') for f, lab in LESSON_FILES] if path else []
            if path and not exists(path + 'sheet.pdf'):
                missing.append(f'no practice sheet: {path}')
            row = ('Lesson', title, code, SITE + path if path else '')
        else:
            files = test_files(it)
            missing += [f'no file: {f}' for f, _ in files if not exists(f)]
            files = [x for x in files if exists(x[0])]
            row = (re.sub(r' - (Form|Version) A$', '', files[0][1]) if files else it['k'], '', '', '')
        if steps is not None:
            steps.append((num, w, udir[3:], row[0], row[1], row[2], row[3],
                          'Yes' if it['k'] == 'l' and (it.get('g'), L[it['l']][0].strip('/').split('/')[-1]) in core else ''))
        for src, name in files:
            out.append((src, '/'.join(base + [udir, f"{num}{' ' + w if w else ''} {name}.pdf"])))
    return out


def plan():
    seq, ints = load('home/sequence.json'), load('home/sequence-intervention.json')
    quizzes, exams = load('lessons/tests/weekly-quizzes.json')['quizzes'], load('lessons/tests/domain-exams.json')['exams']
    missing, titles = [], page_titles()
    fill_paths(seq, titles, missing); fill_paths(ints, titles, missing)
    rows, lists = [], {}
    for pace in PACES:
        for g, gdir in GRADES.items():
            items = add_exams([i for i in seq['paces'][pace]['items'] if i.get('g') == g], [e for e in exams if e['grade'] == g])
            qs = [q for q in quizzes if q['kind'] == 'grade' and q['grade'] == g and q['pacing'] == pace.lower()]
            items = add_quizzes(items, qs, seq['L'], False)
            base = [TOP, '2 PDF copies', '1 Grade level', gdir, f'{PACES.index(pace) + 1} {pace}']
            st = lists.setdefault(('1 Grade level', f'{gdir} pathways.xlsx'), {}).setdefault(pace, [])
            rows += rows_for(items, seq['L'], seq['units'], base, missing, steps=st)
    for si, (k, s) in enumerate(ints['strands'].items(), 1):
        qs = [q for q in quizzes if q['kind'] == 'pathway' and q['strand'] == k]
        items = add_part2(add_quizzes(s['items'], qs, ints['L'], True))
        base = [TOP, '2 PDF copies', '2 Intervention', f'{si:02d} {safe(s["name"])}']
        st = lists.setdefault(('2 Intervention', 'Intervention pathways.xlsx'), {}).setdefault(safe(s['name'])[:31], [])
        rows += rows_for(items, ints['L'], {}, base, missing, interv=True, steps=st, core=short_steps(k))
    rows += off_pathway(seq, ints, lists) + extras()
    rows += step_pictures(rows)
    return rows, lists, sorted(set(missing))


def off_pathway(seq, ints, lists):
    """Every lesson on no pathway (Enrichment and extras), by grade, in the order of lessons/index.json."""
    on = {x[0].strip('/').split('/')[-1] for q in (seq, ints) for x in q['L']}
    rows = []
    for g, gdir in GRADES.items():
        ls = [x for x in load('lessons/index.json')['lessons'] if x['grade'] == g and x['path'].strip('/').split('/')[-1] not in on]
        st = []
        for n, x in enumerate(ls, 1):
            for f, lab in LESSON_FILES:
                rows.append((f"made:{x['path'].strip('/').split('/')[-1]}/{f}", f"{TOP}/3 Lessons not on a pathway/{gdir}/{n:03d} {short(x['title'], 40)} - {lab}.pdf"))
            st.append((f'{n:03d}', '', '', 'Lesson', x['title'], x.get('ccss', ''), SITE + x['path'], ''))
        if st:
            lists.setdefault(('3 Not on a pathway', 'Lessons not on a pathway.xlsx'), {})[gdir] = st
    return rows


def extras():
    """What a teacher needs beside the lessons."""
    rows = []
    for g, gdir in GRADES.items():
        for n, s in enumerate(load(f'lessons/player/fluency/{g}.json')['skills'], 1):
            rows.append((f"made:fluency/{s['id']}.pdf", f"{TOP}/4 Number Fluency/{gdir}/{n:03d} {short(s['name'], 60)}.pdf"))
    for src, sub in [('lessons/materials/print', '1 Materials to print and cut'), ('lessons/cards', '2 No writing cards'),
                     ('lessons/tests/skills-tracker', '3 Skills trackers'), ('pd/onboarding', '4 Teacher guides/Getting started'),
                     ('pd/guides', '4 Teacher guides/How the site works'), ('lessons/pd/guides', '4 Teacher guides/Quick guides')]:
        for f in sorted(os.listdir(os.path.join(ROOT, src))):
            if f.endswith(('.pdf', '.xlsx')):
                b, e = os.path.splitext(f)
                rows.append((f'{src}/{f}', f"{TOP}/5 Materials, trackers and guides/{sub}/{safe(b.replace('_', ' ').replace('-', ' ')).capitalize()}{e}"))
    return rows


def step_pictures(rows):
    """One PDF of step pictures for each lesson (hub_steps.js, hub_steps.py), by grade, in the order the lessons are first taught."""
    names = {x['path'].strip('/').split('/')[-1]: x for x in load('lessons/index.json')['lessons']}
    out, n = [], {}
    for slug in dict.fromkeys(s[5:].split('/')[0] for s, _ in rows if s.startswith('made:') and s.endswith('/slides.pdf')):
        x = names[slug]
        n[x['grade']] = k = n.get(x['grade'], 0) + 1
        out.append((f'made:{slug}/steps.pdf', f"{TOP}/6 Step pictures/{GRADES[x['grade']]}/{k:03d} {short(x['title'], 60)} - Step pictures.pdf"))
    return out


def size_of(src, made=None):
    if not src.startswith('made:'):
        return os.path.getsize(os.path.join(ROOT, src))
    f = os.path.join(made or '', src[5:])
    return os.path.getsize(f) if made and os.path.exists(f) else 1000 * MADE_KB['fluency' if 'fluency/' in src else src.rsplit('/', 1)[1]]


def short_steps(strand):
    """{(grade, lesson folder)} on the strand's Short path (lessons/intervention/pathways.json)."""
    s = next(x for x in load('lessons/intervention/pathways.json')['strands'] if x['id'] == strand)
    return {(r['grade'], x['step']) for r in s['rungs'] for x in r['steps'] if x.get('short')}


def write_lists(lists, out):
    import openpyxl
    from openpyxl.styles import Font, PatternFill
    for (sub, fname), tabs in lists.items():
        wb = openpyxl.Workbook(); wb.remove(wb.active)
        for tab, steps in tabs.items():
            ws = wb.create_sheet(tab)
            head = ['#', 'Week', 'Unit', 'Type', 'Lesson', 'CCSS', 'Open on the site', 'Short path']
            ws.append(head if sub.startswith('2') else head[:7])
            for c in ws[1]:
                c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F6FD1')
            for st in steps:
                ws.append(list(st) if sub.startswith('2') else list(st)[:7])
                if st[6]:
                    ws.cell(ws.max_row, 7).hyperlink = st[6]; ws.cell(ws.max_row, 7).value = 'Open lesson'
            for col, w in zip('ABCDEFGH', (6, 7, 30, 40, 44, 18, 16, 11)):
                ws.column_dimensions[col].width = w
            ws.freeze_panes = 'A2'
        d = os.path.join(out, TOP, '1 Pathway lists', sub); os.makedirs(d, exist_ok=True)
        wb.save(os.path.join(d, fname))


if __name__ == '__main__':
    rows, lists, missing = plan()
    made = os.path.abspath(sys.argv[sys.argv.index('--made') + 1]) if '--made' in sys.argv else None
    if '--plan' in sys.argv:
        with open(sys.argv[sys.argv.index('--plan') + 1], 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(['source', 'drive_path']); w.writerows(rows)
    if '--stage' in sys.argv:
        out = os.path.abspath(sys.argv[sys.argv.index('--stage') + 1])
        assert not out.startswith(ROOT), 'stage outside the repo'
        todo = sorted({s for s, _ in rows if s.startswith('made:') and not (made and os.path.exists(os.path.join(made, s[5:])))})
        if todo:
            raise SystemExit(f'{len(todo)} files are not made yet, such as {todo[0]}: run hub_render.js and hub_merge.py first')
        for src, dst in rows:
            d = os.path.join(out, dst); os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copyfile(os.path.join(made, src[5:]) if src.startswith('made:') else os.path.join(ROOT, src), d)
        write_lists(lists, out)
    size = sum(size_of(s, made) for s, _ in rows)
    dup = len(rows) - len({d.lower() for _, d in rows})
    print(f'{len(rows)} files, {size / 1e6:.1f} MB, {len({os.path.dirname(d) for _, d in rows})} folders, duplicate names {dup}')
    print('longest path', max(len(d) for _, d in rows), 'letters;', len(missing), 'gaps')
    parts = {}
    for s, d in rows:
        k = '/'.join(d.split('/')[1:3 if '/2 PDF' in d else 2]); n, z = parts.get(k, (0, 0)); parts[k] = (n + 1, z + size_of(s, made))
    for k, (n, z) in parts.items():
        print(f'  {k}: {n} files, {z / 1e6:.0f} MB')
    todo = {s for s, _ in rows if s.startswith('made:')}
    print(f'  to make: {len(todo)} different PDFs, about {sum(size_of(s, made) for s in todo) / 1e6:.0f} MB')
    for m in missing:
        print('  ' + m)
