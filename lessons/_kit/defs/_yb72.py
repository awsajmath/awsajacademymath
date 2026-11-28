"""Shared helpers for year batch yb72 (K W06: use a number line to 20; G1 W06: write numbers to 100 in expanded form,
write numbers to 100 in words; G1 W05 support: subtract across 10; G3 W06: use factor pairs; G4 W06: round to the
nearest 10, 100 or 1,000, multiply a 2-digit number by a 2-digit number (area model), multiply up to a 4-digit number
by a 1-digit number; G5 W06: round decimals). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb66 note and sheet helpers (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq,
nline, ...) and adds big, plain pictures: short multiplication in headed place value columns with the exchanges
written small under the answer line, a place value chart with one row of counters per group, a column fact (vertical
+ or -) for the CCSS test format. Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        raw_row, place, nc, W, T, INK, RED, YEL, GRN, BLU, tf_rows, vis, svgw, _lab, _wh, cq, nline,
                        side, num, longmult, BOX, SBOX)

HEADS = {"O": "#f8cfca", "T": "#fdeebd", "H": "#d6ecd0", "Th": "#d3e3f8", "TTh": "#e6dcf3", "HTh": "#f3e0cf"}
CNT = {k: _PV[k] for k in ("O", "T", "H", "Th", "TTh")}
VAL = {"O": "1", "T": "10", "H": "100", "Th": "1,000", "TTh": "10,000"}
NAMES = ["TTh", "Th", "H", "T", "O"]


def _box(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'


# ---------------------------------------------------------------- short multiplication (4-digit x 1-digit)
def shortmult(a, b, ans="show", ex=None, cw=60, rh=66, fs=42, heads=True, ncol=None, op="×", boxes=False):
    """a over op b in headed place value columns, a line, the answer, a line. ans: "show" (the answer in blue),
    "blank" (empty grid squares to write in), or a string right-aligned in the columns ("?" = a box for 1 digit).
    ex: exchanges as {column from the right: digit} written small in red in a strip under the answer
    (None = worked out from a × b when ans == "show"; {} = none). boxes: empty answer squares get a box."""
    t = a * b if op == "×" else (a + b if op == "+" else a - b)
    ncol = ncol or max(len(str(t)), len(str(a)), len(str(b)) + 1)
    names = NAMES[-ncol:]
    lx = 54
    y = 4
    body = ""
    if heads:
        for c, k in enumerate(names):
            body += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{HEADS[k]}" stroke="{INK}" stroke-width="1.6"/>'
                     + T(lx + c * cw + cw / 2, y + 24, k, 20 if len(k) < 3 else 17))
        y += 34
    pad = lambda s: (" " * ncol + str(s))[-ncol:]
    for r, v in enumerate((f"{a}", f"{b}")):
        v = pad(v)
        for c in range(ncol):
            body += f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="#b9c2cc" stroke-width="1.2"/>'
            if v[c].strip():
                body += T(lx + c * cw + cw / 2, y + rh / 2 + fs * 0.36, v[c], fs, w="400")
        if r == 1:
            body += T(lx / 2, y + rh / 2 + fs * 0.36, op, fs, w="400")
        y += rh
    body += f'<line x1="{lx - 12}" y1="{y}" x2="{lx + ncol * cw + 6}" y2="{y}" stroke="{INK}" stroke-width="3.5"/>'
    write = ans != "show"
    if ans == "show":
        v = pad(t)
    elif ans == "blank":
        v = " " * ncol
    else:
        v = pad(ans)
    for c in range(ncol):
        body += f'<rect x="{lx + c * cw}" y="{y + 3}" width="{cw}" height="{rh}" fill="white" stroke="#b9c2cc" stroke-width="1.2"/>'
        ch = v[c]
        if ch == "?" or (boxes and ans != "show" and not ch.strip() and c >= ncol - len(str(t))):
            body += _box(lx + c * cw + 6, y + 9, cw - 12, rh - 12)
        elif ch.strip():
            body += T(lx + c * cw + cw / 2, y + 3 + rh / 2 + fs * 0.36, ch, fs, w="400", fill=BLU if ans == "show" else INK)
    y += rh + 3
    # exchange strip
    if ex is None and ans == "show" and op == "×":
        ex, carry, s = {}, 0, str(a)
        for i, d in enumerate(reversed(s)):
            p = int(d) * b + carry
            carry = p // 10
            if carry and i + 1 < ncol:
                ex[i + 1] = str(carry)
    ex = ex or {}
    sh = 30
    for c in range(ncol):
        body += f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="{sh}" fill="#fbfbfb" stroke="#d4d9de" stroke-width="1"/>'
    for i, d in ex.items():
        c = ncol - 1 - i
        body += T(lx + c * cw + cw / 2, y + 23, d, 22, fill=RED)
    y += sh
    body += f'<line x1="{lx - 12}" y1="{y + 2}" x2="{lx + ncol * cw + 6}" y2="{y + 2}" stroke="{INK}" stroke-width="3.5"/>'
    return svgw(lx + ncol * cw + 10, y + 8, body, write)


# ---------------------------------------------------------------- place value chart: one row per group
def pvrows(n, k, cols=None, r=17, gap=5, cw=None, rh=None, write=False, total=False, fs=22):
    """a headed place value chart with k rows; every row shows n as place value counters (one row per group, so k rows
    of n = n × k). total: one more row, empty (write=True) for the students' total."""
    s = str(n)
    cols = cols or NAMES[-len(s):]
    digits = [int(ch) for ch in s.rjust(len(cols), "0")]
    mx = max(digits)
    per = 2 if mx <= 4 else 3
    cw = cw or max(76, per * (2 * r + gap) + 14)
    rows_ = max(1, (mx + per - 1) // per)
    rh = rh or rows_ * (2 * r + gap) + 10
    lx, y = 4, 4
    b = ""
    for c, k_ in enumerate(cols):
        b += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="36" fill="{HEADS[k_]}" stroke="{INK}" stroke-width="1.8"/>'
              + T(lx + c * cw + cw / 2, y + 25, k_, 22))
    y += 36
    for row in range(k):
        for c, k_ in enumerate(cols):
            x0 = lx + c * cw
            b += f'<rect x="{x0}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="1.6"/>'
            d = digits[c]
            for j in range(d):
                rr, cc = divmod(j, per)
                cx = x0 + 9 + r + cc * (2 * r + gap)
                cy = y + 7 + r + rr * (2 * r + gap)
                b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CNT[k_]}" stroke="{INK}" stroke-width="1.2" data-cell="0"/>'
                      + T(cx, cy + 5, VAL[k_] if k_ in ("O", "T") else "", 13, fill="white"))
        y += rh
    if total:
        for c, k_ in enumerate(cols):
            b += f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="{rh}" fill="#fffbe6" stroke="{INK}" stroke-width="2.4"/>'
        y += rh
    return svgw(lx * 2 + len(cols) * cw, y + 4, b, write or total)


