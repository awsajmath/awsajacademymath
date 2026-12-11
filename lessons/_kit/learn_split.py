"""M8: move the Learn picture (.lvis) out of the .learn block in built lesson pages, exactly as render_html.py now writes it."""
import re, sys, glob
OPEN = '<div class="learn"><div class="chips">'
def end_div(s, i):
    """index just past the </div> closing the <div at s[i]"""
    d = 0
    for m in re.compile(r'<div\b|</div>').finditer(s, i):
        d += 1 if m.group() != '</div>' else -1
        if d == 0: return m.end()
    raise ValueError('unbalanced')
def fix(s):
    i = s.find('<section data-sec="Learn">')
    if i < 0: return s, 'nolearn'
    j = s.find(OPEN, i); k = s.find('</section>', i)
    if j < 0 or j > k:
        return s, ('done' if '<div class="learn lsplit">' in s[i:k] else 'noblock')
    e = end_div(s, j)                               # end of .learn
    c = end_div(s, j + len('<div class="learn">'))  # end of .chips
    rest = s[c:e - len('</div>')]                    # the picture (or nothing)
    if rest and not (rest.startswith('<div class="lvis">') and end_div(rest, 0) == len(rest)): return s, 'odd'
    new = '<div class="learn lsplit">' + s[j + len('<div class="learn">'):c] + '</div>' + rest
    return s[:j] + new + s[e:], 'fixed'
if __name__ == '__main__':
    n = {}
    for f in sorted(glob.glob(sys.argv[1] + '/*/index.html')):
        s = open(f, encoding='utf-8').read(); t, r = fix(s); n[r] = n.get(r, 0) + 1
        if r == 'odd': print('odd', f)
        if t != s and '--write' in sys.argv: open(f, 'w', encoding='utf-8').write(t)
    print(n)
