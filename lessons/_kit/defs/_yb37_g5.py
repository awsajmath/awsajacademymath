"""Helpers for the yb37 G5 W17 lessons (divide a fraction by an integer, divide any fraction by an integer, mixed
questions with fractions). Not a lesson (leading underscore). Big, plain fraction bars: shaded parts shared into
dashed rings, every part split into equal smaller parts, rectangles with stacked fraction side lengths.
Every picture uses svg._svg; fractions in pictures are drawn stacked (defs._yb37.sfrac), never a/b."""
import svg
from defs._yb37 import sfrac, _t, INK, BAR, BAR2

PICK = "#f4a340"


def share_bar(d, n, k, w=540, h=72, fs=26, lab=True, ans=False):
    """a bar of d equal parts, n shaded; the shaded parts are shared into k dashed rings (n/k parts in each ring).
    lab: the fraction n/d stacked under the shaded parts. ans: the first ring's parts in the answer color."""
    x0, y0 = 12, 14
    pw = (w - 2 * x0) / d
    g = n // k
    body = ""
    for i in range(d):
        fill = (PICK if (ans and i < g) else BAR) if i < n else "white"
        body += f'<rect x="{x0 + i * pw:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
    for r in range(k):
        xa = x0 + r * g * pw
        body += (f'<rect x="{xa + 4:.1f}" y="{y0 - 8}" width="{g * pw - 8:.1f}" height="{h + 16}" rx="12" fill="none" '
                 f'stroke="#2f6fd1" stroke-width="3" stroke-dasharray="9,6"/>')
    hh = y0 + h + 14
    if lab:
        body += sfrac(x0 + n * pw / 2, y0 + h + 46, n, d, fs)
        hh = y0 + h + 46 + fs + 12
    return svg._svg(w, hh, body)


def split_bar(d, shade, k, pick=0, w=540, h=72, fs=26, lab=None):
    """a bar of d equal parts (solid lines), every part split into k smaller parts (dashed). The first `shade` parts
    are shaded; in each shaded part the first `pick` small pieces are in the answer color (pick=1: the fraction ÷ k).
    lab: (n, d) stacked fraction under the bar."""
    x0, y0 = 12, 10
    pw = (w - 2 * x0) / d
    sw = pw / k
    body = ""
    for i in range(d):
        for j in range(k):
            fill = (PICK if j < pick else BAR) if i < shade else "white"
            body += f'<rect x="{x0 + i * pw + j * sw:.1f}" y="{y0}" width="{sw:.1f}" height="{h}" fill="{fill}" stroke="none"/>'
            if j:
                xx = x0 + i * pw + j * sw
                body += f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y0 + h}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6,4"/>'
        body += f'<rect x="{x0 + i * pw:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="none" stroke="{INK}" stroke-width="2.8"/>'
    hh = y0 + h + 8
    if lab:
        body += sfrac(w / 2, y0 + h + 40, lab[0], lab[1], fs)
        hh = y0 + h + 40 + fs + 12
    out = svg._svg(w, hh, body)
    return svg.whole_ring(out, x0, y0, w - 2 * x0, h) if d > 1 and shade >= d else out


def rect_pic(top, side, w=300, h=150, fs=26, fill="#d6ecd0", unit="m"):
    """a rectangle with its side lengths: top / side are (whole, n, d) tuples (whole may be None) or a plain string."""
    x0, y0 = 120, 70 + max(0, round((fs - 26) * 1.7))      # room for a big stacked fraction on top
    body = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="3"/>'

    def lab(x, y, v):
        if isinstance(v, str):
            return _t(x, y + fs * 0.36, v, fs)
        wh, n, d = v
        out = sfrac(x, y, n, d, fs, w=wh)
        bw = max(len(str(n)), len(str(d))) * fs * 0.62 + 8
        return out + _t(x + bw / 2 + 18, y + fs * 0.36, unit, fs * 0.9, weight="400")

    body += f'<path d="M{x0},{y0 - 14} H{x0 + w}" stroke="{INK}" stroke-width="2"/>'
    body += lab(x0 + w / 2, y0 - 44, top)
    body += f'<path d="M{x0 - 14},{y0} V{y0 + h}" stroke="{INK}" stroke-width="2"/>'
    body += lab(x0 - 70, y0 + h / 2, side)
    return svg._svg(x0 + w + 10, y0 + h + 10, body)
