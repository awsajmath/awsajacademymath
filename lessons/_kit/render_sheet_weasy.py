"""Student sheet PDF without Chrome: WeasyPrint does the layout and the printing.

    python3 render_sheet_weasy.py OUT_DIR [LESSON_ID ...]     # writes <id>.pdf and <id>.json
    build_pdf(L, pdf_path) -> {map, pages, youdoPage, level, overflow}   (same report as print_sheet.js)

It takes the page from render_sheet2.build_html(L) (blocks, CSS) and does in Python what PAGINATE_JS does in Chrome:
  1. measure every block 188 mm wide as WeasyPrint lays it out (level 0; page 1 with t1, t2, t3 only while it is
     too tall; levels 1 and 2 only when level 0 needs more than 4 pages),
  2. pack the blocks onto A4 pages exactly as pack() does (fewest pages, at most 6 practice problems a page,
     data-newpage blocks start a page, page 1 tightened with t1 / t2 / t3 when too tall),
  3. lay out the real pages with .pbody.fill: each .blk.grow gets its height plus an equal share of the room left
     (Chrome's flex column, worked out here), so the problems stretch to fill each page,
  4. grow each picture in .cell .vis / .remember .vis to fill its box (keeping its shape), lay out again,
  5. print the PDF and report where every [data-q] problem sits on its page (for the lesson player's guide).
Nothing in render_sheet2.py changes: the CSS and blocks are read from build_html each time. Where WeasyPrint lays
out differently from Chrome, this file adds CSS (EXTRA_CSS, _row_css), rewrites the HTML (_chrome_borders,
_paint_order) or adjusts WeasyPrint while a sheet is laid out (_patched): see the notes there.
"""
import os, re, sys, json, time, contextlib
from urllib.parse import urlparse, unquote
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_sheet2 as R2
import page_numbers as PN
from weasyprint import HTML
from weasyprint.text.fonts import FontConfiguration

PX_PER_MM = 96 / 25.4


# WeasyPrint keeps the given height of a flex container even when its min-height is larger (Chrome, like the CSS spec,
# uses the min-height: e.g. ".checkrow .cell .vis { height: 24mm }" with the part-whole ":has(svg[data-write])" min-height).
# Clamp it. (Both changes apply only while this file lays out a sheet.)
from weasyprint.layout import block as _wblock, inline as _winline, flex as _wflex
from weasyprint.text import line_break as _wlb
_FLEX_LAYOUT = _wflex.flex_layout
_FIRST_LINE_METRICS = _wlb.first_line_metrics


def _first_line_metrics_chrome(*args, **kw):
    """line-height: normal as Chrome has it: the font's ascent and descent are each rounded to whole pixels
    (Andika 10.5pt: 17 + 5 = 22 px, where WeasyPrint keeps 22.56 px). Over a sheet that adds up to millimetres."""
    layout, length, resume_at, width, height, baseline = _FIRST_LINE_METRICS(*args, **kw)
    style = args[5] if len(args) > 5 else kw.get('style')
    if style is not None and style['line_height'] == 'normal' and height:
        asc = round(baseline); height = asc + round(height - baseline); baseline = asc
    return layout, length, resume_at, width, height, baseline


def _flex_layout_min_height(context, box, *args, **kw):
    try:
        h, mn, mx = getattr(box, 'height', None), getattr(box, 'min_height', 0), getattr(box, 'max_height', None)
        if isinstance(h, (int, float)) and isinstance(mn, (int, float)):
            if isinstance(mx, (int, float)): h = min(h, mx)
            box.height = max(h, mn)
    except Exception:                         # never let the clamp itself stop a sheet (seen once: a None height)
        pass
    return _FLEX_LAYOUT(context, box, *args, **kw)


@contextlib.contextmanager
def _patched():
    mods = (_wblock, _winline, _wflex)
    for m in mods: m.flex_layout = _flex_layout_min_height
    _wlb.first_line_metrics = _first_line_metrics_chrome
    try: yield
    finally:
        for m in mods: m.flex_layout = _FLEX_LAYOUT
        _wlb.first_line_metrics = _FIRST_LINE_METRICS


def _render(html, fc):
    with _patched():
        return HTML(string=html, base_url=B).render(font_config=fc)

# WeasyPrint-only additions (the sheet CSS itself stays in render_sheet2.py)
EXTRA_CSS = """
.exlv { display: flex; flex-direction: column; } .exlv > .blk { flex: 1 1 auto; }
@page { size: A4; margin: 0; }
@page tall { size: 210mm 6000mm; margin: 0; }
.mwrap { page: tall; break-after: page; }
.mwrap > .pbody { width: 188mm; display: block; }
.pbody > .blk:not(.grow) { display: flow-root; }
/* the page and its body are plain blocks here: build_pdf works out each block's height itself (as Chrome's flex
   column would), which keeps WeasyPrint from laying the nested flex boxes out again and again */
.page { display: block; break-inside: avoid; }
.page > .pbody { display: block; overflow: visible; position: absolute; left: 11mm; right: 11mm; }
.page > .pfoot { position: absolute; left: 11mm; right: 11mm; bottom: 7mm; }
/* (absolute: WeasyPrint then never moves the footer or an overflowing body onto a page of its own; Chrome clips them) */
.phead { display: flow-root; }
.gridpad { background-repeat: repeat; }
/* WeasyPrint works out min-height: auto of an item in a flex column at the item's max-content width; for a flex row
   of growing items (the ★ / ★★ heads) that makes each head wrap and doubles its height. Chrome uses the real width. */
.whead { min-height: 0; }
/* the pages are planned here, so a break rule left in the sheet CSS (".p1 { page-break-after: always }" from the
   older sheet style) must not split a page: in WeasyPrint it would push the rest of the page onto a new sheet. */
.blk, .blk * { break-before: auto !important; break-after: auto !important; break-inside: auto !important; }
"""


