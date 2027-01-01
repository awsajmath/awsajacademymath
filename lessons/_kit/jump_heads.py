"""The arrowhead of every number line jump (Tim, 25 Dec: "This arrow looks wrong", G2 Divide by 4, We Do 2).

Many drawings gave every jump one fixed little triangle, whatever the curve did, so the head pointed sideways where the
curve comes down. The right head has its tip on the end of the curve (the tick mark), points the way the curve comes in,
and is the same on both sides.

    python3 jump_heads.py              lists the pages with a wrong head (exit 1 if any)
    python3 jump_heads.py --write      corrects every jump on those pages and lists the changed pages, one per line
                                       (then print the PDF of each page again and run publish.py --write)

head() draws the right head: use it (or svg.arc_head) in every new drawing. check_arrows.fix_svg calls fix() here, so
the lessons are also corrected each time they are built. Only jumps are touched: one curve that starts and ends at about
the same height, with a small filled triangle of its color at the end. Turn arrows, angle marks and black drawings (a
smile, an arrow between two pictures) are left alone.

A number line jump with no head at all gets one (audit #38, 26 Dec: students could not see which way it goes). bare()
finds them: a curve over a horizontal line, with its own "+3" or "−40" in its color over its middle. The head goes on the right end of a + jump and on the left end of a − jump."""
import math
import os
import re
import subprocess
import sys

NUM = re.compile(r'-?\d*\.?\d+(?:e-?\d+)?')
EL = re.compile(r'<(path|polygon)\b([^>]*)>')
AT = re.compile(r'([\w-]+)="([^"]*)"')
CURVE = re.compile(r'^\s*M\s*([-\d.]+)[ ,]+([-\d.]+)\s*Q\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)\s*$')
TURN = 20      # degrees a head may turn away from its curve
THIN = 2.2     # a head less than this many line widths across does not show as an arrow (Tim, 26 Dec)


def way_in(q, L):
    """the direction the curve M x1 y1 Q cx cy x2 y2 comes in over its last L units (a unit vector)."""
    x1, y1, cx, cy, x2, y2 = q
    t = 1.0
    while t > .02:
        t -= .02
        px = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2
        py = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        if math.hypot(x2 - px, y2 - py) >= L: break
    d = math.hypot(x2 - px, y2 - py) or 1
    return (x2 - px) / d, (y2 - py) / d


def head(q, sw=3, tip=None):
    """the 3 corners (tip first) of the head for the jump q = (x1, y1, cx, cy, x2, y2) drawn sw wide."""
    span = abs(q[4] - q[0])
    L = min(max(min(4.2 * sw, 9 + 2.2 * sw), 9), max(span * .45, 5))            # a very short jump gets a smaller head
    ux, uy = way_in(q, L)
    x, y = tip or q[4:]
    bx, by, w = x - ux * L, y - uy * L, L * .5
    return [(x, y), (bx - uy * w, by + ux * w), (bx + uy * w, by - ux * w)]


def points(x1, y1, cx, cy, x2, y2, sw=3):
    """head() as the points of a polygon"""
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in head((x1, y1, cx, cy, x2, y2), sw))


def _corners(tag, a):
    if tag == 'polygon':
        v = [float(n) for n in NUM.findall(a.get('points', ''))]
        p = list(zip(v[::2], v[1::2]))
    else:
        p, x, y, d = [], 0, 0, a.get('d', '')
        if not re.fullmatch(r'\s*M[^A-Za-z]+(?:[Ll][^A-Za-z]+){2}[Zz]\s*', d): return None
        for c, s in re.findall(r'([MLl])([^A-Za-z]+)', d):
            n = [float(k) for k in NUM.findall(s)]
            if len(n) != 2: return None
            x, y = (x + n[0], y + n[1]) if c == 'l' else n
            p.append((x, y))
    return p if len(p) == 3 else None


