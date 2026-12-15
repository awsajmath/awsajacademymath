"""Assessment pages: use the white space above the problems (Tim, 5 Dec night: "there is still a lot of wasted white
space above the problems that could be used"). Layout only, on the built assessment pages in lessons/tests (unit,
rung and strand assessments, student pages and keys), with every item unchanged:

  1. the standard chip (e.g. 4.NBT.A.1) moves from its own line under the prompt onto the prompt's line, top right
     (render_unit_test.cell now builds it there too);
  2. (5 Dec) a picture sat right under the prompt; Tim, 6 Dec, wants it centred: see 6;
  3. every picture is grown again to fill its box (render_sheet_weasy._picture_sizes, the step the builders run), so
     the height the chip line took goes to the pictures;
  4. hop shift charts (hops_swap_straight / hops_reflow) are kept at full size with no other picture shrinking: on a
     page with a hop chart the growing blocks are re-shared so that the chart is at least its full size and every
     other picture at least the size it had before hops_reflow.py shrank it (else the size it has now); if a page
     cannot hold that, the last problem on it moves to the next page (the page plan, not the items, changes);
  5. (Tim, 6 Dec) the header: the form pill (Post-assessment) moves onto the subtitle line, and the page body starts
     where the header really ends (head_tops / set_top), so "Grade 2 · G2.NBT.2 · Awsaj Academy" no longer runs
     into the score bar;
  6. (Tim, 6 Dec) centre if there is room, else pack (space): the pictures keep their size; the room a box has to
     spare is shared over the page's blocks with pictures and spread evenly above the picture, between it and the
     answer row and under the answer row. A picture that fills its box stays packed under the prompt.

    python3 lessons/_kit/assessment_space.py [--pdf] [--tops TOPS.json] [--hops PRE_REFLOW_ROOT PRE_SWAP_ROOT] [files...]
    python3 lessons/_kit/assessment_space.py --pages OLD_ROOT   page counts into items.json, tests/index.json and the review pages

With no files: every lessons/tests/*/*.html page with planned pages, except lessons/tests/strand-measurement, the old
place value pilot pages (pre/post) and the diagnostic. --pdf re-prints each changed page's PDF from the same
layout (as assessment_wording.reprint does, a key with its teacher notes). --hops gives the trees for step 4 (git archive 29c7810a5^ lessons/tests, and
088277a56^ lessons/tests for the charts that were still fitted). --tops: the header tops (head_tops) read from the
file, or worked out and written there (to share between runs over parts of the list). Steps 1 to 3, 5 and 6 can run
again (they change nothing the second time); run step 4 once, on the pages as main has them, each student page before its key (a key takes its
student page's page plan).
"""
import glob, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
TESTS = os.path.normpath(os.path.join(KIT, '..', 'tests'))
ROOT = os.path.normpath(os.path.join(KIT, '..', '..'))
PILOT = {'pre.html', 'post.html', 'pre-key.html', 'post-key.html'}
MARK = '/* chip on the prompt line */'
CSS = (f'<style>{MARK} .qh > .ccss.qc {{ float: right; display: inline-block; font: 700 7.5pt Andika, sans-serif; color: #3d4752;'
       ' background: #eef2f7; border: 1px solid #9aa6b2; border-radius: 1.5mm; padding: 0.2mm 1.3mm; line-height: 1.25;'
       ' white-space: nowrap; margin: 1mm 0 0.5mm 2.5mm; }'
       ' .qh { display: flex; align-items: flex-start; } .qh > .ccss.qc { float: none; order: 3; flex: none; } .qh > .prompt { flex: 1 1 auto; min-width: 0; }'
       ' .row > .cell:not(:only-child) > .qh { display: block; } .row > .cell:not(:only-child) > .qh > .ccss.qc { display: table; float: none; margin: 0 0 0.6mm auto; }'
       ' .cell > .vis, .cell > .pw > .vis { align-items: center; } .cell > .vis { margin-top: 0; } .cell > .gapb { flex: 0 1 auto; min-height: 0; }'
       ' .ccssl.kline { justify-content: flex-start; } .title small .frm { margin: 0 2mm 0 0; vertical-align: 0.1em; }'
       # a key's answer note keeps a line of its own, which its student page does not have: under it, the picture's box
       # may shrink to the picture itself (not to the fixed minimum height --pic), so the key fits its student page's
       # plan (g4-fractions-a priority and standard pre keys, page 2: the choices ran 11 px past the page body)
       ' .ccssl.kline ~ .vis { min-height: auto !important; }'
       ' .title small .frm.kk { display: inline-block; background: #c62828; color: #fff; font-weight: 700; padding: 0 1.6mm; border-radius: 1.2mm; line-height: 1.3; }</style>')
CSS_AT = re.compile(r'<style>' + re.escape(MARK) + r'.*?</style>', re.S)
SIZE = re.compile(r'max-height:none !important;max-width:none !important;width:[0-9.]+px;height:[0-9.]+px;?'
                  r'(?:min-height:0 !important;)?(?:margin-left:auto !important;margin-right:auto !important;?)?')
NOTES_AT = '<style>@media screen { .knotes'


def pages_list():
    out = []
    for f in sorted(glob.glob(os.path.join(TESTS, '*', '*.html'))):
        rel = os.path.relpath(f, TESTS)
        if rel.startswith(('strand-measurement', 'diagnostic')) or os.path.basename(f) in PILOT: continue
        if 'id="pages"' not in open(f, encoding='utf-8').read(): continue
        out.append(f)
    return out


