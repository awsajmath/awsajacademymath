"""Mockups: 'hops' instead of long straight arrows on the x/÷ 10, 100, 1,000 place value chart (pv_shift).
Standalone: the pv_shift drawing and its helpers are copied from lessons/_kit/defs/_w07_g5.py (the kit cannot be
imported in this checkout), so current.html is the existing chart, unchanged.
Run: python3 make_hops.py  ->  current.html, variant-1.html ... variant-4.html (then shoot.js for the PNGs)."""
import base64, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "..", "..", "..", "lessons", "_kit")
F = "Andika, sans-serif"
ORANGE = "#E08A1E"
BLUE_T = "#1f6fb2"
GREY = "#9aa5b1"
GUIDE = "#c9d3dc"
PV = {4: ("TTh", "#f3dcef"), 3: ("Th", "#e8d5f0"), 2: ("H", "#cfe8cf"), 1: ("T", "#f6e0a8"), 0: ("O", "#f4b6b0"),
      -1: ("Tth", "#fbe7a1"), -2: ("Hth", "#cfe8cf"), -3: ("Thth", "#cfe2f3")}
PROBLEMS = [("3.12", 2, "× 100"), ("3.12", 3, "× 1,000"), ("36.5", -2, "÷ 10²")]
TITLES = ["Find 3.12 × 100.", "Find 3.12 × 1,000.", "Work out 36.5 ÷ 10²."]


