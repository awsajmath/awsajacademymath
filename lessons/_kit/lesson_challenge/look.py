"""Look at the pictures: python3 look.py <data file without .json> [OUT folder] [only=slug.y,slug.e]   ->  OUT/<file>-1.png, -2.png ...
Each picture stands twice: empty (as the student gets it) and finished (as Show answer leaves it). Prints the problems with no
picture yet, marks that leave the picture, and pictures that are too high."""
import html as H, json, os, re, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [B, os.path.dirname(B)]
import lc_draw as draw


def marks_svg(M):
    """the marks as player/showpic.js draws them, near enough to judge (u = 1)"""
    C = dict(r='#C62828', b='#1565C0', g='#2E7D32', k='#222', o='#EF6C00', y='#F2C300', p='#6A1B9A'); F = dict(r='#D62828', b='#2F6FD1', g='#3F9B3A', y='#F2C300', o='#F28C28', p='#7C4DBC'); o = ''
    for q in M:
        t, a = q[0], q[1:]; g = lambda i, d='r': a[i] if len(a) > i and a[i] else d
        if t in ('ring', 'oval'):
            x, y, w, h = a[:4]; c = C[g(4)]
            o += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(min(w, h) / 3, 18)}"' if t == 'ring' else f'<ellipse cx="{x + w / 2}" cy="{y + h / 2}" rx="{w / 2}" ry="{h / 2}"') + f' fill="none" stroke="{c}" stroke-width="5"/>'
        elif t == 'line': o += f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[2]}" y2="{a[3]}" stroke="{C[g(4)]}" stroke-width="5" stroke-linecap="round"/>'
        elif t == 'arrow':
            import math
            x, y, X, Y = a[:4]; A = math.atan2(Y - y, X - x); o += f'<path d="M{x} {y}L{X} {Y}M{X - 14 * math.cos(A - .5)} {Y - 14 * math.sin(A - .5)}L{X} {Y}L{X - 14 * math.cos(A + .5)} {Y - 14 * math.sin(A + .5)}" fill="none" stroke="{C[g(4)]}" stroke-width="5" stroke-linecap="round"/>'
        elif t == 'x': x, y, w, h = a[:4]; o += f'<path d="M{x} {y}l{w} {h}m0 {-h}l{-w} {h}" stroke="{C["r"]}" stroke-width="5"/>'
        elif t == 'path': o += f'<path d="{a[0]}" fill="none" stroke="{C[g(1)]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        elif t == 'paint': o += f'<path d="{a[0]}" fill="{F[g(1, "y")]}" stroke="#222" stroke-width="2.5" stroke-linejoin="round"/>'
        elif t == 'fill': o += f'<rect x="{a[0]}" y="{a[1]}" width="{a[2]}" height="{a[3]}" fill="{F[g(4, "y")]}" fill-opacity=".6"/>'
        elif t == 'dot': o += f'<circle cx="{a[0]}" cy="{a[1]}" r="9" fill="{C[g(2)]}"/>'
        elif t == 't': o += f'<text x="{a[0]}" y="{a[1]}" font-size="{g(4, 25)}" font-family="Andika, sans-serif" font-weight="700" fill="{C[g(3, "k")]}" text-anchor="middle" dominant-baseline="central" stroke="#fff" stroke-width="6" paint-order="stroke">{H.escape(str(a[2]))}</text>'
        else: raise ValueError(f'mark {t}')
    return o


def main(name, out, only):
    D = json.load(open(f'{B}/data/{name}.json', encoding='utf-8')); P = draw.load(); cells, no, bad = [], [], 0
    for slug, d in D.items():
        for k in 'ye':
            p = d.get(k); key = f'{slug}.{k}'
            if not p or not p.get('draw') or (only and key not in only): continue
            if 'pic' in p['draw'] and key not in P: no.append(key); continue
            if any(x in p['draw'] for x in ('grid', 'dots', 'line', 'axes', 'clock', 'blank')) and key not in P: no.append(key + ' (marks)')
            try:
                svg, M = draw.picture(key, p['draw'], P); vb = list(map(float, re.search(r'viewBox="([^"]*)"', svg)[1].split())); done = svg.replace('</svg>', marks_svg(M) + '</svg>'); done = done.replace('<svg ', '<svg overflow="visible" ', 1)
            except Exception as e: print('ERROR', key, type(e).__name__, e); bad += 1; continue
            if '<svg' in svg[4:]: print('ERROR', key, 'an svg inside the svg: use put()'); bad += 1
            if vb[3] > 460: print('TOO HIGH', key, vb[3]); bad += 1
            for q in M:
                if q[0] in ('ring', 'oval', 'dot', 't', 'line', 'arrow', 'x', 'fill') and not (-6 <= q[1] <= vb[2] + 6 and -40 <= q[2] <= vb[3] + 40): print('OUTSIDE', key, q); bad += 1
            L = ' &nbsp;|&nbsp; '.join(H.escape(x) for x in p.get('lines') or [])
            cells.append(f'<div class="c"><b>{key}</b> {p["mode"]}<div class="p">★★★ {H.escape(p["p"])}</div><div class="r"><div>{svg}</div><div>{done}</div></div><div class="l">{L}</div><div class="a">{H.escape(p["also"])}</div></div>')
    if no: print(len(no), 'with no picture or marks yet:', ', '.join(no))
    os.makedirs(out, exist_ok=True); fs = []
    for i in range(0, len(cells), 8):
        f = f'{out}/{name}-{i // 8 + 1}'; fs.append(f)
        open(f + '.html', 'w').write('<meta charset="utf-8"><style>body{margin:8px;width:1500px;display:grid;grid-template-columns:1fr 1fr;gap:10px;font:14px Andika,Arial}.c{border:1px solid #999;padding:6px}.p{font-size:21px;font-weight:700}.r{display:grid;grid-template-columns:1fr 1fr;gap:14px}.r svg{width:100%}.a{color:#c62828}.l{font-size:17px}</style>' + ''.join(cells[i:i + 8]))
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1520,height:900}});for(const f of " + json.dumps(fs) + "){await p.goto('file://'+f+'.html');await p.screenshot({path:f+'.png',fullPage:true});}await b.close()})()"
    if fs: subprocess.run(['node', '-e', js], check=True)
    for f in fs: os.remove(f + '.html')
    print(len(cells), 'pictures on', len(fs), 'pages;', bad, 'faults'); return bad


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('only=')]; o = next((x[5:].split(',') for x in sys.argv if x.startswith('only=')), None)
    sys.exit(1 if main(a[0], a[1] if len(a) > 1 else '/tmp/look', o) else 0)
