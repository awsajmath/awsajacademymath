"""Shared drawings for the G3 place value lessons (WRM Y4 Autumn Block 1): number lines to 1,000 (labelled or blank
marks, arrows, write-in boxes), thousand cubes, 1,000 place value counters, the Th | H | T | O chart, ten frames of
100-counters, jars of 1,000, number tracks and the Gattegno chart. Not a lesson file (leading underscore)."""
import svg
from svg import _svg, _flat, _rod, PV_COL, PV_HEAD

F = 'font-family="Andika, sans-serif"'
ORANGE = "#e07b00"
TH_COL, TH_HEAD = "#1f78c8", "#cfe0f5"
COL = dict(PV_COL, th=TH_COL)
HEAD = dict(PV_HEAD, th=TH_HEAD)
NAMES = (("th", "Thousands"), ("h", "Hundreds"), ("t", "Tens"), ("o", "Ones"))


def fmt(v):
    return f"{v:,}"


def write(s):
    """mark a picture as one students write into (the sheet gives it more room)."""
    return s.replace('<svg ', '<svg data-write="1" ', 1) if 'data-write' not in s else s


# ---------------------------------------------------------------- number lines
def nline(start, end, n, labels="ends", arrows=(), boxes=(), W=640, unit="", fs=19, jumps=None, hl=None,
          extra_marks=(), dashes=False):
    """Number line from start to end with n equal intervals.
    labels: "ends", "all", "none" or a list of values to print under their marks.
    arrows: list of (value, text). text None = empty box to write in; '' = arrow only; 'A' etc. = printed in a box.
    boxes: values whose (unlabelled) marks get an empty write-in box underneath.
    jumps: draw count-on arcs from start up to this value (one per interval).
    hl: index of one interval to highlight (bracket above it).
    extra_marks: values that get a mark even when n=1 (e.g. a midpoint mark)."""
    L, R = 40, W - 40
    top = 64 if arrows else (40 if (jumps is not None or hl is not None) else 14)
    y = top + 12
    step = (end - start) / n
    X = lambda v: L + (v - start) / (end - start) * (R - L)
    marks = [start + i * step for i in range(n + 1)] + list(extra_marks)
    if labels == "ends": lab = {start, end}
    elif labels == "all": lab = set(marks)
    elif labels == "none": lab = set()
    else: lab = set(labels)
    b = f'<line x1="{L-14}" y1="{y}" x2="{R+14}" y2="{y}" stroke="#222" stroke-width="2.6"/>'
    for v in marks:
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y-12}" x2="{x:.1f}" y2="{y+12}" stroke="#222" stroke-width="2.4"/>'
    H = y + 18
    for v in marks:
        x = X(v)
        if v in lab:
            t = fmt(int(v)) + (f" {unit}" if unit else "")
            b += f'<text x="{x:.1f}" y="{y+38}" {F} font-size="{fs}" text-anchor="middle">{t}</text>'
            H = max(H, y + 46)
        elif v in boxes:
            bw = min((R - L) / n - 6, 66)
            b += f'<rect x="{x-bw/2:.1f}" y="{y+18}" width="{bw:.1f}" height="30" rx="4" fill="white" stroke="#555" stroke-width="1.6"/>'
            H = max(H, y + 52)
    if jumps is not None:
        k = round((jumps - start) / step)
        for i in range(k):
            x1, x2 = X(start + i * step), X(start + (i + 1) * step)
            b += (f'<path d="M{x1:.1f},{y-3} Q{(x1+x2)/2:.1f},{y-34} {x2:.1f},{y-3}" fill="none" stroke="#2e8b3a" stroke-width="2.4"/>')
    if hl is not None:
        x1, x2 = X(start + hl * step), X(start + (hl + 1) * step)
        b += (f'<rect x="{x1:.1f}" y="{y-6}" width="{x2-x1:.1f}" height="12" fill="#f9d65c" opacity="0.8"/>'
              f'<path d="M{x1:.1f},{y-16} L{x1:.1f},{y-24} L{x2:.1f},{y-24} L{x2:.1f},{y-16}" fill="none" stroke="#c0392b" stroke-width="2.2"/>')
        b = b.replace(f'<line x1="{L-14}"', f'<line x1="{L-14}"', 1)
    for v, txt in arrows:
        x = X(v)
        bw = 74
        if txt != "":
            b += f'<rect x="{x-bw/2:.1f}" y="4" width="{bw}" height="32" rx="4" fill="white" stroke="#555" stroke-width="1.8"/>'
            if txt:
                b += f'<text x="{x:.1f}" y="27" {F} font-weight="700" font-size="20" text-anchor="middle">{txt}</text>'
        b += (f'<line x1="{x:.1f}" y1="{38 if txt != "" else 10}" x2="{x:.1f}" y2="{y-14}" stroke="{ORANGE}" stroke-width="3"/>'
              f'<polygon points="{x-7:.1f},{y-20} {x+7:.1f},{y-20} {x:.1f},{y-8}" fill="{ORANGE}"/>')
    return write(_svg(W, H + 2, b))


