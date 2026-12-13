"""Fit published sheet / Extra Practice pages that run past the page body (job 3, Ana 11 Dec), in place, no re-render.

Two causes were found (PR 47 listed the 4 pages):
  a. sheets: the planner's natural block heights added up to more than the page, so the growing block was set taller
     than the page body (render_sheet_weasy._fill now shares the shortfall; this applies the same to published pages);
  b. Extra Practice: the answer-box fix of 11 Dec (sync_paper_boxes) widened 1-digit boxes to 3 digits, so a big
     answer line wrapped onto a second line and the box ran past the page. On such a page the big answer lines
     (p.ans with a plain mm size) are made smaller in 5% steps, down to 80% at most, until nothing runs past.
Problems, numbers and boxes are unchanged. The page count must not change; for a sheet the sheetMap is re-measured
(reprint_text does that).   python3 lessons/_kit/fit_page_overflow.py lessons/<slug>/sheet.html ...
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reprint_text as RT
from weasyprint.text.fonts import FontConfiguration

PAGE = '<div class="page"'
PBODY = re.compile(r'<div class="pbody[^"]*" style="height:([\d.]+)px')
GROW = re.compile(r'(<div style="height:)([\d.]+)(px" data-bi="\d+" class="blk[^"]*\bgrow\b)')
ANS = re.compile(r'(<p class="ans [^"]*" style="font-size:)([\d.]+)(mm")')


def pages(h):
    at = [m.start() for m in re.finditer(re.escape(PAGE), h)] + [h.rindex('</body>')]
    return [(at[i], at[i + 1]) for i in range(len(at) - 1)]


def edit_page(h, n, fn):
    a, b = pages(h)[n - 1]
    return h[:a] + fn(h[a:b]) + h[b:]


def clamp_blocks(pg):
    m = PBODY.search(pg)
    if not m: return pg
    cap = float(m.group(1)); hs = [float(x[1]) for x in GROW.findall(pg)]
    if not hs or sum(hs) <= cap + 0.5: return pg
    k = cap / sum(hs)
    return GROW.sub(lambda x: f'{x.group(1)}{float(x.group(2)) * k:.3f}{x.group(3)}', pg)


def shrink_ans(f):
    return lambda pg: ANS.sub(lambda x: f'{x.group(1)}{float(x.group(2)) * f:.2f}{x.group(3)}', pg)


def fit(path, fc):
    h0 = open(path, encoding='utf-8').read()
    over = RT.measure(path, fc)['overflow']
    if not over: return 'fits', h0
    h = h0
    for n in over: h = edit_page(h, n, clamp_blocks)
    base = h
    for step in range(5):
        open(path, 'w', encoding='utf-8').write(h)
        left = RT.measure(path, fc)['overflow']
        if not left: return f'fitted (answer lines x{1 - .05 * step:.2f})', h
        h = base
        for n in left: h = edit_page(h, n, shrink_ans(1 - .05 * (step + 1)))
    open(path, 'w', encoding='utf-8').write(h0)
    return 'STILL OVER: left as it was', h0


if __name__ == '__main__':
    fc = FontConfiguration()
    for p in sys.argv[1:]: print(p, fit(p, fc)[0], flush=True)
