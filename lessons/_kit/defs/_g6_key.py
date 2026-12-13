"""Pictures for the three G5 key lessons with G6 content (Tim, 11 Dec: "put percents, ratios and one-step equations
into G5 as key lessons for struggling learners"; built like the area model division lessons, defs/_area_div.py).

One model per lesson, the same look on slides, sheets, keys and Tier 2-3 notes:
- percent bar (6.RP.A.3c): two bars that line up, 100% on top in 10 equal parts of 10%, the amount underneath;
  the parts we want are coloured, a brace under them names the answer;
- ratio table (6.RP.A.1, 6.RP.A.3a): one row per quantity (a colour chip names it), columns are equal groups,
  "× 3" arrows over and under the table: the same × for both rows;
- bar model for an equation (6.EE.B.7): the whole on top, the parts under it, the unknown part in orange with its
  letter; the cube balance from defs/_yb67 for the first teaching problem (Make it).
Answers in blue, parts not yet filled are short write-on lines (upto = how many are filled; 0 = blank). An answer key
(KEY env set by g6_key_keys.py) fills everything in.
"""
import os
import svg

F = 'font-family="Andika, sans-serif"'
INK = "#222"
BLU = "#1565c0"
ORG = "#e07b00"
PF = ["#cfe3f7", "#fbd9b0", "#cdebc4", "#fff0a8", "#e8d5f5"]      # same fills as the area model lessons
PS = ["#1f5fa8", "#b26a00", "#2e7d32", "#8a6d00", "#6a3fa0"]
GREY = "#f2f2f2"
KEY = lambda: bool(os.environ.get('G6_KEY'))


def fmt(n):
    if isinstance(n, float):
        n = int(n) if n == int(n) else n
    return f"{n:,}" if isinstance(n, int) else str(n)


def T(x, y, t, fs=40, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def _ln(cx, y, w, col="#111"):
    return f'<line x1="{cx - w / 2:.1f}" y1="{y:.1f}" x2="{cx + w / 2:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'


def _ans(cx, cy, t, fs, w=None):
    """an answer box (the problem's own answer) with the answer in blue (or empty)."""
    w = w or max(80, len(t) * fs * 0.6 + 30)
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - fs * 0.8:.1f}" width="{w:.1f}" height="{fs * 1.6:.1f}" rx="8" fill="#fff" '
            f'stroke="#111" stroke-width="4" data-cell="0"/>' + (T(cx, cy + fs * 0.36, t, fs, fill=BLU) if t else ""))


def _brace(x1, x2, y, h=18, col=INK):
    m = (x1 + x2) / 2
    return (f'<path d="M{x1:.1f},{y:.1f} Q{x1:.1f},{y + h:.1f} {x1 + 14:.1f},{y + h:.1f} L{m - 12:.1f},{y + h:.1f} '
            f'Q{m:.1f},{y + h:.1f} {m:.1f},{y + h * 1.8:.1f} Q{m:.1f},{y + h:.1f} {m + 12:.1f},{y + h:.1f} '
            f'L{x2 - 14:.1f},{y + h:.1f} Q{x2:.1f},{y + h:.1f} {x2:.1f},{y:.1f}" fill="none" stroke="{col}" stroke-width="3.5"/>')


