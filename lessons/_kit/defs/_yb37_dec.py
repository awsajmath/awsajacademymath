"""Helpers for year batch yb37, G4 W17 decimals lessons (decimals up to 2 decimal places; equivalent fractions and
decimals, tenths). Not a lesson (leading underscore). Big, plain pictures: a Ones / Tenths / Hundredths place value
chart with labeled counters, a hundred square shaded down the columns, a 0 to 1 decimal number line marked in tenths,
bars of 10 tenths labeled with stacked fractions or decimals, ten frames. Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from defs._yb37 import sfrac, _t, W, F, INK  # noqa: F401

HEADS = {"T": ("Tens", _PVT["T"], "10"), "O": ("Ones", _PVT["O"], "1"), "t": ("Tenths", _DECT["t"], "0.1"),
         "h": ("Hundredths", _DECT["h"], "0.01")}
RING = {"T": "#d69e00", "O": _PV["O"], "t": _DEC["t"], "h": _DEC["h"]}
SHADE = "#9ecbe8"


def pvd(counts, cols=("O", "t", "h"), mode="counters", cw=150, r=19, per=3, dot=True):
    """Ones / Tenths / Hundredths chart. counts: one value per column (int count of counters, or a digit string for
    mode="digits"). mode: counters | digits | blank (empty chart to write in). dot: a decimal point between O and t."""
    hh = 38
    if mode == "counters":                        # more rows once the counters' columns would run out of the cell
        fit = max(1, int((cw - 8) // (2 * r + 6)))
        per = max([per] + [-(-n // fit) for n in counts if isinstance(n, int) and n])
    bh = max(3, per) * (2 * r + 6) + 14 if mode == "counters" else 80
    b = ""
    for i, (c, n) in enumerate(zip(cols, counts)):
        name, fill, lab = HEADS[c]
        x = 3 + i * cw
        b += (f'<rect data-cell="0" x="{x}" y="3" width="{cw}" height="{hh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(x + cw / 2, 3 + hh / 2 + 7, name, min(22, cw * 1.55 / len(name)))
              + f'<rect x="{x}" y="{3 + hh}" width="{cw}" height="{bh}" fill="{'white' if mode == 'blank' else '#fefefe'}" stroke="{INK}" stroke-width="2"/>')
        y0 = 3 + hh
        if mode == "counters" and n:
            dd = 2 * r + 6
            ncol = (n + per - 1) // per
            xx = x + cw / 2 - (ncol - 1) * dd / 2
            for j in range(n):
                cx, cy = xx + (j // per) * dd, y0 + 8 + r + (j % per) * dd
                fs = r * 0.95 if len(lab) <= 2 else r * 0.78 if len(lab) <= 3 else r * 0.62
                b += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{RING[c]}" stroke-width="2.6"/>'
                      + _t(cx, cy + fs * 0.36, lab, fs))
        elif mode == "digits" and n is not None and str(n) != "":
            b += _t(x + cw / 2, y0 + bh / 2 + 16, n, 46, weight="400")
    if dot and "O" in cols and "t" in cols:
        k = cols.index("t")
        b += f'<circle cx="{3 + k * cw}" cy="{3 + hh + bh - 12}" r="7" fill="{INK}"/>'
    s = svg._svg(6 + len(cols) * cw, 6 + hh + bh, b)
    return W(s) if mode == "blank" else s


def hsq(n, cell=26, n2=0):
    """a hundred square (1 whole), n hundredths shaded blue, filling down the columns (3 tenths = 3 full columns);
    n2 more shaded yellow after them."""
    b = ""
    for k in range(100):
        col, row = divmod(k, 10)
        fill = SHADE if k < n else "#ffd98a" if k < n + n2 else "white"
        b += f'<rect data-cell="0" x="{4 + col * cell}" y="{4 + row * cell}" width="{cell}" height="{cell}" fill="{fill}" stroke="#555" stroke-width="1.2"/>'
    b += f'<rect x="4" y="4" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(10 * cell + 8, 10 * cell + 8, b)


def dline(lo=0, hi=1, w=640, fs=24, labels="all", letters=None, boxes=(), arrows=None, hund=False, start_tick=0, top=66):
    """a decimal number line from lo to hi with a tick at every tenth.
    labels: "all" (every tenth labeled 0.1, 0.2 ...), "ends", or a set of tick indexes to label.
    letters: {value: "A"} lettered points (dot on the line, letter above) at any hundredth.
    boxes: tick indexes with a write-in box under the line. arrows: {value: "A"} arrows with a letter, no dot (to read).
    hund: small ticks at every hundredth."""
    n = round((hi - lo) * 10)
    x0, x1 = 34, w - 34
    step = (x1 - x0) / n
    y = top
    b = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    if hund:
        for k in range(n * 10 + 1):
            if k % 10:
                xx = x0 + k * step / 10
                b += f'<line x1="{xx:.1f}" y1="{y - 7}" x2="{xx:.1f}" y2="{y + 7}" stroke="#555" stroke-width="1.4"/>'
    for i in range(n + 1):
        xx = x0 + i * step
        b += f'<line x1="{xx:.1f}" y1="{y - 16}" x2="{xx:.1f}" y2="{y + 16}" stroke="{INK}" stroke-width="2.6"/>'
        v = lo + i / 10
        txt = f"{v:g}"
        show = labels == "all" or (labels == "ends" and i in (0, n)) or (isinstance(labels, (set, list, tuple)) and i in labels)
        if i in boxes:
            b += f'<rect x="{xx - 30:.1f}" y="{y + 22}" width="60" height="40" rx="4" fill="white" stroke="#555" stroke-width="2"/>'
        elif show:
            b += _t(xx, y + 22 + fs, txt, fs)
    for v, lab in (letters or {}).items():
        xx = x0 + (v - lo) * 10 * step
        b += f'<circle cx="{xx:.1f}" cy="{y}" r="7" fill="#d62828"/>' + _t(xx, y - 26, lab, fs + 2, "#d62828")
    for v, lab in (arrows or {}).items():
        xx = x0 + (v - lo) * 10 * step
        b += (f'<line x1="{xx:.1f}" y1="{y - 52}" x2="{xx:.1f}" y2="{y - 10}" stroke="#d62828" stroke-width="3"/>'
              f'<path d="M{xx - 7:.1f},{y - 20} L{xx:.1f},{y - 8} L{xx + 7:.1f},{y - 20}" fill="none" stroke="#d62828" stroke-width="3"/>'
              + _t(xx + 16, y - 38, lab, fs, "#d62828", anchor="start"))
    s = svg._svg(w, y + 24 + fs + (44 if boxes else 8), b)
    return W(s) if boxes else s


def tbar(shade=0, lab=None, wholes=1, w=600, h=64, fs=22, shade_lab=None):
    """bars of 10 tenths (one per whole), the first `shade` tenths shaded. lab: "frac" (stacked 1/10 in every part),
    "dec" (0.1 in every part) or None."""
    pw = (w - 8) / 10
    gap = 18
    b = ""
    for wh in range(wholes):
        y = 4 + wh * (h + gap)
        for i in range(10):
            k = wh * 10 + i
            fill = SHADE if k < shade else "white"
            x = 4 + i * pw
            b += f'<rect data-cell="0" x="{x:.1f}" y="{y}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
            if lab == "frac":
                b += sfrac(x + pw / 2, y + h / 2 + 2, 1, 10, fs)
            elif lab == "dec":
                b += _t(x + pw / 2, y + h / 2 + fs * 0.36, "0.1", fs)
    return svg._svg(w, 8 + wholes * (h + gap) - gap, b)


def tframes(n, cell=40, gap=26):
    """ten frames holding n counters in all (full frames first)."""
    k = (n + 9) // 10 or 1
    b = ""
    for f in range(k):
        x0 = 4 + f * (5 * cell + gap)
        for i in range(10):
            r_, c_ = divmod(i, 5)
            x, y = x0 + c_ * cell, 4 + r_ * cell
            b += f'<rect data-cell="0" x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if f * 10 + i < n:
                b += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * 0.36}" fill="#d62828"/>'
    return svg._svg(k * (5 * cell + gap) - gap + 8, 2 * cell + 8, b)