# ------------------------------------------------------------------ 1. the chip onto the prompt line
def move_chips(h):
    """each <div class="ccssl"> goes into its cell's .qh as a floated chip. In a key's .ccssl.kline (the red answer note
    and the chip on one line under the prompt) the chip goes too, and the note keeps the line to itself."""
    out, pos, n = [], 0, 0
    for m in re.finditer(r'<div class="ccssl( kline)?">((?:<div class="knote[^"]*">(?:(?!</div>).)*</div>)?)'
                         r'<span class="ccss">([^<]*)</span></div>', h, flags=re.S):
        j = h.rfind('<div class="qh">', 0, m.start())
        if j < 0 or h.rfind('data-q="', 0, m.start()) > j or j < pos: continue
        out.append(h[pos:j]); out.append(f'<div class="qh"><span class="ccss qc">{m.group(3)}</span>')
        out.append(h[j + len('<div class="qh">'):m.start()])
        if m.group(1): out.append(f'<div class="ccssl kline">{m.group(2)}</div>')
        pos = m.end(); n += 1
    out.append(h[pos:])
    h = ''.join(out)
    if MARK in h: h = CSS_AT.sub(lambda m: CSS, h, count=1)
    elif 'class="qh"' in h: h = h.replace('</head>', CSS + '</head>', 1)
    return h, n


# ------------------------------------------------------------------ layout helpers (WeasyPrint, as the builders)
def split_notes(h):
    if NOTES_AT in h: return h[:h.index(NOTES_AT)] + h[h.rindex('</body>'):], h[h.index(NOTES_AT):h.rindex('</body>')]
    return h, ''


def render(page, base, fc):
    import render_sheet_weasy as RW
    from weasyprint import HTML
    with RW._patched():
        return HTML(string=page, base_url=base + '/').render(font_config=fc)


def strip_sizes(h):
    return re.sub(r'<(?:svg|img)\b[^>]*?data-wp="\d+"[^>]*>', lambda m: SIZE.sub('', m.group(0)).replace(' style=""', ''), h)


def setsizes(h, sizes):
    def one(m):
        k = m.group(2)
        if k not in sizes: return m.group(0)
        w, hh, alone = sizes[k][:3]
        st = f'max-height:none !important;max-width:none !important;width:{w:.3f}px;height:{hh:.3f}px;'
        if sizes[k][3:] and sizes[k][3]: st += 'min-height:0 !important;'
        if alone is not None: st += 'margin-left:auto !important;margin-right:auto !important;'
        tag = SIZE.sub('', m.group(0)).replace(' style=""', '')
        if re.search(r'\sstyle="', tag): return re.sub(r'\sstyle="', f' style="{st}', tag, count=1)
        return tag.replace(f'data-wp="{k}"', f'data-wp="{k}" style="{st}"', 1)
    return re.sub(r'<(svg|img)\b[^>]*?data-wp="(\d+)"[^>]*>', one, h)


def cur_sizes(h):
    """{data-wp: (width, height) px} as the page has them."""
    out = {}
    for m in re.finditer(r'<(?:svg|img)\b[^>]*?data-wp="(\d+)"[^>]*>', h):
        s = SIZE.search(m.group(0))
        if s:
            w, hh = re.search(r'width:([0-9.]+)px;height:([0-9.]+)px', s.group(0)).groups()
            out[m.group(1)] = (float(w), float(hh))
    return out


def rooms(doc):
    """{data-wp: (room height, height the box width allows)} as _picture_sizes works them out, and {data-wp: page}."""
    import render_sheet_weasy as RW
    out, pg_of = {}, {}
    for pi, pg in enumerate(doc.pages):
        for b, el, anc in RW._first_boxes(pg._page_box):
            if 'vis' not in RW._classes(el): continue
            if not any({'cell', 'remember'} & set(RW._classes(a)) for a in anc): continue
            kids = [c for c in el if isinstance(c.tag, str) and (c.tag == 'img' or c.tag.endswith('svg'))]
            room, w = b.padding_height() - 6, b.padding_width() - 14
            for c in kids:
                k = c.get('data-wp')
                if k is None: continue
                vb = [float(v) for v in re.split(r'[ ,]+', (c.get('viewBox') or c.get('viewbox') or '').strip()) if v]
                ar = vb[2] / vb[3] if len(vb) == 4 and vb[3] else 1
                out[k] = (room, w / ar); pg_of[k] = pi
    return out, pg_of


def overflow(doc):
    import render_sheet_weasy as RW
    bad = []
    for pi, pg in enumerate(doc.pages):
        for b, el, _ in RW._first_boxes(pg._page_box):
            if 'pbody' in RW._classes(el) and RW._bottom(b) - b.content_box_y() > b.height + 2: bad.append(pi + 1)
    return bad


def cell_over(doc):
    """[(page, overflow px, [data-wp of the cell's pictures])]: a problem cell whose content runs past its bottom edge
    (a picture grown to fill the room pushed the answer row out of the cell)."""
    import render_sheet_weasy as RW
    bad = []
    for pi, pg in enumerate(doc.pages):
        for b, el, _ in RW._first_boxes(pg._page_box):
            if 'cell' not in RW._classes(el): continue
            d = RW._bottom(b) - (b.position_y + b.margin_height())
            if d > 2:
                wps = [x.get('data-wp') for x in el.iter() if isinstance(x.tag, str) and x.get('data-wp') is not None]
                bad.append((pi + 1, d, wps))
    return bad


