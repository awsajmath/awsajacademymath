"""Helpers for year batch yb42, G4 W19 decimals lessons (thousandths as decimals; thousandths on a place value chart;
order and compare decimals, same and any number of decimal places). Not a lesson (leading underscore).
Big, plain pictures: a Ones / Tenths / Hundredths / Thousandths chart with labeled counters (pvd, from yb37, with a
thousandths column added), a chart of several numbers lined up digit by digit (pvrows), a number line with any
number of equal steps (nline), and a row of number cards (cards). Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from defs._yb37 import _t, W, INK
from defs import _yb37_dec as D

# a thousandths column for the yb37 chart (added, nothing changed)
D.HEADS.setdefault("th", ("Thousandths", _DECT["th"], "0.001"))
D.RING.setdefault("th", _DEC["th"])
HEADS, RING = D.HEADS, D.RING
SHADE = D.SHADE


def pvd(counts, cols=("O", "t", "h", "th"), mode="counters", cw=130, r=16, per=3, dot=True):
    """the yb37 place value chart, by default Ones / Tenths / Hundredths / Thousandths."""
    return D.pvd(counts, cols=cols, mode=mode, cw=cw, r=r, per=per, dot=dot)


def _digits(num, cols):
    """digits of a number string per column key (O, t, h, th, T, H); '' where the number has no digit there."""
    s = str(num).replace(",", "")
    whole, _, dec = s.partition(".")
    out = {}
    wk = ["O", "T", "H"]
    for i, ch in enumerate(reversed(whole)):
        if i < 3: out[wk[i]] = ch
    for i, ch in enumerate(dec[:3]):
        out[["t", "h", "th"][i]] = ch
    return [out.get(c, "") for c in cols]


def pvrows(nums, cols=("O", "t", "h", "th"), cw=110, rh=62, fs=40, zeros=None, hl=None, labels=None, blank_rows=0):
    """several numbers written in one place value chart, one row each, the decimal points lined up.
    zeros: {row: [col keys]} placeholder zeros drawn in red. hl: a col key to highlight (the deciding column).
    labels: a name in front of each row. blank_rows: empty rows to write in."""
    lw = 110 if labels else 0
    hh = 44
    n = len(nums) + blank_rows
    b = ""
    for i, c in enumerate(cols):
        name, fill, _ = HEADS[c]
        x = 3 + lw + i * cw
        b += (f'<rect x="{x}" y="3" width="{cw}" height="{hh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(x + cw / 2, 3 + hh / 2 + 7, name, min(22, cw * 1.6 / len(name))))
        if hl == c:
            b += f'<rect x="{x}" y="{3 + hh}" width="{cw}" height="{n * rh}" fill="#fff3b0"/>'
    for r in range(n):
        y = 3 + hh + r * rh
        if labels and r < len(labels):
            b += _t(3 + lw / 2, y + rh / 2 + 9, labels[r], 26)
        for i, c in enumerate(cols):
            x = 3 + lw + i * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="none" stroke="{INK}" stroke-width="2"/>'
            if r < len(nums):
                d = _digits(nums[r], cols)[i]
                z = zeros and c in zeros.get(r, [])
                if z: d = "0"
                if d:
                    b += _t(x + cw / 2, y + rh / 2 + fs * 0.36, d, fs, "#d62828" if z else INK, "400")
        if "O" in cols and "t" in cols:
            k = cols.index("t")
            b += f'<circle cx="{3 + lw + k * cw}" cy="{y + rh / 2 + fs * 0.3}" r="5.5" fill="{INK}"/>'
    s = svg._svg(6 + lw + len(cols) * cw, 6 + hh + n * rh, b)
    return W(s) if blank_rows else s


def _fmt(v, dp):
    return f"{v:.{dp}f}"


def nline(lo, hi, n=10, dp=3, w=660, fs=22, labels="ends", letters=None, arrows=None, boxes=(), top=70, mid=None):
    """a number line from lo to hi split into n equal steps. labels: "ends", "all" or a set of check indexes.
    letters {value: "A"}: a red dot with a letter above. arrows {value: "A"}: an arrow from above with a letter.
    boxes: check indexes with a write-in box under the line. mid: one middle check mark index drawn longer."""
    x0, x1 = 40, w - 40
    st = (x1 - x0) / n
    y = top
    b = f'<line x1="{x0 - 16}" y1="{y}" x2="{x1 + 16}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        xx = x0 + i * st
        hgt = 18 if i in (0, n) or i == mid else 12
        b += f'<line x1="{xx:.1f}" y1="{y - hgt}" x2="{xx:.1f}" y2="{y + hgt}" stroke="{INK}" stroke-width="2.4"/>'
        v = lo + (hi - lo) * i / n
        show = labels == "all" or (labels == "ends" and i in (0, n)) or (isinstance(labels, (set, list, tuple)) and i in labels)
        if i in boxes:
            b += f'<rect x="{xx - 40:.1f}" y="{y + 24}" width="80" height="42" rx="4" fill="white" stroke="#555" stroke-width="2"/>'
        elif show:
            b += _t(xx, y + 26 + fs, _fmt(v, dp), fs)
    pos = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for v, lab in (letters or {}).items():
        xx = pos(v)
        b += f'<circle cx="{xx:.1f}" cy="{y}" r="7" fill="#d62828"/>' + _t(xx, y - 26, lab, fs + 2, "#d62828")
    for v, lab in (arrows or {}).items():
        xx = pos(v)
        b += (f'<line x1="{xx:.1f}" y1="{y - 54}" x2="{xx:.1f}" y2="{y - 10}" stroke="#d62828" stroke-width="3"/>'
              f'<path d="M{xx - 7:.1f},{y - 20} L{xx:.1f},{y - 8} L{xx + 7:.1f},{y - 20}" fill="none" stroke="#d62828" stroke-width="3"/>'
              + _t(xx + 16, y - 40, lab, fs, "#d62828", anchor="start"))
    s = svg._svg(w, y + 30 + fs + (46 if boxes else 8), b)
    return W(s) if boxes else s


def cards(vals, w=None, h=64, fs=30, gap=16, fill="#fdeebd"):
    """a row of number cards (the numbers to order or compare)."""
    cwid = [max(90, len(str(v)) * fs * 0.62 + 28) for v in vals]
    W_ = sum(cwid) + gap * (len(vals) - 1) + 8
    b, x = "", 4
    for v, cwd in zip(vals, cwid):
        b += (f'<rect x="{x:.1f}" y="4" width="{cwd:.1f}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
              + _t(x + cwd / 2, 4 + h / 2 + fs * 0.36, v, fs))
        x += cwd + gap
    return svg._svg(W_, h + 8, b)