def _decl(css, sel, prop, default):
    """Value of prop in the last rule for exactly this selector (render_sheet2's CSS), or default."""
    vals = re.findall(r'(?:^|[}\s])' + re.escape(sel) + r'\s*\{[^}]*?\b' + re.escape(prop) + r'\s*:\s*([^;}]+)', css)
    return vals[-1].strip() if vals else default


def _row_css(css):
    """WeasyPrint lays out the inside of a flex column that is itself an item of a flex row at the row's full width
    (so wrapped text gets the height of one line). Problem cells (.row > .cell, flex 1 1 0) and the picture and
    work sides of a wide problem (.pw) get the definite width that flex gives them in Chrome, which avoids that."""
    gap = _decl(css, '.row', 'gap', '3mm').split()[-1]
    out = '.row > *:only-child { width: 100%; }\n'
    for n in (2, 3, 4):
        out += (f'.row > *:first-child:nth-last-child({n}), .row > *:first-child:nth-last-child({n}) ~ * '
                f'{{ width: calc((100% - {n - 1} * {gap}) / {n}); }}\n')
    pgap = _decl(css, '.pw', 'gap', '4mm').split()[-1]
    gv = float(_decl(css, '.pw > .vis', 'flex', '1.3 1 0').split()[0])
    gw = float(_decl(css, '.pw > .pwork', 'flex', '1 1 0').split()[0])
    out += (f'.pw > .vis {{ width: calc((100% - {pgap}) * {gv / (gv + gw):.5f}); }} '
            f'.pw > .pwork {{ width: calc((100% - {pgap}) * {gw / (gv + gw):.5f}); }}\n')
    return out


# ---------------------------------------------------------------- reading build_html
def _between(s, start, end):
    i = s.index(start) + len(start)
    return s[i:s.index(end, i)]


def _top_divs(s):
    """Split a string of sibling <div>...</div> elements (balanced) into a list."""
    out, depth, start = [], 0, None
    for m in re.finditer(r'<div\b[^>]*>|</div\s*>', s):
        if m.group().startswith('<div'):
            if depth == 0: start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0: out.append(s[start:m.end()])
    return out


BORDER_RE = re.compile(r'(\bborder(?:-(?:top|right|bottom|left))?(?:-width)?\s*:)([^;}"]*)')
LEN_RE = re.compile(r'(?<![\w.#-])(\d*\.?\d+)(px|mm)\b')


def _chrome_borders(s):
    """Chrome draws border widths in whole pixels (1.5px -> 1px, 2.5px -> 2px, 0.3mm -> 1px); WeasyPrint keeps them as
    given, which makes every bordered box a little taller. Snap them the same way in CSS and style attributes."""
    def snap(m):
        px = float(m.group(1)) * (PX_PER_MM if m.group(2) == 'mm' else 1)
        return f'{1 if 0 < px < 1 else int(px + 1e-6)}px'
    return BORDER_RE.sub(lambda m: m.group(1) + LEN_RE.sub(snap, m.group(2)), s)


PAINT_ORDER_RE = re.compile(r'<text\b([^>]*?)\s*(?:paint-order="stroke(?: fill)?(?: markers)?"|style="paint-order:\s*stroke[^"]*")([^>]*)>(.*?)</text>', re.S)


PAINT_ORDER_G_RE = re.compile(r'<g\b([^>]*?)\s*paint-order="stroke(?: fill)?(?: markers)?"([^>]*)>((?:(?!<g\b|</g>).)*)</g>', re.S)


def _paint_order(s):
    """WeasyPrint ignores paint-order, so a label drawn with a white outline under it (paint-order="stroke") gets its
    letters painted over by the outline. Draw it as two texts: the outline first, then the letters without a stroke."""
    def two(m):
        attrs = m.group(1) + m.group(2)
        plain = re.sub(r'\s(?:stroke|stroke-width|stroke-linejoin|stroke-linecap|stroke-opacity)="[^"]*"', '', attrs)
        return f'<text{attrs}>{m.group(3)}</text><text{plain}>{m.group(3)}</text>'
    def two_g(m):                                   # a group of labels with the outline on the group (protractor numbers,
        attrs = m.group(1) + m.group(2)             # defs/_yb56.py: they printed as white blobs, audit 13 Dec)
        plain = re.sub(r'\s(?:stroke|stroke-width|stroke-linejoin|stroke-linecap|stroke-opacity)="[^"]*"', '', attrs)
        return f'<g{attrs}>{m.group(3)}</g><g{plain}>{m.group(3)}</g>'
    s = PAINT_ORDER_G_RE.sub(two_g, s)
    return PAINT_ORDER_RE.sub(two, s)


def _parts(L, **kw):
    h = _paint_order(_chrome_borders(R2.build_html(L, **kw)))
    css = _between(h, '<style>', '</style>')
    bc = re.search(r'<body class="([^"]*)"', h)                  # the grade class (body.g1 ...): the sizes by grade hang on it
    css = f'/*bodyclass:{bc.group(1) if bc else ""}*/' + css
    # body[data-level] -> div[data-level] (same specificity), so one layout can hold every level
    css = css.replace('body[data-level=', 'div[data-level=')
    css = re.sub(r'body\.([\w-]+)\[data-level', r'body.\1 div[data-level', css)
    css += _row_css(css)
    head = _between(h, '<template id="headTpl">', '</template>')
    foot = _between(h, '<template id="footTpl">', '</template>')
    pool = h[h.index('<div id="pool">') + len('<div id="pool">'):h.rindex('</div><script>')]
    blocks = _top_divs(pool)
    k = [0]
    def tag(m):                                     # every picture gets an id, so its size can be set later
        k[0] += 1; return f'{m.group(1)} data-wp="{k[0]}"'
    blocks = [re.sub(r'(<(?:svg|img))\b', tag, b) for b in blocks]
    # the exit ticket is half a page: it is laid out with the compact (level 2) sizes, then grows into its half
    blocks = [f'<div class="exlv" data-level="2">{b}</div>' if 'class="blk exitblk' in b[:200] else b for b in blocks]
    blocks = [b.replace('<div ', f'<div data-bi="{i}" ', 1) for i, b in enumerate(blocks)]
    return css, head, foot, blocks


