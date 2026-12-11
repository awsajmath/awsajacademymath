#!/usr/bin/env python3
"""Make the paper (sheet.html / extra.html) boxes match the fixed slide boxes (Ana, 11 Dec: "the slide and the PDF
problem are the same"). For every slide whose boxes changed since BASE (git), the paper cell with the same prompt and
the same OLD box values gets the NEW values. Prints each change.  python3 -I lessons/_kit/sync_paper_boxes.py BASE"""
import contextlib, io, html, os, re, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(B, '..')); ROOT = os.path.dirname(SITE)
sys.path.insert(0, B)
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import render_sheet2 as R2
import check_answer_boxes as C
GR = {'pk': 'PK4', 'k': 'Kindergarten', 'g1': 'Grade 1', 'g2': 'Grade 2', 'g3': 'Grade 3', 'g4': 'Grade 4', 'g5': 'Grade 5'}
PBOX = re.compile(r'<span class="box dstrip" data-an="([^"]*)" data-nd="\d+" style="height:([\d.]+)mm;width:[\d.]+mm;--dsq:([\d.]+)mm">(?:<span class="d[^"]*"[^>]*>(?:<span class="kd">[^<]*</span>|[^<]*)</span>)*</span>')


def norm(t):
    return re.sub(r'[^a-z0-9]', '', C.clean(t).lower().replace('★', ''))


def slides(src):
    out = []
    for m in re.finditer(r'<section data-sec="([^"]*)">(.*?)</section>', src, re.S):
        b = m.group(2)
        p = re.search(r'<div class="prompt">(.*?)</div>', b, re.S)
        if p:
            out.append((norm(p.group(1)), C.JBOX.findall(b)))
            continue
        for c in re.split(r'(?=<div class="ecell)', b)[1:]:      # exit tickets: one unit per cell
            t = re.search(r'<div class="etxt">(.*?)</div>', c, re.S)
            out.append((norm(t.group(1)) if t else '', C.JBOX.findall(c)))
    return out


def main(base):
    changed = subprocess.run(['git', 'diff', '--name-only', base, '--', 'lessons/*/index.html'], cwd=ROOT,
                             capture_output=True, text=True).stdout.split()
    n = 0
    for f in changed:
        slug = f.split('/')[1]
        old = slides(subprocess.run(['git', 'show', f'{base}:{f}'], cwd=ROOT, capture_output=True, text=True).stdout)
        new = slides(open(os.path.join(ROOT, f), encoding='utf-8').read())
        pairs = [(o[0], o[1], nw[1]) for o, nw in zip(old, new) if o[1] != nw[1] and o[0] and len(o[1]) == len(nw[1])]
        grade = GR.get(slug.split('-')[0], 'Grade 3')
        for paper in ('sheet.html', 'extra.html'):
            pp = os.path.join(SITE, slug, paper)
            if not os.path.exists(pp):
                continue
            s = open(pp, encoding='utf-8').read()
            cells = list(re.finditer(r'<div data-q="[^"]*" class="cell.*?(?=<div data-q=|<div class="pfoot")', s, re.S))
            edits = []
            for cm in cells:
                c = cm.group(0)
                pr = re.search(r'<span class="prompt">(.*?)</span>', c, re.S)
                if not pr:
                    continue
                for ptxt, ov, nv in pairs:
                    if norm(pr.group(1)) != ptxt:
                        continue
                    boxes = list(PBOX.finditer(c))
                    if [b.group(1) for b in boxes] != ov:
                        continue
                    for b, o, v in zip(boxes, ov, nv):
                        if o != v:
                            S = float(b.group(3)); k = S / R2.strip_sq(grade, 1)
                            key = 'class="kd"' in b.group(0)
                            nb = R2.digit_strip(v, grade, k=k, key=key)
                            edits.append((cm.start() + b.start(), cm.start() + b.end(), nb))
                            print(f'{slug}/{paper}: {o} -> {v}'); n += 1
            for a, z, nb in sorted(edits, reverse=True):
                s = s[:a] + nb + s[z:]
            if edits:
                open(pp, 'w', encoding='utf-8').write(s)
    print(n, 'paper boxes changed')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'origin/main')
