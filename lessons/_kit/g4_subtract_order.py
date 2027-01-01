#!/usr/bin/env python3
"""Grade 4, subtract mixed numbers, easy to hard (audit 4, G35-04).

Standard W15 and Priority W16: Subtract from a mixed number, then breaking the whole, then two mixed numbers. Essential W15
gets "breaking the whole" before two mixed numbers, on a day that had no lesson. Every other step keeps its day.

  python3 lessons/_kit/g4_subtract_order.py           writes index.html, pacing.json and schedule.json (safe to run again)
  python3 lessons/_kit/g4_subtract_order.py --check   exit 1 if a week is not in this order
Then: publish.py --write, node home/build_sequence.js, year_docs.py."""
import base64, gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lock_pacing as L, spaced

EASY, BREAK, TWO = 'Subtract from a mixed number', 'Subtract from a mixed number - breaking the whole', 'Subtract two mixed numbers'
PLAN = {('standard', 'W15'): [EASY, BREAK, TWO], ('priority', 'W16'): [EASY, BREAK, TWO], ('essential', 'W15'): [BREAK, TWO]}


def patch(P):
    W = {w['wk']: w['t'] for w in P['grades']['G4']['weeks']}; log = []
    ref = {s['n']: s for s in W['W15']['standard']['st']}
    for (tr, wk), want in PLAN.items():
        t = W[wk][tr]; st = t['st']; names = [s['n'] for s in st if s['n'] in (EASY, BREAK, TWO)]
        if names == want: continue
        i = next(i for i, s in enumerate(st) if s['n'] in want); rest = [s for s in st if s['n'] not in want]
        new = [dict(next((s for s in st if s['n'] == n), ref[n])) for n in want]
        t['st'] = rest[:i] + new + rest[i:]; t['sup'] = max(0, L.days(P, wk) - len(t['st']))
        log.append(f'G4 {tr} {wk}: ' + ', '.join(s['n'] for s in t['st']))
    return log


def main():
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text); P = D['PACING']; log = patch(P)
    print('\n'.join(log) or 'G4 subtract order: all right')
    if '--check' in sys.argv or not log: sys.exit(bool(log))
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    with open(L.SITE, 'w', encoding='utf-8') as f: f.write(text[:m.start(2)] + blob + text[m.end(2):])
    with open(L.PJ, encoding='utf-8') as f: Pj = json.load(f)
    Pj['grades']['G4'] = P['grades']['G4']
    with open(L.PJ, 'w', encoding='utf-8') as f: json.dump(Pj, f, ensure_ascii=False)
    with open(spaced.SCHEDULE, 'w', encoding='utf-8') as f: json.dump(spaced.build_schedule(L.PJ), f, indent=0, ensure_ascii=False)


if __name__ == '__main__':
    main()