def _add_class(block, cls):
    if not cls: return block
    return re.sub(r'class="blk ', f'class="blk {cls} ', block, count=1)


def _doc(css, body):
    bc = re.match(r'/\*bodyclass:([^*]*)\*/', css)
    cls = f' class="{bc.group(1)}"' if bc and bc.group(1) else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}{EXTRA_CSS}</style></head><body{cls}>{body}</body></html>'


_DATE = re.compile(r'<div>(Date:.*?</div>)(</div>)', re.S)       # the Date, the last item of the Name / Date line


def _page(head, foot, inner, pn='', fill=False, kid=False):
    """kid: a student page (sheet, Extra Practice): pn is the page number alone, drawn as page_numbers.PN_CSS's circle.
    The page number sits at the top right (S10, Tim 9 Dec): the last thing in the Name / Date line, placed absolutely
    (render_sheet2.LAYOUT_CSS), and the Date moves left to make room. An assessment's "Page n of N" also keeps a hidden
    copy in the footer, so the footer (and so every page's room for problems) stays exactly as it was."""
    span = f'<span class="pn{" pnb" if kid else ""}">{pn}</span>'
    head, moved = _DATE.subn(lambda m: f'<div class="hdate{" hkid" if kid else ""}">{m.group(1)}{span}{m.group(2)}', head, count=1)
    tail = '' if kid else f'<span class="pn pnslot" aria-hidden="true">{pn}</span>'
    return (f'<div class="page"><div class="phead">{head}</div><div class="pbody{" fill" if fill else ""}">{inner}</div>'
            f'<div class="pfoot">{foot}{tail if moved else span}</div></div>')


# ---------------------------------------------------------------- box tree helpers
def _classes(el):
    return (el.get('class') or '').split() if el is not None else []


def _walk(box, anc=()):
    """Yield (box, ancestor elements) for every box that has its own element."""
    el = getattr(box, 'element', None)
    yield box, anc
    if el is not None and (not anc or anc[-1] is not el): anc = anc + (el,)
    for c in getattr(box, 'children', None) or []:
        yield from _walk(c, anc)


def _first_boxes(page_box):
    """First box of each element (by id) in a page, in tree order."""
    seen, out = set(), []
    for b, anc in _walk(page_box):
        el = getattr(b, 'element', None)
        if el is None or id(el) in seen or not hasattr(b, 'border_height'): continue
        if type(b).__name__ in ('TextBox', 'LineBox'): continue
        seen.add(id(el)); out.append((b, el, anc))
    return out


def _bottom(box):
    """Lowest edge of a box and everything inside it (like scrollHeight)."""
    y = box.position_y + box.margin_height()
    for c in getattr(box, 'children', None) or []:
        if hasattr(c, 'margin_height'): y = max(y, _bottom(c))
    return y


# ---------------------------------------------------------------- 1. measure
T_STEPS = ['', 't1', 't1 t2', 't1 t2 t3', 't1 t2 t3 t4', 't1 t2 t3 t4 t5']
PAGE_CONTENT = (296.5 - 9 - 7) * PX_PER_MM          # .page height less its padding


class Measure:
    """Heights of the blocks (margin box, as flex items of .pbody: 188 mm wide) at each level, page 1 at each tightening."""
    def __init__(self, css, head, foot, blocks, fc, cache=None):
        self.css, self.head, self.foot, self.blocks, self.fc = css, head, foot, blocks, fc
        self.p1 = next((i for i, b in enumerate(blocks) if re.match(r'<div[^>]*class="blk p1\b', b)), None)
        self.exit = next((i for i, b in enumerate(blocks) if 'class="exlv"' in b[:120]), None)
        # heights are kept by the block's own html (ids taken out), so a sheet built again with fewer You Do
        # problems measures only the rows that changed
        self.keys = [re.sub(r' data-(?:bi|wp)="\d+"', '', b) for b in blocks]
        self.C = cache if cache is not None else {}
        self.cap = self.C.get('cap')
        self.top = self.C.get('top')

    @property
    def nprob(self):
        return [self.C[('n', k)] for k in self.keys]

    def h(self, lv, t, j):
        return self.C[(lv, t if j == self.p1 else None, self.keys[j])]

    def run(self, wants, cap=False):
        """wants: list of (level, t, block indexes); t is the page-1 tightening (used only for block p1)."""
        wants = [(lv, t, [i for i in idx if (lv, t if i == self.p1 else None, self.keys[i]) not in self.C]) for lv, t, idx in wants]
        wants = [w for w in wants if w[2]]
        if cap and self.cap is not None: cap = False
        if not wants and not cap: return
        secs = []
        if cap: secs.append(f'<div data-level="0" data-m="cap">{_page(self.head, self.foot, "", "Page 1 of 1")}</div>')
        for lv, t, idx in wants:
            inner = ''.join(_add_class(self.blocks[i], t) if i == self.p1 else self.blocks[i] for i in idx)
            secs.append(f'<div class="mwrap" data-level="{lv}" data-m="{lv}:{t}"><div class="pbody">{inner}</div></div>')
        doc = _render(_doc(self.css, ''.join(secs)), self.fc)
        for pg in doc.pages:
            cur = None
            for b, el, anc in _first_boxes(pg._page_box):
                m = el.get('data-m')
                if m: cur = m
                cl = _classes(el)
                if cur == 'cap':
                    if 'phead' in cl: self.top = b.position_y + b.margin_height()
                    if 'phead' in cl or 'pfoot' in cl:
                        self.cap = (self.cap if self.cap is not None else PAGE_CONTENT) - b.margin_height()
                    continue
                bi = el.get('data-bi')
                if bi is None or cur is None: continue
                bi = int(bi); lv, t = cur.split(':')
                self.C[(int(lv), t if bi == self.p1 else None, self.keys[bi])] = b.margin_height()
                if ('n', self.keys[bi]) not in self.C:
                    self.C[('n', self.keys[bi])] = sum(1 for r in el.iter() if 'row' in _classes(r) and not {'warmrow', 'checkrow'} & set(_classes(r))
                                         for c in r if 'cell' in _classes(c))

        if self.cap is not None: self.C['cap'], self.C['top'] = self.cap, self.top

    def height(self, lv, t):
        """Block heights for packing. The exit ticket is planned as the bottom half of its page (Teacher: "make exit
        tickets half a page so the other half can be practice"), or its own height if that is more."""
        def f(j):
            v = self.h(lv, t, j)
            return max(v, self.cap / 2) if j == self.exit and getattr(self, 'half_exit', True) else v
        return f


