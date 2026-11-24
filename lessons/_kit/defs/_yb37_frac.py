"""yb37 helpers for G4 W17 fractions (find the whole, fractions as operators). Not a lesson.
bar2: a bar model with its own label in each part (number, '?' box, or blank) and the whole on top (number or '?' box),
shaded parts and a stacked fraction under them (never a slash)."""
import svg
from defs._yb37 import _t, sfrac, W, INK, BAR


def bar2(parts, labs=(), total=None, shade=0, frac=None, w=520, h=56, fs=28):
    x0, y0 = 14, 56 if total is not None else 12
    pw = (w - 2 * x0) / parts
    body, write = "", False
    if total is not None:
        body += f'<path d="M{x0},{y0 - 10} v-12 H{w - x0} v12" fill="none" stroke="{INK}" stroke-width="2.4"/>'
        if total == "?":
            write = True
            body += f'<rect x="{w / 2 - 36}" y="2" width="72" height="40" rx="5" fill="white" stroke="#555" stroke-width="2"/>'
        else:
            body += _t(w / 2, y0 - 28, total, fs)
    labs = list(labs) + [None] * parts
    for i in range(parts):
        body += (f'<rect x="{x0 + i * pw:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="{BAR if i < shade else "white"}" '
                 f'stroke="{INK}" stroke-width="2.4"/>')
        lab = labs[i]
        if lab == "?":
            write = True
            bw = min(pw - 12, 62)
            body += (f'<rect x="{x0 + i * pw + (pw - bw) / 2:.1f}" y="{y0 + 9}" width="{bw:.1f}" height="{h - 18}" rx="4" '
                     f'fill="white" stroke="#555" stroke-width="2"/>')
        elif lab not in (None, ""):
            body += _t(x0 + i * pw + pw / 2, y0 + h / 2 + fs * 0.36, lab, fs)
    hh = y0 + h + 8
    if frac:
        k = max(shade, 1)
        body += (f'<path d="M{x0},{y0 + h + 8} v10 H{x0 + k * pw:.1f} v-10" fill="none" stroke="{INK}" stroke-width="2.2"/>'
                 + sfrac(x0 + k * pw / 2, y0 + h + 50, frac[0], frac[1], fs))
        hh = y0 + h + 50 + fs + 10
    s = svg._svg(w, hh, body)
    return W(s) if write else s
