#!/usr/bin/env python3
"""The printed papers with a challenge problem, looked at in the PDF itself:
  WIDE    something runs off the right side of the page
  OVER    a picture or box lies on the words of a problem (and does not on the live page)
  CUT     words that the end of their row cuts off (also in the problems next to the new one)
  GRID    squared paper behind words
  WRAP    a line of the challenge problem that breaks onto a second line in print
    python3 papercheck.py [slug ...]              --fix: WRAP and WIDE lines are made smaller until they fit, and printed again"""
import json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pymupdf as F

HERE = os.path.dirname(os.path.abspath(__file__)); LES = os.path.dirname(os.path.dirname(HERE)); ROOT = os.path.dirname(LES)
sys.path[:0] = [HERE, os.path.dirname(HERE)]
LINE = re.compile(r'<p class="(?:ans|frame)[^>]*>[\s\S]*?</p>')


def cell(x, q):
    from fit import end_of
    i = x.rindex('<div', 0, x.index(f'data-q="{q}"')); return i, end_of(x, i)


def covered(doc):
    """words of a problem's text (bold) with a drawing across them"""
    n = set()
    for pi, pg in enumerate(doc):
        W = pg.rect.width; D = [d['rect'] for d in pg.get_drawings() if d['rect'].width > 4 and d['rect'].height > 4 and d['rect'].width < W * .9]
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines', ()):
                for s in l['spans']:
                    t = s['text'].strip(); x = s['bbox']; k = s['size']
                    if 'old' not in s['font'] or len(re.findall('[a-z]', t)) < 6 or not 8 < k < 16: continue
                    r = F.Rect(x[0], x[3] - k * .95, x[2], x[3] - k * .3)
                    if any(d.x0 < r.x1 - 2 and d.x1 > r.x0 + 2 and d.y0 < r.y1 - .8 and d.y1 > r.y0 + .8 and not (d.y0 < r.y0 and d.y1 > r.y1 and d.x0 < r.x0 + 3 and d.x1 > r.x1 - 3) for d in D): n.add((pi + 1, t[:40]))
        # any words with a long line (the edge of a row, squared paper) or other words across them
        E = [(y, d.x0, d.x1) for d in (g['rect'] for g in pg.get_drawings()) if W * .3 < d.width < W * .97 for y in {d.y0, d.y1}]
        S = [(F.Rect(s['bbox'][0], s['bbox'][3] - s['size'] * .95, s['bbox'][2], s['bbox'][3] - s['size'] * .38), s['text'].strip()) for b in pg.get_text('dict')['blocks'] for l in b.get('lines', ()) for s in l['spans'] if s['text'].strip(' _')]
        S.sort(key=lambda e: e[0].y0)
        for i, (r, t) in enumerate(S):
            if len(re.findall('[A-Za-z]', t)) >= 4 and any(r.y0 + 1.5 < y < r.y1 - 1 and a < r.x1 - 3 and c > r.x0 + 3 for y, a, c in E): n.add((pi + 1, 'line over ' + t[:40]))
            for r2, t2 in S[i + 1:]:
                if r2.y0 > r.y1: break
                if min(r.x1, r2.x1) - max(r.x0, r2.x0) > 3 and min(r.y1, r2.y1) - max(r.y0, r2.y0) > 2: n.add((pi + 1, 'words over ' + t[:30] + ' / ' + t2[:30]))
    return n


def cut(doc):
    """words whose bottom part is not on the paper (the row ends in the middle of them), and words with squared paper behind them"""
    n = set()
    for pg in doc:
        px = pg.get_pixmap(matrix=F.Matrix(2, 2), colorspace=F.csRGB); W, H = px.width, px.height; A = np.frombuffer(px.samples, np.uint8).reshape(H, W, 3).astype(np.int16); Z = pg.get_drawings()
        G = [d['rect'] for d in Z if d.get('fill') and d['rect'].width > 60 and d['rect'].height > 30 and all(abs(a - b) < .02 for a, b in zip(d['fill'], (.624, .714, .812)))]
        for d in Z:                                                 # answer boxes without their bottom line
            r = d['rect']; f = d.get('fill')
            if d['type'] == 'f' and f and max(f) < .2 and 12 < r.height < 60 and 12 < r.width < 260 and r.y1 * 2 < H:
                q = A[int(r.y1 * 2) - 5:int(r.y1 * 2) + 3, int(r.x0 * 2) + 8:int(r.x1 * 2) - 8].sum(2)
                if q.size and (q.min(0) < 360).mean() < .5: n.add('CUT a box')
        for b in pg.get_text('rawdict')['blocks']:
            for l in b.get('lines', ()):
                if abs(l['dir'][0]) < .99: continue
                for v in l['spans']:
                    c = v['color']; c = (c >> 16, c >> 8 & 255, c & 255); t = ''.join(h['c'] for h in v['chars']); k = v['size']
                    if k < 7 or min(c) > 200: continue
                    miss = seen = 0
                    for h in v['chars']:
                        if not re.match('[A-Za-z0-9]', h['c']): continue
                        y = h['origin'][1]; x0, x1 = int(h['bbox'][0] * 2), min(W, int(h['bbox'][2] * 2) + 1); seen += 1
                        miss += not (np.abs(A[max(0, int((y - k * .12) * 2)):int(y * 2) + 1, x0:x1] - c).sum(2) < 150).any()
                    if seen and miss * 2 > seen: n.add('CUT ' + t.strip()[:40])
                    x = v['bbox']; r = F.Rect(x[0] + 2, x[3] - k * .9, x[2] - 2, x[3] - k * .35)
                    if seen and any((r & g).get_area() > .5 * r.get_area() > 0 for g in G): n.add('GRID ' + t.strip()[:40])
    return n


