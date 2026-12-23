"""Tidy the printed lesson sheets and Extra Practice pages (full audit, 23 Dec). Safe to run again.
1. Check problems print in number order (5, 6, 7): the wide one goes last.
2. A sum with only stars above it gets the words "Find the answer."
3. A decimal never breaks over two lines (0. / 73).
4. "Write <, > or =." is on its own line, with the two fractions beside the sign box.
5. When a problem has several choice lines, the last line looks like the others (no A, B at the foot).
    python3 lessons/_kit/sheet_tidy.py [--check] [slug ...]      prints the files changed; then run reprint_text.py --remap on them
"""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# too full to move: the wide problem stays on top
KEEP = '''g1-count-money-notes-and-coins-us-dollars-cents g1-use-arrays g2-add-and-subtract-capacity-and-volume
g4-short-division g4-subtract-whole-numbers-with-more-than-four-digits g4-thousandths-on-a-place-value-chart
g1-compare-lengths-and-heights g1-flexibly-partition-numbers-to-100 g1-recognise-tens-and-ones
g2-collect-and-represent-data g2-add-two-numbers-across-a-100 g2-add-two-numbers-no-exchange
g2-equivalent-capacities-and-volumes-litres-and-millilitres g2-read-time-on-a-digital-clock g4-roman-numerals-to-1000
g4-round-within-100000 g4-round-within-1000000 g4-solve-problems-with-multiplication'''.split()
DOT = '<b class="gdp">.</b>'


def end(t, i):
    d = 0
    for m in re.finditer(r'<div\b|</div>', t[i:]):
        d += -1 if m[0] == '</div>' else 1
        if d == 0: return i + m.end()


def order(t):
    i = t.find('sec-check"')
    if i < 0: return t
    i = j = t.find('</div>', i) + 6; cells = []
    while t.startswith('<div class="row checkrow">', j):
        e = end(t, j); k = t.find('>', j) + 1
        while t.startswith('<div data-q="pre-', k):
            z = end(t, k); cells.append(t[k:z]); k = z
        if t[k:e] != '</div>': return t
        j = e
    q = [c[17] for c in cells]
    if len(cells) != 3 or q == sorted(q): return t
    cells = [re.sub(r'^(<div data-q="pre-\d" class="[^"]*?)\s+full\b', r'\1', c) for c in sorted(cells, key=lambda c: c[17])]
    if q[0] == '1':     # it was the wide one: smaller letters for half the width
        cells[1] = re.sub(r'font-size:(calc\()?([\d.]+)mm', lambda m: f'font-size:{m[1] or ""}{float(m[2]) * .7:.2f}mm', cells[1])
    cells[2] = re.sub(r'\bthird\b', 'third full', cells[2], count=1)
    return t[:i] + f'<div class="row checkrow">{cells[0]}{cells[1]}</div><div class="row checkrow">{cells[2]}</div>' + t[j:]


def tidy(t, slug=''):
    if slug not in KEEP: t = order(t)
    t = re.sub(r'(<div class="cpr"><span class="stars">[★☆]+</span>)\s*</div>', r'\1 Find the answer.</div>', t)
    t = re.sub(r'(<(?:div class="qtxt"|span class="prompt")>)(.*?)(?=</div>|<div)', lambda m: m[1] + re.sub(r'(?<![\d,>])(\d[\d,]*' + re.escape(DOT) + r'\d+)', r'<span style="white-space:nowrap">\1</span>', m[2]), t, flags=re.S)
    t = re.sub(r'<span class="u wd">(Write &lt;, &gt; or =\.) (?:<span class="nw">)?(<span class="sfrac">(?:(?!</p>).)*?)</span></p>',
               lambda m: f'<span class="u wd lead">{m[1]}</span><span class="u wd"><span class="nw">' + re.sub(r'</span></span> (<span class="sfrac">)', r'</span> \1', m[2].replace('<span class="nw"><span class="box"', '<span class="box"')) + '</span></span></p>', t)
    def mix(m):
        s = re.sub(r'<span class="L">\w</span>', '', m[2])
        return m[1] + '<div class="lch mid inplace">' + s + '</div>'
    return re.sub(r'(<div class="lch mid inplace">(?:(?!data-q=|</section).)*?)<div class="gapfill"></div><div class="lch bot[^>]*>((?:<span class="lc">(?:(?!<div).)*?)+)</div>', mix, t, flags=re.S)


if __name__ == '__main__':
    chk = '--check' in sys.argv; want = [a for a in sys.argv[1:] if a[0] != '-']; n = 0
    for f in sorted(glob.glob(ROOT + '/*/sheet.html') + glob.glob(ROOT + '/*/extra.html')):
        if want and os.path.basename(os.path.dirname(f)) not in want: continue
        t = open(f, encoding='utf-8').read(); u = tidy(t, os.path.basename(os.path.dirname(f)))
        if u != t:
            n += 1; print(os.path.relpath(f, os.path.dirname(ROOT)))
            if not chk: open(f, 'w', encoding='utf-8').write(u)
    print(n, 'to fix' if chk else 'fixed', file=sys.stderr); sys.exit(1 if chk and n else 0)