def cell_over_q(doc):
    """[(page, overflow px, data-q of the cell)]: as cell_over, with the cell's question id."""
    import render_sheet_weasy as RW
    bad = []
    for pi, pg in enumerate(doc.pages):
        for b, el, _ in RW._first_boxes(pg._page_box):
            if 'cell' not in RW._classes(el): continue
            d = RW._bottom(b) - (b.position_y + b.margin_height())
            if d > 2: bad.append((pi + 1, d, el.get('data-q')))
    return bad


def shrink_rows(h, q, f):
    """the answer rows of question cell q (data-q) printed f times as big: their font sizes and boxes."""
    i = h.find(f'data-q="{q}"')
    if i < 0: return h
    j = h.find('data-q="', i + 8); j = len(h) if j < 0 else j
    seg = h[i:j]
    seg = re.sub(r'font-size:calc\(([0-9.]+)mm', lambda m: f'font-size:calc({float(m.group(1)) * f:.2f}mm', seg)
    seg = re.sub(r'(height|width|--dsq):([0-9.]+)mm', lambda m: f'{m.group(1)}:{float(m.group(2)) * f:.2f}mm', seg)
    seg = re.sub(r'line-height:calc\(var\(--fl\) \* var\(--k\) \* ([0-9.]+)\)', lambda m: f'line-height:calc(var(--fl) * var(--k) * {float(m.group(1)) * f:.3f})', seg)
    seg = re.sub(r'<p class="ans frame" style="(?!line-height)', f'<p class="ans frame" style="line-height:calc(var(--fl) * var(--k) * {f:.3f});', seg)
    return h[:i] + seg + h[j:]


def page_divs(h):
    import render_sheet_weasy as RW
    i = h.index('<div id="pages"'); i = h.index('>', i) + 1
    return RW._top_divs(h[i:])


GROW = re.compile(r'<div style="height:([0-9.]+)px" data-bi="(\d+)" class="blk[^"]*\bgrow\b')


def block_of(pg):
    """{data-wp: data-bi} and {data-bi: rows} for one page."""
    of, rows = {}, {}
    for m in re.finditer(r'data-bi="(\d+)"', pg):
        s1 = pg.find('data-bi="', m.end()); seg = pg[m.start():s1 if s1 > 0 else len(pg)]
        rows[m.group(1)] = max(1, len(re.findall(r'class="row\b', seg)))
        for k in re.findall(r'data-wp="(\d+)"', seg): of[k] = m.group(1)
    return of, rows


def body_blocks(pg):
    import render_sheet_weasy as RW
    i = pg.index('<div class="pbody'); i = pg.index('>', i) + 1
    return RW._top_divs(pg[i:])


def _pages_span(h):
    """(start of the pages' html, its end) inside <div id="pages">."""
    i = h.index('<div id="pages"'); j = i + len(re.match(r'<div id="pages"[^>]*>', h[i:]).group(0))
    return j, j + sum(len(x) for x in page_divs(h))


def naturals(h, base, fc):
    """{data-bi: natural height px} and {data-wp: (room, height the width allows)} with every block laid out at its
    own height (no share of a page's room), as render_sheet_weasy.Measure measures them."""
    import render_sheet_weasy as RW
    lv = re.search(r'<div id="pages" data-level="(\d+)"', h).group(1)
    blocks = [re.sub(r'^<div style="height:[0-9.]+px" ', '<div ', b) for pg in page_divs(h) for b in body_blocks(pg)]
    i = h.index('<div id="pages"'); _, end = _pages_span(h)
    m = (h[:i] + f'<div class="mwrap" data-level="{lv}"><div class="pbody">' + ''.join(blocks) + '</div>' + h[end:])
    doc = render(m, base, fc)
    nat = {}
    for pg in doc.pages:
        for b, el, _ in RW._first_boxes(pg._page_box):
            bi = el.get('data-bi')
            if bi is not None and bi not in nat: nat[bi] = b.margin_height()
    return nat, rooms(doc)[0]


BI = lambda b: re.search(r'data-bi="(\d+)"', b).group(1)


