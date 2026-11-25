"""Percentage helpers for year batch yb70 (G5 W36: percentage of an amount one step and multi-step, percentages
missing values; WRM Year 6 Spring Block 4 Steps 7 to 9). Not a lesson (the leading underscore keeps it from
auto-loading).
Big, plain pictures for SPED / ELL students:
  pb      a percent bar model: the whole (100%) with a bracket and its amount on top, split into equal parts (10 parts of
          10%, 4 of 25%, 2 of 50%), the percent of each part under it, an amount (or "?" or a write-in box) inside
          each part, shaded parts, and a brace under some parts with a label ("30% = ?")
  ladder  "find 10%, then scale" steps in a column: 100% = 600 -> 10% = 60 -> 30% = 180 (arrows with ÷ 10, × 3)
  ptab    a percent / amount table (missing values), from the yb67 plain table
Fractions are never written with a slash: SF() writes a stacked fraction in HTML.
Every picture uses svg._svg."""
from defs._yb70 import svgw, T, _lab, INK, RED, BLU, stable  # noqa: F401
from defs._yb36 import SF  # noqa: F401

SH = "#bfe0f5"      # shaded part
SH2 = "#ffd98a"     # second shade (e.g. the 5% half part)
BAR_T = lambda total, parts=10, **k: dict({"k": "barmodel", "mode": "share", "total": total, "groups": parts,
                                           "each": round(total / parts, 2) if total is not None else "?"}, **k)
GRID_T = lambda shaded=0: {"k": "decimalgrid", "grid": 100, "shaded": shaded}
COL_T = lambda op, a, b: {"k": "column", "op": op, "a": str(a), "b": str(b)}
MC_T = lambda: {"k": "multchart"}


def _wbox(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'


def pb(parts=10, top=None, cells=None, shade=0, shade2=(), pct=True, brace=None, w=None, h=None, fs=None, half=None):
    """a percent bar. top: the whole's label over a bracket ("600", "QR 600", "?"). cells: one entry per part: text,
    "?" (red), "B" (a write-in box) or None (empty). shade: the first k parts shaded; shade2: part indexes shaded
    yellow. pct: the percent of each part under it (100 / parts). brace: (first, last, label) a brace under parts
    first..last (inclusive) with a label ("30% = ?"). half: a part index split in 2 by a dashed line (5% + 5%)."""
    w = w or (900 if parts >= 10 else 520)
    h = h or (110 if parts >= 10 else 96)
    big = 1.25 if parts >= 10 else 1
    x0 = 10
    pw = (w - 2 * x0) / parts
    fs = fs or (40 if parts <= 4 else 36)
    y0 = 72 * big if top is not None else 8
    b, write = "", False
    if top is not None:
        b += f'<path d="M{x0},{y0 - 8} v-14 H{w - x0} v14" fill="none" stroke="{INK}" stroke-width="2.6"/>'
        b += _lab(w / 2, y0 - 46 * big, top, 38 * big, RED if str(top) == "?" else INK)
    for i in range(parts):
        fill = SH if i < shade else (SH2 if i in shade2 else "#fefefe")
        x = x0 + i * pw
        b += f'<rect x="{x:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        if half == i:
            b += f'<line x1="{x + pw / 2:.1f}" y1="{y0}" x2="{x + pw / 2:.1f}" y2="{y0 + h}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>'
        c = cells[i] if cells else None
        if c == "B":
            bw = min(pw - 10, 90)
            b += _wbox(x + (pw - bw) / 2, y0 + 9, bw, h - 18)
            write = True
        elif c is not None:
            cf = fs if len(str(c)) * fs * 0.56 < pw - 6 else (pw - 6) / (len(str(c)) * 0.56)
            b += _lab(x + pw / 2, y0 + h / 2, c, cf, RED if str(c) == "?" else INK)
    y = y0 + h
    if pct:
        v = 100 / parts
        t = f"{v:g}%"
        pf = min(30, pw / (len(t) * 0.58))
        for i in range(parts):
            b += T(x0 + i * pw + pw / 2, y + 34, t, pf, w="700", fill=BLU)
        y += 46
    if brace:
        a, z, lab = brace
        xa, xz = x0 + a * pw + 4, x0 + (z + 1) * pw - 4
        b += f'<path d="M{xa:.1f},{y + 4} v12 H{xz:.1f} v-12" fill="none" stroke="{RED}" stroke-width="3"/>'
        b += f'<line x1="{(xa + xz) / 2:.1f}" y1="{y + 16}" x2="{(xa + xz) / 2:.1f}" y2="{y + 26}" stroke="{RED}" stroke-width="3"/>'
        lw = len(lab) * 34 * big * 0.3
        cx = min(max((xa + xz) / 2, lw + 6), w - lw - 6)
        b += _lab(cx, y + 52 * big, lab, 34 * big, RED)
        y += 72 * big
    return svgw(w, y + 6, b, write)


def ladder(rows, ops, fs=36, w=600):
    """'find 10%, then scale' steps down a column. rows: [("100%", "600"), ("10%", "60"), ("30%", None)];
    None = a write-in box, "?" = red. ops: the step between rows ("÷ 10", "× 3"), drawn on a blue arrow at the side."""
    rh = 84
    cw1, cw2 = 150, 170
    x1 = 20
    b, write = "", False
    for r, (p, a) in enumerate(rows):
        y = 8 + r * rh
        b += f'<rect x="{x1}" y="{y}" width="{cw1}" height="60" rx="8" fill="#dcebfa" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        b += _lab(x1 + cw1 / 2, y + 30, p, fs)
        b += _lab(x1 + cw1 + 30, y + 30, "=", fs)
        xb = x1 + cw1 + 60
        if a is None:
            b += _wbox(xb, y, cw2, 60)
            write = True
        else:
            b += f'<rect x="{xb}" y="{y}" width="{cw2}" height="60" rx="8" fill="#fefefe" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
            b += _lab(xb + cw2 / 2, y + 30, a, fs, RED if a == "?" else INK)
        if r < len(rows) - 1:
            xa = xb + cw2 + 26
            b += (f'<path d="M{xa},{y + 32} C{xa + 40},{y + 40} {xa + 40},{y + rh + 20} {xa},{y + rh + 28}" fill="none" stroke="{BLU}" stroke-width="3.4"/>'
                  f'<polygon points="{xa},{y + rh + 28} {xa + 13},{y + rh + 19} {xa + 13},{y + rh + 35}" fill="{BLU}"/>')
            b += T(xa + 50, y + rh / 2 + 40, ops[r], 30, fill=BLU, anchor="start")
    return svgw(w, 8 + len(rows) * rh - 16, b, write)


def ptab(rows, heads=("Percent", "Amount"), fs=34, cw=None):
    """a percent / amount table; None = a write-in box, '?' = red."""
    return stable(list(heads), [list(r) for r in rows], cw=cw or [190, 190], fs=fs)
