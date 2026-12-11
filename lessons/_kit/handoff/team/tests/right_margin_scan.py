"""Ink past the right margin of printed student pages (S3, 10 Dec: cards running past the right margin).
    git ls-files 'lessons/*/extra.pdf' > /tmp/list.txt
    python3 right_margin_scan.py REPO_ROOT /tmp/list.txt out.json
A4 portrait pages (sheet.pdf, extra.pdf): the content box ends 11 mm from the right edge. Any dark pixel more than
1 mm past it, above the footer band (the page-number circle sits there), counts. Needs pdftoppm and Pillow.
10 Dec: extra.pdf 16 pages before, 0 after; sheet.pdf 15 (fixed by render_sheet2 _lch_fit on their next print).
S15, 10 Dec: sheet.pdf 16 pages in 14 files before, 4 pages in 2 files after (g2-turns-and-angles and
g2-read-and-write-numbers-to-1000-...: a re-print would move problems, left for S14); cards.pdf 37 files (59 pages)
before, 0 after (nopencil_cards _word_fit). cards.pdf has its own layout (nopencil_cards): read its hits by eye."""
import json, os, subprocess, sys, tempfile, glob
from PIL import Image
root, lst, out = sys.argv[1:4]
DPI = 60
res = []
for rel in open(lst).read().split():
    pdf = os.path.join(root, rel)
    if not os.path.exists(pdf): continue
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['pdftoppm', '-r', str(DPI), '-gray', '-png', pdf, os.path.join(td, 'p')], check=True)
        hits = []
        for f in sorted(glob.glob(os.path.join(td, 'p-*.png'))):
            im = Image.open(f).convert("L"); W, H = im.size; px = im.load()
            mm = W / 210.0
            x0 = int((210 - 11 + 1) * mm); y1 = int(H - 20 * mm)   # 1 mm past the content edge; above the footer
            worst = 0
            for x in range(x0, W):
                if any(px[x, y] < 160 for y in range(int(8 * mm), y1)): worst = x
            if worst: hits.append({'page': int(f.rsplit('-', 1)[1][:-4]), 'mm_past': round(worst / mm - 199, 1)})
        res.append({'pdf': rel, 'hits': hits})
json.dump(res, open(out, 'w'))
n = [r for r in res if r['hits']]
print('pdfs', len(res), 'with ink past the right margin', len(n), 'pages', sum(len(r['hits']) for r in n))
for r in n: print(r['pdf'], r['hits'])
