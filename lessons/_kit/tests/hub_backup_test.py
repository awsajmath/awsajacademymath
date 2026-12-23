#!/usr/bin/env python3
"""The curriculum hub backup plan: nothing left out, in teaching order, names a Windows PC can open.
    python3 lessons/_kit/tests/hub_backup_test.py"""
import glob, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hub_backup as H

rows, lists, missing = H.plan()
src = {a for a, _ in rows}
os.chdir(H.ROOT)
bad = 0


def ok(name, cond, note=''):
    global bad
    bad += not cond
    print('ok  ' if cond else 'FAIL', name, '' if cond else note)


ok('no gaps', not missing, missing[:5])
ok('no two files share a name', len({d.lower() for _, d in rows}) == len(rows))
ok('paths short enough for Windows', max(len(d) for _, d in rows) <= 205)
ok('no letters Windows refuses', not [d for _, d in rows if re.search(r'[<>:"|?*\\\\]', d)])
for kind in ('quiz-*', 'domain-*', 'strand-*', 'rung-*'):
    left = set(glob.glob(f'lessons/tests/{kind}/*.pdf')) - src
    ok(f'every {kind} PDF is in', not left, sorted(left)[:4])
ways = {}
for _, d in rows:
    top, unit, name = d.rsplit('/', 2)
    ways.setdefault(top, []).append((unit, name))
ok('29 pathways', len(ways) == 29, len(ways))
for top, v in ways.items():
    names = [n for _, n in sorted(v)]
    nums = [int(n[:3]) for n in names]
    weeks = [int(m[1]) for n in names if (m := re.match(r'\d+ W(\d\d)', n))]
    ok('order ' + top.split('/', 2)[2], nums == sorted(nums) and len(set(nums)) == max(nums) and weeks == sorted(weeks))
steps = [s for tabs in lists.values() for t in tabs.values() for s in t]
ok('every lesson row has its link', all(s[6] for s in steps if s[3] == 'Lesson'))
print('all passed' if not bad else f'{bad} failed')
sys.exit(bool(bad))