def nline_pair(a, b, gap=14):
    return write(svg.stack(a, b, gap=gap))


# ---------------------------------------------------------------- thousands
def _cube(x, y, s, col=TH_COL):
    """isometric thousand cube with 10 x 10 grid on each face; front face s x s at (x, y + d)."""
    d = s * 0.42
    fx, fy = x, y + d
    b = (f'<polygon points="{fx},{fy} {fx+d},{fy-d} {fx+s+d},{fy-d} {fx+s},{fy}" fill="#5aa3e0" stroke="#123" stroke-width="1.2"/>'
         f'<polygon points="{fx+s},{fy} {fx+s+d},{fy-d} {fx+s+d},{fy+s-d} {fx+s},{fy+s}" fill="#155a96" stroke="#123" stroke-width="1.2"/>'
         f'<rect x="{fx}" y="{fy}" width="{s}" height="{s}" fill="{col}" stroke="#123" stroke-width="1.2"/>')
    g = ""
    for i in range(1, 10):
        k = s * i / 10; e = d * i / 10
        g += (f'M{fx+k:.1f},{fy}V{fy+s} M{fx},{fy+k:.1f}H{fx+s} '
              f'M{fx+k:.1f},{fy}L{fx+k+d:.1f},{fy-d} M{fx+e:.1f},{fy-e:.1f}H{fx+s+e:.1f} '
              f'M{fx+s+e:.1f},{fy-e:.1f}V{fy+s-e:.1f} M{fx+s},{fy+k:.1f}L{fx+s+d:.1f},{fy+k-d:.1f} ')
    return b + f'<path d="{g}" stroke="#0c3d68" stroke-width="0.6" fill="none"/>'