# ---------------------------------------------------------------- percent bar
def pbar(total, pct, parts=10, upto=None, unit="", W=760, H=78, fs=34, brace=True, ask=True):
    """the percent bar for pct% of total: top bar 100% in `parts` equal parts (10 parts of 10%, or 4 of 25%, 2 of 50%),
    bottom bar the amount in the same parts. upto: how many amount parts show their value (None = all, 0 = none:
    write-on lines). The parts that make pct% are coloured; a brace under them asks "pct% = [ ]"."""
    each_p = 100 // parts
    k = pct // each_p
    each = total / parts
    upto = parts if upto is None or KEY() else upto
    lx = 150
    x0, y1 = lx + 14, 64
    y2 = y1 + H + 10
    cw = W / parts
    b = T(lx, y1 + H / 2 + 12, "percent", 26, fill="#465365", anchor="end")
    b += T(lx, y2 + H / 2 + 12, unit or "amount", 26, fill="#465365", anchor="end")
    b += T(x0 + W, y1 - 18, "100%", 30, fill=INK, anchor="end") + T(x0, y1 - 18, "0%", 26, fill="#465365", anchor="start")
    b += T(x0 + W, y2 + H + 40, ("QR " if unit == "riyals" else "") + fmt(total), fs, fill=INK, anchor="end")
    for i in range(parts):
        x = x0 + i * cw
        on = i < k
        b += f'<rect x="{x:.1f}" y="{y1}" width="{cw:.1f}" height="{H}" fill="{PF[0] if on else "#fff"}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
        pf = fs - 8 if parts > 4 else fs + 4
        b += T(x + cw / 2, y1 + H / 2 + pf * 0.36, f"{each_p}%", pf, w="400" if parts > 4 else "700")
        b += f'<rect x="{x:.1f}" y="{y2}" width="{cw:.1f}" height="{H}" fill="{PF[1] if on else "#fff"}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
        if i < upto:
            b += T(x + cw / 2, y2 + H / 2 + fs * 0.36, fmt(each), fs if len(fmt(each)) < 4 else fs - 6, fill=BLU)
        else:
            b += _ln(x + cw / 2, y2 + H / 2 + 18, min(cw - 22, 64), "#555")
    Ht = y2 + H + 52
    if brace and k:
        xb = x0 + k * cw
        b += _brace(x0 + 4, xb - 4, y2 + H + 8)
        if ask:
            val = fmt(each * k)
            cy = y2 + H + 82
            lab = f"{pct}% ="
            cx = x0 + k * cw / 2
            b += T(cx - 12, cy + fs * 0.36, lab, fs, anchor="end")
            if upto >= parts or KEY():
                b += _ans(cx + 60, cy, val, fs, 110)
            else:
                b += _ln(cx + 60, cy + 20, 100)          # the answer box is the problem's own (under the picture)
            Ht = cy + fs + 16
    return svg._svg(int(x0 + W + 12), int(Ht), b)


def tens_card(total, fs=30, unit=""):
    """the helper card for percents: 10% = total ÷ 10 (an orange card, like the multiples card in the area lessons)."""
    q = "QR " if unit == "riyals" else ""
    lines = [f"100% = {q}{fmt(total)}", f"10% = {q}{fmt(total)} ÷ 10", f"10% = {q}{fmt(total / 10)}"]
    rh = fs * 1.45
    w = max(len(s) for s in lines) * fs * 0.56 + 40
    h = (len(lines) + 0.9) * rh + 16
    b = f'<rect x="3" y="3" width="{w:.0f}" height="{h:.0f}" rx="12" fill="#fff6e5" stroke="#b26a00" stroke-width="3" data-cell="0"/>'
    b += T(20, 34, "FIND 10% FIRST", 19, fill="#b26a00", anchor="start")
    y = 14 + rh * 0.9
    for i, s in enumerate(lines):
        y += rh
        b += T(20, y - rh * 0.3, s, fs, fill=BLU if i == 2 else INK, anchor="start")
    return svg._svg(int(w + 6), int(h + 6), b)


# ---------------------------------------------------------------- ratio table
def chip(x, y, col, s=30):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{s}" rx="6" fill="{col}" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'


