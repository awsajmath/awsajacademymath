#!/usr/bin/env python3
"""Sort the site's printable files into the school shared drive layout (Tim, 4 Dec).

Reads only. It never changes a file in the repo and uploads nothing.

Drive root: Awsaj Elementary Curriclum Hub > Math Curriculum PK-5 > White Rose Maths Primary
  Lessons/<Year folder>/<Block folder>/<NN Lesson title>/        lesson PDFs (practice sheet, extra practice, ...)
  Training/Assessments 2026-27/<NN Grade>/<NN Unit>/              unit assessments and keys
  Training/Assessments 2026-27/<NN Grade>/Rung assessments/       intervention rung assessments and keys
  Training/Assessments 2026-27/Strand placement/<NN Strand>/      strand placement assessments and keys
  Training/Assessments 2026-27/Diagnostic/                        diagnostic checks and keys
  Intervention pathway/<NN Strand>/<NN Grade rung>/               the rung's step list (CSV, made here)
  Weekly quizzes/<NN Grade>/<NN Unit>/<Week WNN>/                 weekly quizzes and keys (when on main)

Sources: lessons/*/index.html (window.LESSON: title, grade, "WRM Year N · Season Block K · Step S"),
lessons/tests/index.json and lessons/tests/*/, lessons/intervention/pathways.json, and the block map
lessons/_kit/drive_blocks.json.

Usage (from the repo root):
  python3 lessons/_kit/drive_export.py --manifest handoff/drive-export/drive_manifest.csv
  python3 lessons/_kit/drive_export.py --stage /some/dir/outside/the/repo
  python3 lessons/_kit/drive_export.py --check
"""
import argparse
import csv
import io
import json
import os
import re
import shutil
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
BLOCKS_FILE = os.path.join(HERE, 'drive_blocks.json')

GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GRADE_NAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3',
              'G4': 'Grade 4', 'G5': 'Grade 5'}
GRADE_FOLDER = {g: '%02d %s' % (i, GRADE_NAME[g]) for i, g in enumerate(GRADES)}
SEASONS = ['Autumn', 'Spring', 'Summer']

LESSONS_TOP = 'Lessons'
ASSESS_TOP = 'Training/Assessments 2026-27'
PATHWAY_TOP = 'Intervention pathway'
QUIZ_TOP = 'Weekly quizzes'

# Lesson PDFs: file in the lesson folder -> (label in the Drive name, kind). Order = order in the folder.
# Warm-up, homework and exit-ticket PDFs are not built yet (warmup-audit is JSON only on 4 Dec); the names
# below are the expected ones, so they are picked up as soon as they land on main.
LESSON_FILES = [
    ('warmup.pdf', 'Warm-up', 'lesson-warmup'),
    ('warmup-key.pdf', 'Warm-up key', 'lesson-warmup-key'),
    ('sheet.pdf', 'Practice sheet', 'lesson-sheet'),
    ('sheet-key.pdf', 'Practice sheet key', 'lesson-sheet-key'),
    ('extra.pdf', 'Extra practice', 'lesson-extra'),
    ('extra-key.pdf', 'Extra practice key', 'lesson-extra-key'),
    ('exit.pdf', 'Exit ticket', 'lesson-exit'),
    ('exit-key.pdf', 'Exit ticket key', 'lesson-exit-key'),
    ('homework.pdf', 'Homework', 'lesson-homework'),
    ('homework-key.pdf', 'Homework key', 'lesson-homework-key'),
    ('cards.pdf', 'No writing access cards', 'lesson-cards'),
]
KNOWN_LESSON_PDFS = {f for f, _, _ in LESSON_FILES}

WRM_RE = re.compile(r'^WRM (Reception|Year \d) · (Autumn|Spring|Summer) Block (\d+) · Step (\d+)')
CUSTOM_RE = re.compile(r'^Custom (CCSS|end-of-year) lesson')
REVIEW_RE = re.compile(r'^Review lesson \(Preskills\) · ([^·]+)')

# Characters Google Drive (and the Windows / Mac sync clients) handle badly in names.
BAD_CHARS = set('/\\:*?"<>|')

