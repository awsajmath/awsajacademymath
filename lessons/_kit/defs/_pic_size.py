"""Picture size on paper (picture fixes, shared pattern 7: "pictures drawn too small on paper").

The student sheet caps a picture with no write-in cells at the grade's picture height (--pic, about 32 mm in Grade 3),
so a chart, clock, grid or ruler the child has to read can print 2 to 3 cm wide with labels about 1 mm. paper(svg, mm)
gives that one picture a minimum height on paper (an inline min-height beats the sheet's cap, as in _g1_shapes.grid),
never wider than maxw mm. Use it only on a picture the child must read or count. The slides are not changed in a way
that matters: there the picture is already drawn large and the min-height is far below the slide's own size.

enlarge(L, [(part, index), ...], mm, maxw) applies it to problems of a lesson after the def is built (part is "ido",
"wedo", "youdo", "exit" or "prereq"; the picture is the problem's svg, or the first picture in its q or work)."""
import re


def paper(s, mm=60, maxw=170):
    """s (an svg, or html holding one) with the first picture's minimum printed height set to mm (millimeters),
    capped so the width stays within maxw mm."""
    i = s.find('<svg')
    if i < 0:
        return s
    j = s.index('>', i)
    head = s[i:j]
    if 'min-height' in head:
        return s
    vb = re.search(r'viewBox="[-0-9. ]*?([0-9.]+)[ ,]+([0-9.]+)"', head)
    if vb:
        w, h = float(vb.group(1)), float(vb.group(2))
        if w > 0 and h > 0:
            mm = min(mm, maxw * h / w)
    if 'style="' in head:
        head2 = head.replace('style="', f'style="min-height:{mm:.1f}mm;', 1)
    else:
        head2 = head.replace('<svg', f'<svg style="min-height:{mm:.1f}mm"', 1)
    return s[:i] + head2 + s[j:]


def enlarge(L, which, mm=60, maxw=170):
    for part, k in which:
        p = L[part][k]
        for key in ('svg', 'q', 'work'):
            v = p.get(key)
            if isinstance(v, str) and '<svg' in v:
                p[key] = paper(v, mm, maxw)
                break


def _is_clock(svg):
    """an analog clock face: a circle and the numbers 12, 3, 6 and 9 as text."""
    if '<circle' not in svg:
        return False
    nums = set(re.findall(r'<text\b[^>]*>\s*(\d{1,2})\s*</text>', svg))
    return {'12', '3', '6', '9'} <= nums


def _outer_svgs(s):
    """(start, end) of each top-level <svg>...</svg> in s."""
    out, i = [], 0
    while True:
        j = s.find('<svg', i)
        if j < 0:
            return out
        depth, k = 0, j
        while True:
            a, b = s.find('<svg', k), s.find('</svg>', k)
            if b < 0:
                return out
            if 0 <= a < b:
                depth += 1; k = a + 4
            else:
                depth -= 1; k = b + 6
                if depth == 0:
                    break
        out.append((j, k)); i = k


def clocks_on_paper(L, mm=45, maxw=170):
    """Tim, 4 Dec: every analog clock is at least 4.5 cm across on paper (clock.py). Gives each clock picture in a lesson's problems
    (warm-up, check, I Do, We Do, You Do, exit) a minimum printed height of mm. A picture holding a clock and more
    (2 clocks side by side, a clock and a time line) gets it too, so its clocks stay large."""
    parts = []
    for key in ('warm4', 'prereq', 'ido', 'wedo', 'youdo', 'exit'):
        parts += [p for p in (L.get(key) or []) if isinstance(p, dict)]
    for w in L.get('warm') or []:
        if isinstance(w, dict):
            parts += [v for v in (w.get('low'), w.get('high')) if isinstance(v, dict)]
    n = 0
    for p in parts:
        for key in ('svg', 'q', 'work'):
            v = p.get(key)
            if not isinstance(v, str) or '<svg' not in v:
                continue
            for a, b in reversed(_outer_svgs(v)):
                piece = v[a:b]
                if _is_clock(piece):
                    v = v[:a] + paper(piece, mm, maxw) + v[b:]
                    n += 1
            p[key] = v
    return n


# ---------------------------------------------------------------- g2-sheet-pictures (5 Dec)
# The picture a child reads (pitcher, dial, ruler, line plot, sort table, clock) is the largest thing on its card
# (DESIGN_RULES 3b). These give chosen problem pictures a minimum printed height with paper(); for a wide picture
# (wide=True) the problem also gets a full-width cell, where the sheet keeps the size up to that width
# (render_sheet2._cap_minh_cells, only pictures marked data-fullw). The sheet planner then gives the picture its room: a problem may move to
# Extra Practice (and the slides follow), so each lesson's guide3 file is realigned after a re-render.

