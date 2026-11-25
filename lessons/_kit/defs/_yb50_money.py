"""Helpers for year batch yb50, G3 W22 money lessons (write money using decimals; compare amounts of money).
Not a lesson (the leading underscore keeps it from auto-loading). Grade 3 money is Qatari and written as riyal
decimals (Tim, 24 Nov): plain gray QR notes ("QR 5") and plain gray coins labeled with the riyal decimal
("0.25", "0.10", "0.05", "0.01", "0.50"), no real designs. Pictures are big and uncluttered for SPED / ELL students:
money in rows, two labeled money boxes to compare, a money place value chart (QR 10 · QR 1 · 0.10 · 0.01) with
the decimal point drawn, and several amounts lined up in one chart. Every picture uses svg._svg."""
import svg
from defs._yb37 import _t, W, INK

NOTE_FILL, COIN_FILL = "#f4f4f4", "#efefef"
CR = {1: 30, 5: 33, 10: 35, 25: 38, 50: 41}          # coin radius by dirham value (bigger value, bigger coin)
MH = {"T": ("Tens", "#fdeebd", "QR 10"), "O": ("Ones", "#f8cfca", "QR 1"),
      "t": ("Tenths", "#d6ecd0", "0.10"), "h": ("Hundredths", "#d7e6f7", "0.01")}


def _note(x, y, v, w=118, h=64):
    return (f'<rect data-cell="0" x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="6" fill="{NOTE_FILL}" stroke="#333" stroke-width="2.4"/>'
            f'<rect data-cell="0" x="{x+7:.1f}" y="{y+7:.1f}" width="{w-14}" height="{h-14}" rx="4" fill="none" stroke="#999" stroke-width="1.4"/>'
            + _t(x + w / 2, y + h / 2 + 10, f"QR {v}", 28))


def _coin(cx, cy, v):
    r = CR.get(v, 34)
    return (f'<circle data-cell="0" cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{COIN_FILL}" stroke="#333" stroke-width="2.4"/>'
            + _t(cx, cy + 7.5, f"{v / 100:.2f}", 21))


def _items(notes, coins):
    return [("n", v) for v in notes] + [("c", v) for v in coins]


def _layout(items, x0, y0, per, gap=14):
    """place notes and coins in rows of `per`; returns (svg body, width, height)."""
    b, rows = "", [items[i:i + per] for i in range(0, len(items), per)] or [[]]
    rh, wmax, y = 82, 0, y0
    for row in rows:
        x = x0
        for k, v in row:
            if k == "n":
                b += _note(x, y + 9, v); x += 118 + gap
            else:
                r = CR.get(v, 34); b += _coin(x + r, y + rh / 2, v); x += 2 * r + gap
        wmax = max(wmax, x - gap - x0)
        y += rh + 6
    return b, wmax, y - y0 - 6


def mon(notes=(), coins=(), per=6):
    """notes then coins in rows of `per` (a note counts as one place)."""
    b, w, h = _layout(_items(notes, coins), 6, 4, per)
    return svg._svg(w + 12, h + 8, b)


def mbox(sets, per=4, labels="AB", gap=40):
    """money in boxes side by side, each box labeled A, B ... above it. sets = [(notes, coins), ...]."""
    b, x, H = "", 4, 0
    parts = []
    for i, (nt, cn) in enumerate(sets):
        body, w, h = _layout(_items(nt, cn), x + 14, 46, per)
        parts.append((x, w + 28, h, body, labels[i]))
        x += w + 28 + gap
        H = max(H, h)
    for x0, w, h, body, lab in parts:
        b += (f'<rect data-cell="0" x="{x0}" y="36" width="{w}" height="{H + 22}" rx="12" fill="white" stroke="#2f6fd1" stroke-width="3"/>'
              + _t(x0 + w / 2, 28, lab, 28, "#2f6fd1") + body)
    return svg._svg(x - gap + 8, H + 64, b)


