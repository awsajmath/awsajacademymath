"""Area model division pictures (Tim, 12 Dec: 2 new lessons, G4 4.NBT.B.6 and G5 5.NBT.B.6).
Mockups: /mnt/project-files/large/area-division/mockups/.

The look (shared by both lessons, their papers and their Tier 2-3 notes):
- the divisor on the left side (bold blue), the rectangle split into one part per partial quotient;
- each part has its own fill colour; the matching "What is left?" subtraction row beside it uses the same fill;
- the partial quotients sit on top (bold blue); the parts on top add to the quotient (sum line under the model);
- parts not yet filled in are empty answer boxes (upto = how many parts are filled in, 0 = a blank model to work in).
Parts follow place value (hundreds, then tens, then ones), unless the def passes other parts.
"""
import os
import svg

F = 'font-family="Andika, sans-serif"'
INK = "#222"
BLU = "#1565c0"
PF = ["#cfe3f7", "#fbd9b0", "#cdebc4", "#fff0a8", "#e8d5f5"]      # part fills
PS = ["#1f5fa8", "#b26a00", "#2e7d32", "#8a6d00", "#6a3fa0"]      # matching strong colours (the − signs)


def fmt(n):
    return f"{n:,}"


def T(x, y, t, fs=40, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def _box(cx, cy, w, h):
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="7" fill="#fff" '
            f'stroke="#111" stroke-width="3.5"/>')


def _ln(cx, y, w, col="#111"):
    return f'<line x1="{cx - w / 2:.1f}" y1="{y:.1f}" x2="{cx + w / 2:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'


def place_parts(dividend, dv):
    """the place value partial quotients: the biggest hundreds, then tens, then ones (584 ÷ 4 -> [100, 40, 6])."""
    q, r = divmod(dividend, dv)
    out = []
    for p in (1000, 100, 10, 1):
        k = q // p * p
        if k:
            out.append(k)
            q -= k
    return out, r


def widths(qs, W, minW):
    tot = sum(qs)
    ws = [q / tot * W for q in qs]
    for _ in range(4):
        small = [w < minW for w in ws]
        fixed = sum(small) * minW
        rest = sum(w for w, s in zip(ws, small) if not s) or 1
        ws = [minW if s else w * (W - fixed) / rest for w, s in zip(ws, small)]
    return ws


