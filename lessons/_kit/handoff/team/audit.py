"""List problems whose Guide D note lacks ELL access, Tier 2 access or Watch for.
   cd /home/user/awsajacademymath/lessons/_kit && python3 <this file> LESSON_ID [LESSON_ID ...]"""
import sys
sys.path.insert(0, '.')
from lessons import LESSONS
want = set(sys.argv[1:]); bad = 0
for L in LESSONS:
    if want and L['id'] not in want: continue
    for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
        for i, p in enumerate(L[k]):
            g = p.get('guide', '')
            need = [('ell', 'ELL access'), ('tier2', 'Tier 2 access'), ('watch', 'Watch for')]
            if k == 'youdo': need += [('steps', 'How to do it'), ('tell', 'Tell students')]
            miss = [n for n, t in need if t not in g]
            if miss: bad += 1; print(f"{L['id']} {k}[{i}] missing {','.join(miss)}")
print('problems missing something:', bad)
