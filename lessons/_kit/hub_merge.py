#!/usr/bin/env python3
"""The four PDFs of a lesson in the curriculum hub backup, from the pages hub_render.js printed.

    python3 lessons/_kit/hub_merge.py OUTDIR slug [slug ...]      # needs pymupdf

OUTDIR/<slug>/: slides.pdf, guide.pdf, papers.pdf (every student page), keys.pdf (every answer key).
papers.pdf and keys.pdf start with a list of what is on which page, and have the same list as bookmarks.
"""
import glob, os, sys
import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PARTS = [('warmup-core', 'Warm-up'), ('warmup-support', 'Warm-up, support level'), ('sheet', 'Practice sheet'), ('cards', 'No writing cards'),
         ('exit', 'Exit ticket'), ('extra', 'Extra Practice'), ('mastery', 'Mastery Practice'), ('homework-core', 'Homework'),
         ('homework-support', 'Homework, support level')]


def book(out, title, files):
    """Join the PDFs behind a first page that says where each one starts."""
    doc, toc = pymupdf.open(), []
    for name, f in files:
        toc.append([1, name, len(doc) + 2]); doc.insert_pdf(pymupdf.open(f))
    pg = doc.new_page(0, width=595, height=842)
    pg.insert_textbox((50, 45, 545, 120), title, fontsize=18, fontname='hebo', color=(.12, .29, .53))
    pg.insert_text((50, 130), 'Print only the pages you need.', fontsize=12)
    for i, (_, name, p) in enumerate(toc):
        end = toc[i + 1][2] - 1 if i + 1 < len(toc) else len(doc)
        pg.insert_text((50, 165 + 26 * i), name, fontsize=14)
        pg.insert_text((400, 165 + 26 * i), f'page {p}' if p == end else f'pages {p} to {end}', fontsize=14)
    doc.set_toc([[1, 'What is in this file', 1]] + toc)
    doc.save(out, garbage=3, deflate=True)


def lesson(out, s):
    d, src = os.path.join(out, s), os.path.join(ROOT, 'lessons', s)
    p = lambda n: os.path.join(d, 'parts', n + '.pdf')
    sl = pymupdf.open()
    for j in sorted(glob.glob(os.path.join(d, 'parts', 's-*.jpg'))):
        sl.new_page(width=960, height=540).insert_image((0, 0, 960, 540), filename=j)
    sl.save(os.path.join(d, 'slides.pdf'), garbage=3)
    g = pymupdf.open(p('guide')); title = g[0].get_text().split('\n')
    g.save(os.path.join(d, 'guide.pdf'), garbage=3, deflate=True)
    title = next(t for t in title if t.strip() and not t.startswith('Page ')).split(' \u00b7 ')[0]
    own = lambda n: os.path.join(src, n + '.pdf') if n in ('sheet', 'extra', 'cards') else p(n)
    book(os.path.join(d, 'papers.pdf'), title + ' - Student papers', [(t, own(n)) for n, t in PARTS if os.path.exists(own(n))])
    book(os.path.join(d, 'keys.pdf'), title + ' - Answer keys', [(t, p(n + '-key')) for n, t in PARTS if os.path.exists(p(n + '-key'))])
    return {n: os.path.getsize(os.path.join(d, n + '.pdf')) for n in ('slides', 'guide', 'papers', 'keys')}


if __name__ == '__main__':
    for s in sys.argv[2:]:
        z = lesson(sys.argv[1], s); print(s, {k: f'{v / 1e3:.0f} KB' for k, v in z.items()}, f'{sum(z.values()) / 1e6:.2f} MB')