def plan(h, need, base, fc, force=None):
    """the pages again for the pictures in need: each block at least its natural height plus what its pictures in need
    ask for, the room left on a page shared out equally over its growing blocks. A page that cannot hold its blocks
    so sends its last block to the next page (a new page at the end if needed). force: the pages as lists of data-bi
    (a key follows its student page's plan). Returns (html, pages changed)."""
    nat, rn = naturals(h, base, fc)
    pgs = page_divs(h)
    cap = float(re.search(r'<div class="pbody fill" style="height:([0-9.]+)px', h).group(1))
    mins, grow = {}, {}
    for pg in pgs:
        of, rows = block_of(pg)
        for b in body_blocks(pg):
            bi = BI(b)
            grow[bi] = bool(re.match(r'<div[^>]*class="blk[^"]*\bgrow\b', b))
            ask = [max(0, min(need[k], rn[k][1]) - rn[k][0]) * rows[bi] for k in need if of.get(k) == bi and k in rn]
            mins[bi] = nat[bi] + (max(ask) if ask else 0)
    lists, carry = [], []
    for src in [body_blocks(pg) for pg in pgs] + [[]] * 8:
        cur = carry + src; carry = []
        if not cur: break
        while len(cur) > 1 and sum(mins[BI(b)] for b in cur) > cap + 1: carry.insert(0, cur.pop())
        lists.append(cur)
    if force:
        by = {BI(b): b for pg in pgs for b in body_blocks(pg)}
        lists = [[by[bi] for bi in l] for l in force]
    old = [[BI(b) for b in body_blocks(pg)] for pg in pgs]
    moved = [n + 1 for n, l in enumerate(lists) if n >= len(old) or [BI(b) for b in l] != old[n]]
    import render_sheet_weasy as RW
    head, _b, foot = RW._top_divs(pgs[0][pgs[0].index('>') + 1:-len('</div>')])
    pstyle = re.search(r'<div class="pbody fill" style="[^"]*">', pgs[0]).group(0)
    out = []
    for n, l in enumerate(lists):
        ids = [BI(b) for b in l]
        g = [bi for bi in ids if grow[bi]]
        free = cap - sum(mins[bi] for bi in ids)
        bl = []
        for b, bi in zip(l, ids):
            b = re.sub(r'^<div style="height:[0-9.]+px" ', '<div ', b)
            hh = max(mins[bi] * .5, mins[bi] + free / len(g))
            if len(g) == 1 and sum(x.count('data-q="') for x in l) == 1:
                hh = max(mins[bi], min(hh, cap / 2))   # a lone problem takes at most half a page (render_sheet_weasy._fill)
            if grow[bi]: b = b.replace('<div ', f'<div style="height:{hh:.3f}px" ', 1)
            bl.append(b)
        out.append(f'<div class="page">{head}{pstyle}{"".join(bl)}</div>'
                   + re.sub(r'Page \d+ of \d+', f'Page {n + 1} of {len(lists)}', foot) + '</div>')
    j, end = _pages_span(h)
    return h[:j] + ''.join(out) + h[end:], moved


def reshare(h, need, base, fc, rounds=5):
    """re-share the growing blocks' heights on each page holding a picture in need ({data-wp: min height px}) so every
    picture in need gets at least that height. Returns (html, keys still short)."""
    short = {}
    for _ in range(rounds):
        doc = render(h, base, fc)
        R, _pg = rooms(doc)
        short = {k: v - min(R[k]) for k, v in need.items() if k in R and min(R[k]) < v - 0.5}
        if not short: return h, {}
        changed = False
        for pg in page_divs(h):
            keys = [k for k in re.findall(r'data-wp="(\d+)"', pg) if k in need]
            if not any(k in short for k in keys): continue
            of, rows = block_of(pg)
            blocks = GROW.findall(pg)
            if len(blocks) < 2: continue
            slack = {}
            for hh, bi in blocks:
                ks = [k for k in need if of.get(k) == bi and k in R]
                # room above the need; a picture whose need is bound by its box width does not ask for height
                sl = [(R[k][0] - min(need[k] - 0.5, R[k][1])) * rows[bi] for k in ks]
                slack[bi] = min(sl) if sl else float(hh) * 0.3
            total = sum(slack.values())
            if total < 0: continue
            share = total / len(blocks)
            new = pg
            for hh, bi in blocks:
                nh = float(hh) - slack[bi] + share
                new = new.replace(f'<div style="height:{hh}px" data-bi="{bi}"', f'<div style="height:{nh:.3f}px" data-bi="{bi}"', 1)
            if new != pg: h = h.replace(pg, new, 1); changed = True
        if not changed: break
    return h, short


def refill(h, base, fc):
    """every picture grown again to fill its box (the builders' step 4)."""
    import render_sheet_weasy as RW
    h0 = strip_sizes(h)
    doc = render(h0, base, fc)
    sizes = RW._picture_sizes(doc)
    return setsizes(h0, sizes) if sizes else h0


# ------------------------------------------------------------------ 5. the header (Tim, 6 Dec)
KEY_PILL = '<span class="frm kk">Answer key</span>'
KEY_TITLE = re.compile(r' · ANSWER KEY((?:<span class="trk"[^>]*>[^<]*</span>)?)<small>((?:<span class="frm">[^<]*</span>)?)')


def fix_head(h):
    """the form pill (Post-assessment) goes onto the subtitle line ("Grade 2 · G2.NBT.2 · Awsaj Academy"), so the
    header is the Name line, the title line and one line under it. A key's " · ANSWER KEY" leaves the title for a red
    "Answer key" pill on the subtitle line (6 Dec): on the title it wrapped a long title onto a second line, so the key's
    body started 26 px lower than its student page's and the key no longer fit its student page's plan (304 keys;
    g1-addition-and-subtraction standard-post-key page 2 ran 17 px into the margin)."""
    h = re.sub(r'(<span class="frm">[^<]*</span>)<small>', r'<small>\1', h)
    return KEY_TITLE.sub(lambda m: f'{m.group(1)}<small>{m.group(2)}{KEY_PILL}', h)


PBODY = re.compile(r'<div class="pbody fill" style="height:([0-9.]+)px;top:([0-9.]+)px">')


