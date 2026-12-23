"""Hands print with the right number of fingers (final audit, 23 Dec).

WeasyPrint leaves out transform="rotate(...)" on the shapes INSIDE a <clipPath>, so on paper the skin color of each
finger was cut to the wrong place: 3 fingers looked like 5, while the screen was right. It also leaves a hole where two
clip shapes drawn opposite ways round overlap. Both are now worked into the clip shape's own points, so the browser and the printer draw the same hand.

    python3 lessons/_kit/hands_clip.py [--check]      fixes hands_data.json and every page that holds a hand
Run it after hands_build.js. It prints each page it changed: print those again (reprint_text.py, fix_test_keys.reprint).
"""
import base64, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLIP = re.compile(r'<clipPath\b.*?</clipPath>', re.S)
PATH = re.compile(r'<path d=(\\?")([^"\\]+)\\?"(?: transform=\\?"rotate\(([-\d.]+) ([-\d.]+) ([-\d.]+)\)\\?")?\s*/>')
B64 = re.compile(r'(data:image/svg\+xml;base64,)([A-Za-z0-9+/=]+)')
NARG = {'M': 2, 'L': 2, 'C': 6, 'Q': 4, 'A': 7, 'Z': 0}


def segs(d, a=0, cx=0, cy=0):
    """[[command, numbers]] of a path in capitals (absolute), turned a degrees about cx, cy"""
    r = math.radians(a); co, si = math.cos(r), math.sin(r)
    pt = lambda x, y: (cx + (x - cx) * co - (y - cy) * si, cy + (x - cx) * si + (y - cy) * co)
    out = []
    for c, args in re.findall(r'([A-Za-z])([^A-Za-z]*)', d):
        n = NARG[c]; v = [float(x) for x in re.findall(r'-?(?:\d+\.?\d*|\.\d+)', args)]      # KeyError: a command not handled
        if not n: out.append([c, []]); continue
        assert v and len(v) % n == 0, (c, args)
        for i in range(0, len(v), n):
            w = v[i:i + n]
            out.append([c, [w[0], w[1], w[2] + a, w[3], w[4], *pt(w[5], w[6])] if c == 'A' else [z for j in range(0, n, 2) for z in pt(w[j], w[j + 1])]])
    return out


def clockwise(S):
    """the same closed shape, always drawn the same way round: two shapes drawn opposite ways left a hole where they overlap"""
    P = [tuple(s[1][-2:]) for s in S if s[1]]
    if sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1])) >= 0: return S
    assert [s[0] for s in S].count('M') == 1, S
    out, D = [['M', list(P[-1])]], [s for s in S if s[1]]
    for i in range(len(D) - 1, 0, -1):
        c, w = D[i]; to = list(P[i - 1])
        out.append([c, {'L': lambda: to, 'Q': lambda: w[:2] + to, 'C': lambda: w[2:4] + w[:2] + to, 'A': lambda: w[:4] + [1 - w[4]] + to}[c]()])
    return out + [['Z', []]]


def write(S):
    f = lambda x: f'{x:.2f}'.rstrip('0').rstrip('.')
    return ''.join(c + ' '.join(f(x) for x in w) for c, w in S)


def bake(s):
    """the svg text (plain or inside a JSON string) with every clip shape turned in place and drawn the same way round"""
    def one(p):
        S = segs(p[2], *(float(x) for x in (p[3], p[4], p[5]))) if p[3] else segs(p[2])
        T = clockwise(S)
        return p[0] if not p[3] and T is S else f'<path d={p[1]}{write(T)}{p[1]}/>'
    return CLIP.sub(lambda m: PATH.sub(one, m[0]) if m[0].count('<path') > 1 else m[0], s)


def bake_page(t):
    def b(m):
        try: s = base64.b64decode(m[2]).decode('utf-8')
        except ValueError: return m[0]
        n = bake(s); return m[0] if n == s else m[1] + base64.b64encode(n.encode('utf-8')).decode()
    return bake(B64.sub(b, t))


def main(write=True):
    done = []
    for top in ('lessons',):
        for r, ds, fs in os.walk(os.path.join(ROOT, top)):
            ds[:] = [d for d in ds if d not in ('bundles', 'node_modules', '.git')]
            for f in fs:
                if not f.endswith(('.html', '.json')): continue
                p = os.path.join(r, f); t = open(p, encoding='utf-8', newline='').read()
                if 'svg' not in t: continue
                n = bake_page(t)
                if n != t:
                    done.append(os.path.relpath(p, ROOT)); print(done[-1], flush=True)
                    if write: open(p, 'w', encoding='utf-8', newline='').write(n)
    return done


if __name__ == '__main__':
    d = main('--check' not in sys.argv); print(len(d), 'pages', 'to fix' if '--check' in sys.argv else 'fixed', file=sys.stderr)
    sys.exit(1 if d and '--check' in sys.argv else 0)
