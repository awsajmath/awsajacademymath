#!/usr/bin/env python3
"""The week numbers printed on the unit and domain assessments, moved to the calendar as it is now (January plans, Dec 2026).

  python3 lessons/_kit/test_weeks.py            change the week numbers that moved, and print those pages again
  python3 lessons/_kit/test_weeks.py --check    exit 1 if a page or list shows a week that the calendar does not

When a lesson or a whole unit moves in the calendar, the questions of its assessment stay right, but the answer key still
says the old week next to each lesson ("W16"), the week the assessment is given, and the domain's weeks. This changes only
those numbers: in items.json, on the answer keys (.html and .pdf) and in domain-exams.json. No question changes.
Run it after the calendar and assess/sequence.py. After it: render_unit_test.py --page, render_domain_exam.py --page, publish.py --write.
A unit whose set of lessons changed needs render_unit_test.py UNIT instead (its questions change); this lists those."""
import glob, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
if B not in sys.path: sys.path.insert(0, B)
import render_domain_exam as RD, render_unit_test as RU
from tests import tracks as T

TESTS = os.path.join(B, '..', 'tests')
ROOT = os.path.abspath(os.path.join(B, '..', '..'))
LESSON = re.compile(r'(<a href="\.\./\.\./([a-z0-9-]+)/">[^<]*</a>(?:<br>| )<span style="?color:#555"?>)W(\d\d)')
FROM = 15                                                         # the January plans: a week number of weeks 1 to 14 is left as it was printed
W = lambda n: f'W{n:02d}'


def new(old, n):
    """the week to print: the calendar's, unless both weeks are before the January plans."""
    return W(n) if max(int(str(old)[1:]), n) >= FROM else old


def dump(x, raw):
    m = re.match(r'[\{\[]\n( +)', raw)
    return json.dumps(x, ensure_ascii=False, indent=len(m.group(1)) if m else None, separators=None if m else (',', ':')) + ('\n' if raw.endswith('\n') else '')


def put(p, s, write, out):
    old = open(p, encoding='utf-8', newline='').read()
    if s == old: return
    if write: open(p, 'w', encoding='utf-8', newline='').write(s)
    out.append(os.path.relpath(p, ROOT))


def keys(h, weeks):
    return LESSON.sub(lambda m: m.group(1) + (new('W' + m.group(3), weeks[m.group(2)]) if m.group(2) in weeks else 'W' + m.group(3)), h)


def unit(uid, write, out, bad):
    d = os.path.join(TESTS, RU.slug(uid)); p = os.path.join(d, 'items.json')
    if not os.path.isfile(p): return
    raw = open(p, encoding='utf-8', newline='').read(); J = json.loads(raw)
    by, tw, _ = T.lessons_by_track(uid); bor = T.borrowed_by_track(uid)
    for tr, v in J['versions'].items():
        ls = {T.lesson_slug(l.L): l for l in by[tr] + bor[tr]}; ids = {l.L['id']: l.week for l in ls.values()}
        gone = [x['id'] for x in v['lessons'] if x['id'] not in ids]; more = [i for i in ids if i not in {x['id'] for x in v['lessons']}]
        if gone or more: bad.append(f'{uid} {tr}: the lessons changed (off: {", ".join(gone) or "none"}; on: {", ".join(more) or "none"})'); continue
        weeks = {s: l.week for s, l in ls.items()}
        v['test_week'] = new(v['test_week'], tw[tr])
        for x in v['lessons']: x['week'] = new(x['week'], ids[x['id']])
        for f in v['forms'].values():
            for it in f['items']:
                s = it.get('source_lesson') or {}; at = (s.get('url') or '').strip('/').split('/')[-1]
                if at in weeks and s.get('week'): s['week'] = new(s['week'], weeks[at])
        for k in glob.glob(os.path.join(d, f'{tr}-*-key.html')):
            h = open(k, encoding='utf-8', newline='').read()
            put(k, re.sub(r'( teaches by )W\d\d(, and nothing else)', rf'\g<1>{v["test_week"]}\2', keys(h, weeks)), write, out)
    put(p, dump(J, raw), write, out)


def taught(g):
    """{lesson folder: the first week any pacing of the grade teaches it}: a domain assessment also asks lessons of other domains."""
    out = {}
    for w in json.load(open(RD.SEQ, encoding='utf-8'))['grades'][g]['weeks']:
        for tr in RD.TRS:
            for it in w[tr]:
                if it.get('slug') and not it.get('review'): out.setdefault(it['slug'], RD.wk(w['wk']))
    return out


def domain(E, row, write, out, bad):
    d = os.path.join(TESTS, E['slug']); p = os.path.join(d, 'items.json')
    raw = open(p, encoding='utf-8', newline='').read(); J = json.loads(raw)
    weeks = {**taught(E['grade']), **{x['slug']: x['week'] for x in E['lessons']}}
    blocks = [dict(id=b['id'], weeks=f'{b["frm"]}-{b["to"]}') for b in E['blocks']]
    for v in J['versions'].values():
        for x in v['lessons']:
            s = next((s for s, L in RD.defs_by_slug().items() if L['id'] == x['id']), None)
            if s in weeks: x['week'] = new(x['week'], weeks[s])
            if x.get('tested', True) and weeks.get(s, 99) > E['post_week']: bad.append(f'{E["uid"]}: {x["id"]} is not taught by {W(E["post_week"])}')
        for f in v['forms'].values():
            for it in f['items']:
                s = it.get('source_lesson') or {}; at = (s.get('url') or '').strip('/').split('/')[-1]
                if at in weeks and s.get('week'): s['week'] = new(s['week'], weeks[at])
            f['week'] = W(E['post_week'])
    for x in (J, row):
        x['blocks'] = blocks; x['pre_week'] = W(E['pre_week']); x['post_week'] = W(E['post_week'])
    when = ' and '.join(f'{b["frm"]} to {b["to"]}' for b in E['blocks'])
    for k in glob.glob(os.path.join(d, '*-key.html')):
        h = keys(open(k, encoding='utf-8', newline='').read(), weeks)
        h = re.sub(r'(block weeks )W\d\d to W\d\d(?: and W\d\d to W\d\d)*', rf'\g<1>{when}', h)
        h = re.sub(r'(at the end of the domain \()W\d\d(\))', rf'\g<1>{W(E["post_week"])}\2', h)
        h = re.sub(r'\bW\d\d( or soon after\))', rf'{W(E["post_week"])}\1', h)
        put(k, h, write, out)
    put(p, dump(J, raw), write, out)


def main(write):
    out, bad = [], []
    for uid, u in T.unit_map().items():
        if not u.get('test_with'): unit(uid, write, out, bad)
    p = os.path.join(TESTS, 'domain-exams.json'); raw = open(p, encoding='utf-8', newline='').read(); J = json.loads(raw)
    rows = {x['slug']: x for x in J['exams']}
    for E in RD.exams():
        if E['slug'] in rows: domain(E, rows[E['slug']], write, out, bad)
    put(p, dump(J, raw), write, out)
    return out, bad


if __name__ == '__main__':
    check = '--check' in sys.argv
    out, bad = main(not check)
    for x in out: print('OLD WEEK' if check else 'changed', x)
    for x in bad: print('LOOK', x)
    print(len(out), 'files', 'to change' if check else 'changed', '·', len(bad), 'to look at')
    if not check:
        import fix_box_sums as F
        F.reprint([f for f in out if f.endswith('.html')])
    sys.exit(1 if check and (out or bad) else 0)
