#!/usr/bin/env python3
"""steps.pdf of a lesson in the curriculum hub backup: the pictures hub_steps.js took, 6 to a page, each problem on its own page.

    python3 lessons/_kit/hub_steps.py OUTDIR slug [slug ...]      # needs pymupdf and pillow
"""
import glob, io, os, re, sys
import pymupdf
from PIL import Image

NAME = {'ido': 'I Do', 'wedo': 'We Do'}


def steps(out, s):
    d, doc, by = os.path.join(out, s), pymupdf.open(), {}
    for f in sorted(glob.glob(os.path.join(d, 'steps', '*.png'))):
        by.setdefault(re.sub(r'-\d+\.png$', '', os.path.basename(f)), []).append(f)
    toc = []
    for q in sorted(by, key=lambda q: (q.split('-')[0] != 'ido', int(q.split('-')[1]))):
        kind, n = q.split('-')
        name = f'{NAME[kind]} {int(n) + 1}'
        for at in range(0, len(by[q]), 6):
            pg = doc.new_page(width=842, height=595)
            if not at:
                toc.append([1, name, len(doc)])
            pg.draw_circle((46, 32), 15, color=None, fill=(.12, .43, .82))
            pg.insert_textbox((26, 20, 66, 50), str(int(n) + 1), fontsize=16, fontname='hebo', color=(1, 1, 1), align=1)
            pg.insert_text((70, 38), NAME[kind] + (' - next steps' if at else ''), fontsize=18, fontname='hebo', color=(.12, .29, .53))
            for i, f in enumerate(by[q][at:at + 6]):
                pic = Image.open(f).convert('RGB'); w, h = pic.size
                im = io.BytesIO(); pic.crop((6, int(h * .1), w - 6, h - 6)).quantize(96).save(im, 'PNG')      # without the row of buttons at the top
                x, y = 40 + (i % 2) * 386, 60 + (i // 2) * 176
                r = pymupdf.Rect(x, y, x + 376, y + 170)
                pg.insert_image(r, stream=im.getvalue(), keep_proportion=True)
                pg.draw_rect(r, color=(.84, .8, .74), width=.8)
    doc.set_toc(toc); f = os.path.join(d, 'steps.pdf'); doc.save(f, garbage=3, deflate=True)
    return len(doc), os.path.getsize(f)


if __name__ == '__main__':
    for s in sys.argv[2:]:
        n, z = steps(sys.argv[1], s); print(s, n, 'pages', f'{z / 1e6:.2f} MB')
