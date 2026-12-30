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
  Weekly quizzes/<NN Grade>/<Pacing>/                             grade-level weekly quizzes and keys
  Intervention pathway/<NN Strand>/<NN Grade rung>/Weekly quizzes/  the pathway's review-day quizzes and keys
  Family pages/, Challenge problems/, Printable materials/        the site's other papers
  Training/Assessments 2026-27/Skills trackers/                   skills trackers

Papers the site only makes when somebody prints (Lesson slides, Homework, Advanced Practice, answer keys, Group
packets) are made by lessons/_kit/drive_papers.js and drive_split.py; --papers DIR files them with the lesson.

Sources: lessons/*/index.html (window.LESSON: title, grade, "WRM Year N · Season Block K · Step S"),
lessons/tests/index.json and lessons/tests/*/, lessons/intervention/pathways.json, and the block map
lessons/_kit/drive_blocks.json.

Usage (from the repo root):
  python3 lessons/_kit/drive_export.py --manifest handoff/drive-export/drive_manifest.csv
  python3 lessons/_kit/drive_export.py --papers /tmp/papers --stage /some/dir/outside/the/repo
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
LONGEST_LABEL = ' - No writing access cards.pdf'
PATH_MAX = 160       # Windows opens 260 characters at most, and the shared drive's own folders take about 95
FAMILY_TOP = 'Family pages'
CHALLENGE_TOP = 'Challenge problems'
MATERIALS_TOP = 'Printable materials'

# Lesson PDFs: file -> (label in the Drive name, as on the site's own buttons, and kind). Order = order in the folder.
# These are kept in the lesson's folder on the site; PAPER_FILES come from --papers DIR/<slug>/.
LESSON_FILES = [
    ('sheet.pdf', 'Lesson PDF', 'lesson-sheet'),
    ('extra.pdf', 'Extra Practice', 'lesson-extra'),
    ('cards.pdf', 'No writing access cards', 'lesson-cards'),
    ('answers.pdf', 'Answers', 'lesson-answers'),
]
PAPER_FILES = [
    ('slides.pdf', 'Lesson slides', 'lesson-slides'),
    ('sheet-key.pdf', 'Lesson PDF key', 'lesson-sheet-key'),
    ('extra-key.pdf', 'Extra Practice key', 'lesson-extra-key'),
    ('advanced.pdf', 'Advanced Practice', 'lesson-advanced'),
    ('advanced-key.pdf', 'Advanced Practice key', 'lesson-advanced-key'),
    ('homework.pdf', 'Homework', 'lesson-homework'),
    ('homework-key.pdf', 'Homework key', 'lesson-homework-key'),
    ('g2-students.pdf', '2 groups, student packet', 'lesson-groups'),
    ('g2-teacher.pdf', '2 groups, teacher set', 'lesson-groups'),
    ('g3-students.pdf', '3 groups, student packet', 'lesson-groups'),
    ('g3-teacher.pdf', '3 groups, teacher set', 'lesson-groups'),
]
KNOWN_LESSON_PDFS = {f for f, _, _ in LESSON_FILES}

WRM_RE = re.compile(r'^WRM (Reception|Year \d) · (Autumn|Spring|Summer) Block (\d+) · Step (\d+)')
CUSTOM_RE = re.compile(r"^Custom (CCSS lesson|end-of-year lesson|lesson\b)")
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


