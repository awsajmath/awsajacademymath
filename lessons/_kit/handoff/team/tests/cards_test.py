"""No writing access cards (data-np specs in lessons/*/index.html): audit F3 and F4 (accuracy audit, 4 Dec 2026).
    python3 lessons/_kit/handoff/team/tests/cards_test.py        (at the repo root; no server needed)
Checks:
 - F3: each PK position item the audit listed has the answer set by hand from its picture (FIXED below), or is
   teacher-observed (mode point, no choices, no answer, no at: the adult taps Right or Try again);
   the same holds in the def source (lessons/_kit/defs/<lesson>.py), so a rebuild keeps it
 - an "at" list (2 or more right places) has "answers" equal to it, and only on mode point
 - no card of type fingers (a spec or one of its steps) has an answer above 10
 - no "fingers or number cards" step card whose answers are all above 10 (F4: they say "number cards")
 - every answer, every "answers" item and every step answer is among its choices
"""
import ast, glob, html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
RX = re.compile(r'data-np=\\"((?:[^"\\]|\\[^"])*)\\"')
LR, LMR, TMB = ['left', 'right'], ['left', 'middle', 'right'], ['top', 'middle', 'bottom']
TEACHER = None
# (lesson, key): the position answer read off the picture, or TEACHER (no position answer makes sense)
FIXED = {
    ('pk-find-a-balance', 'ido-1'): dict(choices=LR, answer='right', at='right'),            # the second scale is level
    ('pk-take-away', 'youdo-3'): dict(choices=LMR, answer='middle', at='middle'),            # cards 4, 6, 10: 6 is in the middle
    ('pk-my-day-and-night', 'exit-0'): dict(choices=[1, 2, 3, 4], answers=[1, 3], at=[1, 3]),  # pajamas, house, bed, bowl
    ('pk-sharing', 'wedo-1'): dict(choices=LR, answer='right', at='right'),                  # the 2 dates left over, far right
    ('pk-sharing', 'wedo-2'): dict(choices=LR, answer='right', at='right'),                  # the strawberry left over, right
    ('pk-grouping', 'wedo-2'): dict(choices=LR, answer='right', at='right'),                 # the seed left over, right
    ('pk-explore-capacity', 'exit-0'): dict(choices=LR, answer='right', at='right'),         # cup, stones, bowl: the bowl
    ('pk-select-shapes-for-a-purpose', 'wedo-3'): dict(choices=[1, 2, 3, 4], answers=[2, 3], at=[2, 3]),  # boat, trapezoid, triangle, circle
    ('pk-1-less', 'youdo-3'): TEACHER,                                                       # cross out 1 balloon (moved from youdo-0 by the CPV reorder)
    ('pk-explore-grouping', 'youdo-3'): TEACHER,
    ('pk-continue-patterns-beyond-10-14-20', 'wedo-2'): TEACHER,
    ('pk-create-own-maps-from-familiar-places', 'wedo-0'): TEACHER,
    ('pk-create-own-maps-from-familiar-places', 'exit-0'): TEACHER,
    ('pk-order-and-sequence-time', 'exit-0'): TEACHER,
    ('pk-3-d-shapes-in-the-environment', 'wedo-3'): TEACHER,
    ('pk-visualise-from-different-positions', 'ido-0'): TEACHER,
    ('pk-identify-and-name-circles-and-triangles', 'wedo-2'): TEACHER,
    ('pk-use-3-d-shapes-for-tasks', 'wedo-2'): TEACHER,
    ('pk-use-3-d-shapes-for-tasks', 'youdo-3'): TEACHER,
    ('pk-manipulate-shapes', 'wedo-0'): TEACHER,
    ('pk-rotate-shapes', 'wedo-3'): TEACHER,
    ('pk-compare-length', 'youdo-2'): dict(choices=TMB, answers=['top', 'bottom'], at=['top', 'bottom']),
    ('pk-patterns-and-relationships', 'pre-1'): dict(choices=TMB, answers=['top', 'bottom'], at=['top', 'bottom']),
    ('pk-conceptual-subitising-to-10', 'youdo-2'): dict(choices=[1, 2, 3], answers=[1, 3], at=[1, 3]),  # reading order: 4+4, 6+1, 5+3
    ('pk-subitise-1-2-and-3', 'youdo-0'): dict(choices=[1, 2, 3, 4], answers=[1, 3], at=[1, 3]),
    ('pk-subitise-1-2-and-3', 'youdo-2'): dict(choices=[1, 2, 3, 4], answers=[1, 3], at=[1, 3]),
    ('pk-make-pairs-odd-and-even', 'pre-1'): dict(choices=LMR, answers=['left', 'right'], at=['left', 'right']),
    ('pk-play-with-and-build-doubles', 'pre-0'): dict(choices=LMR, answers=['left', 'right'], at=['left', 'right']),
    ('pk-replicate-and-build-scenes-and-constructions', 'pre-1'): dict(choices=LMR, answers=['left', 'right'], at=['left', 'right']),
}
# picture fixes (4 Dec): pk-explore-grouping wedo-1 (0, 1 or 2 left over), pk-even-and-odd-sharing exit-0 (even / odd
# card) and pk-explore-even-and-odd exit-0 (odd / even for each group) are no longer point items: they have card answers.
FINGERS_OR = 'Show each answer with your fingers or number cards, one at a time.'
passes = fails = 0


