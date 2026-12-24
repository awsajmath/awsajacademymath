"""Shared helpers for year batch yb01 (Kindergarten W11): spaced 4-box warm-ups and pictures for
take away, subtraction on a number line, doubles, missing number problems and groups of tens and ones.
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED / ELL Kindergarten."""
import svg
from lessons import BOX, SBOX
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, pw, RED, YEL, GRN
from defs._k_w09 import tfn, trk, rods, b10
from defs._k_addition import icon, BLU
from defs._k_w11 import crow
from defs._cc_b1 import obj

_F = 'font-family="Andika, sans-serif"'
MINUS = "−"


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def vis(s):
    return f'<div class="vis">{s}</div>'


def big(text):
    return f'<p class="big">{text.replace("{B}", SBOX)}</p>'


def fr(text):
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def frs(*texts):
    return "".join(fr(t) for t in texts)


def choices(items):
    return '<p class="choices">' + "".join(f'<span class="ch">{n}</span>' for n in items) + '</p>'


TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


def w4(items):
    """4 warm-up dicts (q, a, slide, strand, when, calc) easy to hard -> (warm4, old 4-row warm)."""
    for it in items:
        it.setdefault("calc", False)
    warm = [dict(low={k: it[k] for k in ("q", "a", "slide")}, high={k: it[k] for k in ("q", "a", "slide")}) for it in items]
    return [dict(it) for it in items], warm


