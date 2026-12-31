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
json.dump({'pages': len(doc), 'v': hashlib.md5(raw).hexdigest()[:8]}, open(os.path.join(OUT, 'pages.json'), 'w'))
print(len(doc), 'pages,', sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) // 1024, 'KB')