# ---------------------------------------------------------------- 2. pack (PAGINATE_JS pack())
def _pack(blocks, height, nprob, cap):
    pages = [[]]
    for i, b in enumerate(blocks):
        if re.match(r'<div[^>]*data-newpage="1"', b) and pages[-1]: pages.append([])
        pages[-1].append(i)
        fits = sum(height(j) for j in pages[-1]) <= cap + 1
        if (not fits or sum(nprob[j] for j in pages[-1]) > 6) and len(pages[-1]) > 1:
            pages[-1].pop(); pages.append([i])
    over = [n + 1 for n, p in enumerate(pages) if sum(height(j) for j in p) > cap + 2]
    return pages, len(pages) + (100 if over else 0), over


def _plan(M, most=4):
    """Same choices as PAGINATE_JS: tighten page 1 (t1, t2, t3) while it is too tall, then pack at level 0,
    and try levels 1 and 2 only when level 0 needs more than `most` pages (4, or the grade's cap if smaller).
    Measures only what it needs."""
    n = len(M.blocks); allb = list(range(n))
    M.run([(0, '', allb)], cap=True)
    t = ''
    if M.p1 is not None:
        for nxt in T_STEPS[1:]:
            if M.h(0, t, M.p1) <= M.cap - 4: break          # a small margin: page 1 never runs past its body
            t = nxt
            M.run([(0, t, [M.p1])])
    best, (pages, bestN, over) = 0, _pack(M.blocks, M.height(0, t), M.nprob, M.cap)
    for lv in (1, 2):
        if bestN <= most: break
        M.run([(lv, t, allb)])
        pg, nn, ov = _pack(M.blocks, M.height(lv, t), M.nprob, M.cap)
        if nn < bestN: best, bestN, pages, over = lv, nn, pg, ov
    _shift(M, pages, M.height(best, t))
    return best, t, pages, over


def _shift(M, pages, h):
    """The exit ticket is the bottom half of a page whose top half holds the last You Do problems: when it would sit
    alone on the last page, the last block of the page before moves down to it (if the two fit)."""
    if M.exit is None or len(pages) < 2 or pages[-1] != [M.exit] or len(pages[-2]) < 2: return
    j = pages[-2][-1]
    if re.match(r'<div[^>]*data-newpage="1"', M.blocks[j]) or j == M.p1: return
    if h(j) + h(M.exit) <= M.cap + 1:
        pages[-2].pop(); pages[-1].insert(0, j)


# ---------------------------------------------------------------- 3-5. lay out, grow pictures, print
_AR = {}


def _img_ar(src):
    if src not in _AR:
        try:
            from PIL import Image
            p = unquote(urlparse(src).path) if src.startswith('file:') else os.path.join(B, src)
            with Image.open(p) as im: _AR[src] = (im.width or 1) / (im.height or 1)
        except Exception:
            _AR[src] = None
    return _AR[src]


def _fill(M, pages, level, t):
    """Chrome's flex column with .fill: every .blk.grow gets its height plus an equal share of the room left."""
    h = M.height(level, t); out = {}
    for pg in pages:
        grow = [j for j in pg if re.match(r'<div[^>]*class="blk[^"]*\bgrow\b', M.blocks[j]) and j != M.exit]
        free = M.cap - sum(h(j) for j in pg)
        if M.exit in pg:                          # the exit ticket keeps its half page; the You Do above it grows
            out[M.exit] = h(M.exit)                # never more: it must not grow to fill a page
        # free < 0: the planner's natural heights add up to more than the page (the grid rows and gaps can still
        # shrink): share the shortfall so the blocks never run past the page body (job 3, 11 Dec: 2 sheets ran past page 1)
        for j in grow: out[j] = h(j) + free / len(grow)
        # a lone problem on a page (often the last Extra Practice page) takes at most half a page
        if len(grow) == 1 and sum(M.nprob[j] for j in pg) == 1 and M.exit not in pg:
            j = grow[0]; out[j] = max(h(j), min(out[j], M.cap / 2))
    return out


