"""Decision 2 helper: a paper cut-out of one question WITHOUT a browser.
Renders the real student paper page with WeasyPrint (the same engine that made its PDF), finds the question's own
cell in the layout, and crops the page picture to it, the way lessons/_kit/paper_cutouts.js does with Playwright
(then at most 1100 px wide, 256 colors, as paper_cutouts.py shrink()). Circled numbers are set to 7 mm (Tim's pick).
Mockup only: writes nothing into lessons/."""
import os, subprocess, tempfile
from weasyprint import HTML, CSS
from PIL import Image

NUM7 = '.qh > .num, .cband > .num { width: 7mm !important; height: 7mm !important; line-height: 7mm !important; font-size: 12pt !important; }'

def find(box, q, hit):
    el = getattr(box, 'element', None)
    if el is not None and el.get('data-q') == q and 'cell' in (el.get('class') or ''):
        hit.append(box)
    for c in getattr(box, 'children', None) or []:
        find(c, q, hit)

def cut(paper_html, data_q, out_png, dpi=220, page=None):
    doc = HTML(paper_html).render(stylesheets=[CSS(string=NUM7)])
    for i, pg in enumerate(doc.pages):
        hit = []; find(pg._page_box, data_q, hit)
        if hit and (page is None or page == i): break
    else:
        raise SystemExit(f'{data_q} not found in {paper_html}')
    b = hit[0]; x, y, w, h = b.border_box_x(), b.border_box_y(), b.border_width(), b.border_height()
    with tempfile.TemporaryDirectory() as d:
        pdf = os.path.join(d, 'p.pdf'); doc.write_pdf(pdf)
        subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(i + 1), '-l', str(i + 1), '-png', '-singlefile', pdf, os.path.join(d, 'pg')], check=True)
        im = Image.open(os.path.join(d, 'pg.png')).convert('RGB')
    k = dpi / 96
    im = im.crop((round(x * k), round(y * k), round((x + w) * k), round((y + h) * k)))
    if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out_png, optimize=True)
    return im.size