def mpv(digits=None, cols=("T", "O", "t", "h"), cw=128, mode="digits"):
    """a money place value chart: Tens (QR 10) | Ones (QR 1) . Tenths (0.10) | Hundredths (0.01).
    digits: an amount string like "13.05" (mode digits) or None with mode="blank" (empty boxes to write in)."""
    hh, sh, bh = 40, 32, 84
    d = {}
    if digits:
        whole, _, dec = str(digits).partition(".")
        for i, ch in enumerate(reversed(whole)): d[["O", "T"][i]] = ch
        for i, ch in enumerate(dec[:2]): d[["t", "h"][i]] = ch
    b = ""
    for i, c in enumerate(cols):
        name, fill, val = MH[c]
        x = 3 + i * cw
        b += (f'<rect data-cell="0" x="{x}" y="3" width="{cw}" height="{hh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(x + cw / 2, 3 + hh / 2 + 8, name, min(22, cw * 1.6 / len(name)))
              + f'<rect data-cell="0" x="{x}" y="{3+hh}" width="{cw}" height="{sh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(x + cw / 2, 3 + hh + sh / 2 + 7, val, 20, weight="400")
              + f'<rect x="{x}" y="{3+hh+sh}" width="{cw}" height="{bh}" fill="white" stroke="{INK}" stroke-width="2"/>')
        if mode == "digits" and d.get(c):
            b += _t(x + cw / 2, 3 + hh + sh + bh / 2 + 17, d[c], 50, weight="400")
    if "O" in cols and "t" in cols:
        k = cols.index("t")
        b += f'<circle cx="{3 + k * cw}" cy="{3 + hh + sh + bh - 14}" r="8" fill="{INK}"/>'
    s = svg._svg(6 + len(cols) * cw, 6 + hh + sh + bh, b)
    return W(s) if mode == "blank" else s


def mrows(amounts, cols=("T", "O", "t", "h"), cw=104, rh=62, fs=40, hl=None, labels=None):
    """several amounts in one money chart, one row each, the decimal points lined up (to compare or order).
    hl: a column key shaded yellow (the column that decides)."""
    lw = 70 if labels else 0
    hh = 44
    b = ""
    for i, c in enumerate(cols):
        name, fill, val = MH[c]
        x = 3 + lw + i * cw
        b += (f'<rect data-cell="0" x="{x}" y="3" width="{cw}" height="{hh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + _t(x + cw / 2, 3 + hh / 2 + 8, val, 22))
    for r, a in enumerate(amounts):
        y = 3 + hh + r * rh
        whole, _, dec = a.partition(".")
        d = {}
        for i, ch in enumerate(reversed(whole)): d[["O", "T"][i]] = ch
        for i, ch in enumerate(dec[:2]): d[["t", "h"][i]] = ch
        if labels:
            b += _t(3 + lw / 2, y + rh / 2 + 10, labels[r], 26)
        for i, c in enumerate(cols):
            x = 3 + lw + i * cw
            fill = "#fff3a6" if c == hl else "white"
            b += f'<rect data-cell="0" x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            if d.get(c): b += _t(x + cw / 2, y + rh / 2 + fs * 0.36, d[c], fs, weight="400")
        if "O" in cols and "t" in cols:
            k = cols.index("t")
            b += f'<circle cx="{3 + lw + k * cw}" cy="{y + rh - 12}" r="6" fill="{INK}"/>'
    return svg._svg(6 + lw + len(cols) * cw, 6 + hh + len(amounts) * rh, b)


def cards(vals, h=66, fs=30, gap=18, fill="#fdeebd"):
    """a row of amount cards (to order)."""
    cw = [max(110, len(str(v)) * fs * 0.6 + 30) for v in vals]
    b, x = "", 4
    for v, w in zip(vals, cw):
        b += (f'<rect data-cell="0" x="{x:.1f}" y="4" width="{w:.1f}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
              + _t(x + w / 2, 4 + h / 2 + fs * 0.36, v, fs))
        x += w + gap
    return svg._svg(x - gap + 4, h + 8, b)


# player tools preloaded with each problem's numbers
def COINS(notes=(), coins=()):
    return {"k": "coins", "bills": list(notes), "coins": list(coins)}


def PVC(digits):
    return {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": digits}


def DG(n):
    return {"k": "decimalgrid", "shaded": n}


def CMP(a, b):
    return {"k": "compare", "a": a, "b": b, "towers": False}


def NLQ(lo, hi, step=1, marks=()):
    d = {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "all"}
    if marks: d["marks"] = list(marks)
    return d