def _turned(p, q):
    """(degrees the head p is turned from its curve q, how far its tip is off the end, how lopsided it is)"""
    best = None
    for i in range(3):
        t, b, c = p[i], p[i - 1], p[i - 2]
        m = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)
        L = math.hypot(t[0] - m[0], t[1] - m[1]) or 1
        ux, uy = way_in(q, L)
        ang = math.degrees(math.acos(max(-1, min(1, ((t[0] - m[0]) * ux + (t[1] - m[1]) * uy) / L))))
        gap = math.hypot(t[0] - q[4], t[1] - q[5])           # the tip on the end, or the end at the base
        gap = min(gap, math.hypot(m[0] - q[4], m[1] - q[5])) / L
        e, f = math.dist(t, b), math.dist(t, c)
        r = (ang / 90 + gap, ang, gap, abs(e - f) / max(e, f))
        if best is None or r < best: best = r
    return best[1:]


def jumps(s):
    """[(attribute value of the head, its corrected value, degrees turned, wrong?)] for the jumps in one svg string."""
    out, curves = [], []
    for m in EL.finditer(s):
        a = dict(AT.findall(m[2]))
        if m[1] == 'path' and a.get('fill') == 'none':
            c = CURVE.match(a.get('d', ''))
            if c and 'marker-end' not in a:
                q = tuple(float(v) for v in c.groups())
                if abs(q[5] - q[1]) <= .7 * abs(q[4] - q[0]):
                    curves.append((q, a.get('stroke', '').lower(), float(NUM.findall(a.get('stroke-width', '3'))[0])))
            continue
        fill = a.get('fill', '').lower()
        p = fill not in ('', 'none', 'white', '#fff', '#000', '#111', '#222', '#222222') and _corners(m[1], a)
        if not p: continue
        size = max(math.dist(p[0], p[1]), math.dist(p[1], p[2]), math.dist(p[0], p[2]))
        if not 4 < size < 34: continue
        for q, col, sw in reversed(curves):                  # its own curve is drawn just before it
            if col == fill and min(math.dist(c, q[4:]) for c in p) < .75 * size: break
        else:
            continue
        ang, gap, lop = _turned(p, q)
        thin = size > 9 and min(math.dist(p[0], p[1]), math.dist(p[1], p[2]), math.dist(p[0], p[2])) < THIN * sw
        wrong = ang > TURN or gap > .5 or thin
        if not wrong and lop < .1: continue
        n = head(q, sw)
        k = 'points' if m[1] == 'polygon' else 'd'
        new = ' '.join(f'{x:.1f},{y:.1f}' for x, y in n) if k == 'points' else 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in n) + ' Z'
        out.append((a[k], new, ang, wrong))
    return out


LABEL = re.compile(r'<text\b([^>]*)>\s*([+\u2212-])\s?\d[\d,]*\s*</text>')
LINE = re.compile(r'<line\b([^>]*)>')