def _final_html(M, pages, level, t, heights, sizes=None, kid=False):
    n = len(pages)
    def blk(j):
        b = _add_class(M.blocks[j], t) if j == M.p1 else M.blocks[j]
        if j in heights: b = b.replace('<div ', f'<div style="height:{heights[j]:.3f}px" ', 1)
        return b
    def gap(pg):                                  # an exit ticket alone on its page still sits in the bottom half
        if M.exit is None or pg != [M.exit]: return ''
        return f'<div style="height:{max(0, M.cap - heights.get(M.exit, 0)):.3f}px"></div>'
    # student sheets (Tim, 6 Dec, style B): the page number alone in a blue circle; assessments keep "Page n of N"
    body = ''.join(_page(M.head, M.foot, gap(pg) + ''.join(blk(j) for j in pg), f'{i + 1}' if kid else f'Page {i + 1} of {n}',
                         fill=True, kid=kid) for i, pg in enumerate(pages))
    body = body.replace('<div class="pbody fill">', f'<div class="pbody fill" style="height:{M.cap:.3f}px;top:{M.top:.3f}px">')
    html = _doc(M.css, f'<div id="pages" data-level="{level}">{body}</div>')
    if kid: html = PN.add_css(html)
    if sizes:
        def setsize(m):
            k = m.group(2)
            if k not in sizes: return m.group(0)
            w, h, alone = sizes[k][:3]
            st = f'max-height:none !important;max-width:none !important;width:{w:.3f}px;height:{h:.3f}px;'
            if sizes[k][3:] and sizes[k][3]: st += 'min-height:0 !important;'   # width-bound: a min-height from the def would push it past its cell
            if alone is not None: st += 'margin-left:auto !important;margin-right:auto !important;'   # one picture: centred in its box
            tag = m.group(0)
            if re.search(r'\sstyle="', tag): return re.sub(r'\sstyle="', f' style="{st}', tag, count=1)
            return tag.replace(f'data-wp="{k}"', f'data-wp="{k}" style="{st}"', 1)
        html = re.sub(r'<(svg|img)\b[^>]*?data-wp="(\d+)"[^>]*>', setsize, html)
    return html


def _picture_sizes(doc):
    sizes = {}
    kinds = {}                                    # (page, picture shape) -> keys: pictures of one kind share one scale
    for pi, pg in enumerate(doc.pages):
        for b, el, anc in _first_boxes(pg._page_box):
            if 'vis' not in _classes(el): continue
            if not any({'cell', 'remember'} & set(_classes(a)) for a in anc): continue
            kids = [c for c in el if isinstance(c.tag, str) and (c.tag == 'img' or c.tag.endswith('svg'))]
            if not kids: continue
            room, w = b.padding_height() - 6, b.padding_width() - 14
            boxes = {id(x.element): x for x, _ in _walk(b) if getattr(x, 'element', None) is not None}
            for c in kids:
                k = c.get('data-wp')
                if k is None: continue
                ar = None
                if c.tag == 'img': ar = _img_ar(c.get('src') or '')
                else:
                    vb = [float(v) for v in re.split(r'[ ,]+', (c.get('viewBox') or c.get('viewbox') or '').strip()) if v]
                    if len(vb) == 4 and vb[3]: ar = vb[2] / vb[3]
                if not ar:
                    cb = boxes.get(id(c))
                    ar = (cb.width or 1) / (cb.height or 1) if cb is not None and cb.height else 1
                h = max(min(20, w / ar), min(room, w / ar))      # never wider than its box
                # grow to fill the cell, but never past about 3 x the picture's own size (never blurry or absurd)
                nat = None
                if c.tag == 'img':
                    try:
                        from PIL import Image
                        src = c.get('src') or ''
                        pth = unquote(urlparse(src).path) if src.startswith('file:') else os.path.join(B, src)
                        with Image.open(pth) as im: nat = im.height * .75
                    except Exception: nat = None
                else:
                    try: nat = float(c.get('height') or 0) or None
                    except ValueError: nat = None
                    if nat is None:
                        vb = [float(v) for v in re.split(r'[ ,]+', (c.get('viewBox') or c.get('viewbox') or '').strip()) if v]
                        nat = vb[3] if len(vb) == 4 else None
                if nat and not c.get('data-write'): h = max(min(h, 6 * nat), min(20, h))   # fill the cell; only absurd blow-ups are capped
                # (a picture students draw or write on, such as a blank graph, always grows to fill its cell)
                sizes[k] = (h * ar, h, (b.padding_width() - h * ar) / 2 if len(kids) == 1 else None, h * ar >= w - 2)
                vbk = (c.get('viewBox') or c.get('viewbox') or c.get('src') or '').strip()
                if vbk: kinds.setdefault((pi, vbk), []).append(k)
    # (pictures of one kind are no longer shrunk to the smallest on the page: each fills its own cell)
    return sizes


def _report(doc, level):
    out_map, over, yd = [], [], 0
    for pi, pg in enumerate(doc.pages):
        fb = _first_boxes(pg._page_box)
        page = next((b for b, el, _ in fb if 'page' in _classes(el)), None)
        if page is None: continue
        px, py, pw, ph = page.border_box_x(), page.border_box_y(), page.border_width(), page.border_height()
        for b, el, _ in fb:
            cl = _classes(el)
            if 'pbody' in cl:
                if _bottom(b) - b.content_box_y() > b.height + 2: over.append(pi + 1)
            if 'sec-youdo' in cl and not yd: yd = pi + 1
            q = el.get('data-q')
            if q is not None:
                x, y = b.border_box_x(), b.border_box_y()
                out_map.append({'q': q, 'p': pi, 't': round((y - py) / ph, 4), 'b': round((y + b.border_height() - py) / ph, 4),
                                'l': round((x - px) / pw, 4), 'r': round((x + b.border_width() - px) / pw, 4)})
    return {'map': out_map, 'pages': len(doc.pages), 'youdoPage': yd, 'level': level, 'overflow': over}


