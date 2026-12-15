"""M13 missing-slot scan (Tim, 8 and 10 Dec, option B): every sequence or counting pattern with a missing number, in
slides, papers (warm-up, homework, exit, fluency bank), lesson sheets and assessments, all grades.

Option B: the answer box sits IN the sequence at the missing place ("4,000, 5,000, 6,000, [box]"; "35, [box], 45, 50"),
on one line with the numbers. Where each form is laid out:
  * slides (lessons/<slug>/index.html): the box is already in the text; the player keeps the run of numbers and boxes on
    one line (player.js seqGlue). "stray space": a box followed by " ," in the HTML (render_html.plain fixes it at the
    next render; the player also drops the space at run time);
  * papers (lessons/papers/**.json): an answer_line with ___ in a sequence is drawn as one no-wrap run (paper.js
    seqSplit, .pp-seq); a K sequence fact ("20, 30, 40,") is drawn with its box in the question line (paper.js seqFact):
    "seq fact, old data" = no answer_line yet (landed before M13), "seq fact, new data" = display seq + answer_line
    (warmup/render.py since M13);
  * sheets (lessons/<slug>/sheet.html): the sequence and its box inside one .u span (white-space: nowrap);
  * assessments (lessons/tests/**.html, not keys, never strand-measurement): the same .u spans.

  python3 missing_slot_scan.py [REPO_ROOT] [--items out.tsv] [--md]
Prints the counts per form, kind and grade (--md: as Markdown tables); --items writes every item (form, kind, grade,
file, text).
"""
import collections
import glob
import json
import os
import re
import sys

args = [a for a in sys.argv[1:]]
ITEMS = args[args.index('--items') + 1] if '--items' in args else ''
MD = '--md' in args
pos = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] != '--items')]
ROOT = os.path.abspath(pos[0] if pos else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../..'))
R = os.path.join(ROOT, 'lessons')
ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']


def grade(slug):
    m = re.match(r'(pk|k|g\d)-', slug)
    return m.group(1).upper() if m else 'other'


NUM = r'(?:\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)'
TOK = r'(?:' + NUM + r'|\[\])'
RUN = re.compile(TOK + r'(?:\s*,\s*' + TOK + r')+')                  # numbers and boxes ([]) separated by commas


def seq_kind(flat):
    """'trailing' or 'middle' when flat (boxes written []) has a sequence run with a box and 2 or more numbers in it."""
    kind = None
    for m in RUN.finditer(flat):
        r = m.group(0)
        if '[]' in r and len(re.findall(NUM, r.replace('[]', ''))) >= 2:
            kind = 'trailing' if r.endswith('[]') and kind != 'middle' else 'middle'
    return kind


JB = re.compile(r'<span class="jbox"[^>]*>(?:<span class="j[dps][^"]*"[^>]*>(?:<span[^>]*>[^<]*</span>)?</span>)*</span>')
cnt = collections.defaultdict(collections.Counter)
rows = []


def add(form, kind, g, path, txt):
    cnt[(form, kind)][g] += 1
    rows.append((form, kind, g, os.path.relpath(path, ROOT), re.sub(r'\s+', ' ', txt)[:140]))


# slides: one row per distinct problem text per lesson
for f in sorted(glob.glob(R + '/*/index.html')):
    slug = f.split('/')[-2]; g = grade(slug)
    if g == 'other': continue
    h = open(f, encoding='utf-8').read(); seen = set()
    for m in re.finditer(r'<div class="(wtxt|atxt|ctxt|etxt|frame|prompt|ptxt|lead)">((?:(?!</div>).)*?)</div>', h):
        t = m.group(2)
        if 'jbox' not in t: continue
        flat = re.sub(r'<[^>]+>', '', JB.sub('[]', t)).strip()
        if flat in seen: continue
        seen.add(flat)
        hit = seq_kind(flat)
        if hit: add('slides', hit, g, f, flat)
    # any answer box with a space before the comma after it ("[box] , 45"; also answer lists "[box] , [box]" and points
    # "( 6 , [box] )"): one row per distinct place in the lesson
    sp = set()
    for m in re.finditer(r'(?:' + JB.pattern + r') ,', h):
        ctx = re.sub(r'<[^>]+>', '', JB.sub('[]', h[max(0, m.start() - 160):m.end() + 40]))
        ctx = ctx[max(0, ctx.find('[] ,') - 30):][:70]
        if ctx not in sp: sp.add(ctx); add('slides', 'stray space before comma', g, f, ctx)

# papers and the fluency bank
SEQ_FACT = re.compile(r'(?:\d[\d,.]*\s*,\s*){2,}')


def walk(o):
    if isinstance(o, dict):
        if 'prompt' in o and ('answer' in o or 'paper_answer' in o): yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)


