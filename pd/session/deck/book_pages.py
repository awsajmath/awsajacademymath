#!/usr/bin/env python3
"""The PD book as page pictures for PD mode (pd/session/book-view.html). Run after pd/session/book/book.pdf changes.
Needs PyMuPDF and Pillow. Writes pd/session/book/pages/NN.webp and pages.json."""
import hashlib, io, json, os
import pymupdf
from PIL import Image
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'book')
OUT = os.path.join(B, 'pages')
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
raw = open(os.path.join(B, 'book.pdf'), 'rb').read()
doc = pymupdf.open(stream=raw, filetype='pdf')
for i, p in enumerate(doc, 1):
    px = p.get_pixmap(matrix=pymupdf.Matrix(1500 / p.rect.width, 1500 / p.rect.width))
    Image.open(io.BytesIO(px.tobytes('png'))).convert('RGB').save(os.path.join(OUT, f'{i:02d}.webp'), quality=78, method=4)
# the links of each page: [left, top, width, height in % of the page, a page number or an address]; the numbers at the foot also give the bar of book-view.html
def links(p):
    W, H = p.rect.width, p.rect.height; o = []
    for l in p.get_links():
        to = l.get('uri') or l.get('page', -1) + 1
        if to: r = l['from']; o.append([round(r.x0 / W * 100, 2), round(r.y0 / H * 100, 2), round(r.width / W * 100, 2), round(r.height / H * 100, 2), to])
    return o
nums, seen = [], set()
for l in sorted(doc[1].get_links(), key=lambda l: l['from'].x0):
    if not l.get('uri') and l['from'].y0 > doc[1].rect.height * .9 and l['page'] not in seen: seen.add(l['page']); nums.append([doc[1].get_textbox(l['from']).strip(), l['page'] + 1])
json.dump({'pages': len(doc), 'links': [links(p) for p in doc], 'nums': nums, 'v': hashlib.md5(raw).hexdigest()[:8]}, open(os.path.join(OUT, 'pages.json'), 'w'))
print(len(doc), 'pages,', sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) // 1024, 'KB')
