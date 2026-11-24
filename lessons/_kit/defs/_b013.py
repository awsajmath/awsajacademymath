"""Shared drawings and tool setups for builder b013's Grade 3 W15 lessons (WRM Y4 Autumn Block 2, Steps 2 to 5):
add up to two 4-digit numbers (no exchange, one exchange, more than one exchange) and subtract two 4-digit numbers
(no exchange). Not a lesson (name starts with _).
pvrows(): a Th | H | T | O chart with labelled place value counters, one row per number (subtraction: one row, the
counters taken away crossed out), with an optional answer row. colm4(): the written column method on squared grid
paper with Th H T O heads, missing-digit boxes and the small exchanged 1 under the answer. bars2(): two comparison
bars. abc_line(): A to B to C distances. hexagon/pentagon shapes for the warm-up."""
from svg import _svg
from defs._g3_place_value import _counter, HEAD, F, fmt, write
from defs._wk14g3 import Q, PVT, frame, learn_note2  # noqa: F401

INK = "#222"
BLUE = "#1f6fd1"
GRID = "#9fd3ea"
KINDS = ("th", "h", "t", "o")
SHORT = ("Th", "H", "T", "O")
LONG = ("Thousands", "Hundreds", "Tens", "Ones")


def digits4(n):
    """1,025 -> (1, 0, 2, 5)"""
    s = f"{n:04d}"
    return tuple(int(c) for c in s)


