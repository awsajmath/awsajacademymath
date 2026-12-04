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