def head_tops(files, fc):
    """{file: top px the page body needs}: the bottom of each page's header as WeasyPrint lays it out (after
    move_chips and fix_head), one document per stylesheet. The tops written in the pages came from the builders'
    measure; the subtitle line ran into the score bar where the header has since grown a line."""
    import render_sheet_weasy as RW
    groups = {}
    for f in files:
        h = fix_head(move_chips(split_notes(open(f, encoding='utf-8').read())[0])[0])
        m = PBODY.search(h)
        if not m: continue
        s, _e = _pages_span(h)
        pg = page_divs(h)[0]
        groups.setdefault(re.sub(r'<title>.*?</title>', '', h[:s], flags=re.S), []).append(
            (f, pg[:pg.index('<div class="pbody')] + m.group(0) + '</div></div>', float(m.group(2))))
    out = {}
    for pre, items in groups.items():
        doc = render(pre + ''.join(x[1] for x in items) + '</div></body></html>', os.path.dirname(items[0][0]), fc)
        heads, bodies = [], []
        for pg in doc.pages:
            for b, el, _ in RW._first_boxes(pg._page_box):
                cl = RW._classes(el)
                if 'phead' in cl: heads.append(b.position_y + b.margin_height())
                if 'pbody' in cl: bodies.append(b.position_y)
        assert len(heads) == len(bodies) == len(items), (len(heads), len(bodies), len(items))
        for (f, _x, top), hb, pt in zip(items, heads, bodies): out[f] = round(top + hb - pt, 3)
    return out


def set_top(h, top):
    """the page body starts at top (px) on every page; the room it gains or loses is shared over each page's growing
    blocks. Returns (html, px the body grew)."""
    m = PBODY.search(h)
    if not m or abs(float(m.group(2)) - top) < 0.5: return h, 0
    cap, old = float(m.group(1)), float(m.group(2)); d = old - top
    h = PBODY.sub(f'<div class="pbody fill" style="height:{cap + d:.3f}px;top:{top:.3f}px">', h)
    for pg in page_divs(h):
        g = GROW.findall(pg)
        new = pg
        for hh, bi in g:
            new = new.replace(f'<div style="height:{hh}px" data-bi="{bi}"', f'<div style="height:{float(hh) + d / len(g):.3f}px" data-bi="{bi}"', 1)
        h = h.replace(pg, new, 1)
    return h, d


def match_student(h, f):
    """a key takes its student page's plan: when the key's page body starts where its student page's does, each growing
    block gets the student block's height (same data-bi). (6 Dec: g1-addition-and-subtraction standard-post-key page 2
    kept blocks 17 px taller than its body after the header moved.) Returns (html, blocks changed, on plan): on plan is
    True when the key has a student page whose body starts where the key's does (then space() must not share room
    between blocks, or the key's blocks drift off the student heights again: M1, 11 Dec)."""
    s = f[:-len('-key.html')] + '.html' if f.endswith('-key.html') else None
    if not s or not os.path.exists(s): return h, 0, False
    sh = open(s, encoding='utf-8').read()
    a, b = PBODY.search(sh), PBODY.search(h)
    if not a or not b or abs(float(a.group(2)) - float(b.group(2))) > 0.5: return h, 0, False
    want = {bi: hh for hh, bi in GROW.findall(sh)}
    n = 0
    for hh, bi in GROW.findall(h):
        if bi in want and abs(float(want[bi]) - float(hh)) > 0.05:
            h = h.replace(f'<div style="height:{hh}px" data-bi="{bi}"', f'<div style="height:{want[bi]}px" data-bi="{bi}"', 1); n += 1
    return h, n, True


# ------------------------------------------------------------------ 6. centre if there is room, else pack (Tim, 6 Dec)
GAPB = re.compile(r'<div class="gapb" style="height:[0-9.]+px"></div>')
H0 = re.compile(r'<div style="height:[0-9.]+px" (data-bi="\d+" class="[^"]*") data-h0="([0-9.]+)">')
PACK = 6       # px under a picture that fills its box (render_sheet_weasy._picture_sizes: room = box - 6): packed


def strip_space(h):
    """undo space(): the spacers out, each block back to its height before."""
    return H0.sub(lambda m: f'<div style="height:{m.group(2)}px" {m.group(1)}>', GAPB.sub('', h))


def _cell_end(pg, q):
    """index of the closing </div> of the cell with data-q q in pg, or None."""
    i = pg.find(f'data-q="{q}"')
    if i < 0: return None
    i = pg.rfind('<div', 0, i); depth = 0
    for m in re.compile(r'<div\b|</div>').finditer(pg, i):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0: return m.start()
    return None


