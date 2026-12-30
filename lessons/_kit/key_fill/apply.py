#!/usr/bin/env python3
"""Write the answers in the boxes of the assessment keys (Ana, 29 Dec 2026: "Fill the boxes on the paper keys, so a key looks
like a finished student page"). See README.md.

    node lessons/_kit/key_fill/solve.js /tmp/k.json @list.txt        what goes in each box (page.js, fixes.json)
    python3 lessons/_kit/key_fill/apply.py /tmp/k.json               write it in the keys, print what changed
    python3 lessons/_kit/key_fill/apply.py /tmp/k.json --check       exit 1 if a key still has an empty box that can be filled
The changed pages are listed in /tmp/k.json.pages, for answer_boxes.py --pdf. Safe to run again."""
import html as H, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(B))
ROOT = os.path.abspath(os.path.join(B, '..', '..', '..'))
import fix_test_keys as FT

RED = '#c62828'
CH = re.compile(r'<(span|div) (?:[^>]*?\s)?(?:class="(?:[^"]*\s)?(?:ch|pick|lc)(?:\s[^"]*)?"|style="[^"]*border:1px solid #(?:8a939d|7a8794)[^"]*")[^>]*>')
SMALL = {'and', 'the', 'is', 'or', 'a', 'an', 'so', 'answer', 'by', 'in', 'of', 'to'}


def inside(c, pat):
    """the matches of pat inside the cell's pictures"""
    return [(v.start() + m.start(), m) for v in FT.SVG.finditer(c) for m in re.finditer(pat, v.group(0), re.S)]


def tokens(t):
    t = H.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', ' ', t, flags=re.S))).lower().replace('−', '-').replace('’', "'")
    return set(re.findall(r'\d[\d,]*(?:\.\d+)?(?<!,)|[a-z]+|[<>=+×÷-]', t))


def finish(c, r):
    """one question with its answers written in"""
    n = r['n']; sh = inside(c, r'<(rect|circle)\b[^>]*?(?:/>|>\s*</\1>|>.*?</\1>)'); tx = inside(c, r'<text\b[^>]*>.*?</text>'); bs = FT.boxes(c); ch = list(CH.finditer(c))
    got = [len(bs), len(sh), len(ch), len(tx)]
    for k, need in enumerate((r['b'], r.get('m'), r['r'], r.get('w') or r.get('x') or r.get('d'))):
        if need and got[k] != n[k]: raise ValueError(f'{r["q"]}: found {got}, the page has {n}')
    ed = []                                                            # (from, to, new)
    for i, s in r.get('m') or []: at = sh[i][0] + len(sh[i][1].group(0)); ed.append((at, at, s))
    for i in r.get('x') or []: ed.append((tx[i][0], tx[i][0] + len(tx[i][1].group(0)), ''))
    for w in r.get('w') or []:
        s = tx[w[0]][1].group(0); v = H.escape(w[1], quote=False)
        s2 = re.sub(r'>[^<]*</text>$', f'>{v}</text>', s) if len(w) > 2 else s[:-7].rstrip() + f' <tspan fill="{RED}" font-weight="700">{v}</tspan></text>'
        ed.append((tx[w[0]][0], tx[w[0]][0] + len(s), s2))
    vs = [v for v in FT.SVG.finditer(c)]
    for i, s in r.get('d') or []: at = tx[i][0] if i >= 0 else vs[-1 - i].end() - 6; ed.append((at, at, s))      # clock hands, points, shapes
    for i in r['r']:
        m = ch[i]; t = m.group(0)
        if 'pick' in t and 'style=' not in t: t2 = re.sub(r'class="([^"]*)"', r'class="\1 kc"', t)
        else: t2 = re.sub(r'style="([^"]*)"', lambda x: f'style="{x.group(1).rstrip(";")}{FT.RING}"', t) if 'style="' in t else t[:-1] + f' style="{FT.RING.lstrip(";")}">'
        if re.search(r'class="ch\b', t): t2 = t2.replace(FT.RING.lstrip(';'), FT.RING.lstrip(';') + ';margin:-2px calc(2mm - 2px)')      # the ring takes no more room than the border it replaces
        if 'class="' in t2 and ' kc' not in t2: t2 = re.sub(r'class="([^"]*)"', r'class="\1 kc"', t2)
        ed.append((m.start(), m.end(), t2))
    ed.sort(key=lambda e: (-e[0], -e[1]))
    for a, z, s in ed: c = c[:a] + s + c[z:]
    if r['b']:
        v = [None] * n[0]
        for x in r['b']: v[x[0]] = x[1]
        c = FT.fill(c, v)
    # the red line under the question goes when the finished page says all of it
    k = re.search(r'<div class="knote[^"]*">(.*?)</div>', c, re.S)
    if k and (r['b'] or r.get('c') or r['r'] or r.get('kc')) and not r['open'] and not r.get('bopen'):
        said = tokens(' '.join([str(x[1]) for x in r['b'] + r['c'] + (r.get('w') or [])] + [c[ch2.end():FT._end(c, ch2.start(), ch2.group(1))] for ch2 in CH.finditer(c) if ' kc' in ch2.group(0) or 'c62828' in ch2.group(0)]
                                + re.findall(r'data-an="([^"]*)"', c)))
        if tokens(k.group(1)) - SMALL <= said: c = c[:k.start()] + c[k.end():]
    return c


def main(argv):
    K = json.load(open(argv[0])); check = '--check' in argv; pages, cells, bad = [], 0, 0
    for f in sorted(K):
        p = os.path.join(ROOT, f); h = old = open(p, encoding='utf-8').read(); at = FT.cells(h); seen = {}
        ids = [re.match(r'<div data-q="([^"]*)"', h[a:]).group(1) for a, z in at]
        for i in range(len(K[f]) - 1, -1, -1):
            r = K[f][i]
            if not (r['b'] or r.get('m') or r['r'] or r.get('w') or r.get('d')): continue
            j = [k for k, q in enumerate(ids) if q == r['q']]
            if len(j) != 1: print(f, r['q'], 'is on the page', len(j), 'times'); bad += 1; continue
            a, z = at[j[0]]
            try: c = finish(h[a:z], r)
            except ValueError as e: print(f, e); bad += 1; continue
            if c != h[a:z]: h = h[:a] + c + h[z:]; cells += 1; at = FT.cells(h)
        if any(r['r'] for r in K[f]) and 'class="pick' in h and '.pick.kc' not in h: h = h.replace('</head>', FT.PICK_CSS + '</head>', 1)
        if h != old:
            pages.append(f)
            if not check: open(p, 'w', encoding='utf-8').write(h)
    if not check: open(argv[0] + '.pages', 'w').write('\n'.join(pages) + '\n')
    print(f'{cells} questions {"to fill" if check else "filled"} on {len(pages)} keys' + (f', {bad} not done' if bad else ''))
    return 1 if bad or (check and cells) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
