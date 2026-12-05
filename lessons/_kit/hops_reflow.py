"""Assessment shift charts at their old full size (Tim, 5 Dec night: "re-flow those pages so the hop charts keep their
old full size", drawing only, items unchanged).

hops_swap_straight.py --fit drew the hop charts inside the old picture's box, so the chart came out smaller. This puts
back, for each chart, the same hop drawing at the old chart's scale (hops_swap_straight.redraw without --fit: the cells
stay the size they were, the picture grows taller by the hop band) and the page re-flows around it. It needs the
pages as they were before the swap (the old straight-arrow charts) in OLD_ROOT, at the same paths:

    git archive 088277a56^ lessons/tests | tar -x -C /tmp/pre      (088277a56: the hops swap)
    python3 lessons/_kit/hops_reflow.py /tmp/pre lessons/tests/<folder>/<page>.html ...

Each old chart is redrawn with --fit (what is on the page now) and without (full size); the fitted drawing on the
page is replaced by the full-size one. A chart not found on the page is reported and left. Re-print after
(assessment_wording.py --pdf, or answer_boxes.py --pdf).
"""
import os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import hops_swap_straight as HS
import render_sheet_weasy as RW  # _top_divs

WH = lambda svg: tuple(float(re.search(rf'(?<![-\w]){k}:([0-9.]+)px', svg).group(1)) for k in ('width', 'height'))


def relayout(html, full, fitted):
    """re-flow the pages that hold a full-size chart (full / fitted: {data-wp key: (width, height) px}, the chart at its
    old scale and as it was fitted in its old box). Each sheet page is laid out like render_sheet_weasy.build_pdf: every
    .blk.grow has its height plus a share of the page's room, and every picture fills its cell's box. The chart's block
    gets the extra height the full-size chart needs; the other growing blocks on the page give it up in equal shares,
    and their pictures lose the same height (shape kept), so every box still holds its picture and the page keeps its
    size. Returns (html, pages laid out, chart keys on pages with no other block to take the room from)."""
    i = html.index('<div id="pages"'); i = html.index('>', i) + 1
    pages = RW._top_divs(html[i:])
    done, bad = 0, []
    for pg in pages:
        keys = [k for k in re.findall(r'data-wp="(\d+)"', pg) if k in full]
        if not keys: continue
        blocks = re.findall(r'<div style="height:([0-9.]+)px" data-bi="(\d+)" class="blk[^"]*\bgrow\b', pg)
        bi_of = {}
        for k in keys:
            j = pg.index(f'data-wp="{k}"')
            bi_of[k] = re.findall(r'data-bi="(\d+)"', pg[:j])[-1]
        need = {}
        for k in keys: need[bi_of[k]] = need.get(bi_of[k], 0) + full[k][1] - fitted[k][1]
        others = [(h, bi) for h, bi in blocks if bi not in need]
        if not others: bad += keys; continue       # the charts alone on their page: they stay fitted
        d = sum(need.values()) / len(others)
        new = pg
        for h, bi in blocks:
            nh = float(h) + need[bi] if bi in need else float(h) - d
            new = new.replace(f'<div style="height:{h}px" data-bi="{bi}"', f'<div style="height:{nh:.3f}px" data-bi="{bi}"', 1)
        for h, bi in others:                           # the pictures in a giving block lose d (per row of cells)
            s0 = new.index(f'data-bi="{bi}"'); s1 = new.find('data-bi="', s0 + 10); s1 = len(new) if s1 < 0 else s1
            seg = new[s0:s1]; rows = max(1, seg.count('class="row'))
            def shrink(t):
                w = re.search(r'width:([0-9.]+)px;height:([0-9.]+)px', t.group(0))
                if not w: return t.group(0)
                pw, ph = float(w.group(1)), float(w.group(2)); nh = max(ph * .5, ph - d / rows)
                return t.group(0).replace(w.group(0), f'width:{pw * nh / ph:.3f}px;height:{nh:.3f}px', 1)
            seg = re.sub(r'<(?:svg|img)\b[^>]*?data-wp="\d+"[^>]*>', shrink, seg)
            new = new[:s0] + seg + new[s1:]
        html = html.replace(pg, new, 1); done += 1
    return html, done, bad


def reflow(old_html, new_html):
    n, miss, keys, fulls, fits = 0, 0, {}, {}, {}
    for m in HS.SVG.finditer(old_html):
        fit = HS.redraw(m.group(0), True)
        if fit is None: continue
        full = HS.redraw(m.group(0), False)
        if fit not in new_html:                        # already at full size (a second run), or not on the page
            miss += full not in new_html; continue
        new_html = new_html.replace(fit, full, 1); n += 1
        k = re.search(r'data-wp="(\d+)"', full)
        if k: keys[k.group(1)] = (WH(full), WH(fit)); fulls[k.group(1)] = full; fits[k.group(1)] = fit
    if keys:
        new_html, _, bad = relayout(new_html, {k: v[0] for k, v in keys.items()}, {k: v[1] for k, v in keys.items()})
        for k in bad:                                  # put the fitted chart back
            new_html = new_html.replace(fulls[k], fits[k], 1); n -= 1; miss += 1
    return new_html, n, miss


if __name__ == '__main__':
    root, files = sys.argv[1], sys.argv[2:]
    for f in files:
        rel = os.path.relpath(os.path.abspath(f), os.path.abspath(os.path.join(B, '..', '..')))
        old = open(os.path.join(root, rel), encoding='utf-8').read()
        new = open(f, encoding='utf-8', newline='').read()
        h, n, miss = reflow(old, new)
        if h != new: open(f, 'w', encoding='utf-8', newline='').write(h)
        print(rel, n, 'charts at full size', f'({miss} kept fitted: not found, or no other block on the page)' if miss else '', flush=True)