# ---------------------------------------------------------------- column facts (G1 test format)
def vfact(top, bot, op, ans=None, cw=62, rh=70, fs=50):
    """a column fact: top over op bot, a line, the answer (None = an empty box to write in)."""
    n = max(len(str(top)), len(str(bot)), 2)
    lx = 56
    pad = lambda s: (" " * n + str(s))[-n:]
    b, y = "", 4
    for r, v in enumerate((top, bot)):
        v = pad(v)
        for c in range(n):
            if v[c].strip():
                b += T(lx + c * cw + cw / 2, y + rh / 2 + fs * 0.36, v[c], fs, w="400")
        if r == 1:
            b += T(lx / 2, y + rh / 2 + fs * 0.36, op, fs, w="400")
        y += rh
    b += f'<line x1="{lx - 40}" y1="{y + 2}" x2="{lx + n * cw + 6}" y2="{y + 2}" stroke="{INK}" stroke-width="4"/>'
    y += 8
    if ans is None:
        b += _box(lx + 4, y + 4, n * cw - 8, rh - 6)
    else:
        v = pad(ans)
        for c in range(n):
            if v[c].strip():
                b += T(lx + c * cw + cw / 2, y + rh / 2 + fs * 0.36, v[c], fs, w="400", fill=BLU)
    y += rh + 4
    return svgw(lx + n * cw + 10, y, b, ans is None)


def vfacts(items, gap=60):
    """several column facts side by side (no letters)."""
    return side(*[vfact(*it) for it in items], gap=gap)