def _t(x, y, t, fs=22, w="700", fill="#222", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def _th(x, y, t, fs, fill=ORANGE, w="700", anchor="middle"):
    """text with a white halo so it stays readable where it crosses the decimal line or a column guide."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}" stroke="white" stroke-width="6" stroke-linejoin="round" paint-order="stroke">{t}</text>')


def _svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'


def _digits(s):
    s = s.replace(",", "")
    ip, _, fp = s.partition(".")
    return [(len(ip) - 1 - i, d) for i, d in enumerate(ip)] + [(-(i + 1), d) for i, d in enumerate(fp)]


def _real(ds):
    nz = [e for e, d in ds if d != "0"]
    if not nz:
        return set()
    hi, lo = max(nz), min(nz)
    return {e for e, d in ds if lo <= e <= hi}


def _fill(dmap):
    hi, lo = max(max(dmap), 0), min(min(dmap), 0)
    return {e: (dmap[e], False) if e in dmap else ("0", True) for e in range(hi, lo - 1, -1)}


# ---------------------------------------------------------------- the existing drawing (verbatim logic)
def pv_shift(num, k, op=None, show=True, arrows=True, span=None, cw=66, fs=34, rh=60, band=70):
    ds = _digits(num)
    real = _real(ds)
    ans = _fill({e + k: d for e, d in ds if e in real})
    if span is None:
        exps = [e for e, _ in ds] + list(ans) + [0, -1]
        span = (max(exps), min(exps))
    hi, lo = span
    cols = list(range(hi, lo - 1, -1))
    lw = 112 if op else 12
    hh = 42
    y1 = 4 + hh
    y2 = y1 + rh + band
    Wd = lw + cw * len(cols) + 8
    H = y2 + rh + 8
    x = lambda e: lw + (hi - e) * cw
    body = ""
    for e in cols:
        lab, fill = PV[e]
        body += f'<rect x="{x(e)}" y="4" width="{cw}" height="{hh}" fill="{fill}" stroke="#222" stroke-width="2"/>'
        body += _t(x(e) + cw / 2, 4 + hh / 2 + 8, lab, 21 if len(lab) < 4 else 18)
        for yy in (y1, y2):
            body += f'<rect x="{x(e)}" y="{yy}" width="{cw}" height="{rh}" fill="white" stroke="#222" stroke-width="2"/>'
        if e != hi:
            body += f'<line x1="{x(e)}" y1="{y1 + rh}" x2="{x(e)}" y2="{y2}" stroke="{GUIDE}" stroke-width="1.5" stroke-dasharray="5 5"/>'
    if hi >= 0 > lo:
        px = x(-1)
        body += f'<line x1="{px}" y1="4" x2="{px}" y2="{y2 + rh}" stroke="#222" stroke-width="3.5"/>'
        for yy in (y1, y2):
            body += f'<circle cx="{px}" cy="{yy + rh * 0.74}" r="7" fill="#222"/>'
    for e, d in ds:
        body += _t(x(e) + cw / 2, y1 + rh / 2 + fs * 0.36, d, fs, fill="#222" if e in real else GREY)
    if arrows and k:
        for e, d in ds:
            if e not in real:
                continue
            x1, x2 = x(e) + cw / 2, x(e + k) + cw / 2
            ya, yb = y1 + rh + 6, y2 - 6
            a = math.atan2(yb - ya, x2 - x1)
            body += f'<line x1="{x1:.1f}" y1="{ya}" x2="{x2 - 10 * math.cos(a):.1f}" y2="{yb - 10 * math.sin(a):.1f}" stroke="{ORANGE}" stroke-width="3"/>'
            p1 = (x2 - 16 * math.cos(a - 0.45), yb - 16 * math.sin(a - 0.45))
            p2 = (x2 - 16 * math.cos(a + 0.45), yb - 16 * math.sin(a + 0.45))
            body += f'<polygon points="{x2:.1f},{yb} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{ORANGE}"/>'
    if op:
        body += _t(lw / 2 + 2, y1 + rh + band / 2 + 10, op, 28, fill=ORANGE)
    if show:
        for e, (d, ph) in ans.items():
            body += _t(x(e) + cw / 2, y2 + rh / 2 + fs * 0.36, d, fs, fill=ORANGE if ph else BLUE_T)
    return _svg(Wd, H, body)


# ---------------------------------------------------------------- hops
GAP = 7                   # variant 1b: px each hop is pulled in from the column center at both ends
HEAD_L, HEAD_W = 13, 7.5   # arrowhead length along the curve, half-width


def hop(x1, x2, yb, ry, color=ORANGE, sw=3):
    """One hop: half an ellipse above the baseline yb from x1 to x2 (both column centers), height ry.
    The arrowhead tip is exactly the arc's end point; the head is laid along the chord from the point on the
    arc one head-length back, and the stroke stops inside the head, so the head sits on the end of the curve."""
    cx, rx = (x1 + x2) / 2, abs(x2 - x1) / 2
    s = 1 if x2 > x1 else -1
    P = lambda t: (cx - s * rx * math.cos(t), yb - ry * math.sin(t))   # t = 0 at x1, t = pi at x2
    tip = P(math.pi)
    lo, hi = 0.0, math.pi
    for _ in range(60):                       # t where the chord to the tip is one head length
        m = (lo + hi) / 2
        q = P(m)
        if math.hypot(tip[0] - q[0], tip[1] - q[1]) > HEAD_L:
            lo = m
        else:
            hi = m
    tb = lo
    base = P(tb)
    stop = P(tb + 0.25 * (math.pi - tb))      # stroke ends a little inside the head (no hairline gap)
    sweep = 1 if s > 0 else 0
    d = f'M {x1:.2f} {yb:.2f} A {rx:.2f} {ry:.2f} 0 0 {sweep} {stop[0]:.2f} {stop[1]:.2f}'
    ux, uy = (tip[0] - base[0]) / HEAD_L, (tip[1] - base[1]) / HEAD_L
    px, py = -uy, ux
    pts = (f'{tip[0]:.2f},{tip[1]:.2f} {base[0] + px * HEAD_W:.2f},{base[1] + py * HEAD_W:.2f} '
           f'{base[0] - px * HEAD_W:.2f},{base[1] - py * HEAD_W:.2f}')
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<polygon points="{pts}" fill="{color}"/>')


def chart(num, k, op, mode, cw=66, fs=34, rh=60, gap=0):
    """mode: 'one' (variant 1), 'single' (variant 2), 'stack' (variant 3), 'point' (variant 4)."""
    ds = _digits(num)
    real = _real(ds)
    ans = _fill({e + k: d for e, d in ds if e in real})
    exps = [e for e, _ in ds] + list(ans) + [0, -1]
    hi, lo = max(exps), min(exps)
    if mode == "point":     # only the original digits (plus the zeros the point needs) are on the chart
        dex = [e for e, _ in ds]
        hi, lo = max(dex + [0]) + (1 if k < 0 else 0), min(dex + [-1, -k])
    cols = list(range(hi, lo - 1, -1))
    n = abs(k)
    step = 1 if k > 0 else -1
    word = "left" if k > 0 else "right"
    unit = "× 10" if k > 0 else "÷ 10"
    lw = 112
    hh = 42
    r = cw / 2
    movers = [e for e, _ in ds if e in real]
    if mode == "stack":
        levels = len(movers)
        ry_of = {e: r * (0.55 + 0.45 * i / max(1, levels - 1)) * 1.0 for i, e in enumerate(sorted(movers, reverse=k > 0))}
        top_ry = max(ry_of.values())
    else:
        top_ry = r
    hop_label = mode in ("one", "point")
    band = top_ry + 10 + (30 if hop_label else 0) + 34       # hops + small per-hop labels + big label
    yh = 4                      # header top
    yband = yh + hh             # hop band top
    y1 = yband + band           # digit row top (hops land on its top edge)
    two_rows = mode in ("one", "stack")
    rh1 = 84 if mode == "single" else rh
    y2 = y1 + rh1
    Wd = lw + cw * len(cols) + 8
    H = (y2 + rh if two_rows else y2) + 8
    note = ""
    x = lambda e: lw + (hi - e) * cw
    cxe = lambda e: x(e) + cw / 2
    body = ""
    for e in cols:
        lab, fill = PV[e]
        body += f'<rect x="{x(e)}" y="{yh}" width="{cw}" height="{hh}" fill="{fill}" stroke="#222" stroke-width="2"/>'
        body += _t(cxe(e), yh + hh / 2 + 8, lab, 21 if len(lab) < 4 else 18)
        # the hop band: the columns carry on as light guides so a hop visibly lands in a column
        if e != hi:
            body += f'<line x1="{x(e)}" y1="{yband}" x2="{x(e)}" y2="{y1}" stroke="{GUIDE}" stroke-width="1.5" stroke-dasharray="5 5"/>'
        body += f'<rect x="{x(e)}" y="{y1}" width="{cw}" height="{rh1}" fill="white" stroke="#222" stroke-width="2"/>'
        if two_rows:
            body += f'<rect x="{x(e)}" y="{y2}" width="{cw}" height="{rh}" fill="white" stroke="#222" stroke-width="2"/>'
    for xx in (x(hi), x(lo) + cw):
        body += f'<line x1="{xx}" y1="{yband}" x2="{xx}" y2="{y1}" stroke="{GUIDE}" stroke-width="1.5" stroke-dasharray="5 5"/>'
    px = x(-1)
    yend = y2 + rh if two_rows else y2
    if mode != "point":
        body += f'<line x1="{px}" y1="{yh}" x2="{px}" y2="{yend}" stroke="#222" stroke-width="3.5"/>'
        for yy in ((y1, y2) if two_rows else (y1,)):
            hgt = rh if yy != y1 else rh1
            body += f'<circle cx="{px}" cy="{yy + (rh * 0.74 if hgt == rh else hgt - 16)}" r="7" fill="#222"/>'
    else:
        body += f'<line x1="{px}" y1="{yh}" x2="{px}" y2="{yh + hh}" stroke="#222" stroke-width="3.5"/>'
    yb = y1 - 4                 # hops start and end 4 px above the digit row
    lab_y = yb - top_ry - (36 if hop_label else 12)   # baseline of the big label

    if mode == "one":
        e0 = max(movers)       # the leading digit
        d0 = dict(ds)[e0]
        for i in range(n):
            a, b = cxe(e0 + i * step), cxe(e0 + (i + 1) * step)
            # gap > 0 (variant 1b): every hop is pulled in by gap px at both ends, so a hop's arrowhead tip
            # and the next hop's start are 2 * gap apart at the baseline and never touch
            body += hop(a + step * -gap, b + step * gap, yb, r - gap)
            body += _th((a + b) / 2, yb - r - 8, unit, 17)
        mid = (cxe(e0) + cxe(e0 + k)) / 2
        body += _th(x(hi) + 2, lab_y, f"{op}: {n} places {word}", 24, anchor="start")
        for e, d in ds:
            body += _t(cxe(e), y1 + rh / 2 + fs * 0.36, d, fs, fill=("#222" if e in real else GREY))
        # ring the digit that hops
        body += f'<circle cx="{cxe(e0):.1f}" cy="{y1 + rh / 2:.1f}" r="{rh / 2 - 9}" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>'
        for e, (d, ph) in ans.items():
            body += _t(cxe(e), y2 + rh / 2 + fs * 0.36, d, fs, fill=ORANGE if ph else BLUE_T)
        note = f"The {d0} hops {n} places {word}. Every digit moves {n} places {word}."
    elif mode == "single":
        e0 = max(movers)
        for i in range(n):
            body += hop(cxe(e0 + i * step), cxe(e0 + (i + 1) * step), yb, r)
        mid = (cxe(e0) + cxe(e0 + k)) / 2
        body += _th(x(hi) + 2, lab_y, op, 26, anchor="start")
        # old place: small and faded at the top of the cell; new place: big and bold below it
        for e, d in ds:
            body += _t(cxe(e), y1 + 22, d, 20, w="700", fill="#b8c1ca")
        for e, (d, ph) in ans.items():
            body += _t(cxe(e), y1 + rh1 - 16, d, fs, fill=ORANGE if ph else BLUE_T)
        body += f'<line x1="{x(hi) + 6}" y1="{y1 + 30}" x2="{x(lo) + cw - 6}" y2="{y1 + 30}" stroke="#e3e8ed" stroke-width="1.5"/>'
        note = f"Every digit hops {n} places {word}. Gray: where it was. Blue: where it lands."
    elif mode == "stack":
        for e, d in ds:
            if e not in real:
                continue
            for i in range(n):
                body += hop(cxe(e + i * step), cxe(e + (i + 1) * step), yb, ry_of[e])
        span_l = min(cxe(e) for e in movers + [m + k for m in movers])
        span_r = max(cxe(e) for e in movers + [m + k for m in movers])
        body += _th(x(hi) + 2, lab_y, op, 24, anchor="start")
        note = f"Every digit hops {n} places {word}."
        for e, d in ds:
            body += _t(cxe(e), y1 + rh / 2 + fs * 0.36, d, fs, fill="#222" if e in real else GREY)
        for e, (d, ph) in ans.items():
            body += _t(cxe(e), y2 + rh / 2 + fs * 0.36, d, fs, fill=ORANGE if ph else BLUE_T)
    elif mode == "point":
        # digits stay; the point hops the other way (right for ×, left for ÷), boundary to boundary
        bx = lambda j: x(-1) + j * cw     # j = 0: the Ones | Tenths line; +1 one column right
        for i in range(n):
            body += hop(bx(i * step), bx((i + 1) * step), yb, r)
        for i in range(n):
            a, b = bx(i * step), bx((i + 1) * step)
            body += _th((a + b) / 2, yb - r - 8, unit, 17)
        mid = (bx(0) + bx(n if k > 0 else -n)) / 2
        pword = "right" if k > 0 else "left"
        body += _th(x(hi) + 2, lab_y, op, 24, anchor="start")
        for e, d in ds:
            body += _t(cxe(e), y1 + rh / 2 + fs * 0.36, d, fs, fill="#222" if e in real else GREY)
        # placeholder zeros the move needs (orange): after the digits for ×, a leading 0 before the point for ÷
        newp = bx(n if k > 0 else -n)
        dexp = [e for e, _ in ds]
        zeros = range(min(dexp) - 1, -k - 1, -1) if k > 0 else [max(dexp) + 1]
        for e in zeros:
            body += _t(cxe(e), y1 + rh / 2 + fs * 0.36, "0", fs, fill=ORANGE)
        body += f'<circle cx="{bx(0)}" cy="{y1 + rh * 0.74}" r="7" fill="none" stroke="{GREY}" stroke-width="2.5"/>'
        body += f'<circle cx="{newp}" cy="{y1 + rh * 0.74}" r="7" fill="#222"/>'
        note = f"The point hops {n} places {pword}. Gray ring: where it was. Black dot: where it lands."
    return _svg(Wd, H, body), note


def font_css():
    out = ""
    for w in (400, 700):
        p = os.path.join(KIT, "fonts", f"andika-latin-{w}-normal.woff")
        b = base64.b64encode(open(p, "rb").read()).decode()
        out += f"@font-face{{font-family:Andika;font-weight:{w};src:url(data:font/woff;base64,{b}) format('woff');}}"
    return out


def page(name, title, note, svgs):
    svgs = [v if isinstance(v, tuple) else (v, "") for v in svgs]
    items = "".join(f'<div class="q"><p class="p"><b>{i + 1}.</b> {t}</p>{s}' + (f'<p class="c">{c}</p>' if c else '') + '</div>'
                    for i, (t, (s, c)) in enumerate(zip(TITLES, svgs)))
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{font_css()}'
            'body{margin:0;background:#fff;font-family:Andika,sans-serif;color:#222}'
            '#wrap{display:inline-block;padding:20px 24px}h1{font-size:22px;margin:0 0 4px}.n{font-size:15px;margin:0 0 14px;color:#444;max-width:760px}'
            '.q{margin:0 0 22px}.p{font-size:19px;margin:0 0 6px}.c{font-size:17px;margin:4px 0 0 112px;color:#333}svg{display:block}</style></head>'
            f'<body><div id="wrap"><h1>{title}</h1><p class="n">{note}</p>{items}</div></body></html>')
    open(os.path.join(HERE, name), "w").write(html)


if __name__ == "__main__":
    page("current.html", "Current: pv_shift (straight arrows)",
         "The existing chart, drawn with the same code as pv_shift (answer row filled in).",
         [pv_shift(n, k, op=o) for n, k, o in PROBLEMS])
    page("variant-1b.html", "Variant 1b: one digit hops, with gaps",
         "Variant 1 with a clear gap between consecutive hops: each hop starts just past one column center and lands just before the next.",
         [chart(n, k, o, "one", gap=GAP) for n, k, o in PROBLEMS])
    page("variant-1.html", "Variant 1: one digit hops",
         "Only the leading digit (ringed) hops, one hop per place, each hop labeled × 10 or ÷ 10. A note says every digit moves. The answer row stays below.",
         [chart(n, k, o, "one") for n, k, o in PROBLEMS])
    page("variant-2.html", "Variant 2: one row, old place faded",
         "No second row. Each cell shows the digit that was there (small, gray) and the digit that lands there (big, blue; orange zeros hold places).",
         [chart(n, k, o, "single") for n, k, o in PROBLEMS])
    page("variant-3.html", "Variant 3: every digit hops, stacked heights",
         "Each digit gets its own hops; hops of different digits have different heights so they do not sit on top of each other.",
         [chart(n, k, o, "stack") for n, k, o in PROBLEMS])
    page("variant-4.html", "Variant 4: the point hops (not recommended)",
         "Digits stay still and the decimal point hops the other way. Shown for comparison only: WRM teaches that the digits move and the point stays still.",
         [chart(n, k, o, "point") for n, k, o in PROBLEMS])