PAGE_CAP = {'PK4': 2}          # Teacher: student sheet at most PK4 2 pages, K to Grade 5 5 (K was 4; Tim, 4 Dec: allow a 5th page)


def page_cap(L):
    return PAGE_CAP.get(L.get('grade'), 5)


def move_order(youdo, grade=None):
    """The You Do problems that may go to the Extra Practice sheet, in the order they move: from the end, but the
    first ★, the first ★★ and the first ★★★ always stay on the main sheet (PK4: only the first ★ and ★★ stay).
    Kindergarten (Tim, 24 Nov, Q5): every ★★★ problem moves first (from the end), then the rest as above."""
    forced = [i for i in range(len(youdo)) if youdo[i].get('extra') is True]   # extra=True: always on the Extra Practice sheet
    if forced:
        rest = move_order([dict(p, extra=None) for p in youdo], grade)
        return forced + [i for i in rest if i not in forced]
    stars = [p.get('stars', 1) for p in youdo]
    if grade == 'Kindergarten':
        three = [i for i in reversed(range(len(youdo))) if stars[i] >= 3]
        keep = {stars.index(s) for s in set(stars) if s < 3}
        return three + [i for i in reversed(range(len(youdo))) if i not in keep and i not in three]
    keep = {stars.index(s) for s in set(stars) if grade != 'PK4' or s < 3}
    return [i for i in reversed(range(len(youdo))) if i not in keep]


def exit_plan(L, fc, cache):
    """Tim, 24 Nov, Q6 (all grades): an exit ticket that fits in half a page stays as it is; otherwise it is made a
    little smaller; if it is still too tall, only the first exit problem stays (the others go to Extra Practice).
    Returns (exit indexes kept on the sheet, small)."""
    nx = len(L['exit'])
    allx = list(range(nx))
    if nx == 0: return allx, False
    for exits, small in ((allx, False), (allx, True), ([0], False), ([0], True)):
        if exits == [0] and nx == 1: continue
        M = Measure(*_parts(L, exits=exits, exit_small=small), fc, cache)
        if M.exit is None: return exits, small
        M.run([(0, '', [M.exit])], cap=True)
        if M.h(0, '', M.exit) <= M.cap / 2 + 1: return exits, small
    return [0], True


EXTRA_CAP = 2                                      # Teacher: the Extra Practice PDF is at most 2 pages (every grade)


def drop_extra(L, moved):
    """The next Extra Practice problem to leave out when the sheet is over EXTRA_CAP pages, or None:
    a We Do first (the last one), then the latest ★★★ You Do, then ★★, then ★, never the last one of a star level;
    then a moved exit problem."""
    wd = [x for x in moved if x[0] == 'wedo' or x[0] == 'youdo' and 'xp_for' in L['youdo'][x[1]]]   # or the new problem in its place (extra_new.py)
    if wd: return wd[-1]
    yd = [x for x in moved if x[0] == 'youdo']
    for st in (3, 2, 1):
        same = [x for x in yd if L['youdo'][x[1]].get('stars', 1) == st]
        if len(same) > 1: return same[-1]
    ex = [x for x in moved if x[0] == 'exit']      # last resort: the second exit problem (the sheet keeps the first)
    if ex: return ex[-1]
    return None


def extra_path_for(pdf_path):
    d, f = os.path.split(pdf_path)
    if f == 'sheet.pdf': return os.path.join(d, 'extra.pdf')
    return os.path.join(d, os.path.splitext(f)[0] + '_extra.pdf')


def _print(M, level, t, pages, fc, pdf_path, kid=False):
    heights = _fill(M, pages, level, t)
    doc = _render(_final_html(M, pages, level, t, heights, kid=kid), fc)
    sizes = _picture_sizes(doc)
    if sizes:
        doc = _render(_final_html(M, pages, level, t, heights, sizes, kid=kid), fc)
    try: _save_html(_final_html(M, pages, level, t, heights, sizes or None, kid=kid), pdf_path)
    except Exception as e: print('  sheet html not saved:', type(e).__name__, e, file=sys.stderr)
    rep = _report(doc, level); rep['p1'] = t
    if len(doc.pages) != len(pages):              # a page broke in two: count it as overflow on the planned page
        rep['overflow'] = sorted(set(rep['overflow']) | {len(pages)})
    doc.write_pdf(pdf_path)
    return rep


_FONT_URI = {}


