#!/usr/bin/env python3
"""Write the PDFs of a STAGED copy of the site tighter (Tim, 1 Jan 2027: GitHub Pages' 1 GB limit; about 60 MB less).

  python3 lessons/_kit/tighten_pdfs.py DIR      rewrites DIR/**/*.pdf in place

Only how a PDF is stored changes: unused and double parts go, the rest is packed better. Pictures, fonts and words stay as they
are, so a page looks and prints the same. Every new file is read again: another number of pages, other words or other links, or a
file that is not smaller, and the old one stays. publish.py --stage DIR --compress runs this. Needs PyMuPDF (pip install
pymupdf); without it the PDFs stay as they are. Never run it on the repo."""
import os, sys
from concurrent.futures import ProcessPoolExecutor


def read(d):
    return [(p.rect, p.get_text(), len(p.get_links()), len(p.get_images())) for p in d], len(d.get_toc())


def tight(p):
    """(the tighter PDF or None, its old size, what went wrong)"""
    import pymupdf
    pymupdf.TOOLS.mupdf_display_errors(False)
    n = os.path.getsize(p)
    try:
        with pymupdf.open(p) as d:
            if d.needs_pass or d.is_repaired:
                return None, n, ''
            b = d.tobytes(garbage=4, deflate=True, deflate_images=True, deflate_fonts=True, use_objstms=1)
            if len(b) >= n:
                return None, n, ''
            with pymupdf.open('pdf', b) as e:
                if read(d) != read(e):
                    return None, n, 'reads differently when tighter'
        return b, n, ''
    except Exception as e:
        return None, n, str(e)[:100]


def one(p, write=True):
    b, n, why = tight(p)
    if b is None:
        return n, n, why and f'{p}: {why}'
    if write:
        open(p, 'wb').write(b)
    return n, len(b), ''


def size_only(p):
    return one(p, write=False)


def have():
    try:
        import pymupdf  # noqa: F401
        return True
    except ImportError:
        return False


def saving(paths):
    """How much smaller (bytes, negative) these PDFs get; None without PyMuPDF. Writes nothing."""
    if not have():
        return None
    with ProcessPoolExecutor() as ex:
        return sum(r[1] - r[0] for r in ex.map(size_only, paths, chunksize=16))


def tighten_dir(dest):
    if not have():
        return print('PDFs left as they are: PyMuPDF is not on this computer (pip install pymupdf)')
    ps = sorted(os.path.join(d, f) for d, _, fs in os.walk(dest) for f in fs if f.endswith('.pdf'))
    with ProcessPoolExecutor() as ex:
        r = list(ex.map(one, ps, chunksize=16))
    for x in r:
        if x[2]:
            print('left as it is:', x[2])
    a, b = sum(x[0] for x in r), sum(x[1] for x in r)
    print(f'{sum(x[1] < x[0] for x in r)} of {len(r)} PDFs written tighter: {a / 1e6:.1f} MB to {b / 1e6:.1f} MB (freed {(a - b) / 1e6:.1f} MB)')


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) == 2 else sys.exit(__doc__)
    if os.path.exists(os.path.join(d, '.git')):
        sys.exit('Refusing: that folder is a git checkout. Run this on a staged copy (publish.py --stage DIR).')
    tighten_dir(d)
