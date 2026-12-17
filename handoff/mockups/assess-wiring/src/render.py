"""Render a static HTML mockup to PNG at 2x (192 dpi = deviceScaleFactor 2 for 96 dpi CSS px).
usage: python3 render.py in.html out.png [width_px]
The page is sized to its content: WeasyPrint lays out on a tall page, then the PNG is cropped to the content."""
import sys, subprocess, tempfile, os
from weasyprint import HTML, CSS
src, out = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 1400
doc = HTML(src).render(stylesheets=[CSS(string=f'@page{{size:{w}px 6000px;margin:0}} html{{zoom:1}}')])
# real content height: the bottom of the deepest box on page 1
def leaves(box, b=0):
    kids = getattr(box, 'children', None) or []
    tag = getattr(box, 'element_tag', '')
    if not kids or tag not in ('html', 'body', None, ''):
        try: b = max(b, box.position_y + box.margin_height())
        except Exception: pass
        if tag not in ('html', 'body'): return b
    for c in kids: b = leaves(c, b)
    return b
pg = doc.pages[0]; h = int(leaves(pg._page_box)) + 24
doc2 = HTML(src).render(stylesheets=[CSS(string=f'@page{{size:{w}px {h}px;margin:0}} html{{zoom:1}}')])
with tempfile.TemporaryDirectory() as d:
    pdf = os.path.join(d, 'm.pdf'); doc2.write_pdf(pdf)
    subprocess.run(['pdftoppm', '-r', '192', '-png', '-singlefile', pdf, out[:-4]], check=True)
print(out, w, 'x', h, 'css px', '(', len(doc2.pages), 'page)')