def pvrows(rows, sign="+", cross=None, foot=None, cw=158, r=15, per=4):
    """Th | H | T | O chart. rows: numbers (int) or (th, h, t, o) tuples, one row each. sign: drawn left of row 2.
    cross: {col: n} crosses out the last n counters of row 1 in that column (subtraction: take away).
    foot: None (no answer row), 'boxes' (an empty row to write the answer), or a number (its digits shown)."""
    rows = [digits4(x) if isinstance(x, int) else tuple(x) for x in rows]
    cross = cross or {}
    lx = 44 if len(rows) > 1 else 4
    hh, dd = 40, 2 * r + 7
    b, y = "", 2
    for c in range(4):
        x = lx + c * cw
        b += (f'<rect x="{x}" y="{y}" width="{cw}" height="{hh}" fill="{HEAD[KINDS[c]]}" stroke="{INK}" stroke-width="1.8"/>'
              f'<text x="{x + cw / 2}" y="{y + hh / 2 + 7}" {F} font-size="20" text-anchor="middle">{LONG[c]}</text>')
    y += hh
    for ri, row in enumerate(rows):
        nr = max(1, max(-(-n // per) for n in row))
        h = nr * dd + 14
        for c in range(4):
            x = lx + c * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{h}" fill="white" stroke="{INK}" stroke-width="1.8"/>'
            n = row[c]
            k = min(per, n)
            for j in range(n):
                cx = x + cw / 2 + ((j % per) - (k - 1) / 2) * dd
                cy = y + 7 + r + (j // per) * dd
                b += _counter(round(cx, 1), round(cy, 1), r, KINDS[c])
                if ri == 0 and j >= n - cross.get(c, 0):
                    b += (f'<line x1="{cx - r - 3:.1f}" y1="{cy + r + 3:.1f}" x2="{cx + r + 3:.1f}" y2="{cy - r - 3:.1f}" '
                          f'stroke="{INK}" stroke-width="3.2"/>')
        if ri == 1 and sign:
            b += f'<text x="{lx / 2}" y="{y + h / 2 + 12}" {F} font-size="38" font-weight="700" text-anchor="middle">{sign}</text>'
        y += h
    if foot is not None:
        fh = 62
        ds = digits4(foot) if isinstance(foot, int) else None
        for c in range(4):
            x = lx + c * cw
            b += f'<rect x="{x}" y="{y + 6}" width="{cw}" height="{fh}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            if ds:
                b += f'<text x="{x + cw / 2}" y="{y + 6 + fh / 2 + 13}" {F} font-size="38" font-weight="700" text-anchor="middle">{ds[c]}</text>'
        if len(rows) > 1:
            b += f'<text x="{lx / 2}" y="{y + 6 + fh / 2 + 12}" {F} font-size="36" font-weight="700" text-anchor="middle">=</text>'
        y += fh + 6
    s = _svg(lx + 4 * cw + 3, y + 3, b)
    return write(s) if foot == "boxes" else s


def _cells(v):
    """'2151' or '125 ' or '4?03' -> 4 cells (right-aligned when shorter than 4)."""
    v = v.replace(",", "")
    return list(v.rjust(4))


def colm4(top, bot, op="+", ans=None, carry=None, cs=54, name=None, blank=False, room=None):
    """the written column method on squared grid paper: a sign column, then Th H T O.
    top / bot / ans: digit strings ('?' = a box to write a missing digit, ' ' = no digit; right-aligned when shorter).
    ans None = an empty answer row. carry = {col: '1'} small exchanged 1s under the answer (col 0 = Th).
    blank=True: the top and bottom rows are empty too (students write the numbers). name: a label above.
    room: add a row for the exchanged 1s (addition) and a spare row (default: only when carry is given)."""
    if room is None:
        room = bool(carry)
    carry = carry or {}
    ncol, x0 = 5, 4
    rows = []
    rows.append(("head", None))
    rows.append(("top", [" "] * 4 if blank else _cells(top)))
    rows.append(("bot", [" "] * 4 if blank else _cells(bot)))
    rows.append(("ans", ["?"] * 0 + ([" "] * 4 if ans is None else _cells(ans))))
    if room and op == "+":
        rows.append(("carry", None))
    if room and blank:
        rows.append(("spare", None))
    ty = 0
    b = ""
    if name:
        b += f'<text x="{x0 + ncol * cs / 2}" y="30" {F} font-size="26" font-weight="700" text-anchor="middle">{name}</text>'
        ty = 42
    H = ty + len(rows) * cs
    for i in range(ncol + 1):
        b += f'<line x1="{x0 + i * cs}" y1="{ty}" x2="{x0 + i * cs}" y2="{H}" stroke="{GRID}" stroke-width="1.6"/>'
    for j in range(len(rows) + 1):
        b += f'<line x1="{x0}" y1="{ty + j * cs}" x2="{x0 + ncol * cs}" y2="{ty + j * cs}" stroke="{GRID}" stroke-width="1.6"/>'
    fs = cs * 0.66
    write_in = blank or ans is None
    for j, (kind, cells) in enumerate(rows):
        y = ty + j * cs
        if kind == "head":
            for c in range(4):
                b += (f'<text x="{x0 + (c + 1.5) * cs}" y="{y + cs * 0.68}" {F} font-size="{cs * 0.44:.1f}" font-weight="700" '
                      f'text-anchor="middle">{SHORT[c]}</text>')
            continue
        if kind in ("top", "bot", "ans"):
            for c, v in enumerate(cells):
                cx = x0 + (c + 1.5) * cs
                if v == "?":
                    write_in = True
                    b += (f'<rect x="{cx - cs / 2 + 5}" y="{y + 5}" width="{cs - 10}" height="{cs - 10}" fill="white" '
                          f'stroke="{BLUE}" stroke-width="3"/>')
                elif v.strip():
                    b += f'<text x="{cx}" y="{y + cs * 0.75}" {F} font-size="{fs:.1f}" text-anchor="middle">{v}</text>'
        if kind == "bot":
            b += f'<text x="{x0 + cs / 2}" y="{y + cs * 0.75}" {F} font-size="{fs:.1f}" font-weight="700" text-anchor="middle">{op}</text>'
            b += f'<line x1="{x0 + cs * 0.8}" y1="{y + cs}" x2="{x0 + 5 * cs - 4}" y2="{y + cs}" stroke="{INK}" stroke-width="3"/>'
        if kind == "ans":
            b += f'<line x1="{x0 + cs * 0.8}" y1="{y + cs}" x2="{x0 + 5 * cs - 4}" y2="{y + cs}" stroke="{INK}" stroke-width="3"/>'
        if kind == "carry":
            for c, v in carry.items():
                b += (f'<text x="{x0 + (c + 1.5) * cs}" y="{y + cs * 0.5}" {F} font-size="{cs * 0.4:.1f}" fill="{BLUE}" '
                      f'font-weight="700" text-anchor="middle">{v}</text>')
    s = _svg(x0 * 2 + ncol * cs, H + 2, b)
    return write(s) if write_in else s


def side(*pics, gap=40):
    import svg
    return svg.side_by_side(*pics, gap=gap)


def bars2(top_lab, top_val, bot_lab, bot_val, W=560, h=54, unknown="bot", fs=24):
    """two comparison bars (lengths to scale). The bar named in `unknown` ('top' or 'bot') shows '?'."""
    big = max(top_val, bot_val)
    lw = 120
    sc = (W - lw - 10) / big
    b = ""
    for i, (lab, v, col) in enumerate(((top_lab, top_val, "#fde8a8"), (bot_lab, bot_val, "#cfe0f5"))):
        y = 6 + i * (h + 18)
        show = "?" if (unknown == ("top" if i == 0 else "bot")) else fmt(v)
        b += (f'<text x="{lw - 10}" y="{y + h / 2 + 8}" {F} font-size="{fs}" text-anchor="end">{lab}</text>'
              f'<rect x="{lw}" y="{y}" width="{v * sc:.1f}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
              f'<text x="{lw + v * sc / 2:.1f}" y="{y + h / 2 + 9}" {F} font-size="{fs + 2}" font-weight="700" text-anchor="middle">{show}</text>')
    return _svg(W + 4, 12 + 2 * h + 18, b)


def diff_bars(a_lab, a, b_lab, bv, W=600, h=54, fs=24):
    """two bars to compare: the longer one on top; the difference is a dashed '?' part on the shorter bar."""
    lw = 160
    sc = (W - lw - 10) / max(a, bv)
    big, small = (a, bv) if a >= bv else (bv, a)
    blab, slab = (a_lab, b_lab) if a >= bv else (b_lab, a_lab)
    b = ""
    y1, y2 = 6, 6 + h + 20
    b += (f'<text x="{lw - 10}" y="{y1 + h / 2 + 8}" {F} font-size="{fs}" text-anchor="end">{blab}</text>'
          f'<rect x="{lw}" y="{y1}" width="{big * sc:.1f}" height="{h}" fill="#cfe0f5" stroke="{INK}" stroke-width="2"/>'
          f'<text x="{lw + big * sc / 2:.1f}" y="{y1 + h / 2 + 9}" {F} font-size="{fs + 2}" font-weight="700" text-anchor="middle">{fmt(big)} m</text>'
          f'<text x="{lw - 10}" y="{y2 + h / 2 + 8}" {F} font-size="{fs}" text-anchor="end">{slab}</text>'
          f'<rect x="{lw}" y="{y2}" width="{small * sc:.1f}" height="{h}" fill="#fde8a8" stroke="{INK}" stroke-width="2"/>'
          f'<text x="{lw + small * sc / 2:.1f}" y="{y2 + h / 2 + 9}" {F} font-size="{fs + 2}" font-weight="700" text-anchor="middle">{fmt(small)} m</text>'
          f'<rect x="{lw + small * sc:.1f}" y="{y2}" width="{(big - small) * sc:.1f}" height="{h}" fill="white" stroke="{INK}" '
          f'stroke-width="2" stroke-dasharray="7,5"/>'
          f'<text x="{lw + (small + big) / 2 * sc:.1f}" y="{y2 + h / 2 + 10}" {F} font-size="{fs + 4}" font-weight="700" text-anchor="middle">?</text>')
    return _svg(W + 4, y2 + h + 6, b)


def abc_line(ab, ac, W=620, fs=24):
    """A to B to C on one straight line: A to B and A to C labelled, B to C a '?'."""
    x0, x1 = 30, W - 30
    xb = x0 + (x1 - x0) * ab / ac
    y = 90
    b = (f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="3"/>')
    for x, lab in ((x0, "A"), (xb, "B"), (x1, "C")):
        b += (f'<line x1="{x:.1f}" y1="{y - 12}" x2="{x:.1f}" y2="{y + 12}" stroke="{INK}" stroke-width="3"/>'
              f'<text x="{x:.1f}" y="{y + 42}" {F} font-size="{fs + 4}" font-weight="700" text-anchor="middle">{lab}</text>')
    b += (f'<path d="M{x0} {y - 22} L{xb:.1f} {y - 22}" stroke="{BLUE}" stroke-width="2.4"/>'
          f'<text x="{(x0 + xb) / 2:.1f}" y="{y - 32}" {F} font-size="{fs}" text-anchor="middle">{fmt(ab)} m</text>'
          f'<path d="M{xb:.1f} {y - 22} L{x1} {y - 22}" stroke="{INK}" stroke-width="2" stroke-dasharray="6,5"/>'
          f'<text x="{(xb + x1) / 2:.1f}" y="{y - 32}" {F} font-size="{fs + 4}" font-weight="700" text-anchor="middle">?</text>'
          f'<path d="M{x0} {y + 62} L{x1} {y + 62}" stroke="#c0392b" stroke-width="2.4"/>'
          f'<text x="{(x0 + x1) / 2:.1f}" y="{y + 92}" {F} font-size="{fs}" text-anchor="middle">A to C: {fmt(ac)} m</text>')
    return _svg(W, y + 102, b)


def poly(n, r=70, fill="#cfe0f5"):
    """a regular polygon with n sides (warm-up shapes)."""
    import math
    pts = " ".join(f"{r + 6 + r * math.cos(math.pi * (2 * i / n - .5)):.1f},{r + 6 + r * math.sin(math.pi * (2 * i / n - .5)):.1f}"
                   for i in range(n))
    return _svg(2 * r + 12, 2 * r + 12, f'<polygon points="{pts}" fill="{fill}" stroke="{INK}" stroke-width="3"/>')


# ---------------------------------------------------------------- tool setups (TOOLS_SPEC.md)
def CM(a, b, op="+"):
    """the column method tool, set up with the problem's numbers."""
    return {"k": "columnmethod", "op": op, "a": fmt(a), "b": fmt(b)}


def BMP(whole, parts, unit=None, answer=None):
    d = {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
    if unit: d["unit"] = unit
    if answer is not None: d["answer"] = answer
    return d


def BMC(l1, v1, l2, v2):
    return {"k": "barmodel", "mode": "compare", "bars": [{"label": l1, "value": v1}, {"label": l2, "value": v2}], "diff": "?"}


def fbar(shaded, d, wholes=1, uw=220, h=56):
    """fraction bars: `wholes` bars of d equal parts, the first `shaded` parts shaded."""
    b = ""
    for w in range(wholes):
        y = 4 + w * (h + 14)
        for i in range(d):
            k = w * d + i
            b += (f'<rect x="{4 + i * uw / d:.1f}" y="{y}" width="{uw / d:.1f}" height="{h}" '
                  f'fill="{'#8fc1ec' if k < shaded else 'white'}" stroke="{INK}" stroke-width="2.4"/>')
    return _svg(uw + 8, 8 + wholes * (h + 14) - 14, b)