def bare(s):
    """[(the curve's element, the same with its missing head)] for the labeled number line jumps in one svg string that have no head."""
    if 'Q' not in s: return []
    f = lambda a, k: float(NUM.findall(a.get(k) or '0')[0])
    labs = [(f(a, 'x'), f(a, 'y'), a.get('fill', '').lower(), t) for a, t in ((dict(AT.findall(m[1])), m[2]) for m in LABEL.finditer(s))]
    flat = [(f(a, 'x1'), f(a, 'x2'), f(a, 'y1')) for a in (dict(AT.findall(m[1])) for m in LINE.finditer(s)) if f(a, 'y1') == f(a, 'y2')]
    if not labs or not flat: return []
    els, out = list(EL.finditer(s)), []
    heads = [c for m, a in ((m, dict(AT.findall(m[2]))) for m in els) if a.get('fill', '').lower() not in ('none', '#000', '#111', '#222', '#222222') for c in [_corners(m[1], a)] if c]
    for m in els:
        a = dict(AT.findall(m[2]))
        c = m[1] == 'path' and a.get('fill') == 'none' and 'marker-end' not in a and CURVE.match(a.get('d', ''))
        if not c: continue
        q, col = tuple(float(v) for v in c.groups()), a.get('stroke', '').lower()
        x1, y1, cx, cy, x2, y2 = q
        if abs(y1 - y2) > 2 or cy >= y1 or abs(x2 - x1) < 12: continue
        sign = next((t for x, y, k, t in labs if k == col and abs(x - (x1 + x2) / 2) < 3 and y < y1), None)
        if not sign: continue
        if (x2 > x1) != (sign == '+'): q = (x2, y2, cx, cy, x1, y1)              # adding goes right, taking away goes left
        if not any(min(l) - 2 <= min(x1, x2) and max(l) + 2 >= max(x1, x2) and -2 <= y - y1 <= 24 for *l, y in flat): continue
        if any(min(math.dist(p, q[4:]) for p in h) < 18 for h in heads): continue
        path = m[0] if q[4] == x2 else m[0].replace(a['d'], f'M{c[5]},{c[6]} Q{c[3]},{c[4]} {c[1]},{c[2]}')    # drawn the way it goes
        out.append((m[0], path + f'<polygon points="{points(*q, sw=float(NUM.findall(a.get("stroke-width", "3"))[0]))}" fill="{a["stroke"]}"/>'))
    return out


def fix(s):
    """the svg with the head of every jump in it right."""
    for el, new in bare(s): s = s.replace(el, new, 1)
    for old, new, _, _ in jumps(s): s = s.replace('"' + old + '"', '"' + new + '"')
    return s


SVG = re.compile(r'<svg\b(?:(?!<svg\b|</svg>|<\\/svg>).)*(?:</svg>|<\\/svg>)', re.S)


def fix_text(t):
    """(a page or a data file with its jumps right, how many heads were wrong, how many heads were redrawn). The svgs in
    a data string have \\" for "; only the numbers of a head change, so the rest of the file stays as it was."""
    wrong = done = 0

    def one(m):
        nonlocal wrong, done
        s = m[0]
        if 'Q' not in s: return s
        esc = re.search(r'=(\\*)"', s)
        esc = esc[1] if esc else ''
        for el, new in bare(s.replace(esc + '"', '"') if esc else s):
            el, new = el.replace('"', esc + '"'), new.replace('"', esc + '"')
            s = s.replace(el, new, 1); done += 1; wrong += 1
        for old, new, _, w in jumps(s.replace(esc + '"', '"') if esc else s):
            s = s.replace(esc.join(('', '"')) + old + esc + '"', esc + '"' + new + esc + '"')
            done += 1; wrong += w
        return s
    return SVG.sub(one, t), wrong, done


ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SKIP = re.compile(r'^(handoff|old|preview)/|^lessons/(_kit/handoff|_pp)/|^lessons/[^/]+/mastery\.js$')   # mastery.js: mastery/build.py writes it


def _file(f):
    p = os.path.join(ROOT, f)
    with open(p, encoding='utf-8', newline='') as h: t = h.read()
    if '<svg' not in t: return f, 0, 0
    n, wrong, done = fix_text(t)
    if wrong and '--write' in sys.argv:
        with open(p, 'w', encoding='utf-8', newline='') as h: h.write(n)
    return f, wrong, done


if __name__ == '__main__':
    from multiprocessing import Pool
    fs = [f for f in subprocess.check_output(['git', 'ls-files', '*.html', '*.json'], cwd=ROOT, text=True).splitlines() if not SKIP.search(f)]
    with Pool() as p: r = [x for x in p.imap(_file, fs, 40) if x[1]]
    for f, w, d in r: print(f, w, d)
    print(sum(x[1] for x in r), 'wrong or missing jump arrowheads on', len(r), 'pages', file=sys.stderr)
    sys.exit(1 if r and '--write' not in sys.argv else 0)