_PARTS = ('ido', 'wedo', 'youdo', 'exit')


def _problems(L, parts, which=None):
    if which:
        return [L[part][k] for part, k in which]
    return [p for part in parts for p in (L.get(part) or []) if isinstance(p, dict)]


def focus_on_paper(L, mm=60, maxw=160, parts=_PARTS, which=None, test=None, wide=False):
    """The first picture of every problem in parts (or only the problems in which [(part, index), ...]; test(svg)
    -> bool skips others) prints at least mm tall and at most maxw mm wide (paper()). wide=True: a picture more than
    1.6 times as wide as tall also gets a full-width cell on the sheet."""
    n = 0
    for p in _problems(L, parts, which):
        for key in ('svg', 'q', 'work'):
            v = p.get(key)
            if isinstance(v, str) and '<svg' in v:
                a, b = _outer_svgs(v)[0]
                if test is None or test(v[a:b]):
                    p[key] = v[:a] + _fullw(paper(v[a:b], mm, maxw)) + v[b:]
                    if wide and _aspect(v[a:b]) > 1.6:
                        p['wide'] = True
                    n += 1
                break
    return n


def _fullw(s):
    """paper()'s min-height as data-paper-minh="mm" instead of a style: only the student sheet applies it
    (render_sheet2._paper_minh), so slides, cards and group views keep their own sizes. The picture is also marked
    data-fullw: in a full-width cell it keeps the size up to 170 mm wide (render_sheet2._cap_minh_cells)."""
    m = re.match(r'(<svg\b[^>]*?)\s*style="min-height:([0-9.]+)mm;?"', s)
    if m:
        s = f'{m.group(1)} data-paper-minh="{m.group(2)}"' + s[m.end():]
    elif 'style="min-height:' in s[:s.find('>')]:
        s = re.sub(r'min-height:([0-9.]+)mm;', r'', s, count=1).replace('<svg', '<svg data-paper-minh="%s"' % re.search(r'min-height:([0-9.]+)mm', s).group(1), 1)
    return s.replace('<svg', '<svg data-fullw="1"', 1)


def _aspect(svg):
    vb = re.search(r'viewBox="[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)[ ,]+([0-9.]+)"', svg[:svg.find('>') + 1])
    return float(vb.group(1)) / float(vb.group(2)) if vb and float(vb.group(2)) else 1.0


def _any_clock(svg):
    """a clock face with the numbers 12, 3, 6, 9 or the Roman numerals XII, III, VI, IX."""
    return _is_clock(svg) or ('<circle' in svg and all(re.search(r'>\s*' + n + r'\s*</text>', svg) for n in ('XII', 'III', 'VI', 'IX')))


def _face_part(svg):
    """the largest clock face (its biggest outlined circle; clock.py: r=94 in a 200 box) in an svg, as a share of the
    svg's height; nested <svg width viewBox> scales are followed."""
    if not _any_clock(svg):
        return None
    scales, best, H = [], 0, None
    for m in re.finditer(r'<svg\b[^>]*>|</svg>|<circle\b[^>]*\br="([0-9.]+)"[^>]*stroke=[^>]*>|<g\b[^>]*scale\(', svg):
        tag = m.group(0)
        if tag.startswith('<svg'):
            vb = re.search(r'viewBox="[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)[ ,]+([0-9.]+)"', tag)
            w = re.search(r'\swidth="([0-9.]+)"', tag)
            if H is None:
                H = float(vb.group(2)) if vb else None
                scales.append(1.0)
            else:
                scales.append(scales[-1] * (float(w.group(1)) / float(vb.group(1)) if vb and w else 1.0))
        elif tag == '</svg>':
            if scales:
                scales.pop()
        elif tag.startswith('<g'):
            return None                                   # a scaled group: size it by hand
        elif scales:
            best = max(best, 2 * float(m.group(1)) * scales[-1])
    return best / H if best and H else None


def clock_faces_on_paper(L, mm=45, maxw=170, parts=_PARTS, which=None):
    """Tim, 4 Dec: every analog clock face at least 4.5 cm across on paper. Unlike clocks_on_paper (the whole picture
    at least mm tall), a picture of 2 or 4 clocks gets the height that makes each face mm across (at most maxw wide)."""
    n = 0
    for p in _problems(L, parts, which):
        for key in ('svg', 'q', 'work'):
            v = p.get(key)
            if not isinstance(v, str) or '<svg' not in v or not _any_clock(v):
                continue
            for a, b in reversed(_outer_svgs(v)):
                f = _face_part(v[a:b])
                if f:
                    v = v[:a] + _fullw(paper(v[a:b], mm / f, maxw)) + v[b:]
                    n += 1
            p[key] = v
    return n