COLUMNS = ['source path', 'Drive folder path', 'Drive file name', 'kind', 'grade', 'year', 'block', 'step']


def safe_name(s):
    """A Drive-safe file or folder name: no / \\ : * ? " < > |, no control characters, single spaces,
    and no leading or trailing spaces or dots."""
    s = s.replace('&', 'and')
    s = re.sub(r'(\d)/(\d)', '\\1\u2044\\2', s)             # 1/10 -> 1⁄10 (fraction slash)
    s = re.sub(r'\s*/\s*', ', ', s)                           # 10 / 100 -> 10, 100
    s = s.replace('(US: ', '(US ')                            # (US: dollars and cents) -> (US dollars and cents)
    s = re.sub(r'\s*:\s*', ' - ', s)                         # Place value: 10 times -> Place value - 10 times
    s = s.replace('?', '').replace('"', "'").replace('*', 'x')
    s = re.sub(r'[\\<>|]', '-', s)
    s = re.sub(r'[\x00-\x1f\x7f]', '', s)
    s = re.sub(r'\s+', ' ', s).strip(' .')
    return s


def name_problems(name):
    """Why a Drive name is unsafe (empty list = fine)."""
    out = []
    if not name:
        out.append('empty')
    if any(c in BAD_CHARS for c in name):
        out.append('bad character')
    if name != name.strip(' .'):
        out.append('leading or trailing space or dot')
    if re.search(r'[\x00-\x1f\x7f]', name):
        out.append('control character')
    if len(name) > 200:
        out.append('longer than 200 characters')
    return out


def load_blocks(path=BLOCKS_FILE):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def read_lesson(index_html):
    """window.LESSON from a lesson page, or None."""
    with open(index_html, encoding='utf-8') as f:
        s = f.read()
    i = s.find('window.LESSON = ')
    if i < 0:
        return None
    try:
        obj, _ = json.JSONDecoder().raw_decode(s[i + len('window.LESSON = '):])
    except ValueError:
        return None
    return obj