def short_title(s, n):
    """A title cut at a word to at most n characters, so that Windows can open the file (260 characters for the whole path)."""
    if len(s) <= n:
        return s
    s = s[:n + 1].rsplit(' ', 1)[0].rstrip(' ,-(.')
    while re.search(r' (a|an|the|of|to|in|on|and|or|is|by|with|for|from|its|when|which|you|that|as)$', s):
        s = s.rsplit(' ', 1)[0].rstrip(' ,-(.')
    return s + ')' if s.count('(') > s.count(')') else s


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
    def __init__(self, root=DEFAULT_ROOT, blocks=None, papers=None):
        self.papers = os.path.abspath(papers) if papers else None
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
            wrm = self.blocks.get('lesson_fixes', {}).get(slug, wrm)    # lessons whose own label names the wrong block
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
                elif L.get('review') and re.search(r'mixed-review-(\d+)$', slug):
                    rec['block'] = 'Mixed review'
                    rec['block_folder'] = self.blocks['review_folder']['folder']
                    rec['how'] = 'mixed review'
                    rec['nn'] = int(slug.rsplit('-', 1)[1])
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
            title = short_title(safe_name(rec['title']), 48)
            if rec['how'] == 'review':
                strand = safe_name(rec['strand_name'])
                parent = '%s/%s/Review lessons' % (PATHWAY_TOP, strand)
                lf = title
            else:
                parent = '%s/%s/%s' % (LESSONS_TOP, rec['year'], rec['block_folder'])
                # Windows: the longest path has to leave room for the files inside
                title = short_title(title, min(48, PATH_MAX - len(parent) - len(LONGEST_LABEL) - 2 - 3 - len('Lesson 00')))
                lf = '%02d %s' % (rec['nn'], title) if rec['how'] != 'mixed review' else '%02d Mixed review' % rec['nn']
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
            # the file repeats the lesson's name, shorter where the whole path would be too long for Windows
            room = PATH_MAX - len(folder) - 1 - len(LONGEST_LABEL)
            name = rec['lesson_folder']
            if len(name) > room:
                name = short_title(name, room) if room >= 26 or not rec.get('nn') else 'Lesson %02d' % rec['nn']
            rec['file_title'] = name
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
                    self.add('%s/%s' % (d, fname), folder, '%s - %s.pdf' % (rec['file_title'], label), kind,
                             rec['grade'], rec['year'], rec['block'], rec['step'])
            for fname, label, kind in PAPER_FILES if self.papers else []:
                p = os.path.join(self.papers, rec['slug'], fname)
                if os.path.isfile(p):
                    self.add(p, folder, '%s - %s.pdf' % (rec['file_title'], label), kind,
                             rec['grade'], rec['year'], rec['block'], rec['step'])
            for fname in sorted(os.listdir(os.path.join(self.root, d))):
                if fname.endswith('.pdf') and fname not in KNOWN_LESSON_PDFS:
                    label = safe_name(fname[:-4].replace('-', ' ').replace('_', ' ').capitalize())
                    self.issues['unrecognized lesson PDF'].append('%s/%s (filed as "%s")' % (d, fname, label))
                    self.add('%s/%s' % (d, fname), folder, '%s - %s.pdf' % (rec['file_title'], label),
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
            strand = safe_name(r.get('part') or r['strand_name'])      # Fractions and Decimals are 2 rungs of one strand in G4 and G5
            folder = '%s/%s/Rung assessments' % (ASSESS_TOP, GRADE_FOLDER[g])
            for when in ('pre', 'post', 'postb'):
                for suffix, kind in (('', 'rung-assessment'), ('-key', 'rung-assessment-key')):
                    src = 'lessons/tests/%s/rung-%s%s.pdf' % (rdir, when, suffix)
                    claimed.add(src)
                    if not self.exists(src):
                        self.issues['missing PDF'].append(src + ' (rung listed in lessons/tests/index.json)')
                        continue
                    name = '%s %s rung - %s-assessment%s.pdf' % (g, strand, {'pre': 'Pre', 'post': 'Post', 'postb': 'Post'}[when], (' Form B' if when == 'postb' else '') + (' key' if suffix else ''))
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

        self.build_quizzes(claimed)
        self.build_domain_papers(claimed)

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

    def rung_folder(self, sid, g):
        for i, st in enumerate((self.pathways() or {}).get('strands', []), 1):
            if st['id'] == sid:
                for j, rung in enumerate(st['rungs'], 1):
                    if rung['grade'] == g:
                        return '%s/%02d %s/%02d %s rung' % (PATHWAY_TOP, i, safe_name(st['name']), j, GRADE_NAME.get(g, g))
        return None

    def build_quizzes(self, claimed):
        gy, names = self.blocks['grade_to_year'], dict(self.strand_list())
        p = os.path.join(self.root, 'lessons', 'tests', 'weekly-quizzes.json')
        if not os.path.isfile(p):
            return
        with open(p, encoding='utf-8') as f:
            quizzes = json.load(f)['quizzes']
        for q in quizzes:
            g, wk = q['grade'], 'W%02d' % q['week']
            if q['kind'] == 'grade':
                pac = q['pacing'].capitalize()
                folder, label = '%s/%s/%s' % (QUIZ_TOP, GRADE_FOLDER[g], pac), '%s %s' % (g, pac)
            else:
                rf = self.rung_folder(q['strand'], g)
                if not rf:
                    self.issues['unfiled assessment PDF'].append(q['files']['paper'] + ' (no rung for this quiz)')
                    continue
                folder, label = rf + '/Weekly quizzes', '%s %s rung' % (g, safe_name(names[q['strand']]))
            for key, suffix, kind in (('paper', '', 'weekly-quiz'), ('key', ' key', 'weekly-quiz-key')):
                src = q['files'].get(key)
                claimed.add(src)
                if not src or not self.exists(src):
                    self.issues['missing PDF'].append('%s (weekly-quizzes.json)' % src)
                    continue
                self.add(src, folder, '%s - %s quiz%s.pdf' % (label, wk, suffix), kind, g, gy[g], q.get('strand') or '', wk)

    def build_domain_papers(self, claimed):
        """Explain your thinking and Minimal help papers (each grade's domains), and the skills trackers."""
        gy, dom = self.blocks['grade_to_year'], {'cc': 'Counting and Cardinality', 'oa': 'Operations and Algebraic Thinking',
            'nbt': 'Number and Operations in Base Ten', 'nf': 'Fractions', 'md': 'Measurement and Data', 'g': 'Geometry'}
        tdir = os.path.join(self.root, 'lessons', 'tests')
        for d in sorted(os.listdir(tdir)):
            m = re.match(r'domain-(pk|k|g[1-5])-([a-z]+)$', d)
            for fn in sorted(os.listdir(os.path.join(tdir, d))) if m or d in ('minimal', 'skills-tracker') else []:
                src = 'lessons/tests/%s/%s' % (d, fn)
                e = m and re.match(r'explain-(pre|post)(-key)?\.pdf$', fn)
                n = d == 'minimal' and re.match(r'(pk|k|g[1-5])-([a-z]+)-([ab])(-key)?\.pdf$', fn)
                t = d == 'skills-tracker' and re.match(r'(ccss|ee)-(.+)\.pdf$', fn)
                if e:
                    g = m.group(1).upper()
                    self.add(src, '%s/%s/Explain your thinking' % (ASSESS_TOP, GRADE_FOLDER[g]), '%s %s - Explain your thinking %s-assessment%s.pdf' % (
                        g, dom[m.group(2)], e.group(1), ' key' if e.group(2) else ''), 'explain-assessment', g, gy[g], m.group(2).upper())
                elif n:
                    g = n.group(1).upper()
                    self.add(src, '%s/%s/Minimal help' % (ASSESS_TOP, GRADE_FOLDER[g]), '%s %s - Minimal help Version %s%s.pdf' % (
                        g, dom[n.group(2)], n.group(3).upper(), ' key' if n.group(4) else ''), 'minimal-help-assessment', g, gy[g], n.group(2).upper())
                elif t:
                    part = 'All skills' if t.group(2) == 'tracker' else safe_name(dict(self.strand_list())[t.group(2)])
                    self.add(src, ASSESS_TOP + '/Skills trackers', '%s skills tracker - %s.pdf' % ({'ccss': 'CCSS', 'ee': 'Essential Elements'}[t.group(1)], part), 'skills-tracker')
                else:
                    continue
                claimed.add(src)

    # ---------- the site's other papers
    def build_other(self):
        gy = self.blocks['grade_to_year']

        def index(rel):
            p = os.path.join(self.root, 'lessons', rel, 'index.json')
            if not os.path.isfile(p):
                return {}
            with open(p, encoding='utf-8') as f:
                return json.load(f)
        strands = {sid: '%02d %s' % (i, safe_name(n)) for i, (sid, n) in enumerate(self.strand_list(), 1)}
        done = set()
        for key, v in index('family').items():
            src, title = 'lessons/family/' + v[0], safe_name(v[1])
            if src in done:
                continue
            done.add(src)
            if not self.exists(src):
                self.issues['missing PDF'].append(src)
                continue
            head = key.replace('/', '.').split('.')[0]
            if head in GRADES:
                self.add(src, '%s/%s' % (FAMILY_TOP, GRADE_FOLDER[head]), '%s %s - Family page (%s).pdf' % (head, title, key), 'family-page', head, gy[head])
            else:
                g = key.split('/')[1]
                self.add(src, '%s/Intervention pathway/%s' % (FAMILY_TOP, strands[head]), '%02d %s %s - Family page.pdf' % (GRADES.index(g), g, title), 'family-page', g, gy[g])
        for key, v in index('challenge').items():
            head, name = key.split('.')[0], v[0].split('/')[-1]
            for suffix in ('', '-key'):
                src = 'lessons/challenge/%s%s.pdf' % (v[0], suffix)
                if src in done:
                    continue
                done.add(src)
                if not self.exists(src):
                    self.issues['missing PDF'].append(src)
                    continue
                self.add(src, '%s/%s' % (CHALLENGE_TOP, GRADE_FOLDER[head]), '%s %s - Challenge problem%s.pdf' % (
                    head, safe_name(name.replace('-', ' ')).capitalize(), ' key' if suffix else ''), 'challenge', head, gy[head])
        for rel in ('lessons/materials/print', 'lessons/cards'):
            d = os.path.join(self.root, rel)
            for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
                if fn.endswith('.pdf'):
                    self.add(rel + '/' + fn, MATERIALS_TOP + ('/No writing cards' if rel.endswith('cards') else ''),
                             safe_name(fn[:-4].replace('_', ' ')).capitalize() + '.pdf', 'material')
        for rel in ('lessons/family', 'lessons/challenge'):
            for dp, _, fns in os.walk(os.path.join(self.root, rel)):
                for fn in fns:
                    src = self.rel(os.path.join(dp, fn))
                    if fn.endswith('.pdf') and src not in done:
                        self.issues['unfiled other PDF'].append(src)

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
        self.build_other()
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
                  'unsafe Drive name', 'off-grade', 'shared WRM step', 'unrecognized lesson PDF', 'unfiled assessment PDF', 'unfiled other PDF']:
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
    ap.add_argument('--papers', help='folder of the papers made by drive_papers.js and drive_split.py (<slug>/homework.pdf ...)')
    ap.add_argument('--stage', help='copy the files into the Drive folder tree under this folder (outside the repo)')
    ap.add_argument('--check', action='store_true', help='report missing footers, missing PDFs, duplicates and unmapped blocks')
    ap.add_argument('--json', action='store_true', help='print the summary as JSON')
    a = ap.parse_args(argv)
    ex = Export(a.root, load_blocks(a.blocks), a.papers).build()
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
