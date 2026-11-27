"""Shared helpers for year batch yb68, Kindergarten part (K W35: compare numbers with the same number of tens, compare
any two numbers; WRM Y1 Summer Block 4 Steps 6 and 7). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb65 note and sheet helpers and adds big, plain pictures: two numbers in base 10 (tens rods standing up,
ones cubes beside them) each in its own frame, two sets of straw bundles, and digit cards. Every picture uses svg._svg."""
import svg
from defs._yb65 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        place, nc, W, T, INK, RED, YEL, GRN, BLU, tf_rows, vis, _wh)
from defs._yb01 import tens_ones
from defs._k_w09 import bundles, trk  # noqa: F401
from defs._yb04 import cards  # noqa: F401
from defs._yb18 import group  # noqa: F401

FRAME = "#5a6b7c"


def _framed(pic, label=None, pad=16, fs=40, minw=150):
    w, h = _wh(pic)
    fw = max(w + 2 * pad, minw)
    inner, ph = place(pic, (fw - w) / 2, pad)
    fh = ph + 2 * pad
    b = f'<rect x="2" y="2" width="{fw - 4:.1f}" height="{fh - 4:.1f}" rx="10" fill="white" stroke="{FRAME}" stroke-width="2.4" data-cell="0"/>' + inner
    H = fh
    if label is not None:
        b += T(fw / 2, fh + fs + 4, str(label), fs)
        H += fs + 16
    return b, fw, H


def b10(n, s=15, label=None):
    """one number in base 10 in a frame (tens rods, then the ones in columns of 5); label = the number under it."""
    b, w, h = _framed(tens_ones(n // 10, n % 10, s=s), label)
    return nc(svg._svg(round(w), round(h), b))


def pair(a, b, s=15, labels=False, gap=60, mid=None, fs=40):
    """2 numbers in base 10 side by side, each in a frame. labels: write each number under its frame.
    mid: a sign written big between them (None = a plain gap)."""
    p1, w1, h1 = _framed(tens_ones(a // 10, a % 10, s=s), a if labels else None, fs=fs)
    p2, w2, h2 = _framed(tens_ones(b // 10, b % 10, s=s), b if labels else None, fs=fs)
    H = max(h1, h2)
    out = p1 + f'<g transform="translate({w1 + gap:.1f},0)">{p2}</g>'
    if mid:
        out += T(w1 + gap / 2, (h1 - (fs + 16 if labels else 0)) / 2 + 18, mid, 50, fill=RED)
    return nc(svg._svg(round(w1 + gap + w2), round(H), out))


def bpair(a, b, s=1.2, gap=24):
    """2 numbers as straw bundles of 10 and loose straws, each in a frame, one frame above the other."""
    p1, w1, h1 = _framed(bundles(a // 10, a % 10, s=s, per=10))
    p2, w2, h2 = _framed(bundles(b // 10, b % 10, s=s, per=10))
    out = p1 + f'<g transform="translate(0,{h1 + gap:.1f})">{p2}</g>'
    return nc(svg._svg(round(max(w1, w2)), round(h1 + gap + h2), out))


def sign(a, b):
    """a K number sentence to complete with <, > or =: a [box] b."""
    return big(f"{a} {{B}} {b}")


def rel(a, b):
    return "&lt;" if a < b else ("&gt;" if a > b else "=")


CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}
BU = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
HS = lambda *sh: {"k": "hundred", "shade": list(sh)}