class Export:
    def __init__(self, root=DEFAULT_ROOT, blocks=None):
        self.root = os.path.abspath(root)
        self.blocks = blocks if blocks is not None else load_blocks()
        self.rows = []              # manifest rows (dicts with COLUMNS + internal keys)
        self.generated = {}         # Drive path -> text for files made here (pathway CSVs)
        self.lessons = []           # one record per lesson page
        self.issues = defaultdict(list)
        self.skipped = []           # (source, reason) for PDFs on main that are left out on purpose

    # ---------- helpers
    def rel(self, p):
        return os.path.relpath(p, self.root).replace(os.sep, '/')

    def add(self, src, folder, name, kind, grade='', year='', block='', step=''):
        self.rows.append({'source path': src, 'Drive folder path': folder, 'Drive file name': name,
                          'kind': kind, 'grade': grade, 'year': year, 'block': block,
                          'step': str(step) if step != '' else ''})

    def exists(self, relpath):
        return os.path.isfile(os.path.join(self.root, relpath))

    # ---------- lessons
    def lesson_dirs(self):
        base = os.path.join(self.root, 'lessons')
        for d in sorted(os.listdir(base)):
            p = os.path.join(base, d, 'index.html')
            if os.path.isfile(p):
                yield d, p

    def build_lessons(self):
        gy = self.blocks['grade_to_year']
        blockmap = self.blocks['blocks']
        custom_folder = self.blocks['custom_folder']['folder']
        custom_next = defaultdict(int)
        recs = []
        for slug, p in self.lesson_dirs():
            L = read_lesson(p)
            if not L or 'title' not in L:
                continue                                   # not a lesson page (e.g. a menu page)
            grade = L.get('grade', '')
            wrm = (L.get('wrm') or '').strip()
            rec = {'slug': slug, 'id': L.get('id', slug), 'grade': grade, 'title': L.get('title', slug),
                   'wrm': wrm, 'year': gy.get(grade, ''), 'block': '', 'step': '', 'folder': None,
                   'mapped': False, 'how': ''}
            m = WRM_RE.match(wrm)
            if m:
                year, season, bn, step = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
                key = '%s · %s Block %d' % (year, season, bn)
                rec.update(year=year, block=key, step=step)
                if year != gy.get(grade):
                    self.issues['off-grade'].append('%s (%s) uses %s; filed under %s' % (slug, grade, wrm, year))
                b = blockmap.get(key)
                if not b:
                    self.issues['unmapped block'].append('%s: %s' % (slug, key))
                else:
                    rec['block_folder'] = b['folder']
                    rec['how'] = b.get('status', 'guess')
                    rec['nn'] = step
                    rec['mapped'] = True
            else:
                self.issues['no WRM footer'].append('%s: %s' % (slug, wrm or '(empty)'))
                c = CUSTOM_RE.match(wrm)
                r = REVIEW_RE.match(wrm)
                if c:
                    n = re.search(r'#(\d+)', wrm)
                    rec['block'] = 'Custom'
                    rec['block_folder'] = custom_folder
                    rec['how'] = 'custom'
                    rec['nn'] = int(n.group(1)) if n else None
                    rec['mapped'] = True
                elif r:
                    rec['block'] = 'Review: ' + r.group(1).strip()
                    rec['how'] = 'review'
                    rec['strand_name'] = r.group(1).strip()
                    rec['mapped'] = True
                else:
                    self.issues['unmapped block'].append('%s: %s' % (slug, wrm or '(no footer)'))
            recs.append((rec, L))

        # custom lessons with no number: number them after the highest custom number in that Year
        for rec, _ in recs:
            if rec['how'] == 'custom' and rec['nn'] is not None:
                custom_next[rec['year']] = max(custom_next[rec['year']], rec['nn'])
        for rec, _ in sorted(recs, key=lambda t: t[0]['slug']):
            if rec['how'] == 'custom' and rec['nn'] is None:
                custom_next[rec['year']] += 1
                rec['nn'] = custom_next[rec['year']]
                rec['step'] = ''

        # lesson folder names, made unique inside each block folder
        used = Counter()
        for rec, _ in recs:
            if not rec['mapped']:
                continue
            title = safe_name(rec['title'])
            if rec['how'] == 'review':
                strand = safe_name(rec['strand_name'])
                parent = '%s/%s/Review lessons' % (PATHWAY_TOP, strand)
                lf = title
            else:
                parent = '%s/%s/%s' % (LESSONS_TOP, rec['year'], rec['block_folder'])
                lf = '%02d %s' % (rec['nn'], title)
                if rec['year'] != gy.get(rec['grade']):
                    lf += ' (%s)' % GRADE_NAME.get(rec['grade'], rec['grade'])
            rec['lesson_folder'] = lf
            rec['parent'] = parent
            used[(parent, lf)] += 1
        for rec, _ in recs:
            if rec['mapped'] and used[(rec['parent'], rec['lesson_folder'])] > 1:
                self.issues['duplicate lesson folder'].append('%s -> %s/%s' % (rec['slug'], rec['parent'], rec['lesson_folder']))
                rec['lesson_folder'] += ' (%s)' % rec['slug']
        steps = Counter((r['block'], r['step']) for r, _ in recs if r['how'] in ('seen on Drive', 'guess'))
        for (blk, st), n in sorted(steps.items()):
            if n > 1:
                who = [r['slug'] for r, _ in recs if r['block'] == blk and r['step'] == st]
                self.issues['shared WRM step'].append('%s · Step %s: %s' % (blk, st, ', '.join(who)))

        for rec, L in recs:
            self.lessons.append(rec)
            if not rec['mapped']:
                continue
            folder = '%s/%s' % (rec['parent'], rec['lesson_folder'])
            rec['folder'] = folder
            d = 'lessons/%s' % rec['slug']
            # PDFs the page says it has
            for key in ('sheet', 'extra', 'cards'):
                v = L.get(key)
                if v and isinstance(v, str) and v.endswith('.pdf') and not self.exists('%s/%s' % (d, v)):
                    self.issues['missing PDF'].append('%s/%s (named on the lesson page)' % (d, v))
            if not self.exists(d + '/sheet.pdf'):
                self.issues['missing PDF'].append('%s/sheet.pdf (every lesson needs a practice sheet)' % d)
            for fname, label, kind in LESSON_FILES:
                if self.exists('%s/%s' % (d, fname)):
                    self.add('%s/%s' % (d, fname), folder, '%s - %s.pdf' % (rec['lesson_folder'], label), kind,
                             rec['grade'], rec['year'], rec['block'], rec['step'])
            for fname in sorted(os.listdir(os.path.join(self.root, d))):
                if fname.endswith('.pdf') and fname not in KNOWN_LESSON_PDFS:
                    label = safe_name(fname[:-4].replace('-', ' ').replace('_', ' ').capitalize())
                    self.issues['unrecognized lesson PDF'].append('%s/%s (filed as "%s")' % (d, fname, label))
                    self.add('%s/%s' % (d, fname), folder, '%s - %s.pdf' % (rec['lesson_folder'], label),
                             'lesson-other', rec['grade'], rec['year'], rec['block'], rec['step'])

    # ---------- assessments
    def tests_index(self):
        p = os.path.join(self.root, 'lessons', 'tests', 'index.json')
        if not os.path.isfile(p):
            return {}
        with open(p, encoding='utf-8') as f:
            return json.load(f)

    def unit_order(self, idx):
        """grade -> list of unit records in teaching order (Standard assessment week)."""
        by = defaultdict(list)
        for u in idx.get('unit_tests', {}).get('units', []):
            by[u['grade']].append(u)

        def wk(u):
            w = u['versions'].get('standard', {}).get('test_week') or 'W99'
            return (int(re.sub(r'\D', '', w) or 99), u['unit'])
        return {g: sorted(us, key=wk) for g, us in by.items()}

    def build_assessments(self):
        idx = self.tests_index()
        gy = self.blocks['grade_to_year']
        units = self.unit_order(idx)
        self.unit_folder = {}
        claimed = set()
        for g in GRADES:
            for i, u in enumerate(units.get(g, []), 1):
                uname = safe_name(u['name'])
                folder = '%s/%s/%02d %s' % (ASSESS_TOP, GRADE_FOLDER[g], i, uname)
                udir = u['items'].split('/')[0]
                self.unit_folder[udir] = (g, i, uname)
                for ver in ('standard', 'priority', 'essential'):
                    v = u['versions'].get(ver)
                    if not v:
                        continue
                    for when in ('pre', 'post'):
                        f = v.get('files', {}).get(when)
                        if not f:
                            continue
                        for key, suffix, kind in (('paper', '', 'unit-assessment'), ('key', ' key', 'unit-assessment-key')):
                            rel = f.get(key)
                            if not rel:
                                continue
                            src = 'lessons/tests/' + rel
                            claimed.add(src)
                            if not self.exists(src):
                                self.issues['missing PDF'].append(src + ' (named in lessons/tests/index.json)')
                                continue
                            name = '%s %s - %s %s-assessment%s.pdf' % (g, uname, ver.capitalize(), when, suffix)
                            self.add(src, folder, name, kind, g, gy[g], u['unit'], '')

        # rung assessments (intervention pathway), filed by grade
        for r in idx.get('rung_tests', {}).get('rungs', []):
            g = r['grade']
            rdir = r['items'].split('/')[0]
            strand = safe_name(r['strand_name'])
            folder = '%s/%s/Rung assessments' % (ASSESS_TOP, GRADE_FOLDER[g])
            for when in ('pre', 'post'):
                for suffix, kind in (('', 'rung-assessment'), ('-key', 'rung-assessment-key')):
                    src = 'lessons/tests/%s/rung-%s%s.pdf' % (rdir, when, suffix)
                    claimed.add(src)
                    if not self.exists(src):
                        self.issues['missing PDF'].append(src + ' (rung listed in lessons/tests/index.json)')
                        continue
                    name = '%s %s rung - %s-assessment%s.pdf' % (g, strand, when.capitalize(), ' key' if suffix else '')
                    self.add(src, folder, name, kind, g, gy[g], r['strand'], '')

        # strand placement assessments (PK4 to Grade 5, Forms A and B)
        strands = self.strand_list()
        tdir = os.path.join(self.root, 'lessons', 'tests')
        for i, (sid, sname) in enumerate(strands, 1):
            d = 'lessons/tests/strand-%s' % sid
            if not os.path.isdir(os.path.join(self.root, d)):
                self.issues['missing PDF'].append(d + '/ (no strand placement assessment)')
                continue
            folder = '%s/Strand placement/%02d %s' % (ASSESS_TOP, i, safe_name(sname))
            for form in ('A', 'B'):
                for suffix, kind in (('', 'strand-assessment'), ('-key', 'strand-assessment-key')):
                    src = '%s/%s%s.pdf' % (d, form, suffix)
                    claimed.add(src)
                    if not self.exists(src):
                        self.issues['missing PDF'].append(src)
                        continue
                    name = '%s - Strand placement Form %s%s.pdf' % (safe_name(sname), form, ' key' if suffix else '')
                    self.add(src, folder, name, kind, 'PK-G5', '', sid, '')

        # diagnostic checks
        for dg in idx.get('diagnostics', []):
            for key, suffix, kind in (('pdf', '', 'diagnostic'), ('key', ' key', 'diagnostic-key')):
                rel = dg.get(key)
                if not rel:
                    continue
                src = 'lessons/tests/' + rel
                claimed.add(src)
                if self.exists(src):
                    self.add(src, ASSESS_TOP + '/Diagnostic', '%s%s.pdf' % (safe_name(dg['title']), suffix), kind)
                else:
                    self.issues['missing PDF'].append(src)

        # weekly quizzes (weekly-quiz-pilot branch: lessons/tests/quiz-<strand>-<unit or rung-grade>/<pacing>-wNN[-key].pdf)
        self.build_quizzes(claimed)

        # anything else under lessons/tests that is a PDF and was not claimed
        for dp, dns, fns in os.walk(tdir):
            dns.sort()
            for fn in sorted(fns):
                if not fn.endswith('.pdf'):
                    continue
                src = self.rel(os.path.join(dp, fn))
                if src in claimed:
                    continue
                if re.match(r'lessons/tests/[^/]+/(pre|post)(-key)?\.pdf$', src):
                    self.skipped.append((src, 'old place value pilot (27 Nov), replaced by the Standard, Priority and Essential unit assessments'))
                else:
                    self.issues['unfiled assessment PDF'].append(src)

    def build_quizzes(self, claimed):
        tdir = os.path.join(self.root, 'lessons', 'tests')
        if not os.path.isdir(tdir):
            return
        gy = self.blocks['grade_to_year']
        names = dict(self.strand_list())
        abbr = {'cpv': 'counting-place-value', 'as': 'addition-subtraction', 'mdo': 'multiplication-division-operations',
                'fdp': 'fractions-decimals-percentages', 'geo': 'geometry', 'meas': 'measurement', 'sd': 'statistics-data'}
        for d in sorted(os.listdir(tdir)):
            m = re.match(r'quiz-([a-z]+)-(.+)$', d)
            if not m or not os.path.isdir(os.path.join(tdir, d)):
                continue
            sid = abbr.get(m.group(1), m.group(1))
            rest = m.group(2)
            rm = re.match(r'rung-(pk|k|g[1-5])$', rest)
            if rm:
                g = rm.group(1).upper()
                unit_folder = 'Intervention rung - %s' % safe_name(names.get(sid, sid))
                label = '%s %s rung' % (g, safe_name(names.get(sid, sid)))
            elif rest in self.unit_folder:
                g, i, uname = self.unit_folder[rest]
                unit_folder = '%02d %s' % (i, uname)
                label = '%s %s' % (g, uname)
            else:
                if any(f.endswith('.pdf') for f in os.listdir(os.path.join(tdir, d))):
                    self.issues['unfiled assessment PDF'].append('lessons/tests/%s/ (quiz folder with no matching unit)' % d)
                continue
            for fn in sorted(os.listdir(os.path.join(tdir, d))):
                qm = re.match(r'(standard|priority|essential|rung)-w(\d+)(-key)?\.pdf$', fn)
                if not qm:
                    continue
                src = 'lessons/tests/%s/%s' % (d, fn)
                claimed.add(src)
                wk = 'W%02d' % int(qm.group(2))
                pac = '' if qm.group(1) == 'rung' else ' %s' % qm.group(1).capitalize()
                key = ' key' if qm.group(3) else ''
                folder = '%s/%s/%s/Week %s' % (QUIZ_TOP, GRADE_FOLDER[g], unit_folder, wk)
                self.add(src, folder, '%s -%s %s quiz%s.pdf' % (label, pac, wk, key),
                         'weekly-quiz-key' if key else 'weekly-quiz', g, gy[g], rest, wk)

    # ---------- intervention pathway
    def pathways(self):
        p = os.path.join(self.root, 'lessons', 'intervention', 'pathways.json')
        if not os.path.isfile(p):
            return None
        with open(p, encoding='utf-8') as f:
            return json.load(f)

    def strand_list(self):
        pw = self.pathways()
        if pw:
            return [(s['id'], s['name']) for s in pw['strands']]
        idx = self.tests_index()
        return [(sid, sid.replace('-', ' ').capitalize()) for sid in idx.get('strand_tests', {}).get('units', {})]

    def build_pathway(self):
        pw = self.pathways()
        if not pw:
            self.issues['missing PDF'].append('lessons/intervention/pathways.json (no strand and rung data)')
            return
        gy = self.blocks['grade_to_year']
        by_id = {r['id']: r for r in self.lessons}
        idx_lessons = {}
        p = os.path.join(self.root, 'lessons', 'index.json')
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                for l in json.load(f).get('lessons', []):
                    idx_lessons[l['id']] = l['path'].strip('/').split('/')[-1]
        by_slug = {r['slug']: r for r in self.lessons}
        for i, s in enumerate(pw['strands'], 1):
            sname = safe_name(s['name'])
            for j, rung in enumerate(s['rungs'], 1):
                g = rung['grade']
                folder = '%s/%02d %s/%02d %s rung' % (PATHWAY_TOP, i, sname, j, GRADE_NAME.get(g, g))
                buf = io.StringIO()
                w = csv.writer(buf, lineterminator='\n')
                w.writerow(['Order', 'Level', 'Step', 'Core or optional', 'Critical', 'CCSS', 'Unit', 'Lesson folder on Drive'])
                for k, st in enumerate(rung.get('steps', []), 1):
                    where = []
                    for lid in st.get('lessons', []):
                        rec = by_id.get(lid) or by_slug.get(idx_lessons.get(lid, ''))
                        if rec and rec.get('folder'):
                            where.append(rec['folder'])
                        else:
                            where.append('(not built yet)' if not rec else '(not filed)')
                    w.writerow([k, st.get('level', ''), st.get('title', ''), st.get('kind', ''),
                                'yes' if st.get('critical') else '', st.get('ccss', ''),
                                st.get('unit_name', ''), ' | '.join(where) or '(no lesson yet)'])
                name = '%s %s rung - Steps and lessons.csv' % (g, sname)
                src = 'generated from lessons/intervention/pathways.json'
                self.generated[folder + '/' + name] = buf.getvalue()
                self.add(src, folder, name, 'pathway-steps', g, gy.get(g, ''), s['id'], '')

    # ---------- run
    def build(self):
        self.build_lessons()
        self.build_assessments()
        self.build_pathway()
        # duplicate Drive paths
        seen = Counter((r['Drive folder path'], r['Drive file name']) for r in self.rows)
        for (fo, fn), n in seen.items():
            if n > 1:
                self.issues['duplicate Drive name'].append('%s/%s (x%d)' % (fo, fn, n))
        for r in self.rows:
            for part in r['Drive folder path'].split('/') + [r['Drive file name']]:
                for prob in name_problems(part):
                    self.issues['unsafe Drive name'].append('%s: %r' % (prob, part))
        return self

    def source_size(self, r):
        p = r['source path']
        if p.startswith('generated'):
            return len(self.generated[r['Drive folder path'] + '/' + r['Drive file name']].encode('utf-8'))
        return os.path.getsize(os.path.join(self.root, p))

    def folders(self):
        out = set()
        for r in self.rows:
            parts = r['Drive folder path'].split('/')
            for i in range(1, len(parts) + 1):
                out.add('/'.join(parts[:i]))
        return out

    def write_manifest(self, path):
        with open(path, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction='ignore', lineterminator='\n')
            w.writeheader()
            for r in self.rows:
                w.writerow(r)

    def stage(self, dest):
        dest = os.path.abspath(dest)
        if dest == self.root or dest.startswith(self.root + os.sep):
            raise SystemExit('--stage must be outside the repo (got %s)' % dest)
        n = 0
        for r in self.rows:
            d = os.path.join(dest, *r['Drive folder path'].split('/'))
            os.makedirs(d, exist_ok=True)
            out = os.path.join(d, r['Drive file name'])
            if r['source path'].startswith('generated'):
                with open(out, 'w', encoding='utf-8', newline='') as f:
                    f.write(self.generated[r['Drive folder path'] + '/' + r['Drive file name']])
            else:
                shutil.copyfile(os.path.join(self.root, r['source path']), out)
            n += 1
        return n

    def summary(self):
        kinds = Counter(r['kind'] for r in self.rows)
        size = sum(self.source_size(r) for r in self.rows)
        return {'files': len(self.rows), 'bytes': size, 'folders': len(self.folders()), 'kinds': dict(sorted(kinds.items())),
                'lessons': len(self.lessons), 'lessons_mapped': sum(1 for r in self.lessons if r['mapped'])}

    def check_report(self):
        out = []
        s = self.summary()
        out.append('Files %d, %.1f MB, folders %d; lessons %d, mapped %d' % (
            s['files'], s['bytes'] / 1e6, s['folders'], s['lessons'], s['lessons_mapped']))
        for k in ['no WRM footer', 'unmapped block', 'missing PDF', 'duplicate Drive name', 'duplicate lesson folder',
                  'unsafe Drive name', 'off-grade', 'shared WRM step', 'unrecognized lesson PDF', 'unfiled assessment PDF']:
            v = self.issues.get(k, [])
            out.append('%s: %d' % (k, len(v)))
            for x in v:
                out.append('  ' + x)
        out.append('skipped on purpose: %d' % len(self.skipped))
        for src, why in self.skipped:
            out.append('  %s (%s)' % (src, why))
        return '\n'.join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default=DEFAULT_ROOT, help='repo root (default: this checkout)')
    ap.add_argument('--blocks', default=BLOCKS_FILE, help='block map JSON')
    ap.add_argument('--manifest', help='write the manifest CSV here')
    ap.add_argument('--stage', help='copy the files into the Drive folder tree under this folder (outside the repo)')
    ap.add_argument('--check', action='store_true', help='report missing footers, missing PDFs, duplicates and unmapped blocks')
    ap.add_argument('--json', action='store_true', help='print the summary as JSON')
    a = ap.parse_args(argv)
    ex = Export(a.root, load_blocks(a.blocks)).build()
    if a.manifest:
        ex.write_manifest(a.manifest)
        print('manifest: %s (%d rows)' % (a.manifest, len(ex.rows)))
    if a.stage:
        print('staged %d files in %s' % (ex.stage(a.stage), a.stage))
    if a.check or not (a.manifest or a.stage):
        print(ex.check_report())
    if a.json:
        print(json.dumps(ex.summary(), indent=1))
    bad = ex.issues.get('duplicate Drive name') or ex.issues.get('unsafe Drive name') or ex.issues.get('unmapped block')
    return 1 if (a.check and bad) else 0


if __name__ == '__main__':
    sys.exit(main())