def look(job):
    s, f, q = job[:3]; p = os.path.join(LES, s, f); x = open(p, encoding='utf-8').read(); out = []; doc = F.open(p[:-4] + 'pdf'); a, z = cell(x, q)
    if doc.page_count != x.count('<div class="page"'): return ['NOT PRINTED AGAIN']
    pg = doc[x[:a].count('<div class="page"') - 1]; W = pg.rect.width
    if any(d['rect'].x1 > W - 14 and d['rect'].width < W * .6 for d in pg.get_drawings()) or any(w[2] > W - 14 for w in pg.get_text('words')): out.append('WIDE')
    c = covered(doc)
    if c:
        o = subprocess.run(['git', 'show', f'origin/main:lessons/{s}/{f[:-4]}pdf'], capture_output=True, cwd=ROOT).stdout; c0 = {t for _, t in covered(F.open(stream=o, filetype='pdf'))} if o else set(); c = [t for _, t in c if t not in c0]
        if c: out.append('OVER ' + ' | '.join(c))
    c = cut(doc)
    if c:
        o = subprocess.run(['git', 'show', f'origin/main:lessons/{s}/{f[:-4]}pdf'], capture_output=True, cwd=ROOT).stdout; c -= cut(F.open(stream=o, filetype='pdf')) if o else set(); out += sorted(c)
    for b in pg.get_text('dict')['blocks']:                          # the words are there, but something white or squared paper lies on them
        for l in b.get('lines', ()):
            for v in l['spans']:
                if 'old' not in v['font'] or len(re.findall('[a-z]', v['text'])) < 5: continue
                r = F.Rect(v['bbox'][0], v['bbox'][3] - v['size'] * .95, v['bbox'][2], v['bbox'][3] - v['size'] * .3); w = min(60, r.width); px = pg.get_pixmap(clip=F.Rect(r.x0, r.y0, r.x0 + w, r.y1), matrix=F.Matrix(2, 2), colorspace=F.csGRAY).samples
                white = sum(1 for c in px if c < 110) < .05 * len(px) and sum(1 for c in px if c < 235) < .35 * len(px)
                if white: out.append('HIDDEN ' + v['text'][:40])
    words = pg.get_text('words', sort=False); T = [w[4] for w in words]; at = 0
    for m in LINE.findall(x[a:z]):
        if 'sfrac' in m or 'class="fr' in m: continue
        t = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg[\s\S]*?</svg>', ' ', m)).replace('&lt;', '<').replace('&gt;', '>').replace('&nbsp;', ' ').split()
        if len(t) < 2: continue
        k = next((k for k in range(at, len(T)) if T[k:k + len(t)] == t), None)
        if k is None: k = next((k for k in range(len(T)) if T[k:k + len(t)] == t), None)
        if k is None: continue
        at = k + len(t); w = words[k:at]
        if max(v[1] for v in w) - min(v[1] for v in w) > .5 * (w[0][3] - w[0][1]): out.append('WRAP ' + ' '.join(t)); break
    return out


def smaller(job):
    import fit
    from fit import prints
    s, f, q = job[:3]; p = os.path.join(LES, s, f); num = lambda t, k: re.sub(r'([\d.]+)mm', lambda m: f'{float(m[1]) * k:.2f}mm', t)
    was = open(p, encoding='utf-8').read()
    for _ in range(7):
        x = open(p, encoding='utf-8').read(); a, z = cell(x, q); open(p, 'w', encoding='utf-8').write(x[:a] + LINE.sub(lambda m: num(m[0], .94), x[a:z]) + x[z:])
        r = prints((s, f))
        if r: return r
        if not [o for o in look(job) if o[:4] in ('WRAP', 'WIDE')]: return ''
    open(p, 'w', encoding='utf-8').write(was); prints((s, f)); return 'still too wide: left as it was'


def main():
    only = [a for a in sys.argv[1:] if a[0] != '-']; J = [j for j in json.load(open('/mnt/project-files/lesson-challenge/lc_fit.json')) if not only or j[0] in only]
    part = next((a[7:].split('/') for a in sys.argv if a.startswith('--part=')), None)
    if part: J = J[int(part[0])::int(part[1])]
    with ProcessPoolExecutor(3) as ex:
        bad = [(j, r) for j, r in zip(J, ex.map(look, J, chunksize=8)) if r]
        for j, r in bad: print(j[0] + '/' + j[1], j[2], ' ; '.join(r))
        if '--fix' in sys.argv:
            todo = [j for j, r in bad if any(o[:4] in ('WRAP', 'WIDE') for o in r)]
            for j, r in zip(todo, ex.map(smaller, todo)): print('smaller' if not r else 'NOT FIXED ' + r, j[0] + '/' + j[1])
    print(len(J), 'papers,', len(bad), 'to look at')


if __name__ == '__main__': main()