def _save_html(html, pdf_path):
    """Teacher: every PDF is also kept as HTML beside it (sheet.pdf -> sheet.html, extra.pdf -> extra.html), so it is
    easy to update later. It opens in a normal browser: pictures are copied to img/ beside it, fonts are linked, and
    the A4 @page rules stay, so Print -> Save as PDF gives the same pages.
    Fonts (Tim, 4 Dec, site size): a relative link to the site's own copy in lessons/player/fonts/ (the same bytes),
    not base64 in every page (286 MB over 3,080 pages). Relative, so it works under a GitHub Pages subpath and when
    the player copies the sheet's <style> into the Sheet view (it sets <base href> to the sheet's own URL). A font with
    no matching site copy is still embedded. The PDF is built from the local files and is unchanged."""
    import base64, shutil
    d = os.path.dirname(os.path.abspath(pdf_path))
    if not os.path.isdir(d): return                  # check_layout lays sheets out without a folder to write to
    site_fonts = os.path.join(os.path.dirname(B), 'player', 'fonts')
    def font(m):
        path = unquote(urlparse(m.group(1)).path) if m.group(1).startswith('file:') else m.group(1)
        if path not in _FONT_URI:
            try:
                raw = open(path, 'rb').read(); same = os.path.join(site_fonts, os.path.basename(path))
                _FONT_URI[path] = ('@site:' + same if os.path.isfile(same) and open(same, 'rb').read() == raw
                                   else 'data:font/woff;base64,' + base64.b64encode(raw).decode())
            except OSError: _FONT_URI[path] = m.group(1)
        u = _FONT_URI[path]
        if u.startswith('@site:'):                   # a page saved outside the site (a test run) keeps the font in it
            site = os.path.dirname(os.path.dirname(os.path.dirname(u[6:])))   # lessons/
            u = (os.path.relpath(u[6:], d).replace(os.sep, '/') if os.path.commonpath([site, d]) == site
                 else 'data:font/woff;base64,' + base64.b64encode(open(u[6:], 'rb').read()).decode())
        return f"url('{u}')"
    html = re.sub(r"url\('?(file://[^')]+\.woff2?)'?\)", font, html)
    def img(m):
        src = m.group(1)
        path = unquote(urlparse(src).path) if src.startswith('file:') else os.path.join(B, src)
        if not os.path.exists(path): return m.group(0)
        os.makedirs(os.path.join(d, 'img'), exist_ok=True)
        dst = os.path.join(d, 'img', os.path.basename(path))
        if not os.path.exists(dst): shutil.copy(path, dst)
        return f'src="img/{os.path.basename(path)}"'
    html = re.sub(r'src="((?:file://)?[^"]+\.(?:png|jpe?g|gif|svg))"', img, html)
    screen = ('<style>@media screen { body { background: #888; } .page { background: #fff; margin: 6mm auto; '
              'position: relative; width: 210mm; height: 296.5mm; box-shadow: 0 1px 6px rgba(0,0,0,.4); } }</style>')
    html = html.replace('</head>', screen + '</head>', 1)
    html = html.replace('</body>', '<script>window.__report = window.__report || {pages: document.querySelectorAll(".page").length}; window.__done = true;</script></body>', 1)
    open(os.path.splitext(pdf_path)[0] + '.html', 'w', encoding='utf-8').write(html)


def _build_review(L, pdf_path, fc):
    """A mixed review day (defs/_mixed_review.py): its problems only, We Do on the first page and You Do on the second."""
    items = [['wedo', i] for i in range(len(L['wedo']))] + [['youdo', i] for i in range(len(L['youdo']))]
    M = Measure(*_parts(L, extra=items), fc)
    level, t, pages, over = _plan(M, 2)
    if len(pages) > 2:                                      # wide pictures pushed it past 2 pages: 2 problems in a row
        M2 = Measure(*_parts(dict(L, review_half=True), extra=items), fc)
        p2 = _plan(M2, 2)
        if len(p2[2]) < len(pages): M, (level, t, pages, over) = M2, p2
    rep = _print(M, level, t, pages, fc, pdf_path, kid=True)
    rep.update(mstepCompact=False, cap=2, overCap=len(pages) > 2 or bool(over), youdo=list(range(len(L['youdo']))), wedo=list(range(len(L['wedo']))),
               exits=[], exitSmall=False, extra=[], extraPages=0, extraPdf=None, dropped=[])
    return rep


