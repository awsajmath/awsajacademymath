"""Helpers for batch yb11 (G1 shapes W13 upgrades). Not a lesson: imported by the yb11 defs."""
import re


def landscape(s, side=44, f=1.5):
    """Widen square write-in boxes (side x side rects) in an svg to landscape boxes (f x side wide), kept centered,
    and widen the svg if a box now runs past its edge (Tim, 24 Nov: answer boxes are landscape, width >= 1.5 x height)."""
    w = side * f; d = (w - side) / 2
    def one(m):
        x = float(m.group(1)) - d
        return f'<rect x="{x:.1f}" y="{m.group(2)}" width="{w:.0f}" height="{side}"'
    pat = re.compile(r'<rect x="([-\d.]+)" y="([-\d.]+)" width="%s" height="%s"' % (side, side))
    s = pat.sub(one, s)
    xs = [float(a) for a in re.findall(r'<rect x="([-\d.]+)" y="[-\d.]+" width="%.0f"' % w, s)]
    if xs and min(xs) < 0:            # shift everything right by the overhang
        sh = -min(xs) + 2
        s = re.sub(r'(<svg[^>]*>)', lambda m: m.group(1) + f'<g transform="translate({sh:.1f},0)">', s, count=1)
        s = s[:s.rfind('</svg>')] + '</g></svg>'
        W = float(re.search(r'width="([\d.]+)"', s).group(1))
        s = re.sub(r'width="[\d.]+"', f'width="{W + 2 * sh:.0f}"', s, count=1)
        s = re.sub(r'viewBox="0 0 ([\d.]+)', lambda m: f'viewBox="0 0 {float(m.group(1)) + 2 * sh:.0f}', s, count=1)
    return s