def area_div(dividend, dv, qs=None, upto=None, W=560, H=190, fs=44, minW=140, left=True, total=True, rem_box=None, blank="line"):
    """the area model for dividend ÷ dv, parts qs (default place value parts), with the "What is left?" column on the
    right and the sum line under it. upto: parts filled in (None = all, 0 = an empty model to work in).
    blank: how an empty place looks: "box" (answer boxes), "line" (a short write-on line), "open" (nothing in the model,
    an open "What is left?" space; only the quotient keeps its box).
    A remainder (dividend not a multiple of dv) shows as the last "left" row and "r" after the quotient."""
    if qs is None:
        qs, _ = place_parts(dividend, dv)
    n = len(qs)
    upto = n if upto is None or os.environ.get('AREA_DIV_KEY') else upto   # an answer key fills every part
    rem = dividend - dv * sum(qs)
    if rem_box is None:
        rem_box = rem > 0
    side, top = 96, 84
    x0 = side + 10
    ws = widths(qs, W, minW)
    b = T(side / 2 + 4, top + H / 2 + fs * 0.36, fmt(dv), fs + 8, fill=BLU)
    x = x0
    for i, (q, w) in enumerate(zip(qs, ws)):
        f = i < upto
        b += f'<rect x="{x:.1f}" y="{top}" width="{w:.1f}" height="{H}" fill="{PF[i % 5]}" stroke="{INK}" stroke-width="5"/>'
        if f:
            b += T(x + w / 2, top - 24, fmt(q), fs, fill=BLU)
            b += T(x + w / 2, top + H / 2 + fs * 0.36, fmt(q * dv), fs)
        elif blank == "box":
            b += _box(x + w / 2, top - 36, min(w - 30, 130), 58)
            b += _box(x + w / 2, top + H / 2, min(w - 30, 150), 66)
        elif blank == "line":
            lw = min(w - 40, 120)
            b += _ln(x + w / 2, top - 14, lw)
            b += _ln(x + w / 2, top + H / 2 + 26, min(w - 40, 140), "#555")
        x += w
    mw = x
    # sum line under the model
    yS = top + H + 70
    if total:
        parts = []
        for i, q in enumerate(qs):
            parts.append(("t", fmt(q), PS[i % 5]) if i < upto else ("b", "", None))
        # lay out: item + item + ... = [box] (r [box])
        cw = fs * 0.56
        items = []
        for k, p in enumerate(parts):
            if k:
                items.append(("s", "+"))
            items.append(p)
        items.append(("s", "="))
        qt = sum(qs)
        items.append(("a", fmt(qt) if upto >= n else ""))
        if rem_box:
            items.append(("s", "r"))
            items.append(("a", str(rem) if upto >= n else ""))
        wid = lambda it: (len(it[1]) * cw + 10) if it[0] == "t" else (fs * 0.9 if it[0] == "s" else (max(70, len(it[1]) * cw + 26) if it[0] == "a" else 64))
        if blank == "open" and upto < n:
            items = [("s", "="), ("a", "")] + ([("s", "r"), ("a", "")] if rem_box else [])
            items = [("t", f"{fmt(dividend)} ÷ {dv}", INK)] + items
        tw = sum(wid(it) + 8 for it in items)
        sx = x0 + (mw - x0) / 2 - tw / 2
        for it in items:
            w_ = wid(it)
            cx = sx + w_ / 2
            if it[0] == "t":
                b += T(cx, yS + fs * 0.36, it[1], fs, fill=it[2])
            elif it[0] == "s":
                b += T(cx, yS + fs * 0.36, it[1], fs)
            elif it[0] == "b":
                b += _box(cx, yS, 56, 54) if blank == "box" else _ln(cx, yS + 22, 56)
            elif not it[1] and blank != "box":
                b += _ln(cx, yS + 22, w_)            # the answer box is the problem's own (under the model): a line here
            else:
                b += (f'<rect x="{cx - w_ / 2:.1f}" y="{yS - 34}" width="{w_:.1f}" height="68" rx="8" fill="#fff" stroke="#111" stroke-width="4"/>'
                      + (T(cx, yS + fs * 0.36, it[1], fs, fill=BLU) if it[1] else ""))
            sx += w_ + 8
    Wt, Ht = mw + 10, yS + 50 if total else top + H + 10
    # What is left? column
    if left:
        cx0 = mw + 48
        nw = max(len(fmt(dividend)), 3) * fs * 0.6 + 30
        colR = cx0 + 40 + nw
        rh = fs * 1.12
        y = top - 34
        b += T(colR, y, "What is left?", 22, fill="#465365", anchor="end")
        y += rh
        b += T(colR - 12, y, fmt(dividend), fs, anchor="end")
        lv = dividend
        for i, q in enumerate(qs):
            a = q * dv
            lv -= a
            f = i < upto
            y += rh
            if blank == "open" and not f:
                y += rh
                continue
            b += f'<rect x="{colR - nw:.1f}" y="{y - fs * 0.9:.1f}" width="{nw:.1f}" height="{rh:.1f}" fill="{PF[i % 5]}"/>'
            b += T(colR - nw - 18, y, "−", fs, fill=PS[i % 5])
            b += (T(colR - 12, y, fmt(a), fs, anchor="end") if f else (_box(colR - nw / 2, y - fs * 0.34, min(nw - 12, 120), rh - 8) if blank == "box" else ""))
            b += f'<line x1="{colR - nw:.1f}" y1="{y + rh * 0.2:.1f}" x2="{colR:.1f}" y2="{y + rh * 0.2:.1f}" stroke="{INK}" stroke-width="4"/>'
            y += rh
            last = i == n - 1
            b += (T(colR - 12, y, fmt(lv), fs, fill=BLU if last else INK, anchor="end") if f else (_box(colR - nw / 2, y - fs * 0.34, min(nw - 12, 120), rh - 8) if blank == "box" else ""))
        if blank == "open" and upto < n:
            yt = top - 34 + rh * 1.35
            b += (f'<rect x="{colR - nw - 40:.1f}" y="{yt:.1f}" width="{nw + 48:.1f}" height="{y - yt:.1f}" rx="12" fill="none" '
                  f'stroke="#9aa3ad" stroke-width="3" stroke-dasharray="10 8"/>')
        Wt = colR + 10
        Ht = max(Ht, y + 20)
    return svg._svg(int(Wt), int(Ht), b)


def multiples(dv, ks=(1, 2, 5, 10), fs=30, title=True):
    """the helper list of easy multiples (G5): "MULTIPLES OF 23" and 23 × 1 = 23 ... in an orange card."""
    rh = fs * 1.45
    lines = [f"{dv} × {k} = {fmt(dv * k)}" for k in ks]
    w = max(len(s) for s in lines) * fs * 0.55 + 40
    h = (len(lines) + (0.9 if title else 0)) * rh + 20
    b = f'<rect x="3" y="3" width="{w:.0f}" height="{h:.0f}" rx="12" fill="#fff6e5" stroke="#b26a00" stroke-width="3"/>'
    y = 14
    if title:
        b += T(20, y + 20, f"MULTIPLES OF {dv}", 19, fill="#b26a00", anchor="start")
        y += rh * 0.9
    for s in lines:
        y += rh
        b += T(20, y - rh * 0.3, s, fs, anchor="start")
    return svg._svg(int(w + 6), int(h + 6), b)


def side_by_side(a, c, gap=36):
    """two svgs in one, top aligned."""
    import re
    def wh(s):
        return int(re.search(r'width="(\d+)"', s).group(1)), int(re.search(r'height="(\d+)"', s).group(1))
    inner = lambda s: re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    (wa, ha), (wc, hc) = wh(a), wh(c)
    body = (f'<svg x="0" y="0" width="{wa}" height="{ha}" viewBox="0 0 {wa} {ha}">{inner(a)}</svg>'
            f'<svg x="{wa + gap}" y="0" width="{wc}" height="{hc}" viewBox="0 0 {wc} {hc}">{inner(c)}</svg>')
    return svg._svg(wa + gap + wc, max(ha, hc), body)