def thousands(n, per_row=5, s=46, gap=16):
    d = s * 0.42
    b = ""
    for i in range(n):
        b += _cube(4 + (i % per_row) * (s + d + gap), 4 + (i // per_row) * (s + d + gap), s)
    cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return _svg(8 + cols * (s + d + gap) - gap, 8 + rows * (s + d + gap) - gap, b)


def chain():
    """1 -> 10 -> 100 -> 1,000: cube, rod, flat, thousand cube, each with its value underneath."""
    b = f'<rect x="12" y="104" width="14" height="14" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
    b += _rod(64, 30, 9) + _flat(122, 30, 9) + _cube(250, 34, 62)
    for x, v in ((19, "1"), (68, "10"), (167, "100"), (288, "1,000")):
        b += f'<text x="{x}" y="150" {F} font-size="20" text-anchor="middle">{v}</text>'
    for x in (44, 100, 230):
        b += f'<text x="{x}" y="84" {F} font-size="26" fill="#555" text-anchor="middle">→</text>'
    return _svg(344, 158, b)


# ---------------------------------------------------------------- counters
def _counter(cx, cy, r, kind, grey=False):
    v = {"th": "1,000", "h": "100", "t": "10", "o": "1"}[kind]
    fill = "#8a8f98" if grey else COL[kind]
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#222" stroke-width="1.5"/>'
    if not grey:
        fs = r * {"th": 0.56, "h": 0.78, "t": 0.95, "o": 0.95}[kind]
        tc = "#222" if kind == "t" else "white"
        b += f'<text x="{cx}" y="{cy+fs*0.35:.1f}" {F} font-weight="700" font-size="{fs:.1f}" fill="{tc}" text-anchor="middle">{v}</text>'
    return b


def counters_row(kind, n, r=20, gap=8, cols=None):
    """n labelled counters of one kind, in rows of `cols` (default: one row)."""
    cols = cols or n
    b = "".join(_counter(4 + r + (i % cols) * (2 * r + gap), 4 + r + (i // cols) * (2 * r + gap), r, kind) for i in range(n))
    rows = (n + cols - 1) // cols
    return _svg(8 + min(n, cols) * (2 * r + gap) - gap, 8 + rows * (2 * r + gap) - gap, b)


def frames100(nframes, cell=30, per_row=2):
    """ten frames (5 x 2) each full of ten 100-counters: 10 hundreds = 1 thousand per frame."""
    b = ""
    fw, fh = 5 * cell, 2 * cell
    for f in range(nframes):
        x0 = 4 + (f % per_row) * (fw + 18); y0 = 4 + (f // per_row) * (fh + 16)
        for i in range(10):
            c, r = i % 5, i // 5
            x, y = x0 + c * cell, y0 + r * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="1.6"/>'
            b += _counter(x + cell / 2, y + cell / 2, cell * 0.42, "h")
    cols = min(nframes, per_row); rows = (nframes + per_row - 1) // per_row
    return _svg(8 + cols * (fw + 18) - 18, 8 + rows * (fh + 16) - 16, b)


# ---------------------------------------------------------------- Th | H | T | O chart
def pv4(th, h, t, o, mode="counters", cw=108, foot=None, body=None):
    """place value chart Thousands | Hundreds | Tens | Ones.
    mode: counters (coloured, labelled), grey (unlabelled: the column gives the value), base10, digits, blank."""
    hh = 32
    bh = body or {"base10": 150, "digits": 64, "blank": 120}.get(mode, 112)
    b = ""
    for i, ((k, name), n) in enumerate(zip(NAMES, (th, h, t, o))):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{HEAD[k]}" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x+cw/2}" y="{2+hh/2+6}" {F} font-size="17" text-anchor="middle">{name}</text>'
              f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="1.5"/>')
        y0 = 2 + hh
        if mode in ("counters", "grey") and n:
            r = 15; dd = 2 * r + 6
            per = 3
            ncol = (n + per - 1) // per
            x0 = x + cw / 2 - (ncol - 1) * dd / 2
            for j in range(n):
                b += _counter(x0 + (j // per) * dd, y0 + 10 + r + (j % per) * dd, r, k, grey=(mode == "grey"))
        elif mode == "digits":
            b += f'<text x="{x+cw/2}" y="{y0+bh/2+13}" {F} font-weight="700" font-size="38" text-anchor="middle">{n}</text>'
        elif mode == "base10" and n:
            if k == "th":
                s = 30; d = s * 0.42
                for j in range(n):
                    b += _cube(x + 14 + (j % 2) * (s + d + 6), y0 + 8 + (j // 2) * (s + d + 6), s)
            elif k == "h":
                s = 4.2
                for j in range(n):
                    b += _flat(x + 12 + (j % 2) * (10 * s + 8), y0 + 8 + (j // 2) * (10 * s + 6), s)
            elif k == "t":
                s = 9
                for j in range(n):
                    b += _rod(x + cw / 2 - (n * (s + 7) - 7) / 2 + j * (s + 7), y0 + 14, s)
            else:
                s = 12
                for j in range(n):
                    cx = x + cw / 2 - s - 3 + (j % 2) * (s + 6); cy = y0 + 14 + (j // 2) * (s + 6)
                    b += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
    H = 4 + hh + bh
    if foot:
        for i, v in enumerate(foot):
            b += f'<text x="{2+i*cw+cw/2}" y="{H+26}" {F} font-size="22" text-anchor="middle">{v}</text>'
        H += 34
    s = _svg(4 + 4 * cw, H, b)
    return write(s) if mode == "blank" else s


# ---------------------------------------------------------------- jars, tracks, Gattegno, labelled options
def jars(n, label="1,000", per_row=5, w=64, h=66):
    b = ""
    for i in range(n):
        x = 4 + (i % per_row) * (w + 14); y = 4 + (i // per_row) * (h + 14)
        b += (f'<rect x="{x+6}" y="{y}" width="{w-12}" height="12" rx="3" fill="#7a4b9c" stroke="#222" stroke-width="1.5"/>'
              f'<rect x="{x}" y="{y+10}" width="{w}" height="{h-10}" rx="10" fill="#eef6fb" stroke="#222" stroke-width="1.8"/>'
              f'<rect x="{x+3}" y="{y+22}" width="{w-6}" height="30" rx="4" fill="white" stroke="#222" stroke-width="1.2"/>'
              f'<text x="{x+w/2}" y="{y+44}" {F} font-weight="700" font-size="18" text-anchor="middle">{label}</text>')
    cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return _svg(8 + cols * (w + 14) - 14, 8 + rows * (h + 14) - 14, b)


def ntrack(cells, w=92, h=52):
    """number track for 4-digit numbers; '' = empty cell to write in."""
    b = ""
    for i, c in enumerate(cells):
        x = 2 + i * w
        b += f'<rect x="{x}" y="2" width="{w}" height="{h}" fill="{"white" if c == "" else "#f4f6f8"}" stroke="#222" stroke-width="2"/>'
        if c:
            b += f'<text x="{x+w/2}" y="{2+h/2+7}" {F} font-size="21" text-anchor="middle">{c}</text>'
    return write(_svg(4 + len(cells) * w, h + 4, b))


def gattegno(on=(), cw=62, ch=36):
    rows = [[v * m for v in range(1, 10)] for m in (1000, 100, 10, 1)]
    b = ""
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            x, y = 2 + c * cw, 2 + r * ch
            fill = "#f9d65c" if v in on else "white"
            b += (f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{fill}" stroke="#222" stroke-width="1.3"/>'
                  f'<text x="{x+cw/2}" y="{y+ch/2+6}" {F} font-size="16" font-weight="{700 if v in on else 400}" text-anchor="middle">{fmt(v)}</text>')
    return _svg(4 + 9 * cw, 4 + 4 * ch, b)


def labelled(s, label, fs=24):
    """a picture with a letter (A, B, C) above it."""
    t = _svg(40, 32, f'<text x="20" y="25" {F} font-weight="700" font-size="{fs}" text-anchor="middle">{label}</text>')
    return svg.stack(t, s, gap=4)


def options(*pics, gap=40):
    return svg.side_by_side(*[labelled(p, chr(65 + i)) for i, p in enumerate(pics)], gap=gap)


# ---------------------------------------------------------------- 3-digit pictures (Represent numbers to 1,000)
def base10_jumble(h, t, o, s=8, seed=None, maxw=440):
    """base-10 pieces out of order (WRM 'jumbled' picture): a loose flow of pieces, none overlapping."""
    import random
    items = ["h"] * h + ["t"] * t + ["o"] * o
    rnd = random.Random(seed if seed is not None else h * 100 + t * 10 + o); rnd.shuffle(items)
    rowh = 10 * s + 14
    x, y, b, W = 6, 6, "", 0
    for k in items:
        w = {"h": 10 * s, "t": s, "o": s * 1.5}[k]
        if x + w > maxw: x, y = 6, y + rowh
        dy = rnd.randint(0, 8) if k != "h" else 0
        if k == "h": b += _flat(x, y, s)
        elif k == "t": b += _rod(x, y + dy * 0.2, s)
        else: b += f'<rect x="{x}" y="{y+rnd.randint(0, int(8*s))}" width="{w:.1f}" height="{w:.1f}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
        x += w + rnd.randint(10, 18); W = max(W, x)
    return _svg(W + 4, y + rowh, b)


def _bag(x, y, w, h, label, col):
    fs = 20 if len(label) > 2 else 22
    return (f'<rect x="{x+w*0.2}" y="{y}" width="{w*0.6}" height="10" rx="3" fill="{col}" stroke="#222" stroke-width="1.4"/>'
            f'<rect x="{x}" y="{y+8}" width="{w}" height="{h-8}" rx="9" fill="#eef6fb" stroke="#222" stroke-width="1.8"/>'
            f'<text x="{x+w/2}" y="{y+h/2+11}" {F} font-weight="700" font-size="{fs}" text-anchor="middle">{label}</text>')


def objects_hto(h, t, o, per_row=6):
    """sweets: jars of 100, then smaller jars of 10, then loose sweets; one row per kind, in place value order."""
    b, y, W = "", 4, 0
    if h:
        for i in range(h): b += _bag(4 + (i % per_row) * 72, y + (i // per_row) * 76, 62, 68, "100", "#3f9b3a")
        y += ((h + per_row - 1) // per_row) * 76 + 6; W = max(W, min(h, per_row) * 72)
    if t:
        for i in range(t): b += _bag(4 + (i % 8) * 50, y + (i // 8) * 58, 42, 50, "10", "#f2b705")
        y += ((t + 7) // 8) * 58 + 6; W = max(W, min(t, 8) * 50)
    if o:
        for i in range(o):
            cx = 22 + (i % 10) * 42
            b += (f'<ellipse cx="{cx}" cy="{y+14}" rx="12" ry="9" fill="#e04a3a" stroke="#222" stroke-width="1.4"/>'
                  f'<path d="M{cx-12},{y+14} l-7,-6 v12 z M{cx+12},{y+14} l7,-6 v12 z" fill="#e04a3a" stroke="#222" stroke-width="1.2"/>')
        y += 32; W = max(W, min(o, 10) * 42 + 12)
    return _svg(W + 6, y + 2, b)


def pv3_blank(cw=120, bh=120):
    """empty Hundreds | Tens | Ones chart for students to draw base 10 or counters in."""
    b = ""
    for i, k in enumerate(("h", "t", "o")):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="32" fill="{HEAD[k]}" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x+cw/2}" y="24" {F} font-size="17" text-anchor="middle">{dict(NAMES)[k]}</text>'
              f'<rect x="{x}" y="34" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="1.5"/>')
    return write(_svg(4 + 3 * cw, 36 + bh, b))