# ---------------------------------------------------------------- pictures
def group(kind, n, s=52, per=5, col=None, gap=10):
    """n pictures in rows of `per`."""
    rows = max(1, (n + per - 1) // per)
    body = "".join(obj(kind, 6 + s / 2 + (i % per) * (s + gap), 6 + s / 2 + (i // per) * (s + gap), s * 0.9, col) for i in range(n))
    return svg._svg(12 + min(n, per) * (s + gap) - gap, 12 + rows * (s + gap) - gap, body)


def nl100(arrow, unit=38, fs=22):
    """0 to 100 number line marked in tens with a red arrow pointing down at `arrow`."""
    x0, y0 = 24, 62
    body = f'<line x1="{x0-10}" y1="{y0}" x2="{x0+10*unit+10}" y2="{y0}" stroke="#222" stroke-width="3"/>'
    for i in range(11):
        x = x0 + i * unit
        body += (f'<line x1="{x}" y1="{y0-12}" x2="{x}" y2="{y0+12}" stroke="#222" stroke-width="2.5"/>'
                 f'<text x="{x}" y="{y0+14+fs}" {_F} font-size="{fs}" text-anchor="middle">{i*10}</text>')
    ax = x0 + arrow / 10 * unit
    body += (f'<line x1="{ax}" y1="8" x2="{ax}" y2="{y0-18}" stroke="{RED}" stroke-width="4"/>'
             f'<polygon points="{ax},{y0-12} {ax-9},{y0-26} {ax+9},{y0-26}" fill="{RED}"/>')
    return svg._svg(2 * x0 + 10 * unit, y0 + 22 + fs, body)


def two_rows(a, b, r=18, gap=46):
    """two rows of counters, lined up from the left, to compare (more / fewer)."""
    body = ""
    for row, (n, col) in enumerate(((a, RED), (b, BLU))):
        for i in range(n):
            body += f'<circle cx="{6+r+i*gap}" cy="{6+r+row*(2*r+16)}" r="{r}" fill="{col}" stroke="#222" stroke-width="2"/>'
    return svg._svg(12 + 2 * r + (max(a, b) - 1) * gap, 12 + 4 * r + 16, body)


def take_row(n, take, kind="counter", s=56, gap=12, per=10, col=None):
    """n pictures in a row (wraps at `per`); the last `take` are crossed out with a big X (taken away)."""
    body = ""
    for i in range(n):
        cx, cy = 6 + s / 2 + (i % per) * (s + gap), 6 + s / 2 + (i // per) * (s + gap)
        if kind == "counter":
            body += f'<circle cx="{cx}" cy="{cy}" r="{s*0.42}" fill="{col or RED}" stroke="#222" stroke-width="2.2"/>'
        else:
            body += obj(kind, cx, cy, s * 0.9, col)
        if i >= n - take:
            h = s * 0.46
            body += (f'<line x1="{cx-h}" y1="{cy-h}" x2="{cx+h}" y2="{cy+h}" stroke="#222" stroke-width="4.5" stroke-linecap="round"/>'
                     f'<line x1="{cx+h}" y1="{cy-h}" x2="{cx-h}" y2="{cy+h}" stroke="#222" stroke-width="4.5" stroke-linecap="round"/>')
    rows = (n + per - 1) // per
    return svg._svg(12 + min(n, per) * (s + gap) - gap, 12 + rows * (s + gap) - gap, body)


def plain_row(n, kind="counter", s=56, gap=12, per=10, col=None, write=False):
    out = take_row(n, 0, kind, s, gap, per, col)
    return W(out) if write else out


def nl10(lo=0, hi=10, start=None, back=0, rings=(), blanks=(), unit=56, fs=30, write=True):
    """big 0 to 10 number line. back = jumps of 1 drawn as arcs going LEFT from `start` (take away).
    rings = numbers circled; blanks = numbers left as empty boxes."""
    n = hi - lo
    x0, y0 = 26, 86
    body = f'<line x1="{x0-12}" y1="{y0}" x2="{x0+n*unit+12}" y2="{y0}" stroke="#222" stroke-width="3.2"/>'
    for i in range(n + 1):
        x, v = x0 + i * unit, lo + i
        body += f'<line x1="{x}" y1="{y0-12}" x2="{x}" y2="{y0+12}" stroke="#222" stroke-width="2.6"/>'
        if v in blanks:
            body += f'<rect x="{x-17}" y="{y0+16}" width="34" height="38" fill="white" stroke="#222" stroke-width="2.2"/>'
        else:
            body += f'<text x="{x}" y="{y0+16+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
        if v in rings:
            body += f'<circle cx="{x}" cy="{y0+16+fs*0.64}" r="{fs*0.74}" fill="none" stroke="{BLU}" stroke-width="3.2"/>'
    if start is not None:
        for j in range(back):
            a, b = x0 + (start - lo - j) * unit, x0 + (start - lo - j - 1) * unit
            body += (f'<path d="M{a-3},{y0-15} Q{(a+b)/2},{y0-66} {b+3},{y0-15}" fill="none" stroke="{RED}" stroke-width="3.4"/>'
                     f'<polygon points="{b+3},{y0-14} {b+12},{y0-25} {b-1},{y0-27}" fill="{RED}"/>')
    out = svg._svg(2 * x0 + n * unit, y0 + 30 + fs, body)
    return W(out) if write else out


def domino(a, b, s=46):
    """a domino with a dots on the left half and b dots on the right half (dice patterns)."""
    P = {0: [], 1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
         5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}
    side = 3 * s
    body = (f'<rect x="4" y="4" width="{2*side}" height="{side}" rx="14" fill="white" stroke="#222" stroke-width="3"/>'
            f'<line x1="{4+side}" y1="10" x2="{4+side}" y2="{side-2}" stroke="#222" stroke-width="3"/>')
    for k, n in enumerate((a, b)):
        for (c, r) in P[n]:
            body += f'<circle cx="{4+k*side+s/2+c*s}" cy="{4+s/2+r*s}" r="{s*0.3}" fill="#222"/>'
    return svg._svg(2 * side + 8, side + 8, body)


def dbl_frame(n, cell=50):
    """a ten frame with n red on the top row and n yellow on the bottom row (a double)."""
    body = ""
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2.5"/>'
        if c < n:
            body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{RED if r == 0 else YEL}" stroke="#222" stroke-width="1.5"/>'
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, body)


def hands(a, b, s=1.0):
    """two hands side by side showing a and b fingers (simple drawn hands: palm + raised fingers)."""
    def hand(x0, n, flip):
        out = f'<rect x="{x0+10}" y="{70*s}" width="{90*s}" height="{70*s}" rx="{22*s}" fill="#f3c9a0" stroke="#222" stroke-width="2.2"/>'
        for f in range(5):
            fx = x0 + (12 + f * 18) * s if not flip else x0 + (12 + (4 - f) * 18) * s
            up = f < n
            hgt = (62 if up else 22) * s
            out += f'<rect x="{fx}" y="{70*s-hgt+8*s}" width="{15*s}" height="{hgt}" rx="{7*s}" fill="#f3c9a0" stroke="#222" stroke-width="2"/>'
        return out
    return svg._svg(240 * s, 146 * s, hand(4, a, False) + hand(130 * s, b, True))


def tens_ones(tens, ones, s=17, gap=10):
    """tens rods standing up side by side, then loose ones cubes in a column of up to 5 beside them."""
    ROD = "#f2c300"
    body = ""
    for t in range(tens):
        x = 4 + t * (s + gap)
        body += f'<rect x="{x}" y="4" width="{s}" height="{10*s}" fill="{ROD}" stroke="#222" stroke-width="1.6"/>'
        body += "".join(f'<line x1="{x}" y1="{4+i*s}" x2="{x+s}" y2="{4+i*s}" stroke="#8a6d00" stroke-width="0.8"/>' for i in range(1, 10))
    x0 = 4 + tens * (s + gap) + (12 if tens else 0)
    for i in range(ones):
        c, r = i // 5, i % 5
        body += f'<rect x="{x0+c*(s+6)}" y="{4+10*s-(r+1)*(s+4)+4}" width="{s}" height="{s}" fill="#e04a3a" stroke="#222" stroke-width="1.6"/>'
    w = x0 + ((ones + 4) // 5) * (s + 6) + 4 if ones else x0 - (12 if tens else 0) + 4
    return svg._svg(w, 10 * s + 8, body)


def pencil_packs(tens, ones, s=1.0):
    """packs of 10 pencils (a band around each pack, labeled 10) and loose pencils."""
    body, x = "", 4
    for t in range(tens):
        for i in range(10):
            px = x + i * 7 * s
            body += (f'<rect x="{px}" y="{16*s}" width="{6*s}" height="{96*s}" fill="#f2c300" stroke="#222" stroke-width="1"/>'
                     f'<polygon points="{px},{16*s} {px+3*s},{4*s} {px+6*s},{16*s}" fill="#f4d9a6" stroke="#222" stroke-width="0.8"/>')
        body += (f'<rect x="{x-3}" y="{54*s}" width="{70*s+3}" height="{18*s}" fill="#1f5fbf" stroke="#222" stroke-width="1.4"/>'
                 f'<text x="{x+35*s}" y="{68*s}" {_F} font-size="{15*s}" fill="white" font-weight="bold" text-anchor="middle">10</text>')
        x += 70 * s + 22 * s
    for i in range(ones):
        px = x + i * 16 * s
        body += (f'<rect x="{px}" y="{16*s}" width="{8*s}" height="{96*s}" fill="#f2c300" stroke="#222" stroke-width="1.2"/>'
                 f'<polygon points="{px},{16*s} {px+4*s},{4*s} {px+8*s},{16*s}" fill="#f4d9a6" stroke="#222" stroke-width="1"/>')
    w = x + (ones * 16 * s if ones else -22 * s) + 6
    return svg._svg(w, 118 * s, body)


def bags(n, kind="apple", s=40, cols=5):
    """a box holding n things (a picture inside)."""
    return group(kind, n, s=s, per=cols)


# ---------------------------------------------------------------- spaced warm-ups (K, W11): 4 boxes per lesson
# last week = W10 (number line to 100, tens to 100, 1 more / 1 less, part-whole); last month = W07 to W08 (compare and
# order to 20, count to 50, count in 10s); last term = W01 to W06 or PK (shapes, length, height, compare groups);
# fluency = counting and subitising. Never the lesson's own skill.
T = dict(cell=62, h=58, fs=27)


def wcount(n, what="counters"):
    return dict(q=f'Count the {what}.{vis(tfn(n, cell=40))}{big("{B}")}', a=str(n), slide=f"Count the {what}.", strand="Counting", when="fluency")


def wpics(kind, n, label):
    return dict(q=f'Count the {label}.{vis(group(kind, n, s=46))}{big("{B}")}', a=str(n), slide=f"Count the {label}.", strand="Counting", when="fluency")


def wshape(word, kinds, ans):
    return dict(q=f'Circle the <b>{word}</b>.{vis(wshapes(*kinds))}', a=ans, slide=f"Circle the {word}.", strand="Shape", when="last term")


def wcmp(word, nums, ans):
    return dict(q=f'Circle the <b>{word}</b> number.{choices(nums)}', a=str(ans), slide=f"Circle the {word} number: {', '.join(map(str, nums))}.",
                strand="Compare", when="last month")


def wtrack(lead, vals, ans, strand="Counting", when="last month"):
    return dict(q=f'{lead}{vis(trk(vals, **T))}', a=str(ans), slide=f"{lead} " + ", ".join("___" if v is None else str(v) for v in vals),
                strand=strand, when=when)


def wtens(n):
    return dict(q=f'Count in tens. How many cubes?{vis(rods(n, s=15, gap=7))}{big("{B}")}', a=str(n * 10), slide="Count in tens. How many cubes?",
                strand="Place value", when="last week")


def warrow(n):
    return dict(q=f'What number is the arrow on?{vis(nl100(n))}{big("{B}")}', a=str(n), slide="What number is the arrow on?",
                strand="Number line", when="last week")


def beside(L, parts=("ido", "wedo", "youdo"), skip=()):
    """K sheets (yb01): a picture with a number sentence goes in a WIDE cell, the picture beside the sentence
    (render_sheet2._cell puts a leading <div class="vis"> picture beside the answer boxes), so a 3-box sentence
    stays on one line and two problems fit on a page. skip = (part, index) pairs to leave as they are."""
    for k in parts:
        for i, p in enumerate(L[k]):
            if (k, i) in skip or not p.get("svg") or 'class="box' not in p.get("work", ""):
                continue
            p["work"] = f'<div class="vis">{p.pop("svg")}</div>' + p["work"]
            p["wide"] = True


def grid_counters(red, white, per=2, r=20, gap=50):
    """red counters then white (empty) counters in a small block, `per` a row (a bond picture for a check box)."""
    body = ""
    for i in range(red + white):
        cx, cy = 6 + r + (i % per) * gap, 6 + r + (i // per) * gap
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{RED if i < red else "white"}" stroke="#222" stroke-width="2.2"/>'
    rows = (red + white + per - 1) // per
    return svg._svg(12 + 2 * r + (per - 1) * gap, 12 + 2 * r + (rows - 1) * gap, body)


def wide3(L, parts=("ido", "wedo", "youdo", "exit"), n=3):
    """K (yb01): a sentence frame with 3 or more answer boxes on one line is too wide for a half-width cell
    (it runs past the cell edge), so that problem takes the full width. The picture stays in `svg` (slides keep it)."""
    import re
    for k in parts:
        for p in L[k]:
            frames = re.findall(r'<p class="frame">(.*?)</p>', p.get("work", ""), re.S)
            if any(f.count('class="box') >= n for f in frames):
                p["wide"] = True
