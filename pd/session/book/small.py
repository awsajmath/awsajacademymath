#!/usr/bin/env python3
"""book.pdf -> book-small.pdf: the same 36 pages with lighter pictures, for the page where teachers type in the book (the download writes on it). render.js runs this."""
import os, pymupdf
H = os.path.dirname(os.path.abspath(__file__))
d = pymupdf.open(os.path.join(H, 'book.pdf')); d.rewrite_images(dpi_threshold=170, dpi_target=130, quality=70)
d.save(os.path.join(H, 'book-small.pdf'), garbage=4, deflate=True, use_objstms=1); print('book-small.pdf', len(d), 'pages', os.path.getsize(os.path.join(H, 'book-small.pdf')) // 1024, 'KB')