def ok(c, m):
    global passes, fails
    if c: passes += 1
    else: fails += 1; print('  FAIL', m)


def big(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v > 10


def specs(path):
    s = open(path, encoding='utf-8').read()
    for m in RX.finditer(s):
        yield json.loads(html.unescape(json.loads('"' + m.group(1) + '"')))


def def_entry(lesson, key):
    """the def's set_nopencil entry for this key, as a dict (literal values only)"""
    sec, i = key.rsplit('-', 1)
    sec = {'pre': 'prereq'}.get(sec, sec)
    s = open(os.path.join(ROOT, 'lessons/_kit/defs', lesson.replace('-', '_') + '.py'), encoding='utf-8').read()
    a = s.index('set_nopencil(L, {')
    m = re.compile(r'\n    "%s": \[\n' % sec).search(s, a)
    lines = s[m.end():s.index('\n    ],', m.end())].split('\n')
    call = ast.parse(lines[int(i)].strip().rstrip(','), mode='eval').body
    return {k.arg: ast.literal_eval(k.value) for k in call.keywords}


def check_f3(e, want, where):
    if want is TEACHER:
        ok(e.get('mode') == 'point' and not any(k in e for k in ('choices', 'answer', 'answers', 'at')),
           f'{where}: teacher-observed (point, no choices / answer / at): {e.get("choices")} {e.get("at")}')
        return
    for k, v in want.items():
        ok(e.get(k) == v, f'{where}: {k} {e.get(k)!r}, want {v!r}')
    ok(e.get('answer') == (want.get('answers') or [want.get('answer')])[0], f'{where}: answer {e.get("answer")!r}')


def main():
    os.chdir(ROOT)
    pages = {}
    for f in sorted(glob.glob('lessons/*/index.html')):
        les = f.split('/')[1]
        for e in specs(f):
            pages.setdefault(les, {}).setdefault(e['key'], []).append(e)
    n = sum(len(v) for p in pages.values() for v in p.values())
    print(f'{len(pages)} lessons, {n} data-np specs')

    print('F3: PK position answers (page and def)')
    for (les, key), want in FIXED.items():
        got = pages.get(les, {}).get(key) or []
        ok(got, f'{les} {key}: no spec on the page')
        for e in got: check_f3(e, want, f'{les} {key} page')
        check_f3(def_entry(les, key), want, f'{les} {key} def')

    print('every spec: answers in choices, fingers cards, at lists')
    fing = allbig = 0
    for les, keys in pages.items():
        for key, lst in keys.items():
            for e in lst:
                w = f'{les} {key}'
                ch = e.get('choices')
                if ch is not None and e.get('answer') is not None:
                    ok(e['answer'] in ch, f'{w}: answer {e["answer"]!r} not in {ch}')
                for a in e.get('answers') or []:
                    ok(ch is not None and a in ch, f'{w}: answers item {a!r} not in {ch}')
                for j, t in enumerate(e.get('steps') or []):
                    ok(t.get('answer') in (t.get('choices') or []), f'{w} step {j}: answer {t.get("answer")!r} not in {t.get("choices")}')
                    if t.get('card') == 'fingers' and big(t.get('answer')): fing += 1; ok(False, f'{w} step {j}: fingers card, answer {t["answer"]}')
                if e.get('card') == 'fingers' and not e.get('steps') and (big(e.get('answer')) or any(big(a) for a in e.get('answers') or [])):
                    fing += 1; ok(False, f'{w}: fingers card, answer {e.get("answer")}')
                if e.get('prompt') == FINGERS_OR and e.get('steps') and all(big(t.get('answer')) for t in e['steps']):
                    allbig += 1; ok(False, f'{w}: says fingers, every answer is above 10')
                if isinstance(e.get('at'), list):
                    ok(e.get('mode') == 'point' and e.get('answers') == e['at'], f'{w}: at list {e["at"]} needs mode point and answers = at')
    ok(fing == 0, f'{fing} fingers cards with an answer above 10')
    ok(allbig == 0, f'{allbig} "fingers or number cards" cards with every answer above 10')
    print(f'{passes} passed, {fails} failed')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
