"""Place value headings in the drawings: one color for each place (audit #35, 26 Dec; the list is model_colors.py).

Some drawings had other sets (ones yellow, tenths green, hundredths blue), so a place changed color from slide to slide.

    python3 place_colors.py            lists the pages with a wrong heading color (exit 1 if any)
    python3 place_colors.py --write    gives every heading its place's tint, with the column under it when it has the
                                       same color (then print the PDF of each changed sheet again and run publish.py --write)

A heading is a box with a place name or its letters in it, in a row of two or more. White and gray headings (no color) and
near shades of the right tint are left alone."""
import os
import re
import subprocess
import sys

from jump_heads import AT, ROOT, SKIP, SVG
from model_colors import DEC_TINT, PV_TINT

TINT = {**PV_TINT, **DEC_TINT}
NAME = {'Millions': 'M', 'Thousands': 'Th', 'Hundreds': 'H', 'Tens': 'T', 'Ones': 'O', 'Tenths': 't', 'Hundredths': 'h', 'Thousandths': 'th'}
NAME.update({k: k for k in TINT})
HEAD = re.compile(r'<rect\b([^>]*)>(?:</rect>)?\s*<text\b[^>]*>\s*(' + '|'.join(sorted(NAME, key=len, reverse=True)) + r')\s*</text>')
RECT = re.compile(r'<rect\b[^>]*>')
NEAR = 26
GROUPS = ['O', 'T', 'H', 'Th', 'TTh', 'HTh', 'M']           # the places from the right


def rgb(c):
    c = c.lstrip('#')
    c = ''.join(x * 2 for x in c) if len(c) == 3 else c
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) if re.fullmatch(r'[0-9a-fA-F]{6}', c) else None


CARD = '#fdf3d0'                                             # the challenge problems' charts were drawn with one card color for every heading
WORD = re.compile(r'<text\b([^>]*)>\s*(' + '|'.join(sorted(NAME, key=len, reverse=True)) + r')\s*</text>')


def cards(s):
    """a chart whose headings all have the card color: each heading gets its place's tint"""
    if CARD not in s: return s, 0
    rows = {}
    for m in WORD.finditer(s):
        a = dict(AT.findall(m[1])); x, y = float(a.get('x') or 0), float(a.get('y') or 0)
        for r in RECT.finditer(s):
            b = dict(AT.findall(r[0]))
            if b.get('fill') == CARD and 0 < x - float(b['x']) < float(b['width']) and 0 < y - float(b['y']) < float(b['height']): rows.setdefault(b['y'], []).append((float(b['x']), r[0], NAME[m[2]]))
    n = 0
    for r in rows.values():
        r.sort(); k = [p for *_, p in r]
        if k == ['H', 'T', 'O'] * 2: k = GROUPS[5::-1]
        if len(set(k)) < 2: continue
        for (_, rect, _), p in zip(r, k): s = s.replace(rect, rect.replace(CARD, TINT[p])); n += 1
    return s, n


def fix(s):
    """the svg with the right tints, and how many headings changed"""
    s, n0 = cards(s); rows = {}
    for m in HEAD.finditer(s):
        a = dict(AT.findall(m[1])); f = rgb(a.get('fill', ''))
        if not f or max(f) - min(f) < 14 or min(f) < 120: continue           # no color, or a strong one with white words
        rows.setdefault(a.get('y'), []).append((a, NAME[m[2]], f))
    new = {}
    for y, r in rows.items():
        r = rows[y] = sorted(r, key=lambda h: float(h[0].get('x') or 0))
        # H T O written once for each group of three (thousands, then ones): the first three are hundred, ten and one thousands
        # (two charts side by side have a gap between them)
        near = all(abs(float(a['x']) + float(a.get('width') or 0) - float(b['x'])) < 8 for (a, *_), (b, *_) in zip(r[-6:], r[-5:]))
        if near and [k for _, k, _ in r][-6:] == ['H', 'T', 'O'] * 2:
            rows[y] = r = [(a, k if i < 3 else GROUPS[i], f) if i < len(GROUPS) else (a, k, f)
                           for i, (a, k, f) in reversed(list(enumerate(reversed(r))))]
    for r in rows.values():
        if len({k for _, k, _ in r}) < 2 or len({f for *_, f in r}) < 2: continue      # one color for all of them is no place color
        # the near shades of a row stay, unless another heading of the row is wrong
        bad = [max(abs(p - q) for p, q in zip(f, rgb(TINT[k]))) > NEAR for _, k, f in r]
        if any(bad):
            for a, k, _ in r: new[(a.get('x'), a.get('width'), a['fill'].lower())] = TINT[k]
    n = 0

    def one(m):
        nonlocal n
        a = dict(AT.findall(m[0])); t = new.get((a.get('x'), a.get('width'), a.get('fill', '').lower()))
        if not t or t == a['fill'].lower(): return m[0]
        n += 1
        return m[0].replace('fill="' + a['fill'] + '"', 'fill="' + t + '"')
    s = RECT.sub(one, s) if new else s
    return s, n + n0


def fix_text(t):
    done = 0

    def one(m):
        nonlocal done
        s = m[0]; esc = re.search(r'=(\\*)"', s); esc = esc[1] if esc else ''
        if not esc:
            r, n = fix(s)
        else:
            p, n = fix(s.replace(esc + '"', '"').replace('<\\/', '</'))
            if not n: return s
            r = p.replace('"', esc + '"'); r = r.replace('</', '<\\/') if '<\\/' in s else r
        done += n
        return r if n else s
    return SVG.sub(one, t), done


def _file(f):
    p = os.path.join(ROOT, f)
    with open(p, encoding='utf-8', newline='') as h: t = h.read()
    if '<rect' not in t: return f, 0
    r, n = fix_text(t)
    if n and '--write' in sys.argv:
        with open(p, 'w', encoding='utf-8', newline='') as h: h.write(r)
    return f, n


if __name__ == '__main__':
    from multiprocessing import Pool
    fs = [f for f in subprocess.check_output(['git', 'ls-files', '*.html', '*.json'], cwd=ROOT, text=True).splitlines() if not SKIP.search(f)]
    with Pool() as p: r = [x for x in p.imap(_file, fs, 40) if x[1]]
    for f, n in r: print(f, n)
    print(sum(x[1] for x in r), 'place headings with a color of their own on', len(r), 'pages', file=sys.stderr)
    sys.exit(1 if r and '--write' not in sys.argv else 0)
