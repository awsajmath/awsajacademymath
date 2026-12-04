"""Assessment checker fixes 2, 3, 6 and 7 (handoff ASSESSMENT_FIXES.md, 29 Nov), on the built unit assessments.
    python3 lessons/_kit/handoff/team/tests/checker_test.py        (from the repo root; no server needed)
 - fix 2: every item whose CCSS codes are all below the unit's grade is marked review, and its label starts "Review · ";
          every below-grade code on a mixed item carries "Review · "; no on-grade item is marked review
 - fix 3: no "cuboid", "triangular-based" or "sweets" in the visible text of the re-rendered assessments
 - fix 6: G3 Shape isosceles keyed A, C and D; G3 Area key without "6 rows of 2"; "Circle Yes or No." on the prime item
 - fix 7: every item still has its paper cut-out on disk
"""
import json, os, re, glob, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *['..'] * 5))
T = os.path.join(ROOT, 'lessons', 'tests')
UNITS = ['g1-mass-capacity-and-temperature', 'g1-position-and-direction', 'g1-shape', 'g3-area', 'g3-money', 'g3-place-value',
         'g3-shape', 'g4-perimeter-and-area', 'g4-shape', 'g4-statistics', 'g4-volume', 'g5-area-perimeter-and-volume',
         'g5-four-operations', 'g5-fractions-a', 'g5-shape', 'g5-statistics', 'k-addition-and-subtraction-within-10',
         'pk-3-d-shapes-patterns', 'pk-compose-decompose-shapes']
GN = {'PK': -1, 'K': 0, 'G1': 1, 'G2': 2, 'G3': 3, 'G4': 4, 'G5': 5}
passes = fails = 0


def ok(c, m):
    global passes, fails
    if c: passes += 1
    else: fails += 1; print('  FAIL', m)


def items(x):
    if isinstance(x, dict):
        if 'ccss_label' in x: yield x
        for v in x.values(): yield from items(v)
    elif isinstance(x, list):
        for v in x: yield from items(v)


def cgrade(c):
    h = c.split('.')[0]
    return 0 if h == 'K' else -1 if h == 'PK' else int(h) if h.isdigit() else 99


every = {}
for u in UNITS:
    d = json.load(open(os.path.join(T, u, 'items.json'), encoding='utf-8'))
    g = GN[d['grade']]
    its = list(items(d)); every[u] = its
    ok(its, f'{u}: no items with ccss_label')
    for it in its:
        codes, lab = it.get('ccss') or [], it['ccss_label']
        below = [c for c in codes if cgrade(c) < g]
        if codes and len(below) == len(codes):
            ok(it.get('review') is True and lab.startswith('Review · '), f'{it["id"]}: all codes below grade but label {lab!r}')
        else:
            ok(not it.get('review'), f'{it["id"]}: on-grade item marked review')
            for c in below: ok('Review · ' + c in lab, f'{it["id"]}: below-grade {c} not labeled review in {lab!r}')
        img = (it.get('image') or '').lstrip('/')
        ok(img and os.path.exists(os.path.join(ROOT, img)), f'{it["id"]}: paper cut-out missing {img}')
    VIS = ('prompt', 'form_prompt', 'answer', 'answer_full', 'paper_answer', 'accept', 'choices', 'help', 'read_aloud', 'answer_line')
    for f in glob.glob(os.path.join(T, u, '*.html')) + ['items.json']:
        # items.json: only the words students and teachers see (URLs and picture helper keys keep their names)
        s = open(f, encoding='utf-8').read() if f != 'items.json' else json.dumps([[it.get(k) for k in VIS] for it in its], ensure_ascii=False)
        s = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', s, flags=re.S)
        s = html.unescape(s)
        s = re.sub(r'Volume[ _]of[ _]a[ _]cuboid', ' ', s)   # a lesson title (source lesson on keys): the lesson pages are not renamed here
        for w in ('cuboid', 'triangular-based', 'sweets'):
            ok(not re.search(r'\b' + w + r'\b', s, flags=re.I), f'{u}/{os.path.basename(f)}: still says {w!r}')

iso = [it for it in every['g3-shape'] if 'isosceles' in (it.get('prompt') or '').lower()]
ok(iso, 'g3-shape: isosceles item not found')
for it in iso: ok(re.match(r'A, C and D', it.get('answer_full') or it.get('answer') or ''), f'{it["id"]}: isosceles key {it.get("answer")!r}')
for it in every['g3-area']:
    ok('6 rows of 2' not in json.dumps(it, ensure_ascii=False), f'{it["id"]}: key still lists 6 rows of 2')
pr = [it for it in every['g5-four-operations'] + every['g5-fractions-a'] if 'prime?' in (it.get('prompt') or '')]
for it in pr: ok('Circle Yes or No.' in it['prompt'], f'{it["id"]}: prime item without "Circle Yes or No."')

print(f'checker_test: {passes} passed, {fails} failed')
raise SystemExit(1 if fails else 0)
