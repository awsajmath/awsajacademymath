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
