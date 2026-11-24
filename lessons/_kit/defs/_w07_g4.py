"""Shared drawings for the W07 / W08 Grade 4 lessons (2-digit × 2-digit multiplication, short division of 3- and
4-digit numbers, remainders, efficient division, common multiples, factors and common factors).
Not a lesson file (leading underscore). Pictures: the column method on squared paper (with the red placeholder 0),
an area model grid, short division ('bus stop') on squared paper with place value headings, carried digits and a
remainder box, the DMSB steps card, a place value chart with counters in groups, dot sets and split arrays."""
import svg
from defs.g4_recognise_equivalent_fractions import F, BLUE, ORANGE
from defs._g4_problems import _t, GREEN, LGREEN, LORANGE

RED = "#C0392B"
INK = "#1f6fb2"
GRIDC = "#cfe0ef"
YEL = "#fff1a8"


def W(s, on=True):
    """mark a picture as one students write into (more room on the sheet)."""
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on and 'data-write' not in s[:160] else s


def _cell(x, y, c, fill="white", stroke=GRIDC, sw=1.6):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{c}" height="{c}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


HEADS = ["O", "T", "H", "Th", "TTh"]


# ---------------------------------------------------------------- column method (long multiplication)
def lmul(top, bot, p1=None, p2=None, total=None, labels=None, heads=True, cols=4, cell=50, fs=30, ink=INK,
         zero_red=True, write=None, xrow=False):
    """2-digit × 2-digit column method on squared paper: a sign column and `cols` digit columns.
    Rows: top number, × bottom number, ones row (p1), tens row (p2), total. Each of p1 / p2 / total is a string
    right-aligned in the columns (None or '' = empty cells to write in; ' ' = empty cell; '?' = a yellow box
    for a missing digit). The last digit of p2 is drawn red when it is the placeholder 0.
    labels = (text beside p1, text beside p2), e.g. ('(23 × 1)', '(23 × 30)').
    xrow = add a short tinted strip under each partial product row for the small exchanged digits."""
    hh = 30 if heads else 0
    xs = round(cell * 0.5) if xrow else 0
    # top of each row: top, bot, p1, p2, total (a strip of height xs follows p1 and p2)
    ry = [0, cell, 2 * cell, 3 * cell + xs, 4 * cell + 2 * xs]
    lw = 0
    if labels:
        lw = max(len(t) for t in labels if t) * fs * 0.42 + 24
    ncol = cols + 1
    Wd = 8 + ncol * cell + lw
    Hd = 8 + hh + 5 * cell + 2 * xs
    ox, oy = 4, 4 + hh
    body = ""
    for r in range(5):
        for c in range(ncol):
            body += _cell(ox + c * cell, oy + ry[r], cell)
    if xrow:
        for r in (2, 3):
            for c in range(ncol):
                body += (f'<rect x="{ox + c * cell:.1f}" y="{oy + ry[r] + cell:.1f}" width="{cell}" height="{xs}" '
                         f'fill="#fff8d6" stroke="#b9c9d8" stroke-width="1.4" stroke-dasharray="4 3"/>')
    if heads:
        names = ["Th", "H", "T", "O"][-cols:] if cols <= 4 else (["TTh", "Th", "H", "T", "O"][-cols:])
        for i, nm in enumerate(names):
            body += _t(ox + (i + 1) * cell + cell / 2, 4 + hh - 8, nm, 18, fill="#666")
    blank = False

    def put(s, r, colr="#222", red_last_zero=False):
        nonlocal body, blank
        if s is None or s == "":
            blank = True
            return
        s = str(s)
        for i, ch in enumerate(reversed(s)):
            c = ncol - 1 - i
            x, y = ox + c * cell, oy + ry[r]
            if ch == "?":
                body += f'<rect x="{x + 5}" y="{y + 5}" width="{cell - 10}" height="{cell - 10}" rx="5" fill="{YEL}" stroke="#9a7b00" stroke-width="2"/>'
                blank = True
            elif ch != " ":
                cc = RED if (red_last_zero and i == 0 and ch == "0") else colr
                body += _t(x + cell / 2, y + cell / 2 + fs * 0.36, ch, fs, fill=cc)
    put(top, 0)
    put(bot, 1)
    body += _t(ox + cell / 2, oy + cell * 1.5 + fs * 0.36, "×", fs)
    put(p1, 2, ink)
    put(p2, 3, ink, red_last_zero=zero_red)
    put(total, 4, ink)
    x2 = ox + ncol * cell
    for yl in (ry[2], ry[4], ry[4] + cell):
        body += f'<line x1="{ox}" y1="{oy + yl}" x2="{x2}" y2="{oy + yl}" stroke="#222" stroke-width="3"/>'
    if labels:
        for k, t in enumerate(labels):
            if t:
                body += _t(x2 + 12, oy + ry[2 + k] + cell / 2 + 8, t, round(fs * 0.7), w="700", fill="#666", anchor="start")
    s = svg._svg(round(Wd), round(Hd), body)
    return W(s, blank if write is None else write)


