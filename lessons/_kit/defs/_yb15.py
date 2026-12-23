"""Shared helpers for the yb15 G2 place value lessons (WRM Y3 Autumn Block 2 Steps 3, 4 and 7):
Add and subtract 10s, Add and subtract 100s, Add 10s across a 100. Not a lesson (leading underscore).
Re-uses the G2 pictures already built: pvc() (Hundreds / Tens / Ones chart with base 10 or place value counters,
cross-outs for take away, a dashed ring for 10 tens = 1 hundred), enl() (an empty number line with labeled jumps),
track() (a big number track), plus small warm-up pictures drawn here (shapes, halves)."""
import math
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd, coins_svg  # noqa: F401
from defs._w07_g2 import pvc, enl, side, speech, W  # noqa: F401
from defs._g2_w09 import track  # noqa: F401
from defs._g2_mult import groups  # noqa: F401
from defs._g2_numberline import pick  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"


def fr(text):
    """one frame line: {B} = box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def frs(*texts):
    return "".join(fr(t) for t in texts)


def big(text):
    return f'<p class="big">{text.replace("{B}", SBOX).replace("{S}", SBOX)}</p>'


def vis(s):
    return f'<div class="vis">{s}</div>'


def w4(items):
    """4 warm-up dicts easy to hard -> (warm4, old warm rows) like the samples."""
    warm = [dict(low={k: it[k] for k in ("q", "a", "slide")}, high={k: it[k] for k in ("q", "a", "slide")}) for it in items]
    return [dict(it) for it in items], warm


def b10(h, t, o, s=8):
    """organized base 10 (flats, rods, cubes) in one row."""
    return svg.base10_hto(h, t, o, s=s)


def plus_rods(h, t, o, add, s=8, sign="+"):
    """a number in base 10, a big + sign, then `add` more tens (rods)."""
    a = svg.base10_hto(h, t, o, s=s)
    b = svg.base10_hto(0, add, 0, s=s)
    return svg.side_by_side(a, _sign(sign, 10 * s + 8), b, gap=10)


def plus_flats(h, t, o, add, s=6, sign="+"):
    a = svg.base10_hto(h, t, o, s=s)
    b = svg.base10_hto(add, 0, 0, s=s)
    return svg.side_by_side(a, _sign(sign, 10 * s + 8), b, gap=10)


def _sign(t, h, fs=40):
    return svg._svg(30, h, f'<text x="15" y="{h/2+fs*0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')


def poly(n, r=56, fill="#cfe3f7"):
    """a regular polygon with n sides."""
    c = r + 6
    pts = " ".join(f"{c + r*math.sin(2*math.pi*i/n):.1f},{c - r*math.cos(2*math.pi*i/n):.1f}" for i in range(n))
    return svg._svg(2 * c, 2 * c, f'<polygon points="{pts}" fill="{fill}" stroke="{INK}" stroke-width="3"/>')


def halves(shaded=1, parts=2, w=200, h=90, fill="#9ecbe8"):
    """a rectangle cut into equal columns, the first `shaded` filled."""
    pw = w / parts
    b = ""
    for i in range(parts):
        b += f'<rect x="{4+i*pw:.1f}" y="4" width="{pw:.1f}" height="{h}" fill="{fill if i < shaded else "white"}" stroke="{INK}" stroke-width="3"/>'
    out = svg._svg(w + 8, h + 8, b)
    return svg.whole_ring(out, 4, 4, w, h) if shaded >= parts else out


def nl_tool(a, b, jumps, step=10, labels=None):
    """player number line tool set to a bridge: jumps = [(from, to), ...]."""
    js = [[x, y, ("+" if y > x else "−") + str(abs(y - x))] for x, y in jumps]
    return {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels or sorted({a, b} | {y for _, y in jumps}), "jumps": js}


def PV(n, show="hidden"):
    return {"k": "pvchart", "digits": n, "show": show}


def pvs(h, t, o, kind="c", add=(0, 0, 0), cross=(0, 0, 0), heads=True, r=15):
    """a compact Hundreds / Tens / Ones chart, small enough for a half-width cell.
    kind 'c' = place value counters (100 green, 10 yellow, 1 red), 'b' = base 10 (flats, rods, cubes).
    add = (h, t, o): extra pieces drawn after the number inside a dashed blue ring (the amount added).
    cross = (h, t, o): cross out the last n pieces of each place (taken away)."""
    from defs._w07_g2 import _counter, _xline, HEAD, NAME, _piece
    BL = "#1f5fbf"
    if kind == "c":
        d = 2 * r + 6
        per, px, py, iw, ih, cw = (2, 2, 2), (d,) * 3, (d,) * 3, (2 * r,) * 3, (2 * r,) * 3, (104, 104, 104)
    else:
        per, px, py, iw, ih, cw = (1, 5, 2), (46, 15, 19), (46, 46, 19), (40, 9, 14), (40, 40, 14), (104, 104, 70)
    n0 = (h, t, o)
    tot = [n0[c] + add[c] for c in range(3)]
    hh = 34 if heads else 0
    # the added pieces start on a new row, so the dashed ring holds only them (audit G2: a ring around a part-row took in
    # pieces of the start number: 8 of 13 tens ringed for 380 + 50, 4 hundreds for 351 + 300)
    st = [(-(-n0[c] // per[c]) * per[c] if add[c] else n0[c]) for c in range(3)]
    slots = [st[c] + add[c] for c in range(3)]
    rowsn = [-(-slots[c] // per[c]) if slots[c] else 1 for c in range(3)]
    bh = max(rowsn[c] * py[c] - (py[c] - ih[c]) for c in range(3)) + 18
    if kind == "b" and add[1]:
        bh += 4
    b, x = "", 3
    for c in range(3):
        if heads:
            b += (f'<rect x="{x}" y="3" width="{cw[c]}" height="{hh}" fill="{HEAD[c]}" stroke="{INK}" stroke-width="2"/>'
                  f'<text x="{x+cw[c]/2}" y="{3+hh/2+7}" {F} font-size="{17 if cw[c] > 80 else 15}" font-weight="700" text-anchor="middle">{NAME[c]}</text>')
        b += f'<rect x="{x}" y="{3+hh}" width="{cw[c]}" height="{bh}" fill="white" stroke="{INK}" stroke-width="2"/>'
        k = max(min(n0[c], per[c]), min(add[c], per[c])) if add[c] else min(per[c], tot[c])
        x0 = x + (cw[c] - ((k - 1) * px[c] + iw[c])) / 2
        y0 = 3 + hh + 9
        new = []
        for i in range(tot[c]):
            j = i if i < n0[c] else st[c] + i - n0[c]
            px_, py_ = x0 + (j % per[c]) * px[c], y0 + (j // per[c]) * py[c]
            if kind == "c":
                b += _counter(px_ + r, py_ + r, r, c)
            else:
                b += _piece("b", c, px_, py_)
            if i < n0[c] and i >= n0[c] - cross[c]:
                b += _xline(px_ - 3, py_ + ih[c] + 3, px_ + iw[c] + 3, py_ - 3)
            if i >= n0[c]:
                new.append((px_, py_))
        if new:
            x1 = min(a for a, _ in new) - 4; y1 = min(q for _, q in new) - 4
            x2 = max(a for a, _ in new) + iw[c] + 4; y2 = max(q for _, q in new) + ih[c] + 4
            b += f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2-x1:.1f}" height="{y2-y1:.1f}" rx="7" fill="none" stroke="{BL}" stroke-width="2.6" stroke-dasharray="6,4"/>'
        x += cw[c]
    return svg._svg(x + 3, 6 + hh + bh, b)


def roomy(pic):
    """give a key picture the sheet's bigger minimum height (marks it as a write-in picture)."""
    return W(pic)


def fh(text):
    """a frame line for a half-width cell: a little smaller type so a 3-digit sentence and its box fit the width."""
    return f'<p class="frame" style="font-size:1.05em">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'