def build_pdf(L, pdf_path, extra_path=None):
    """Print the student sheet for lesson L to pdf_path with WeasyPrint, at most page_cap(L) pages. You Do problems
    that do not fit move (from the end, see move_order) to a second PDF, the Extra Practice sheet, at extra_path
    (default: extra.pdf beside sheet.pdf, else <name>_extra.pdf). Returns the print_sheet.js report
    {map, pages, youdoPage, level, overflow} plus youdo (kept indexes), extra (moved indexes), extraPages, extraPdf, cap."""
    fc = FontConfiguration(); cache = {}
    if L.get('review'): return _build_review(L, pdf_path, fc)
    cap = page_cap(L); n = len(L['youdo']); order = move_order(L['youdo'], L.get('grade'))
    nw, nx = len(L['wedo']), len(L['exit'])
    exits, small = exit_plan(L, fc, cache)
    if extra_path is None: extra_path = extra_path_for(pdf_path)
    best = None
    # You Do problems move first (one at a time); only if the sheet is still over its cap does the last We Do move too.
    # Kindergarten (Q5): the ★★★ You Do problems, then the last We Do, then more You Do.
    # then more We Do, from the end, while at least 2 We Do stay on the sheet (teacher, 24 Nov)
    wcand = [i for i in range(nw) if L['wedo'][i].get('extra') is not True]   # extra=True: that We Do is always on Extra Practice
    nwm = max(0, len(wcand) - 2) if 'wedo' not in L.get('sheet_skip', ()) else 0
    if L.get('grade') == 'Kindergarten':
        n3 = sum(1 for p in L['youdo'] if p.get('stars', 1) >= 3)
        n3 += sum(1 for p in L['youdo'] if p.get('extra') is True and p.get('stars', 1) < 3)   # these always move
        plans = [(0, r) for r in range(n3 + 1)] + [(m, r) for m in range(1, nwm + 1) for r in range(n3, len(order) + 1)]
    else:
        plans = [(m, r) for m in range(nwm + 1) for r in range(len(order) + 1)]
    nf = sum(1 for p in L['youdo'] if p.get('extra') is True)
    plans = [(m, r) for m, r in plans if r >= nf]
    # multi-step work areas side by side first; if the sheet cannot keep its cap that way, the compact variant
    # (problem on top, grid below) is tried with the same moves (teacher: page caps always win)
    plans = [(False, wd, r) for wd, r in plans] + [(True, wd, r) for wd, r in plans]
    # Teacher (Q5): never shrink pictures to fit. Every move to Extra Practice is tried at full size (level 0) first;
    # the sheet is squeezed (levels 1, 2) only when no set of moves fits the cap at full size.
    plans = [(sq, mc, wd, r) for sq in (False, True) for mc, wd, r in plans]
    for sq, mc, wd, r in plans:
        wedo = wcand[:len(wcand) - wd]
        keep = [i for i in range(n) if i not in order[:r]]
        M = Measure(*_parts(L, youdo=keep, wedo=wedo, exits=exits, exit_small=small, mstep_compact=mc), fc, cache)
        M.half_exit = L.get('grade') != 'PK4'            # PK4 (2 pages): the exit ticket keeps its own height
        level, t, pages, over0 = _plan(M, cap if sq else 10 ** 6)   # no squeeze on the first pass
        alone = M.exit is not None and len(pages[-1]) < 2
        ok = not over0 and len(pages) <= cap and not alone
        score = (0 if ok else 1, len(pages) + (100 if over0 else 0), alone, sq, mc, wd, r)
        if best is None or score < best[0]: best = (score, keep, wedo, M, level, t, pages, mc)
        if ok: break
    _, keep, wedo, M, level, t, pages, mcomp = best
    ok = best[0][0] == 0
    rep = _print(M, level, t, pages, fc, pdf_path, kid=True)
    # Extra Practice, in lesson order: the We Do that moved, the You Do that moved, then the other exit problems
    # (a We Do is never printed again: the new problem written for it takes its place, extra_new.py)
    xnew = {i: [['youdo', j] for j, p in enumerate(L['youdo']) if p.get('xp_for') == i and j not in keep] for i in range(nw) if i not in wedo}
    moved = ([x for i in xnew for x in xnew[i] or [['wedo', i]]] +
             [['youdo', i] for i in range(n) if i not in keep and not any(['youdo', i] in v for v in xnew.values())] +
             [['exit', i] for i in range(nx) if i not in exits])
    rep.update(mstepCompact=mcomp, cap=cap, overCap=len(pages) > cap or bool(best[0][1] >= 100), youdo=keep, wedo=wedo, exits=exits, exitSmall=small, extra=moved, extraPages=0, extraPdf=None)
    dropped = []
    if moved:
        # Teacher rule: the Extra Practice sheet is at most EXTRA_CAP pages. If the moved problems need more, the
        # lowest-priority ones are left out: extra We Do first, then the latest ★★★ (then ★★, ★) You Do, always
        # keeping at least one You Do of each star level that moved.
        while True:
            while True:
                E = Measure(*_parts(L, extra=moved, mstep_compact=mcomp), fc)
                elevel, et, epages, eover = _plan(E, EXTRA_CAP)
                if len(epages) <= EXTRA_CAP and not eover: break
                x = drop_extra(L, moved)
                if x is None: break
                moved.remove(x); dropped.append(x)
            er = _print(E, elevel, et, epages, fc, extra_path, kid=True)
            # the plan can be a few mm short of the printed sheet: printed over the cap, leave out one more and print again
            if er['pages'] <= EXTRA_CAP: break
            x = drop_extra(L, moved)
            if x is None: break
            moved.remove(x); dropped.append(x)
        rep.update(extra=moved, extraPages=er['pages'], extraPdf=os.path.basename(extra_path), extraOverflow=er['overflow'])
    elif os.path.exists(extra_path):
        os.remove(extra_path)                     # no Extra Practice any more: take away an old one
    rep['dropped'] = dropped
    return rep


def _one(args):
    lid, out = args
    from lessons import LESSONS
    L = next(L for L in LESSONS if L['id'] == lid)
    t0 = time.time()
    try:
        rep = build_pdf(L, os.path.join(out, f'{lid}.pdf'))
    except Exception as e:                        # one broken lesson should not stop the others
        return lid, L['grade'], None, f'{type(e).__name__}: {e}', time.time() - t0
    json.dump(rep, open(os.path.join(out, f'{lid}.json'), 'w'))
    return lid, L['grade'], rep, None, time.time() - t0


if __name__ == '__main__':
    # python3 render_sheet_weasy.py OUT_DIR [-j N] [LESSON_ID ...]
    args = sys.argv[1:]
    jobs = 1
    if '-j' in args:
        k = args.index('-j'); jobs = int(args[k + 1]); del args[k:k + 2]
    out = args[0] if args else os.path.join(B, 'out')
    os.makedirs(out, exist_ok=True)
    from lessons import LESSONS
    want = set(args[1:])
    ids = [L['id'] for L in LESSONS if not want or L['id'] in want]
    t0 = time.time()
    if jobs > 1:
        import multiprocessing as mp
        pool = mp.Pool(jobs); it = pool.imap_unordered(_one, [(i, out) for i in ids])
    else:
        it = map(_one, [(i, out) for i in ids])
    for lid, grade, rep, err, dt in it:
        if err: print(lid, grade, 'ERROR', err, flush=True); continue
        print(lid, grade, 'pages', rep['pages'], f"(cap {rep['cap']}{' OVER' if rep['overCap'] else ''})", 'extra', rep['extraPages'],
              'moved', [f'{k} {i + 1}' for k, i in rep['extra']], 'level', rep['level'], 'youdo p', rep['youdoPage'],
              'overflow', rep['overflow'], f'{dt:.1f}s', flush=True)
    print(f'{len(ids)} sheets in {time.time() - t0:.0f}s', flush=True)
