"""guide3: a lesson whose Check slides are numbered on from the warm-up (Check 5, 6, 7) lists its Check answers by those
numbers: "A: 30 · B: 300 · C: 30" becomes "5: 30 · 6: 300 · 7: 30", and "for B:" in a mistake becomes "for problem 6:".
Only the files check_guide3 reports with "right must list every problem of slide N: "5: ..."" are changed, in place,
keeping each file's layout.   python3 lessons/_kit/guide3_check_numbers.py [--grade g2]"""
import json, os, re, subprocess, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
out = subprocess.run([sys.executable, os.path.join(R, 'lessons/guide3/check_guide3.py')] + sys.argv[1:], capture_output=True, text=True).stdout
want = {}
for m in re.finditer(r'FAIL (\S+) slide (\d+): right must list every problem of slide \d+: "(\d+): \.\.\.', out):
    want.setdefault(m.group(1), set()).add((int(m.group(2)), int(m.group(3))))
n = 0
for sl, slides in sorted(want.items()):
    f = os.path.join(R, 'lessons/guide3', sl + '.json'); raw = open(f, encoding='utf-8').read(); d = json.loads(raw)
    for k, first in slides:
        M = {c: str(first + i) for i, c in enumerate('ABCDEF')}
        e = next(x for x in d['slides'] if x['n'] == k)
        for o, key in ((e['look_for'], 'right'), (e['look_for'], 'mistake'), (e, 'ask')):
            old = o[key]
            new = re.sub(r'(^|· )([A-F]):', lambda m: m.group(1) + M[m.group(2)] + ':', old)
            new = re.sub(r'\b(for|in|on) ([A-F])([:.,])', lambda m: f'{m.group(1)} problem {M[m.group(2)]}{m.group(3)}', new)
            new = re.sub(r'\bproblem ([A-F])\b', lambda m: 'problem ' + M[m.group(1)], new)
            a = json.dumps(old, ensure_ascii=False)
            if new != old and a in raw:
                raw = raw.replace(a, json.dumps(new, ensure_ascii=False)); n += 1
    open(f, 'w', encoding='utf-8').write(raw)
print(len(want), 'lessons,', n, 'lines')