for f in sorted(glob.glob(R + '/papers/**/*.json', recursive=True)):
    slug = f.split('/papers/')[1].split('/')[0]
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    form = 'fluency bank' if slug == 'fluency' else 'papers'
    g = os.path.basename(f).split('.')[0].upper() if slug == 'fluency' else grade(slug)
    for it in walk(d):
        al = (it.get('answer_line') or '').strip(); pr = re.sub(r'<[^>]+>', '', str(it.get('prompt') or '')).strip()
        if it.get('display') == 'seq' and '___' in al:
            add(form, 'seq fact, new data (box in the line)', g, f, al); continue
        if al:
            k = seq_kind(re.sub(r'_{3,}', '[]', al))
            if k: add(form, k, g, f, al)
        elif SEQ_FACT.fullmatch(pr) and not it.get('choices') and not it.get('svg'):
            add(form, 'seq fact, old data (no slot in text)', g, f, pr)
        if seq_kind(re.sub(r'_{3,}', '[]', pr)):          # a blank written in the question's words, not a box
            add(form, 'blank in the question words (no box)', g, f, pr)

# lesson sheets and assessments: a sequence and its box in one .u span (nowrap), or not
U = re.compile(r'<span class="u[^"]*"[^>]*>((?:(?!</p>).)*?)</span></p>', re.S)
BOX = re.compile(r'<span class="box[^"]*"[^>]*>(?:<span class="dc"></span>)*</span>')
SVG = re.compile(r'<svg.*?</svg>', re.S)


def html_scan(form, f, g):
    h = SVG.sub(' ', open(f, encoding='utf-8').read()); seen = set()
    for m in re.finditer(r'<p class="ans[^"]*"[^>]*>(.*?)</p>', h, re.S):
        t = re.sub(r'<[^>]+>', '', BOX.sub('[]', m.group(1))).strip()
        if '[]' not in t or t in seen: continue
        k = seq_kind(t)
        if k:
            seen.add(t)
            inu = bool(re.search(r'<span class="u[ "]', m.group(1)))
            add(form, k + ('' if inu else ' (not in a no-wrap span)'), g, f, t)


for f in sorted(glob.glob(R + '/*/sheet.html')):
    slug = f.split('/')[-2]; g = grade(slug)
    if g != 'other': html_scan('sheets', f, g)
for f in sorted(glob.glob(R + '/tests/**/*.html', recursive=True)):
    if 'strand-measurement' in f or f.endswith('-key.html'): continue
    slug = f.split('/tests/')[1].split('/')[0]
    g = grade(slug) if grade(slug) != 'other' else slug.split('-')[0]
    html_scan('assessments', f, g)

gs = ORDER + sorted({g for c in cnt.values() for g in c} - set(ORDER))
if MD:
    used = [g for g in gs if any(c[g] for c in cnt.values())]
    print('| Form | Kind | Total | ' + ' | '.join(used) + ' |'); print('|' + '---|' * (3 + len(used)))
    for k in sorted(cnt):
        c = cnt[k]; print(f'| {k[0]} | {k[1]} | {sum(c.values())} | ' + ' | '.join(str(c[g] or '') for g in used) + ' |')
else:
    for k in sorted(cnt):
        c = cnt[k]; print(k, 'total', sum(c.values()), {g: c[g] for g in gs if c[g]})
if ITEMS:
    with open(ITEMS, 'w', encoding='utf-8') as fh:
        fh.write('form\tkind\tgrade\tfile\ttext\n')
        for r in rows: fh.write('\t'.join(r) + '\n')
    print('items:', len(rows), '->', ITEMS)