def area(a, b, fill=False, cw=112, rh=62, fs=28):
    """Area model grid for a × b (both 2-digit): columns = tens and ones of a, rows = tens and ones of b.
    fill = write the four partial products in; otherwise the cells are empty to write in."""
    ta, oa = (a // 10) * 10, a % 10
    tb, ob = (b // 10) * 10, b % 10
    hw = 84
    body = ""
    x0, y0 = 4, 4
    head = [("×", "#e9eef4"), (str(ta), "#dbeaf7"), (str(oa), "#fde3c0")]
    for i, (t, f) in enumerate(head):
        w = hw if i == 0 else cw
        x = x0 + (0 if i == 0 else hw + (i - 1) * cw)
        body += f'<rect x="{x}" y="{y0}" width="{w}" height="{rh}" fill="{f}" stroke="#555" stroke-width="2"/>'
        body += _t(x + w / 2, y0 + rh / 2 + fs * 0.36, t, fs)
    for j, (v, f) in enumerate([(tb, "#dbeaf7"), (ob, "#fde3c0")]):
        y = y0 + (j + 1) * rh
        body += f'<rect x="{x0}" y="{y}" width="{hw}" height="{rh}" fill="{f}" stroke="#555" stroke-width="2"/>'
        body += _t(x0 + hw / 2, y + rh / 2 + fs * 0.36, str(v), fs)
        for i, u in enumerate([ta, oa]):
            x = x0 + hw + i * cw
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="#555" stroke-width="2"/>'
            if fill:
                body += _t(x + cw / 2, y + rh / 2 + fs * 0.36, f"{u * v:,}", fs, fill=INK)
    s = svg._svg(8 + hw + 2 * cw, 8 + 3 * rh, body)
    return W(s, not fill)


# ---------------------------------------------------------------- short division ('bus stop')
def bus(dividend, divisor, ans=None, carries=None, rem=None, rbox=False, heads=True, cell=52, fs=30, ink=INK,
        write=None):
    """Short division on squared paper. dividend = digits as a string ('6253'); ans = answer digits lined up
    with the dividend (' ' = empty cell; None = all empty to write in). carries = {index: digit}: small red
    exchanged digits in front of that dividend digit. rbox = add 'r' and a box after the answer (rem fills it)."""
    d = str(dividend)
    n = len(d)
    hh = 28 if heads else 0
    extra = 2 if (rbox or rem is not None) else 0
    ox, oy = 4 + cell, 4 + hh
    body = ""
    for i in range(-1, n):
        for j in range(2):
            body += _cell(ox + i * cell, oy + j * cell, cell)
    for k in range(extra):
        body += _cell(ox + (n + k) * cell, oy, cell)
    if heads:
        for i in range(n):
            nm = HEADS[n - 1 - i] if n - 1 - i < len(HEADS) else ""
            body += _t(ox + i * cell + cell / 2, 4 + hh - 8, nm, 17, fill="#666")
    # the bracket
    body += f'<path d="M {ox} {oy + 2 * cell - 4} L {ox} {oy + cell} L {ox + n * cell} {oy + cell}" fill="none" stroke="#222" stroke-width="3.5"/>'
    body += _t(ox - cell / 2, oy + cell * 1.5 + fs * 0.36, str(divisor), fs)
    for i, ch in enumerate(d):
        body += _t(ox + i * cell + cell / 2 + 4, oy + cell * 1.5 + fs * 0.36, ch, fs)
        if carries and i in carries:
            body += _t(ox + i * cell + 11, oy + cell * 1.5 - 1, str(carries[i]), 18, fill=RED)
    blank = ans is None
    if ans is not None:
        for i, ch in enumerate(str(ans)):
            if ch.strip():
                body += _t(ox + i * cell + cell / 2 + 4, oy + cell / 2 + fs * 0.36, ch, fs, fill=ink)
    if extra:
        body += _t(ox + n * cell + cell / 2, oy + cell / 2 + fs * 0.36, "r", fs, fill="#222")
        if rem is None:
            body += f'<rect x="{ox + (n + 1) * cell + 5}" y="{oy + 5}" width="{cell - 10}" height="{cell - 10}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
            blank = True
        else:
            body += _t(ox + (n + 1) * cell + cell / 2, oy + cell / 2 + fs * 0.36, str(rem), fs, fill=ink)
    s = svg._svg(ox + (n + extra) * cell + 6, oy + 2 * cell + 6, body)
    return W(s, blank if write is None else write)


def dmsb(hi=None, w=150, h=96, gap=26):
    """The DMSB card: Divide, Multiply, Subtract, Bring down, with a sign on each tile. hi = letter to highlight."""
    tiles = [("D", "Divide", "÷"), ("M", "Multiply", "×"), ("S", "Subtract", "−"), ("B", "Bring down", "↓")]
    body = ""
    for i, (k, word, sign) in enumerate(tiles):
        x = 4 + i * (w + gap)
        on = k == hi
        body += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="12" fill="{YEL if on else "#eef5fb"}" stroke="{GREEN if on else "#7a8794"}" stroke-width="{4 if on else 2}"/>'
        body += _t(x + 30, 54, k, 40, fill=INK)
        body += _t(x + w - 32, 54, sign, 34, fill=ORANGE)
        body += _t(x + w / 2, 4 + h - 14, word, 21, w="700", fill="#222")
        if i < 3:
            xa = x + w + 4
            body += (f'<line x1="{xa}" y1="{4 + h / 2}" x2="{xa + gap - 12}" y2="{4 + h / 2}" stroke="#555" stroke-width="3"/>'
                     f'<polygon points="{xa + gap - 14},{h / 2 - 3} {xa + gap - 4},{4 + h / 2} {xa + gap - 14},{h / 2 + 11}" fill="#555"/>')
    return svg._svg(8 + 4 * w + 3 * gap, h + 8, body)


# ---------------------------------------------------------------- place value chart with counters in groups
PVN = {"Th": ("Thousands", "1,000", "#1f6fb2", "white", "#cfe2f3"),
       "H": ("Hundreds", "100", "#2E7D32", "white", "#d7ecd2"),
       "T": ("Tens", "10", "#f2c300", "#222", "#f6e0a8"),
       "O": ("Ones", "1", "#d9534f", "white", "#f4b6b0")}


def pvc(counts, cols=None, divisor=None, per_row=4, r=15, gap=36, cw=None, write=None, cap=None):
    """Place value chart with counters. counts = counters per column; cols default from the length
    (('T','O'), ('H','T','O') or ('Th','H','T','O')). divisor = put the counters in rows of that many, one ring
    per full group (a leftover row gets a dashed orange ring). Without a divisor the counters are loose
    (rows of per_row) for students to ring (a write-in picture)."""
    cols = cols or (("T", "O"), ("H", "T", "O"), ("Th", "H", "T", "O"))[len(counts) - 2]
    per = divisor or per_row
    cw = cw or max(132, per * gap + 30)
    head = 40
    nrows = max(1, max((c + per - 1) // per for c in counts))
    rh = gap + (12 if divisor else 0)
    H = head + nrows * rh + 16
    body = ""
    for j, c in enumerate(cols):
        name, val, bg, fg, hb = PVN[c]
        x = 4 + j * cw
        body += f'<rect x="{x}" y="4" width="{cw}" height="{head}" fill="{hb}" stroke="#222" stroke-width="2"/>'
        body += _t(x + cw / 2, 4 + head / 2 + 7, name, 19)
        body += f'<rect x="{x}" y="{4 + head}" width="{cw}" height="{H - head}" fill="white" stroke="#222" stroke-width="2"/>'
        n = counts[j]
        for g in range((n + per - 1) // per):
            k = min(per, n - g * per)
            cy = 4 + head + 8 + g * rh + rh / 2
            x0 = x + cw / 2 - (per - 1) * gap / 2
            if divisor:
                full = k == per
                rx0 = x0 - r - 6
                body += (f'<rect x="{rx0:.1f}" y="{cy - r - 5:.1f}" width="{(per - 1) * gap + 2 * r + 12:.1f}" height="{2 * r + 10}" rx="{r + 5}" '
                         f'fill="none" stroke="{INK if full else ORANGE}" stroke-width="2.6"{"" if full else " stroke-dasharray=\"6 4\""}/>')
            for i in range(k):
                cx = x0 + i * gap
                fsz = r * (1.0 if len(val) <= 2 else 0.72 if len(val) == 3 else 0.56)
                body += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{bg}" stroke="#222" stroke-width="1.5"/>'
                         + _t(cx, cy + fsz * 0.36, val, round(fsz), fill=fg))
    Hs = H + 8
    if cap:
        body += _t(4 + len(cols) * cw / 2, H + 32, cap, 22)
        Hs = H + 44
    s = svg._svg(8 + len(cols) * cw, round(Hs), body)
    return W(s, (divisor is None) if write is None else write)


# ---------------------------------------------------------------- dots and arrays
def dotset(n, per_row=10, r=11, gap=32, write=True, fill="#1f6fb2"):
    """n loose dots in rows (students ring the groups)."""
    rows = (n + per_row - 1) // per_row
    body = ""
    for i in range(n):
        body += f'<circle cx="{18 + (i % per_row) * gap}" cy="{18 + (i // per_row) * gap}" r="{r}" fill="{fill}"/>'
    s = svg._svg(36 + (min(n, per_row) - 1) * gap, 36 + (rows - 1) * gap, body)
    return W(s, write)


def split_array(rows, cols, split=None, r=10, gap=30, label=None, fs=22):
    """An array of rows × cols dots. split = draw a red dashed line after every `split` rows (equal parts)."""
    body = ""
    ox, oy = 14, 14
    for i in range(rows):
        for j in range(cols):
            body += f'<circle cx="{ox + j * gap + gap / 2}" cy="{oy + i * gap + gap / 2}" r="{r}" fill="#1f6fb2"/>'
    body += f'<rect x="{ox}" y="{oy}" width="{cols * gap}" height="{rows * gap}" rx="8" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>'
    if split:
        for k in range(split, rows, split):
            y = oy + k * gap
            body += f'<line x1="{ox - 8}" y1="{y}" x2="{ox + cols * gap + 8}" y2="{y}" stroke="{RED}" stroke-width="3" stroke-dasharray="8 5"/>'
    H = oy + rows * gap + 14
    if label:
        body += _t(ox + cols * gap / 2, H + 20, label, fs)
        H += 34
    return svg._svg(ox * 2 + cols * gap, H, body)


def says(name, text, w=440, fs=22):
    """a named speech box with one or two lines of plain text."""
    from defs._w09_g3g4 import says_t
    return says_t(name, text, w=w, fs=fs)
