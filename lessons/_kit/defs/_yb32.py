"""Helpers for year batch yb32 (G1 W15: parts and whole, complete symmetric shapes, order lengths, four operations
with lengths; G2 W15: subtract 10s across a 100, subtract (no exchange), compare lengths, equivalent lengths;
G4 W15: subtract fractions). Not a lesson (leading underscore).
Fraction subtraction pictures: the first fraction shaded in the common denominator, the second crossed out."""
from defs._yb17 import (conv, fs_, xeq, fbars, R, col, C1, C2, W, vis, tools_fb, tools_fl, stack)  # noqa: F401


def subbars(a, b, split=True, h=50, fs=30, unit=330, cross=True):
    """a as a fraction bar (cut into the common denominator when split), then the same bar with b's parts crossed out."""
    D, x, y, f, which = conv(a, b)
    rows = []
    if split or a[-1] == D:
        rows.append(R(D, x, fill=C1, lab=(a[-2], a[-1]), cross=y if cross else 0))
    else:
        rows.append(R(a[-1], a[-2], fill=C1, lab=(a[-2], a[-1])))
        rows.append(R(D, x, fill=C1, lab=(x, D), cross=y if cross else 0))
    return fbars(rows, unit=unit, h=h, fs=fs)


def twobars(a, b, h=46, fs=30, unit=330):
    """a over b, each in its own denominator (to compare and see the difference)."""
    return fbars([R(a[-1], a[-2], fill=C1, lab=(a[-2], a[-1])), R(b[-1], b[-2], fill=C2, lab=(b[-2], b[-1]))], unit=unit, h=h, fs=fs)


def eqs(a, b, fs=40, conv_line=True):
    """working for a − b: 'changed = □/D' then '□/D − □/D = □/D'."""
    D, x, y, f, which = conv(a, b)
    lines = []
    A, B = (a[-2], a[-1]), (b[-2], b[-1])
    if which is not None:
        ch = [a, b][which]
        if conv_line:
            lines.append(xeq([(ch[-2], ch[-1]), "=", (None, D)], fs=fs))
        if which == 0:
            A = (None, D)
        else:
            B = (None, D)
    lines.append(xeq([A, "−", B, "=", (None, D)], fs=fs))
    return W(col(*lines, gap=4))


def psub(f1, f2, bars=True, prompt=None, split=True, **kw):
    """a subtraction problem: bar picture on top (optional), the working below."""
    pic = eqs(f1, f2)
    if bars:
        pic = stack(subbars(f1, f2, split=split) if bars is True else bars, pic, gap=20)
    d = dict(prompt=prompt or f"Find {fs_(f1)} − {fs_(f2)}.", svg=pic)
    d.update(kw)
    return d


def n_sub(a, b, you=True, tools=None, **kw):
    """the teacher note for a − b."""
    D, x, y, f, which = conv(a, b)
    s = x - y
    ch = [a, b][which] if which is not None else None
    ct = f"{fs_(ch)} = {ch[-2] * f}/{D}" if ch else ""
    pt = (f"{D} is a multiple of {ch[-1]}, so make both denominators {D}: {ct}. " if ch else "") + \
        f"Now the parts are the same size, so subtract the numerators: {x}/{D} − {y}/{D} = {s}/{D}."
    st = [f"Look at the denominators: {a[-1]} and {b[-1]}."]
    if ch:
        st.append(f"Change {fs_(ch)} to {ch[-2] * f}/{D}: × {f} top and bottom.")
    st.append(f"Subtract the numerators: {x} − {y} = {s}. Keep {D}.")
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d = dict(intro=f"In this problem we find {fs_(a)} − {fs_(b)}.", point=pt, steps=st,
             ell=(f"Point to each denominator: “Same or different?” Frame: “I change {fs_(ch)} to {ch[-2] * f}/{D}.”" if ch
                  else "Frame: “The denominators are the same, so I subtract the numerators.”"),
             tier2=f"Shade {x} parts of a bar of {D}. Cross out {y} parts. Count what is left.",
             watch=f"Subtracting the denominators too ({abs(a[-2] - b[-2])}/{abs(a[-1] - b[-1])}). Response: “Do the parts change size? No. The denominator stays {D}.”",
             tools=tools or [tools_fb(D, s), tools_fl(sorted({a[-1], b[-1]}))])
    if you:
        d["tell"] = "“Make the denominators the same first. Then subtract the numerators.”"
    d.update(kw)
    return d


# ---------------------------------------------------------------- length pictures (G1, G2)
import svg as _s
_F = 'font-family="Andika, sans-serif"'
_INK = "#222"
_RED = "#C0392B"