def rtable(names, rows, upto=None, arrows=(), fs=40, cw=118, rh=82, hw=None, ask=None):
    """a ratio table: names = (top name, bottom name); rows = [(a, b), ...] column by column (a value "?" is the
    unknown: an answer box). upto: columns filled in (None = all; later columns get write-on lines; the first column
    always shows). arrows = [(from col, to col, "× 3"), ...] drawn over and under the table (same × both rows).
    The colour chips match the tape diagram (tapes())."""
    n = len(rows)
    hw = hw or max(210, int(max(len(x) for x in names) * 15 + 80))
    full = upto is None
    upto = n if upto is None or KEY() else max(1, upto)
    top = 84 if arrows else 16
    x0 = hw + 10
    b = ""
    cols = (PF[0], PF[1])
    strong = ("#1f5fa8", "#b26a00")
    for r in range(2):
        y = top + r * rh
        b += f'<rect x="4" y="{y}" width="{hw}" height="{rh}" fill="{cols[r]}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
        b += chip(18, y + rh / 2 - 15, strong[r])
        nm = names[r]
        b += T(60, y + rh / 2 + 10, nm, 28 if len(nm) < 11 else 25, anchor="start")
        for c, pair in enumerate(rows):
            x = x0 + c * cw
            v = pair[r]
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="4" data-cell="0"/>'
            if v == "?":
                if ask is not None and (KEY() or full):
                    b += _ans(x + cw / 2, y + rh / 2, fmt(ask), fs - 4, cw - 22)
                else:                                     # the unknown: an orange ? (the answer box is the problem's own)
                    b += T(x + cw / 2, y + rh / 2 + fs * 0.36, "?", fs + 4, fill=ORG)
            elif c < upto or not full:                    # given amounts always show; only "?" is unknown
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, fmt(v), fs, fill=BLU if (full and c and n > 2) else INK)
            else:
                b += _ln(x + cw / 2, y + rh / 2 + 20, cw - 40, "#555")
    yb = top + 2 * rh
    for (c1, c2, lab) in arrows:
        xa, xb_ = x0 + c1 * cw + cw / 2, x0 + c2 * cw + cw / 2
        for up in (True, False):
            sgn = -1 if up else 1
            y = (top - 8) if up else (yb + 8)             # arrow ends just off the table edge
            cy = y + sgn * 48                             # the curve's control point
            mid = (xa + xb_) / 2
            b += (f'<path d="M{xa:.1f},{y:.1f} Q{mid:.1f},{cy:.1f} {xb_ - 6:.1f},{y + sgn * 6:.1f}" fill="none" stroke="{ORG}" '
                  f'stroke-width="6" stroke-linecap="round"/>')
            # a filled arrowhead pointing into the target column
            hx, hy = xb_, y
            b += (f'<polygon points="{hx:.1f},{hy:.1f} {hx - 20:.1f},{hy + sgn * 10:.1f} {hx - 6:.1f},{hy + sgn * 22:.1f}" '
                  f'fill="{ORG}" data-cell="0"/>')
            ly = (y - 36) if up else (y + 58)            # label just outside the curve's peak (peak = y ± 24)
            if lab.endswith("__"):                         # a write-on × (students fill the number)
                b += T(mid - 30, ly, "×", 40, fill=ORG) + _ln(mid + 18, ly + 4, 50, ORG)
            else:
                b += f'<rect x="{mid - 34:.1f}" y="{ly - 28:.1f}" width="68" height="36" rx="8" fill="#fff" data-cell="0"/>' + T(mid, ly + 4, lab, 40, fill=ORG)
    Ht = yb + (76 if arrows else 12)
    return svg._svg(int(x0 + n * cw + 8), int(Ht), b)


def tapes(names, a, b_, groups=1, s=44, fs=26):
    """the tape picture of a ratio: a squares then b squares per group, groups side by side in rings (Make it / See it)."""
    cols = (PF[0], PF[1]); strong = ("#1f5fa8", "#b26a00")
    gw = max(a, b_) * (s + 6) + 24
    W = groups * (gw + 18)
    body = ""
    for g in range(groups):
        gx = g * (gw + 18) + 4
        body += f'<rect x="{gx}" y="4" width="{gw}" height="{2 * s + 46}" rx="14" fill="none" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="9 7" data-cell="0"/>'
        for r, k in enumerate((a, b_)):
            for i in range(k):
                body += f'<rect x="{gx + 12 + i * (s + 6)}" y="{16 + r * (s + 12)}" width="{s}" height="{s}" rx="6" fill="{strong[r]}" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
    return svg._svg(int(W), 2 * s + 54, body)


