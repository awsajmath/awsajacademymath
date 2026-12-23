"""Mixed numbers in drawn pictures keep a clear space between the whole number and its fraction (print audit, 23 Dec):
in the Grade 5 fraction line plots "1 1/2" was drawn with the 1 touching the fraction, so it read as 11/2.

    python3 mixed_gap.py [--check] <page.html> ...      in place: the whole number moves left, the fraction right (half each)
    mixed_gap.fix(svg_or_page)                          -> (text, how many mixed numbers moved)
Safe to run twice. Re-print the changed papers after (reprint_text.py; keys and assessments: answer_boxes.py --pdf)."""
import re, sys

_N = r'-?[\d.]+'
_T = r'(<text x=")(%s)("[^>]*font-size=")(%s)("[^>]*text-anchor="middle">)(\d+)(</text>)' % (_N, _N)
PAT = re.compile(_T + _T + r'(<line x1=")(%s)("[^>]*x2=")(%s)("[^>]*/>)' % (_N, _N) + r'(<text x=")(%s)("[^>]*text-anchor="middle">\d+</text>)' % _N)
GAP = 3.5                      # clear space (drawing units) between the whole number and the fraction


def _move(m):
    g = list(m.groups())
    w, fw, x, ff = float(g[1]), float(g[3]), float(g[8]), float(g[10])
    gap = (x - w) - .28 * (fw * len(g[5]) + ff * max(len(g[12]), 1))
    if not 0 < x - w < 60 or gap >= 0: return m.group(0), 0          # not a mixed number, or clear already
    s = (GAP - gap) / 2
    for i, d in ((1, -s), (8, s), (15, s), (17, s), (20, s)): g[i] = f'{float(g[i]) + d:.1f}'
    return ''.join(g), 1


def fix(t):
    n = 0
    def f(m):
        nonlocal n
        s, k = _move(m); n += k
        return s
    return PAT.sub(f, t), n


def fix_strings(o):
    """the same for every string of a lesson (changed in place); lessons.py runs it after loading."""
    for k, v in list(o.items() if isinstance(o, dict) else enumerate(o)):
        if isinstance(v, str):
            if '<line' in v: o[k] = fix(v)[0]
        elif isinstance(v, (dict, list)): fix_strings(v)


if __name__ == '__main__':
    check, bad = '--check' in sys.argv, 0
    for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
        t = open(f, encoding='utf-8').read(); h, n = fix(t)
        if not n: continue
        bad += 1; print(f, n)
        if not check: open(f, 'w', encoding='utf-8').write(h)
    sys.exit(1 if check and bad else 0)