def _t(x, y, t, fs=24, w="700", fill=_INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {_F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def _bx(x, y, w=58, h=36):
    return f'<rect x="{x - w / 2:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="4" fill="white" stroke="#555" stroke-width="1.8" data-cell="1"/>'


def dnl(top, bot, tu, bu, op=None, Wd=600, blanks=(), fs=24):
    """a double number line: one line, values `top` above (unit tu) and `bot` below (unit bu), same marks.
    blanks = indexes whose BOTTOM value is a write-in box (or ('t', i) for a top box). op: a label on a curved arrow
    from top to bottom at the right end (for example "× 100")."""
    n = len(top)
    L, R = 70, Wd - (90 if op else 30)
    y = 70
    X = lambda i: L + i * (R - L) / (n - 1)
    b = f'<line x1="{L - 20}" y1="{y}" x2="{R + 20}" y2="{y}" stroke="{_INK}" stroke-width="3"/>'
    b += _t(L - 34, y - 22, tu, fs - 2, "700", "#2f6fd1") + _t(L - 34, y + 40, bu, fs - 2, "700", "#c0392b")
    w = False
    for i in range(n):
        x = X(i)
        b += f'<line x1="{x:.1f}" y1="{y - 14}" x2="{x:.1f}" y2="{y + 14}" stroke="{_INK}" stroke-width="2.6"/>'
        if ("t", i) in blanks:
            b += _bx(x, y - 56); w = True
        else:
            b += _t(x, y - 24, top[i], fs, "700", "#2f6fd1")
        if i in blanks:
            b += _bx(x, y + 20); w = True
        else:
            b += _t(x, y + 42, bot[i], fs, "700", "#c0392b")
    if op:
        x = R + 46
        b += (f'<path d="M {x - 10} {y - 30} Q {x + 24} {y} {x - 10} {y + 30}" fill="none" stroke="{_RED}" stroke-width="3"/>'
              f'<polygon points="{x - 14},{y + 22} {x - 4},{y + 36} {x - 18},{y + 36}" fill="{_RED}"/>' + _t(x + 22, y + 8, op, 20, "700", _RED, "start"))
    s = _s._svg(Wd + (40 if op else 0), y + 64, b)
    return W(s) if w else s


def mbars(k, unit="1 m", sub="100 cm", part=None, uw=130, h=54, fs=22):
    """k equal bars side by side, each labeled `unit` inside and `sub` under it; part = (width share, label) adds
    a shorter last bar (for example half a meter: (0.5, '50 cm'))."""
    b, x = "", 6
    for i in range(k):
        b += f'<rect x="{x}" y="6" width="{uw}" height="{h}" fill="#d6ecd0" stroke="{_INK}" stroke-width="2.4"/>' + _t(x + uw / 2, 6 + h / 2 + 8, unit, fs + 2)
        b += _t(x + uw / 2, h + 38, sub, fs, "700", "#c0392b")
        x += uw
    if part:
        pw = uw * part[0]
        b += f'<rect x="{x}" y="6" width="{pw}" height="{h}" fill="#fdeebd" stroke="{_INK}" stroke-width="2.4"/>' + _t(x + pw / 2, 6 + h / 2 + 8, part[1], fs - 2)
        x += pw
    return _s._svg(x + 8, h + 48, b)


LCOL = ["#2f6fd1", "#e07b1a", "#2e9b4f", "#8b4fc9"]


def lines_abc(lengths, letters="ABC", unit=26, gap=56, lab=None, h=18, dotted=False, bars=False, start_line=True):
    """lettered lines (or bars) lined up at a start line, for comparing and ordering. lengths in units;
    lab = labels written at the right end (for example '7 cm'), None = none."""
    b, y = "", 14
    x0 = 44
    H = 14 + (len(lengths) - 1) * gap + 30           # the svg height: the start line stops at its bottom edge
    if start_line:
        b += f'<line x1="{x0}" y1="4" x2="{x0}" y2="{H - 4}" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>'
    for i, L in enumerate(lengths):
        c = LCOL[i % len(LCOL)]
        b += _t(18, y + 11, letters[i], 32)
        if bars:
            b += f'<rect x="{x0}" y="{y - 10}" width="{L * unit}" height="{h + 12}" fill="{c}" stroke="{_INK}" stroke-width="2"/>'
        else:
            dash = ' stroke-dasharray="2 12" stroke-linecap="round"' if dotted else ''
            b += f'<line x1="{x0}" y1="{y + 2}" x2="{x0 + L * unit}" y2="{y + 2}" stroke="{c}" stroke-width="{12 if dotted else 10}"{dash}/>'
        if lab:
            b += _t(x0 + L * unit + 12, y + 12, lab[i], 28, "700", _INK, "start")
        y += gap
    # wide enough for the longest line plus its label (a label like '2 m = 200 cm' needs more than a fixed 110)
    wmax = max(L * unit + x0 + (12 + _s.text_w(lab[i], 28) + 6 if lab else 16) for i, L in enumerate(lengths))
    return _s._svg(round(wmax), H, b)


import re as _re
_UNIT = _re.compile(r'(\d) (m|cm|mm|km|dirhams|dh)\b')


def nobreak(L):
    """amounts never break across lines (Tim, 24 Nov): '109 cm' -> '109&nbsp;cm' in visible text (not inside svg)."""
    def fix(s):
        parts = _re.split(r'(<svg\b.*?</svg>)', s, flags=_re.S)
        return "".join(p if p.startswith("<svg") else _UNIT.sub(r'\1&nbsp;\2', p) for p in parts)
    for k in ("warm4", "prereq", "ido", "wedo", "youdo", "exit"):
        for p in L.get(k, []):
            for f in ("q", "prompt", "work"):
                if isinstance(p.get(f), str):
                    p[f] = fix(p[f])
    return L


def towers(heights, letters="ABC", unit=34, w=76, gap=40, lab=None, cubes=True):
    """vertical towers (cube towers or plain bars) standing on one base line, a letter under each; lab = labels on top."""
    H = max(heights) * unit
    top = 36 if lab else 8
    b, x = "", 16
    for i, h in enumerate(heights):
        c = LCOL[i % len(LCOL)]
        y0 = top + H - h * unit
        if cubes:
            for k in range(h):
                b += f'<rect x="{x}" y="{y0 + k * unit}" width="{w}" height="{unit}" fill="{c}" stroke="{_INK}" stroke-width="1.6"/>'
        else:
            b += f'<rect x="{x}" y="{y0}" width="{w}" height="{h * unit}" fill="{c}" stroke="{_INK}" stroke-width="2"/>'
        if lab:
            b += _t(x + w / 2, y0 - 10, lab[i], 22)
        b += _t(x + w / 2, top + H + 32, letters[i], 26)
        x += w + gap
    b += f'<line x1="6" y1="{top + H}" x2="{x - gap + 10}" y2="{top + H}" stroke="{_INK}" stroke-width="3"/>'
    return _s._svg(x - gap + 16, top + H + 42, b)


# ---------------------------------------------------------------- parts and whole (G1)
def house(s=1.0):
    """a plain house (the whole): roof, walls, door, 2 windows, a chimney."""
    b = (f'<rect x="150" y="30" width="26" height="50" fill="#9c6b4a" stroke="{_INK}" stroke-width="2.4"/>'
         f'<polygon points="40,110 140,30 240,110" fill="#c0392b" stroke="{_INK}" stroke-width="3"/>'
         f'<rect x="56" y="110" width="168" height="130" fill="#fdeebd" stroke="{_INK}" stroke-width="3"/>'
         f'<rect x="118" y="168" width="44" height="72" fill="#2f6fd1" stroke="{_INK}" stroke-width="2.4"/>'
         f'<circle cx="153" cy="206" r="4" fill="#fdeebd"/>')
    for x in (72, 172):
        b += (f'<rect x="{x}" y="130" width="38" height="34" fill="#cfe3f7" stroke="{_INK}" stroke-width="2.4"/>'
              f'<line x1="{x + 19}" y1="130" x2="{x + 19}" y2="164" stroke="{_INK}" stroke-width="2"/>'
              f'<line x1="{x}" y1="147" x2="{x + 38}" y2="147" stroke="{_INK}" stroke-width="2"/>')
    return _s._svg(280, 250, b)


def tree():
    """a plain tree (the whole): trunk, branches, leaves."""
    b = (f'<rect x="92" y="120" width="30" height="110" fill="#9c6b4a" stroke="{_INK}" stroke-width="2.4"/>'
         f'<line x1="107" y1="150" x2="60" y2="110" stroke="#7a4a2a" stroke-width="9"/>'
         f'<line x1="107" y1="140" x2="160" y2="100" stroke="#7a4a2a" stroke-width="9"/>'
         f'<circle cx="107" cy="80" r="62" fill="#3f9b3a" stroke="{_INK}" stroke-width="2.4" opacity="0.9"/>'
         f'<circle cx="55" cy="105" r="28" fill="#3f9b3a" stroke="{_INK}" stroke-width="2"/>'
         f'<circle cx="162" cy="96" r="30" fill="#3f9b3a" stroke="{_INK}" stroke-width="2"/>')
    return _s._svg(214, 236, b).replace('width="214" height="236"', 'width="150" height="165"', 1)


def ctower(cols, s=40):
    """one cube tower (bottom to top) in the given colors: the whole, its colors are the parts."""
    n = len(cols)
    b = ""
    for i, c in enumerate(cols):
        b += f'<rect x="8" y="{6 + (n - 1 - i) * s}" width="{s}" height="{s}" fill="{c}" stroke="{_INK}" stroke-width="2"/>'
    return _s._svg(s + 16, n * s + 12, b)


def cubes_row(groups, s=40, gap=36):
    """groups of cubes side by side: groups = [(n, color), ...]."""
    b, x = "", 8
    for n, c in groups:
        for i in range(n):
            b += f'<rect x="{x}" y="6" width="{s}" height="{s}" fill="{c}" stroke="{_INK}" stroke-width="2"/>'
            x += s
        x += gap
    return _s._svg(x - gap + 8, s + 12, b)
