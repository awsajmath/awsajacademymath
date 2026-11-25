"""Helpers for year batch yb59, G1 W28 money lessons (count money - notes and coins; two-step problems), taught in
Qatari money. Not a lesson (the leading underscore keeps it from auto-loading). Plain QR notes and dh coins come from
defs.g1_count_money_pence.C (values of 100 or more are riyal notes). Adds a big part-whole bar model (the whole on
top, the parts under it, "?" for the unknown) and two bar models stacked (step 1 over step 2). Every picture uses
svg._svg."""
import re
import svg
from defs._yb41 import F, INK, W, nc  # noqa: F401

PART = ("#d6ecd0", "#fdeebd", "#cfe3f6")
WHOLE = "#eef1f5"


def bar(whole, parts, vals=None, w=360, h=60, fs=30, title=None):
    """a part-whole bar model: the whole bar on top (label `whole`, "?" or None = empty), the parts under it.
    parts = labels ("QR 15", "?", None = empty). vals = sizes for the part widths (default equal)."""
    vals = vals or [1] * len(parts)
    tot = sum(vals)
    x0 = 6
    y0 = 6 + (fs + 12 if title else 0)
    b = ""
    if title:
        b += f'<text x="{x0}" y="{fs + 4}" {F} font-size="{fs * 0.8:.0f}" font-weight="700">{title}</text>'
    b += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{WHOLE}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    if whole:
        b += f'<text x="{x0 + w / 2}" y="{y0 + h / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{whole}</text>'
    x = x0
    for i, (p, v) in enumerate(zip(parts, vals)):
        pw = w * v / tot
        b += f'<rect x="{x:.1f}" y="{y0 + h}" width="{pw:.1f}" height="{h}" fill="{PART[i % 3]}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        if p:
            b += f'<text x="{x + pw / 2:.1f}" y="{y0 + h + h / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{p}</text>'
        x += pw
    return svg._svg(w + 12, y0 + 2 * h + 6, b)


def _wh(s):
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s)
    return float(m.group(1)), float(m.group(2))


def _inner(s):
    return s[s.index('>') + 1:s.rindex('</svg>')]


def two_bars(a, b_, gap=24):
    """two bar models stacked (step 1 on top, step 2 under it)."""
    (w1, h1), (w2, h2) = _wh(a), _wh(b_)
    body = f'<g>{_inner(a)}</g><g transform="translate(0,{h1 + gap})">{_inner(b_)}</g>'
    return svg._svg(max(w1, w2), h1 + gap + h2, body)
