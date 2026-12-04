"""Every lesson on the pacing keeps its paperclip after the Operations and Algebra move (Tim's rule, SPED_ELL_DECISIONS.md).

    python3 handoff/ops-algebra-strand/clip_test.py [BASE_REV]      # BASE_REV: a commit before the move (default origin/main)

The paperclip (ResBadge in index.html) is drawn from the pacing entry itself: its grade (st.g, else the page's grade),
WRM block (st.b), step (st.s) and flag (st.f, CCSS build lessons). The move only changes which week a lesson sits in.
Checks, for every grade and pacing (Standard, Priority, Essential):
  - the lessons and their clip fields are exactly those of BASE_REV (none lost, none added, none changed), so every row
    that had a clip still has the same one;
  - each moved lesson (handoff/ops-algebra-strand/pacing_moves.json) is in its new week with the block and step it had
    before, so its clip opens its own files (not the files of the slot it moved into);
  - every lesson row on G2 to G5 has clip inputs: a block and step, a CCSS build flag, or a title for the core lookup.
Exit 1 on any failure.
"""
import base64, gzip, json, os, re, subprocess, sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TRACKS = ('standard', 'priority', 'essential')


def pacing(html):
    m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', html, re.S)
    return json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))['PACING']['grades']


def clip(st, g):
    return (st.get('n'), st.get('g') or g, st.get('b'), st.get('s'), st.get('f'))


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else 'origin/main'
    before = pacing(subprocess.run(['git', 'show', f'{base}:index.html'], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    after = pacing(open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read())
    moves = json.load(open(os.path.join(ROOT, 'handoff', 'ops-algebra-strand', 'pacing_moves.json'), encoding='utf-8'))['site']
    fails, n = [], 0
    def ok(c, msg):
        nonlocal n
        n += 1
        if not c: fails.append(msg)
    for g in after:
        for tr in TRACKS:
            A = Counter(clip(st, g) for w in before[g]['weeks'] for st in ((w['t'].get(tr) or {}).get('st') or []))
            B = Counter(clip(st, g) for w in after[g]['weeks'] for st in ((w['t'].get(tr) or {}).get('st') or []))
            ok(A == B, f'{g} {tr}: lessons or clip fields differ from {base}: lost {list((A - B).elements())[:3]} added {list((B - A).elements())[:3]}')
            if g in ('G2', 'G3', 'G4', 'G5'):
                for w in after[g]['weeks']:
                    for st in (w['t'].get(tr) or {}).get('st') or []:
                        if st.get('f') in ('exam', 'map'): continue
                        ok(st.get('b') is not None or st.get('f') == 'committee' or bool(st.get('n')), f'{g} {tr} {w["wk"]}: "{st.get("n")}" has no clip inputs')
    for r in moves:
        for g, v in r.items():
            for tr, x in v['tracks'].items():
                for m in x['moved']:
                    old = [clip(st, g) for w in before[g]['weeks'] if w['wk'] == m['from'] for st in ((w['t'].get(tr) or {}).get('st') or []) if st.get('n') == m['n']]
                    new = [clip(st, g) for w in after[g]['weeks'] if w['wk'] == m['to'] for st in ((w['t'].get(tr) or {}).get('st') or []) if st.get('n') == m['n']]
                    ok(old and new and old[0] == new[0], f'{g} {tr}: "{m["n"]}" {m["from"]} -> {m["to"]}: clip {old[:1]} -> {new[:1]}')
    for f in fails[:30]: print('FAIL', f)
    print(f'clip_test: {n - len(fails)} passed, {len(fails)} failed')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