# ---------------------------------------------------------------- bar model for an equation
def eqbar(whole, parts, W=620, H=84, fs=40, upto=None, ans=None):
    """the bar model of an equation: `whole` on top (a number or a letter), `parts` under it: numbers or a letter
    (the unknown, orange). parts may repeat the letter (4n = 20: ["n"] * 4). A letter whole (n − 3 = 9, n ÷ 4 = 5) is
    orange on top. ans: the unknown's value, shown in the key (and when upto is None on teaching slides)."""
    vals = [p if isinstance(p, (int, float)) else None for p in parts]
    known = [v for v in vals if v is not None]
    letters = [p for p in parts if not isinstance(p, (int, float))]
    # widths: proportional when we know all values (with the answer), else equal shares
    av = ans if ans is not None else (max(known) if known else 1)
    ws = [(v if v is not None else av) for v in vals]
    tot = sum(ws) or 1
    ws = [max(90, w / tot * W) for w in ws]
    sc = W / sum(ws)
    ws = [w * sc for w in ws]
    show = (upto is None) or KEY()
    x0, y1 = 10, 10
    y2 = y1 + H + 14
    b = ""
    wl = isinstance(whole, str)
    b += f'<rect x="{x0}" y="{y1}" width="{W}" height="{H}" rx="4" fill="{"#ffe2bf" if wl else GREY}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
    b += T(x0 + W / 2, y1 + H / 2 + fs * 0.36, (whole if wl else fmt(whole)), fs + 4, fill=ORG if wl else INK)
    if wl and show and ans is not None:
        b = b.replace(T(x0 + W / 2, y1 + H / 2 + fs * 0.36, whole, fs + 4, fill=ORG), T(x0 + W / 2, y1 + H / 2 + fs * 0.36 - 14, whole, fs + 4, fill=ORG))
        b += T(x0 + W / 2, y1 + H - 8, f"= {fmt(ans)}", 30, fill=BLU)
    x = x0
    for p, w in zip(parts, ws):
        lt = not isinstance(p, (int, float))
        b += f'<rect x="{x:.1f}" y="{y2}" width="{w:.1f}" height="{H}" rx="4" fill="{"#ffe2bf" if lt else PF[0]}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
        t = p if lt else fmt(p)
        b += T(x + w / 2, y2 + H / 2 + fs * 0.36 - (16 if lt and show and ans is not None else 0), t, fs, fill=ORG if lt else INK)
        if lt and show and ans is not None:
            b += T(x + w / 2, y2 + H - 8, f"= {fmt(ans)}", 30, fill=BLU)
        x += w
    return svg._svg(int(x0 + W + 10), int(y2 + H + 10), b)


def steps_card(lines, fs=28, title="SOLVE IT"):
    """a small card with the solving steps (the inverse and the check), as on the teaching slides."""
    rh = fs * 1.45
    w = max(len(s) for s in lines) * fs * 0.55 + 40
    h = (len(lines) + 0.9) * rh + 16
    b = f'<rect x="3" y="3" width="{w:.0f}" height="{h:.0f}" rx="12" fill="#fff6e5" stroke="#b26a00" stroke-width="3" data-cell="0"/>'
    b += T(20, 34, title, 19, fill="#b26a00", anchor="start")
    y = 14 + rh * 0.9
    for s in lines:
        y += rh
        if "___" in s:                                   # a write-on line (not a box: the answer box is the problem's own)
            head = s.split("___")[0]
            x = 20 + len(head) * fs * 0.55
            b += T(20, y - rh * 0.3, head, fs, anchor="start") + _ln(x + 34, y - rh * 0.3 + 4, 60, "#555")
        else:
            b += T(20, y - rh * 0.3, s, fs, anchor="start")
    return svg._svg(int(w + 6), int(h + 6), b)