def space(h, doc, sizes, share=True):
    """Tim, 6 Dec: "the picture must be CENTRED vertically (and horizontally) in the space below the prompt ...
    keep full size, centre them, and spread the leftover space evenly above and below the picture and the answer row.
    Only when there is NOT enough room is it fine to pack the picture tight under the prompt." doc: the pages laid
    out with the pictures unsized (as refill lays them out), sizes: their sizes (render_sheet_weasy._picture_sizes).
    The pictures keep their sizes. On each page the room a picture's box has to spare (a picture bound by its box's
    width) is shared out equally over the page's blocks with pictures, so a block whose picture fills its box gets
    some too. Then in each box the room left is spread evenly: above the picture, between it and the answer row and
    under the answer row (a spacer at the end of the box; the picture centred in its box does the rest). A picture
    with no room to spare stays packed under the prompt. share=False: no room moves between blocks. Returns (html, {"centred": n, "packed": n})."""
    import render_sheet_weasy as RW
    cells = {}                                         # page -> {bi: [[q, L, after]]}
    for pi, pg in enumerate(doc.pages):
        for b, el, anc in RW._first_boxes(pg._page_box):
            cl = RW._classes(el)
            bi = next((a.get('data-bi') for a in reversed(anc) if a.get('data-bi') is not None), None)
            if bi is None: continue
            if 'cell' in cl and el.get('data-q'):
                cells.setdefault(pi, {}).setdefault(bi, []).append([el.get('data-q'), None, False]); continue
            if 'vis' not in cl or not anc or 'cell' not in RW._classes(anc[-1]) or not anc[-1].get('data-q'): continue
            kids = [c for c in el if isinstance(c.tag, str)]
            if not kids or any(not (c.tag == 'img' or c.tag.endswith('svg')) or c.get('data-wp') not in sizes for c in kids): continue
            if sum(sizes[c.get('data-wp')][0] for c in kids) > b.padding_width() + 1: continue
            sib = [c for c in anc[-1] if isinstance(c.tag, str)]
            after = any(set(RW._classes(c)).isdisjoint({'knote', 'gapb'}) for c in sib[sib.index(el) + 1:])
            for c in cells.get(pi, {}).get(bi, []):
                if c[0] == anc[-1].get('data-q'): c[1] = b.padding_height() - max(sizes[x.get('data-wp')][1] for x in kids); c[2] = after
    pgs = page_divs(h); st = {'centred': 0, 'packed': 0}
    out = []
    for pi, pg in enumerate(pgs):
        _of, rows = block_of(pg)
        blocks = {bi: float(hh) for hh, bi in GROW.findall(pg)}
        info = cells.get(pi, {})
        pic = [bi for bi in blocks if any(c[1] is not None for c in info.get(bi, []))]
        give = {bi: max(0, min(c[1] for c in info[bi]) - PACK) for bi in pic
                if rows.get(bi, 1) == 1 and all(c[1] is not None for c in info[bi])}
        total = sum(give.values())
        d = {bi: 0.0 for bi in blocks}
        if share and len(pic) > 1 and total > 2 * PACK:
            for bi in pic: d[bi] = total / len(pic) - give.get(bi, 0)
        new = pg
        for bi, hh in blocks.items():
            if abs(d[bi]) < 0.5: d[bi] = 0; continue
            was = _fmt(pg, bi)
            new = re.sub(r'<div style="height:[0-9.]+px" (data-bi="' + bi + r'" class="[^"]*")>',
                         lambda m: f'<div style="height:{hh + d[bi]:.3f}px" {m.group(1)} data-h0="{was}">', new, count=1)
        for bi in blocks:
            for q, L, after in info.get(bi, []):
                if L is None: continue
                L += d[bi] / rows.get(bi, 1)
                if L <= 2 * PACK: st['packed'] += 1; continue
                st['centred'] += 1
                if not after: continue
                j = _cell_end(new, q)
                if j is not None: new = new[:j] + f'<div class="gapb" style="height:{L / 3:.3f}px"></div>' + new[j:]
        out.append(new)
    j, end = _pages_span(h)
    return h[:j] + ''.join(out) + h[end:], st


def _fmt(pg, bi):
    """the block's height as the page writes it"""
    return re.search(r'<div style="height:([0-9.]+)px" data-bi="' + bi + '"', pg).group(1)


# ------------------------------------------------------------------ hop charts
def hop_needs(f, h, pre_reflow, pre_swap):
    """(html with any still-fitted chart swapped for its full-size drawing, {data-wp: min height}) for a hop page:
    the charts at their full size, every other picture at least as big as before hops_reflow.py shrank it."""
    import hops_reflow as HR, hops_swap_straight as HS
    rel = os.path.relpath(f, ROOT)
    need, charts = {}, set()
    if pre_swap and os.path.exists(os.path.join(pre_swap, rel)):
        old = open(os.path.join(pre_swap, rel), encoding='utf-8').read()
        for m in HS.SVG.finditer(old):
            fit = HS.redraw(m.group(0), True)
            if fit is None: continue
            full = HS.redraw(m.group(0), False)
            k = re.search(r'data-wp="(\d+)"', full)
            if fit in h: h = h.replace(fit, full, 1)
            if k: charts.add(k.group(1)); need[k.group(1)] = HR.WH(full)[1]
    before = {}
    if pre_reflow and os.path.exists(os.path.join(pre_reflow, rel)):
        before = cur_sizes(open(os.path.join(pre_reflow, rel), encoding='utf-8').read())
    now = cur_sizes(h)
    for k, (w, hh) in now.items():
        if k in charts: continue
        need[k] = max(hh, before.get(k, (0, 0))[1])
    return h, need, charts


