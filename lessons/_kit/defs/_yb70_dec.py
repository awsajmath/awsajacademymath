"""Helpers for year batch yb70, decimals and money lessons (G4 W36: subtract decimals with different numbers of decimal
places; G3 W37: write money using decimals). Not a lesson (the leading underscore keeps it from auto-loading).
Big, plain pictures:
  dcol   a column subtraction (or addition) grid with place value headings (Tens, Ones, tenths, hundredths,
         thousandths), the decimal points lined up, placeholder zeros in blue, exchanges (crossed digit + small red
         digit above) and write-in boxes
  pvx    a place value chart of labeled counters with some counters crossed out (taken away)
  plank  a long bar with its length on top and a part cut off (a measure story)
Money pictures come from defs/_yb50_money.py (plain QR notes, plain coins labeled 0.25, 0.10 ...).
Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
from defs._yb70 import svgw, T, INK, RED, BLU, GREY  # noqa: F401
from defs._yb37_dec import HEADS as _H, RING as _R

HEADC = {"T": ("T", _PVT["T"]), "O": ("O", _PVT["O"]), "t": ("t", _DECT["t"]), "h": ("h", _DECT["h"]), "th": ("th", _DECT["th"])}
PH = "#1f6fd1"


def _cells(s, ni, nd):
    whole, _, dec = s.partition(".")
    whole = (" " * ni + whole)[-ni:]
    dec = (dec + " " * nd)[:nd]
    return list(whole) + list(dec)


def dcol(rows, ni=1, nd=2, sign="−", line_after=1, ex=None, cell=62, fs=40, heads=True, write=None, dots=None):
    """column method grid. rows: strings like "6.73", "1.3z" (z = a placeholder 0 drawn in blue), "?.??" (? = a
    write-in box, _ = an empty box for a placeholder). ex: {(row, col): "new digit"}: the digit there is crossed out and
    the new digit is written small in red above it. Columns: ni whole columns, then nd decimal columns.
    A row may also be a list of cells (one character each) with dots={row: column after which its point sits}
    (to show a number set out wrongly)."""
    dots = dots or {}
    keys = (["T", "O"] if ni == 2 else ["O"] if ni == 1 else ["H", "T", "O"][-ni:]) + ["t", "h", "th"][:nd]
    ex = ex or {}
    x0 = 56
    n = ni + nd
    top = 4
    b = ""
    if heads:
        for c, k in enumerate(keys):
            lab, fill = HEADC.get(k, (k, "#e9e0f5"))
            b += (f'<rect x="{x0 + c * cell}" y="{top}" width="{cell}" height="40" fill="{fill}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                  + T(x0 + c * cell + cell / 2, top + 29, lab, 26))
        top += 40
    rh = cell + (16 if ex else 0)
    wr = False
    for r, s in enumerate(rows):
        y = top + r * rh
        cs = list(s) if isinstance(s, list) else _cells(s, ni, nd)
        for c, ch in enumerate(cs):
            x = x0 + c * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{rh}" fill="white" stroke="#9db7cf" stroke-width="1.6" data-cell="0"/>'
            cy = y + rh - cell / 2 + fs * 0.36
            if ch in "?_":
                wr = True
                dash = ' stroke-dasharray="6 4"' if ch == "_" else ""
                b += (f'<rect x="{x + 8}" y="{y + rh - cell + 7}" width="{cell - 16}" height="{cell - 14}" rx="5" fill="white" '
                      f'stroke="{PH if ch == "_" else "#555"}" stroke-width="2.4"{dash}/>')
            elif ch == "z":
                b += T(x + cell / 2, cy, "0", fs, w="700", fill=PH)
            elif ch.strip():
                b += T(x + cell / 2, cy, ch, fs, w="400")
            if (r, c) in ex:
                b += (f'<line x1="{x + 14}" y1="{y + rh - 10}" x2="{x + cell - 14}" y2="{y + rh - cell + 12}" stroke="{RED}" stroke-width="3"/>'
                      + T(x + cell - 12, y + 20, ex[(r, c)], fs * 0.55, fill=RED))
        if any(ch.strip() for ch in cs):
            b += f'<circle cx="{x0 + dots.get(r, ni) * cell}" cy="{y + rh - 12}" r="6.5" fill="{INK}" data-cell="0"/>'
        if sign and r == 1:
            b += T(x0 / 2, y + rh - cell / 2 + fs * 0.36, sign, fs)
        if r == line_after:
            b += f'<line x1="{x0 - 30}" y1="{y + rh}" x2="{x0 + n * cell + 4}" y2="{y + rh}" stroke="{INK}" stroke-width="5"/>'
    if write is None:
        write = wr
    return svgw(x0 + n * cell + 10, top + len(rows) * rh + 6, b, write)


def pvx(counts, crossed=(0, 0, 0), cols=("O", "t", "h"), cw=170, r=19, per=4):
    """Ones / tenths / hundredths chart of labeled counters; `crossed` counters in each column (the last ones) are
    crossed out in red (taken away)."""
    hh = 40
    mx = max(counts) if counts else 1
    ncol = max(1, (cw - 10) // (2 * r + 6))
    rows_ = max(1, -(-mx // ncol))
    bh = rows_ * (2 * r + 6) + 16
    b = ""
    for i, (c, n) in enumerate(zip(cols, counts)):
        name, fill, lab = _H[c]
        x = 3 + i * cw
        b += (f'<rect data-cell="0" x="{x}" y="3" width="{cw}" height="{hh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + T(x + cw / 2, 3 + hh / 2 + 8, name, min(24, cw * 1.6 / len(name)))
              + f'<rect data-cell="0" x="{x}" y="{3 + hh}" width="{cw}" height="{bh}" fill="#fefefe" stroke="{INK}" stroke-width="2"/>')
        dd = 2 * r + 6
        k = min(ncol, max(n, 1))
        xs = x + cw / 2 - (k - 1) * dd / 2
        for j in range(n):
            cx, cy = xs + (j % ncol) * dd, 3 + hh + 8 + r + (j // ncol) * dd
            f2 = r * 0.95 if len(lab) <= 2 else r * 0.75 if len(lab) <= 3 else r * 0.6
            b += (f'<circle data-cell="0" cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{_R[c]}" stroke-width="2.6"/>'
                  + T(cx, cy + f2 * 0.36, lab, f2))
            if j >= n - crossed[i]:
                b += (f'<line x1="{cx - r:.1f}" y1="{cy - r:.1f}" x2="{cx + r:.1f}" y2="{cy + r:.1f}" stroke="{RED}" stroke-width="3.4"/>'
                      f'<line x1="{cx + r:.1f}" y1="{cy - r:.1f}" x2="{cx - r:.1f}" y2="{cy + r:.1f}" stroke="{RED}" stroke-width="3.4"/>')
    if "O" in cols and "t" in cols:
        k = cols.index("t")
        b += f'<circle data-cell="0" cx="{3 + k * cw}" cy="{3 + hh + bh - 12}" r="7" fill="{INK}"/>'
    return svgw(6 + len(cols) * cw, 6 + hh + bh, b)


def plank(total, cut, unit="m", w=600, h=70, fs=44, col="#c98b4f"):
    """a plank `total` long with a part `cut` off at the right (dashed, labeled); the rest is labeled '?'."""
    fc = cut / total
    xr = 10 + w * (1 - fc)
    b = (f'<line x1="10" y1="22" x2="{10 + w}" y2="22" stroke="{INK}" stroke-width="2.4"/>'
         f'<line x1="10" y1="8" x2="10" y2="28" stroke="{INK}" stroke-width="2.4"/>'
         f'<line x1="{10 + w}" y1="8" x2="{10 + w}" y2="28" stroke="{INK}" stroke-width="2.4"/>'
         + f'<rect x="{10 + w / 2 - 90}" y="0" width="180" height="40" fill="white" data-cell="0"/>'
         + T(10 + w / 2, 36, f"{total} {unit}", fs)
         + f'<rect x="10" y="52" width="{xr - 10:.1f}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
         + f'<rect x="{xr:.1f}" y="52" width="{10 + w - xr:.1f}" height="{h}" fill="#f1dcc4" stroke="{INK}" stroke-width="2.6" stroke-dasharray="8 5" data-cell="0"/>'
         + T((10 + xr) / 2, 52 + h / 2 + fs * 0.36, "?", fs + 4, fill=RED)
         + T(10 + w, 52 + h + fs + 6, f"cut off: {cut} {unit}", fs * 0.85, anchor="end"))
    return svgw(w + 20, 52 + h + fs + 16, b)