# ------------------------------------------------------------------ one page
def print_pdf(f, doc, notes, fc):
    """the PDF beside the page from the laid-out doc (and a key's teacher notes), as assessment_wording.reprint prints
    it. Returns (pages before, pages now), or None when the page has no PDF."""
    import render_test as RT
    from pypdf import PdfReader, PdfWriter
    import assessment_wording as AW
    pdf = f[:-5] + '.pdf'
    if not os.path.exists(pdf): return None
    old = len(PdfReader(pdf).pages)
    if not notes:
        doc.write_pdf(pdf); return old, len(doc.pages)
    body = notes[notes.index('<div class="knotes">') + len('<div class="knotes">'):notes.rindex('</div>')]
    doc.write_pdf(pdf + '.a.tmp')
    for pre in ('', AW.TIGHT):
        RT.render_notes(pre + body, pdf + '.n.tmp', fc)
        w = PdfWriter(); w.append(pdf + '.a.tmp'); w.append(pdf + '.n.tmp')
        with open(pdf + '.tmp', 'wb') as o: w.write(o)
        new = len(PdfReader(pdf + '.tmp').pages)
        if new <= old: break
    os.replace(pdf + '.tmp', pdf); os.remove(pdf + '.a.tmp'); os.remove(pdf + '.n.tmp')
    return old, new


def one(f, fc, hops=None, pdf=False, tops=None):
    h = open(f, encoding='utf-8', newline='').read()
    page, notes = split_notes(h)
    base = os.path.dirname(os.path.abspath(f))
    before = cur_sizes(page)
    page, n = move_chips(page)
    page = strip_space(fix_head(page))
    need, charts, short = {}, set(), {}
    if hops is not None:
        page, need, charts = hop_needs(f, page, *hops)
        if not charts: need = {}
    page = strip_sizes(page)
    grew = 0
    if tops and f in tops: page, grew = set_top(page, tops[f])
    page, matched, onplan = match_student(page, f)
    moved = []
    if need:
        force = None
        if f.endswith('-key.html') and os.path.exists(f[:-len('-key.html')] + '.html'):
            force = [[BI(b) for b in body_blocks(pg)] for pg in page_divs(open(f[:-len('-key.html')] + '.html', encoding='utf-8').read())]
        page, moved = plan(page, need, base, fc, force)
        page, short = reshare(page, need, base, fc)
    import render_sheet_weasy as RW
    doc0 = render(page, base, fc)                     # refill, then the room spread (one layout for both)
    sizes = RW._picture_sizes(doc0)
    if sizes: page = setsizes(page, sizes)
    sized = page
    page, sp = space(sized, doc0, sizes, share=not onplan)
    doc = render(page, base, fc)
    ov = overflow(doc)
    if ov and not onplan:                                            # the room shared over the page did not fit: spacers only
        page, sp = space(sized, doc0, sizes, share=False)
        doc = render(page, base, fc)
        ov = overflow(doc)
    if cell_over(doc) and not onplan:     # the room shared over the row ran a cell with a longer prompt out of its box (re-audit 13 Dec,
        p2, sp2 = space(sized, doc0, sizes, share=False)   # G2 MD exam Q4 line at half size): spacers only, before any picture shrinks
        d2 = render(p2, base, fc)
        if not cell_over(d2) and not overflow(d2): page, sp, doc, ov = p2, sp2, d2, []
    for _ in range(4):                    # a cell whose answer row ran out of it: its pictures shrink by the overflow
        co = cell_over(doc)
        if not co or not sizes: break
        hit = False
        for _pg, d, wps in co:
            for k in wps:
                if k in sizes and sizes[k][1] > 40:
                    f_ = max(.5, (sizes[k][1] - d - 6) / sizes[k][1])
                    # min-height 0: a least height from the picture's def (number space, detail) would keep its box as
                    # tall, so the shrink never cleared the overflow and ran 4 times (QC 15 Dec: key pictures at 1/5 size)
                    sizes[k] = (sizes[k][0] * f_, sizes[k][1] * f_, sizes[k][2] if len(sizes[k]) > 2 else None, True); hit = True
        if not hit: break
        sized = setsizes(strip_sizes(sized), sizes)
        page, sp = space(sized, doc0, sizes, share=False)
        doc = render(page, base, fc)
        ov = overflow(doc)
    for _ in range(3):                    # still out of its cell (no picture left to shrink): its answer rows a size smaller
        co = [(pg_, d, q) for pg_, d, q in cell_over_q(doc) if q]
        if not co: break
        for _pg, d, q in co: page = shrink_rows(page, q, .85)
        doc = render(page, base, fc)
        ov = overflow(doc)
    after = cur_sizes(page)
    out = page if not notes else page[:page.rindex('</body>')] + notes + page[page.rindex('</body>'):]
    if out != h: open(f, 'w', encoding='utf-8', newline='').write(out)
    pp = print_pdf(f, doc, notes, fc) if pdf else None
    smaller = [k for k in after if k in before and after[k][1] < before[k][1] - 0.5 and k not in charts]
    bigger = [k for k in after if k in before and after[k][1] > before[k][1] + 0.5]
    return dict(file=os.path.relpath(f, TESTS), chips=n, pages=len(doc.pages), overflow=ov, cell_over=[(p_, round(d / 3.78, 1)) for p_, d, _w in cell_over(doc)], pictures=len(after),
                bigger=len(bigger), smaller=smaller, short=sorted(short), charts=sorted(charts),
                chart_h={k: round(after[k][1], 1) for k in charts if k in after},
                need={k: round(v, 1) for k, v in need.items() if k in charts}, moved=moved, matched=matched, changed=out != h, pdf=pp,
                head=round(grew, 1), **sp)


def sync_pages(old_root):
    """page counts where they are written down (items.json forms, lessons/tests/index.json, the unit and rung review
    pages) for each student page whose page count differs from the same page under old_root (e.g. git archive
    origin/main lessons/tests). Returns [(page, old, new)]."""
    out = []
    idx_p = os.path.join(TESTS, 'index.json'); idx = open(idx_p, encoding='utf-8', newline='').read()
    rev = {p: open(os.path.join(TESTS, p), encoding='utf-8', newline='').read() for p in ('unit-tests.html', 'rung-tests.html')}
    for f in pages_list():
        if f.endswith('-key.html'): continue
        rel = os.path.relpath(f, TESTS).replace(os.sep, '/'); pdf = rel[:-5] + '.pdf'
        n = open(f, encoding='utf-8').read().count('<div class="page">')
        o = os.path.join(old_root, os.path.relpath(f, ROOT))
        if not os.path.exists(o) or open(o, encoding='utf-8').read().count('<div class="page">') == n: continue
        pat = re.compile(r'("paper": "' + re.escape(pdf) + r'",\s*"key": "[^"]*",\s*(?:"items": \d+,\s*)?"pages": )(\d+)')
        it_p = os.path.join(os.path.dirname(f), 'items.json')
        old = None
        if os.path.exists(it_p):
            s = open(it_p, encoding='utf-8', newline='').read(); m = pat.search(s)
            if m:
                old = int(m.group(2))
                if old != n: open(it_p, 'w', encoding='utf-8', newline='').write(pat.sub(lambda x: x.group(1) + str(n), s, 1))
        m = pat.search(idx)
        if m: old = int(m.group(2)) if old is None else old; idx = pat.sub(lambda x: x.group(1) + str(n), idx, 1)
        form = os.path.basename(rel)[:-5]
        if form in ('A', 'B'):                         # a strand assessment: "A_html": ..., "A_pages": n
            sp = re.compile(r'("' + form + r'_html": "' + re.escape(rel) + r'",\s*"' + form + r'_key_html": "[^"]*",\s*"' + form + r'_pages": )(\d+)')
            m = sp.search(idx)
            if m: old = int(m.group(2)); idx = sp.sub(lambda x: x.group(1) + str(n), idx, 1)
        if old is not None and old != n:
            out.append((rel, old, n))
            ver, fm = form.rsplit('-', 1) if '-' in form else (form, '')
            for p, t in rev.items():                   # "... · 3 / 3 pages" in the cell that links this version's papers
                i = t.find(f'href="{rel[:-5].rsplit("-", 1)[0]}-pre.pdf"')
                if i < 0: continue
                j = t.find(' pages', i)
                m = re.search(r'(\d+|\?) / (\d+|\?)$', t[i:j])
                if not m: continue
                a, b = m.group(1), m.group(2)
                a, b = (str(n), b) if fm == 'pre' else (a, str(n))
                rev[p] = t[:i + m.start()] + f'{a} / {b}' + t[j:]
    open(idx_p, 'w', encoding='utf-8', newline='').write(idx)
    for p, t in rev.items(): open(os.path.join(TESTS, p), 'w', encoding='utf-8', newline='').write(t)
    return out


LAYOUT_KEYS = {'pages', 'image'}


def items_check(old_root):
    """every lessons/tests/*/items.json against the same file under old_root (e.g. git archive origin/main
    lessons/tests): (identical, layout fields only, other) with the files in each."""
    def strip(o):
        if isinstance(o, dict): return {k: strip(v) for k, v in o.items() if k not in LAYOUT_KEYS}
        if isinstance(o, list): return [strip(x) for x in o]
        return o
    same, layout, other = [], [], []
    for f in sorted(glob.glob(os.path.join(TESTS, '*', 'items.json'))):
        rel = os.path.relpath(f, ROOT); o = os.path.join(old_root, rel)
        if not os.path.exists(o): other.append(rel + ' (new)'); continue
        a, b = open(o, encoding='utf-8').read(), open(f, encoding='utf-8').read()
        if a == b: same.append(rel)
        elif strip(json.loads(a)) == strip(json.loads(b)): layout.append(rel)
        else: other.append(rel)
    return same, layout, other


def main(a):
    if a[:1] == ['--items-check']:
        s, l, o = items_check(a[1])
        print(f'items.json: {len(s)} identical, {len(l)} differ only in layout fields ({", ".join(sorted(LAYOUT_KEYS))}), {len(o)} other')
        for x in l: print('  layout only:', x)
        for x in o: print('  OTHER:', x)
        return
    if a[:1] == ['--pages']:
        for x in sync_pages(a[1]): print('pages', *x)
        return
    pdf = '--pdf' in a; a = [x for x in a if x != '--pdf']
    hops = None
    if '--hops' in a:
        i = a.index('--hops'); hops = (a[i + 1], a[i + 2]); a = a[:i] + a[i + 3:]
    tops = None
    if '--tops' in a:                                 # head_tops for these pages, read from (or first written to) a file
        i = a.index('--tops'); tp = a[i + 1]; a = a[:i] + a[i + 2:]
        if os.path.exists(tp): tops = json.load(open(tp, encoding='utf-8'))
    files = [os.path.abspath(x) for x in a] or pages_list()
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    if tops is None:
        tops = head_tops(files, fc)
        if '--tops' in sys.argv: json.dump(tops, open(tp, 'w', encoding='utf-8'), indent=0)
    for f in files:
        print(json.dumps(one(f, fc, hops, pdf, tops)), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
