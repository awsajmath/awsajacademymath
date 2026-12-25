"""G3 · Add fractions and mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 12 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg.
Upgraded by year batch yb30 in the new design (warm4, intros, tools, test formats). Every fraction is stacked: the
number sentences, true / false rows, choices, stories and speech bubbles are drawn in svg (FR toolkit below), and the
answers and notes say fractions in words ("1 and 6 sevenths"), so no slash fraction is printed anywhere.

FR toolkit (used by the G3 W10 yb30 fraction lessons, imported by g3_subtract_two_fractions and
g3_convert_improper_fractions_to_mixed_numbers):
  EQ(*tokens)   a number sentence: 7 or "+" (text), (n, d) a stacked fraction, M(w, n, d) a mixed number,
                None a write-in box (inside a fraction: box over a bar over box; landscape boxes)
  TF(*rows)     true / false rows: each row a list of tokens, then True and False to circle
  MC(opts)      a) b) c) d) choices, each a token
  STORY(*lines) a short story: each line a list of words and tokens (fractions stay stacked)
  SAYS(name, tokens)  a speech bubble with a name
  PW(whole, parts)    part-whole model
  NL(d, lo, hi, ...)  a number line with jumps (one color per group), marks under tick marks
  BARS(d, parts)      bars cut into d equal parts, colored by part, crossed-out parts
  wf / wm       fractions in words for answers and notes ("6 sevenths", "1 and 6 sevenths")"""
import re
import svg
from lessons import BOX, lines, yes_no, _gd
from defs._g4_fractions import col, row
from defs._yb30 import add_intros, add_tools, calc, big_boxes, warm_text, warm_guide, fix_prompts, fr

FF = 'font-family="Andika, sans-serif"'
INK, BLUE, ORANGE, RED, GREEN = "#222", "#1f6fb2", "#E08A1E", "#c0392b", "#2e8b57"
YEL, LBLUE, LGREEN, PINK = "#F6C445", "#7FB3E0", "#8BC98A", "#E9A6C8"
M = lambda w, n, d: ("m", w, n, d)
_OPS = set("+−-×÷=<>?,")
_S = {'bs': 1.0}
BIGC = ' data-cell="1"'   # the whole-number boxes set the print size (the stacked boxes are 2 thirds as tall)
_DEN = {2: "half", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth",
        11: "eleventh", 12: "twelfth"}


def wf(n, d):
    """a fraction in words: wf(6, 7) = '6 sevenths'."""
    name = _DEN[d] + ("" if n == 1 else ("ves" if d == 2 else "s"))
    if d == 2 and n != 1: name = "halves"
    return f"{n} {name}"


def wm(w, n, d):
    """a mixed number in words: wm(1, 6, 7) = '1 and 6 sevenths'."""
    return f"{w} and {wf(n, d)}" if n else str(w)


# ---------------------------------------------------------------- tokens
def _t(x, y, s, fs, fill=INK, anchor="middle", weight="700"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {FF} font-size="{fs:.0f}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def _bx(x, y, w, h, cell=""):
    """a write-in box; cell=' data-cell="1"' marks the whole-number box that sets the picture's print size."""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="white" stroke="{INK}" stroke-width="2.6"{cell}/>'


def _isnum(s):
    return bool(re.fullmatch(r"[\d,.]+", s)) or s in _OPS


def _fw(n, d, fs):
    bw = fs * 1.45 * _S['bs']
    a = bw if n is None else len(str(n)) * fs * 0.62
    b = bw if d is None else len(str(d)) * fs * 0.62
    return max(a, b) + 14


def _ww(w, fs):
    return fs * 2.2 * _S['bs'] if w is None else len(str(w)) * fs * 0.8 + 6


def tw(it, fs):
    """width of one token."""
    if it is None: return fs * 2.2 * _S['bs']
    if isinstance(it, tuple):
        if it[0] == "m": return _ww(it[1], fs) + 6 + _fw(it[2], it[3], fs)
        return _fw(it[0], it[1], fs)
    s = str(it)
    if _isnum(s): return len(s) * fs * 0.7 + 14 if s not in _OPS else fs * 1.0
    return len(s) * fs * 0.47 + 8


def _frac(cx, cy, n, d, fs, fill=INK):
    w = _fw(n, d, fs)
    bh, bw = fs * 0.95 * _S['bs'], fs * 1.45 * _S['bs']
    o = f'<line x1="{cx - w / 2 + 3:.1f}" y1="{cy:.1f}" x2="{cx + w / 2 - 3:.1f}" y2="{cy:.1f}" stroke="{fill}" stroke-width="{max(2.4, fs / 14):.1f}"/>'
    o += _bx(cx - bw / 2, cy - fs * 0.12 - bh, bw, bh) if n is None else _t(cx, cy - fs * 0.2, n, fs, fill)
    o += _bx(cx - bw / 2, cy + fs * 0.12, bw, bh) if d is None else _t(cx, cy + fs * 0.93, d, fs, fill)
    return o


def tok(x, cy, it, fs, fill=INK):
    """draw one token with its left edge at x and its middle (fraction line) at cy."""
    if it is None:
        k = _S['bs']
        return _bx(x + 2, cy - fs * 0.7 * k, fs * 2.2 * k - 4, fs * 1.4 * k, BIGC)
    if isinstance(it, tuple):
        if it[0] == "m":
            _, w, n, d = it
            ww = _ww(w, fs)
            o = _bx(x + 2, cy - fs * 0.7 * _S['bs'], ww - 4, fs * 1.4 * _S['bs'], BIGC) if w is None else _t(x + ww / 2, cy + fs * 0.45, w, fs * 1.3, fill)
            return o + _frac(x + ww + 6 + _fw(n, d, fs) / 2, cy, n, d, fs, fill)
        return _frac(x + _fw(it[0], it[1], fs) / 2, cy, it[0], it[1], fs, fill)
    s = str(it)
    if _isnum(s): return _t(x + tw(s, fs) / 2, cy + fs * 0.4, s, fs * 1.15, fill)
    return _t(x + 4, cy + fs * 0.3, s, fs * 0.85, fill, anchor="start", weight="400")


def _blank(items):
    for it in items:
        if it is None: return True
        if isinstance(it, tuple) and None in it: return True
    return False


def _wr(s):
    return s if "data-write" in s[:120] else s.replace("<svg ", '<svg data-write="1" ', 1)


def _line(items, fs, x=0, cy=0, gap=12, fill=INK):
    out = ""
    for it in items:
        out += tok(x, cy, it, fs, fill)
        x += tw(it, fs) + gap
    return out, x - gap


def EQ(*items, fs=44, gap=12, bs=1.0):
    """a number sentence with stacked fractions; None = a write-in box. bs: box size factor (bigger boxes print the
    picture smaller, e.g. so 2 exit problems fit in half a page)."""
    _S['bs'] = bs
    cy = fs * 1.2 * max(1, bs) + 6
    body, x = _line(items, fs, 8, cy, gap)
    _S['bs'] = 1.0
    s = svg._svg(round(x + 8), round(2 * cy), body)
    return _wr(s) if _blank(items) else s


def _pill(x, cy, s, fs):
    w, h = len(s) * fs * 0.55 + 26, fs * 1.35
    return (f'<rect x="{x:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="#eef3f8" stroke="{INK}" stroke-width="2"/>'
            + _t(x + w / 2, cy + fs * 0.33, s, fs * 0.9)), w


def TF(*rows, fs=44):
    """true / false rows: each row a list of tokens; True and False pills to circle at the right."""
    lw = max(sum(tw(i, fs) + 12 for i in r) - 12 for r in rows)
    rh = fs * 2.5
    body = ""
    for k, r in enumerate(rows):
        cy = fs * 1.25 + k * rh
        b, _ = _line(r, fs, 8, cy)
        x = lw + 8 + fs * 0.8
        p1, w1 = _pill(x, cy, "True", fs)
        p2, _ = _pill(x + w1 + fs * 0.5, cy, "False", fs)
        body += b + p1 + p2
        if k: body += f'<line x1="4" y1="{cy - rh / 2:.1f}" x2="{x + w1 * 2 + fs:.1f}" y2="{cy - rh / 2:.1f}" stroke="#c9ced4" stroke-width="1.5" stroke-dasharray="6 5"/>'
    W = lw + 8 + fs * 0.8 + 2 * (len("False") * fs * 0.55 + 26) + fs * 0.5 + 8
    return _wr(svg._svg(round(W), round(len(rows) * rh), body))


def MC(opts, fs=40, per=4, letters="abcd"):
    """a) b) c) d) choices (tokens) to circle, `per` in a row."""
    lab = fs * 1.5
    cw = max(tw(o, fs) for o in opts) + lab + fs * 1.4
    rh = fs * 2.7
    body = ""
    for i, o in enumerate(opts):
        x, cy = 6 + (i % per) * cw, fs * 1.3 + (i // per) * rh
        body += _t(x + 4, cy + fs * 0.35, letters[i] + ")", fs * 0.95, anchor="start") + tok(x + lab, cy, o, fs)
    n = min(len(opts), per)
    return _wr(svg._svg(round(12 + n * cw - fs * 1.4), round(((len(opts) - 1) // per + 1) * rh), body))


def STORY(*lns, fs=34):
    """a short story, one list of words / tokens per line (fractions stay stacked); None = a box to write in."""
    rh = fs * 2.55
    body, W = "", 0
    for k, ln in enumerate(lns):
        b, x = _line(ln, fs, 6, fs * 1.25 + k * rh, gap=6)
        body += b
        W = max(W, x)
    s = svg._svg(round(W + 10), round(len(lns) * rh), body)
    return _wr(s) if any(_blank(ln) for ln in lns) else s


def SAYS(name, items, fs=36):
    """a speech bubble: the name, then the tokens."""
    w = sum(tw(i, fs) + 12 for i in items) - 12 + 44
    w = max(w, len(name) * fs * 0.5 + 60)
    h = fs * 2.6 + fs * 1.1
    body = (f'<rect x="3" y="3" width="{w:.1f}" height="{h:.1f}" rx="18" fill="#fffdf3" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M 34 {h + 2:.1f} L 26 {h + 26:.1f} L 60 {h + 2:.1f}" fill="#fffdf3" stroke="{INK}" stroke-width="2.4"/>'
            f'<line x1="36" y1="{h + 2:.1f}" x2="58" y2="{h + 2:.1f}" stroke="#fffdf3" stroke-width="4"/>'
            + _t(22, fs * 1.0 + 4, name + ":", fs * 0.8, anchor="start"))
    b, _ = _line(items, fs, 22, fs * 1.1 + fs * 1.3 + 8)
    s = svg._svg(round(w + 8), round(h + 30), body + b)
    return _wr(s) if _blank(items) else s


def PW(whole, parts, fs=34, r=None, gap=34):
    """part-whole model: the whole on top, the parts below; tokens, None = blank to write in."""
    r = r or max([tw(t, fs) for t in [whole] + list(parts)] + [fs * 2.2]) / 2 + 14
    n = len(parts)
    W = n * 2 * r + (n - 1) * gap + 8
    wx, wy = W / 2, 4 + r
    py = wy + 2.6 * r
    body = ""
    xs = [4 + r + i * (2 * r + gap) for i in range(n)]
    for px in xs:
        body += f'<line x1="{wx:.1f}" y1="{wy:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{INK}" stroke-width="2.4"/>'

    def node(cx, cy, it, fill):
        o = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
        o += tok(cx - tw(it, fs) / 2, cy, it, fs)
        return o
    body += node(wx, wy, whole, "#fff4d6")
    for px, p in zip(xs, parts):
        body += node(px, py, p, "#fffdf3")
    s = svg._svg(round(W), round(py + r + 4), body)
    return _wr(s) if _blank([whole] + list(parts)) else s


def NL(d, lo, hi, start=None, hops=(), marks=None, w=640, fs=42, back=False, dot=True):
    """number line from lo to hi (whole numbers), each whole cut into d equal steps.
    start: the step (from lo) where the jumps begin; hops: [(k, color, label token or None), ...] groups of k unit jumps
    (forward, or back when back=True); marks: {step: token} under a tick mark (e.g. a mixed number)."""
    steps = d * (hi - lo)
    x0 = 36
    X = lambda i: x0 + w * i / steps
    lab = any(h[2] is not None for h in hops)
    y = (fs * 2.6 + 80 if lab else 78) if hops else 26
    body = f'<line x1="{x0 - 16}" y1="{y}" x2="{X(steps) + 16:.1f}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    for i in range(steps + 1):
        big = i % d == 0
        body += f'<line x1="{X(i):.1f}" y1="{y - (17 if big else 11)}" x2="{X(i):.1f}" y2="{y + (17 if big else 11)}" stroke="{INK}" stroke-width="{3 if big else 2.2}"/>'
        if big:
            body += _t(X(i), y + fs * 1.5 + 6, lo + i // d, fs * 1.2)
        elif marks and i in marks:
            body += tok(X(i) - tw(marks[i], fs * 0.8) / 2, y + fs * 1.45, marks[i], fs * 0.8, BLUE)
    if start is not None and hops:
        sgn = -1 if back else 1
        at = start
        for k, colr, lb in hops:
            a0 = at
            for j in range(k):
                a, b = X(at), X(at + sgn)
                body += f'<path d="M{a:.1f},{y - 4} Q{(a + b) / 2:.1f},{y - 62} {b:.1f},{y - 4}" fill="none" stroke="{colr}" stroke-width="4"/>'
                at += sgn
            body += svg.arc_head((a + b) / 2, y - 62, b, y - 4, colr, L=17, W=9)
            if lb is not None:
                mid = (X(a0) + X(at)) / 2
                body += tok(mid - tw(lb, fs * 0.75) / 2, y - 62 - fs * 1.05, lb, fs * 0.8, colr)
        if dot:
            body += f'<circle cx="{X(start):.1f}" cy="{y}" r="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/>'
    H = y + fs * 2.6 + (14 if marks else 4)
    return svg._svg(round(X(steps) + 36), round(H), body)


def BARS(d, parts, cols=(LBLUE, YEL, LGREEN, PINK), n=None, w=440, h=52, gap=12, cross=0, write=False):
    """bars each cut into d equal parts, filled in order with `parts` (counts, one color each), on to the next bar
    past a whole. n = number of bars. cross = the last `cross` shaded parts crossed out. write = students shade."""
    total = sum(parts)
    n = n or max(1, -(-total // d))
    fill = []
    for i, k in enumerate(parts):
        fill += [cols[i % len(cols)]] * k
    body, x0, cw = "", 6, w / d
    for b in range(n):
        y0 = 6 + b * (h + gap)
        for i in range(d):
            j = b * d + i
            c = fill[j] if j < len(fill) and not write else "white"
            x = x0 + i * cw
            body += f'<rect x="{x:.1f}" y="{y0}" width="{cw:.1f}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="2.4"{NCA if not write else ""}/>'
            if cross and total - cross <= j < total:
                body += (f'<path d="M{x + 7:.1f},{y0 + 7} L{x + cw - 7:.1f},{y0 + h - 7} M{x + cw - 7:.1f},{y0 + 7} L{x + 7:.1f},{y0 + h - 7}" '
                         f'stroke="{RED}" stroke-width="3.6" stroke-linecap="round"/>')
    s = svg._svg(round(w + 2 * x0), round(12 + n * (h + gap) - gap), body)
    return _wr(s) if write else s


pic = lambda *s: col(*s, gap=18)
side = lambda *s: row(*s, gap=44)   # picture and sentence side by side: a wide picture that fills a full-width cell
NCA = ' data-cell="0"'


def ntool(d, lo, hi, start=None, jumps=()):
    """numberline tool set up with this problem's line and jumps (values as numbers)."""
    t = {"k": "numberline", "from": lo, "to": hi, "den": d}
    if start is not None:
        t["marks"] = [round(lo + start / d, 4)]
    if jumps:
        t["jumps"] = [[round(a, 4), round(b, 4), ""] for a, b in jumps]
    return t


def fbar(d, shaded, bars=None):
    t = {"k": "fractionbar", "den": d, "shaded": shaded}
    if bars: t["bars"] = bars
    return t


def pwt(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": parts}


# ================================================================ the lesson
L = dict(
    id="G3_Add_fractions_and_mixed_numbers", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "partwhole", "grid"],
    grade="Grade 3",
    title="Add fractions and mixed numbers",
    ican="I can add a fraction to a whole number or a mixed number.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 12",
    student_intro="In this lesson we will add a fraction to a whole number or to a mixed number.",
    warm4=[
        dict(q=f'Find the total.<div class="vis">{__import__("lessons").notes_svg([5, 1, 1], w=150, h=78)}</div><p class="frame">QR {BOX}</p>', a="QR 7",
             slide="QR 5 + QR 1 + QR 1 = QR ___", strand="Money", when="last term", calc=False),
        dict(q=calc("7 × 6 ="), a="42", slide="7 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=calc("356 + 248 ="), a="604", slide="356 + 248 = ___", strand="Add", when="last term", calc=True),
        dict(q=f'Ali has 3 bags. Each bag has 8 dates. Ali eats 5 dates. How many dates are left?<p class="frame">{BOX} dates</p>', a="19 dates (3 × 8 = 24, 24 − 5 = 19)",
             slide="Ali has 3 bags of 8 dates. Ali eats 5 dates. How many dates are left?", strand="Two-step problems", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Complete the part-whole model.<div class="vis">{PW(M(3, 2, 5), [None, (None, None)], fs=30)}</div>', a="3 and 2 fifths",
             slide="Split the mixed number into a whole number and a fraction."),
        dict(q=f'Add.<div class="vis">{pic(EQ((2, 5), "+", (2, 5), fs=44), EQ("=", (None, 5), fs=44))}</div>', a="4 fifths", slide="Add the fifths."),
        dict(q=f'Write as a mixed number.<div class="vis">{pic(EQ((7, 5), fs=44), EQ("=", M(None, None, 5), fs=44))}</div>', a="1 and 2 fifths",
             slide="Write the improper fraction as a mixed number."),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction"), ("partition", "split into parts"),
               ("improper fraction", "the numerator is equal to or greater than the denominator")],
        svg=pic(BARS(6, [8, 3], w=380, h=44), EQ(M(1, 2, 6), "+", (3, 6), "=", M(1, 5, 6), fs=40)),
        rule="Keep the whole number. Add only the fractions. If the fractions make a whole, regroup.",
        stem="The denominators are the same, so I add the numerators.",
    ),
    ido=[
        dict(prompt="Add a whole number and a fraction.", svg=pic(BARS(5, [5, 2]), EQ(1, "+", (2, 5), "=", M(None, None, None))), work="",
             a="1 and 2 fifths"),
        dict(prompt="Add. Keep the whole. Add the sevenths.", svg=pic(BARS(7, [10, 3]), EQ(M(1, 3, 7), "+", (3, 7), "=", M(None, None, 7))), work="",
             a="1 and 6 sevenths"),
        dict(wide=True, prompt="Start on the mixed number. Break apart the fraction. Jump to the next whole, then jump again.",
             svg=side(NL(8, 2, 4, start=6, hops=[(2, ORANGE, (2, 8)), (3, GREEN, (3, 8))], marks={6: M(2, 6, 8)}, w=560),
                      EQ(M(2, 6, 8), "+", (5, 8), "=", M(None, None, 8))), work="",
             a="3 and 3 eighths (5 eighths = 2 eighths + 3 eighths)"),
    ],
    wedo=[
        dict(prompt="Add. Keep the 3 wholes.", wide=True, svg=side(BARS(8, [27, 2], w=360, h=36, gap=8), EQ(M(3, 3, 8), "+", (2, 8), "=", M(None, None, 8))), work="",
             a="3 and 5 eighths"),
        dict(prompt="Find the total. Circle the answer.",
             wide=True, svg=side(EQ(M(1, 1, 5), "+", (3, 5), "=", "?"), MC([M(1, 4, 5), (4, 5), M(1, 4, 10), M(2, 4, 5)], per=2)), work="",
             a="a) 1 and 4 fifths"),
        dict(wide=True, prompt="Break apart the fraction to jump to the next whole. Complete.",
             svg=side(NL(7, 1, 3, start=4, hops=[(3, ORANGE, (None, 7)), (3, GREEN, (None, 7))], marks={4: M(1, 4, 7)}, w=560),
                      EQ(M(1, 4, 7), "+", (6, 7), "=", M(None, None, 7))), work="",
             a="Break apart 6 sevenths into 3 sevenths and 3 sevenths. The total is 2 and 3 sevenths."),
        dict(prompt="Wafa adds. Is Wafa right? Explain why.",
             svg=side(SAYS("Wafa", [M(1, 4, 9), "+", (2, 9), "=", (7, 9)]), EQ(M(1, 4, 9), "+", (2, 9), "=", M(None, None, 9), fs=40)),
             work=yes_no() + fr("Wafa is not right because") + lines(1),
             a="No. The total is 1 and 6 ninths. Wafa added the whole number 1 to the numerator. The 1 is 1 whole, not 1 ninth."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Add. Keep the whole.", svg=side(BARS(8, [9, 5], w=360, h=44), EQ(M(1, 1, 8), "+", (5, 8), "=", M(None, None, 8))), work="",
             a="1 and 6 eighths"),
        dict(stars=1, prompt="Add a whole number and a fraction.", svg=pic(BARS(4, [8, 3], w=360, h=34), EQ(2, "+", (3, 4), "=", M(None, None, None))), work="",
             a="2 and 3 fourths"),
        dict(stars=1, prompt="Circle True or False for each one.",
             svg=TF([M(1, 2, 5), "+", (2, 5), "=", M(1, 4, 5)], [3, "+", (1, 6), "=", (4, 6)], [M(2, 1, 3), "+", (1, 3), "=", M(2, 2, 3)]), work="",
             a="True. False (3 + 1 sixth = 3 and 1 sixth). True."),
        dict(stars=2, prompt="Shade the bars. Then add.", svg=pic(BARS(8, [], n=3, h=40, write=True), EQ(M(2, 4, 8), "+", (3, 8), "=", M(None, None, 8))), work="",
             a="2 and 7 eighths"),
        dict(stars=2, prompt="Start on the mixed number. Jump to 2 first. Write the 2 jumps. Then add.",
             svg=side(NL(9, 1, 3, start=7, hops=[(2, ORANGE, (None, 9)), (3, GREEN, (None, 9))], marks={7: M(1, 7, 9)}, w=560),
                      EQ(M(1, 7, 9), "+", (5, 9), "=", M(None, None, 9))), work="",
             a="2 and 3 ninths (5 ninths = 2 ninths + 3 ninths)"),
        dict(stars=2, prompt="Find the total. Circle the answer.",
             svg=pic(EQ(M(4, 3, 6), "+", (5, 6), "=", "?"), MC([M(4, 8, 12), M(5, 2, 6), M(4, 2, 6), (12, 6)], per=2)), work="",
             a="b) 5 and 2 sixths (8 sixths = 1 and 2 sixths)"),
        dict(stars=3, prompt="Ahmed's answer is not finished. Explain why. Write a better answer.",
             svg=side(SAYS("Ahmed", [M(5, 7, 10), "+", (6, 10), "=", M(5, 13, 10)]), EQ(M(5, 13, 10), "=", M(None, None, 10), fs=40)),
             work=fr("13 tenths is more than 1 whole because") + lines(1),
             a="6 and 3 tenths. 13 tenths is more than 1 whole: 10 tenths make 1 whole, so 13 tenths = 1 and 3 tenths, and 5 + 1 and 3 tenths = 6 and 3 tenths."),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="Sara walks on 3 days. Find how far she walks in all.",
             svg=STORY(["Sunday:", M(1, 2, 6), "km"], ["Monday:", (3, 6), "km"], ["Tuesday:", (4, 6), "km"], ["In all:", None, "km"]),
             a="2 and 3 sixths km (2 sixths + 3 sixths + 4 sixths = 9 sixths = 1 and 3 sixths; 1 + 1 and 3 sixths = 2 and 3 sixths)"),
    ],
    exit=[
        dict(prompt="Add. Keep the whole.", svg=EQ(M(2, 3, 10), "+", (6, 10), "=", M(None, None, 10), bs=1.3), work="", a="2 and 9 tenths"),
        dict(prompt="Add. Make a whole first.", svg=EQ(M(1, 4, 5), "+", (3, 5), "=", M(None, None, 5), bs=1.3),
             work="", a="2 and 2 fifths"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 12 · Add fractions and mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/19pln5eqxK4t_64RPTIPhkbEtzzDyA2RL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add a fraction to a whole number or a mixed number, keep the whole and add only the fractions (same denominator); when the fractions make a whole, regroup: “The denominators are the same, so I add the numerators.”</p>
<div class="dnm"><b>Do not miss:</b> in 1 and 3 sevenths the 1 is 1 whole, not part of the fraction. Do not leave 1 and 6 fifths: 6 fifths is 1 whole and 1 fifth, so the total is 2 and 1 fifth.</div>
<h4>Key model</h4><p>Bars (one bar for each whole) and a number line that starts on the mixed number (best for crossing a whole).</p>
<h4>Avoid</h4><p>Subtracting fractions and different denominators. They come later.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Break apart a mixed number: 3 and 2 fifths = 3 + 2 fifths.</li><li>Add fractions with the same denominator: 2 fifths + 2 fifths = 4 fifths.</li><li>Improper fraction to mixed number: 7 fifths = 1 and 2 fifths.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot break apart a mixed number into a whole number and a fraction, stop and run the WR instructional assistant pre-teach first. Every method here depends on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole number and a fraction</li><li><b>break apart</b> = split into parts</li><li><b>improper fraction</b> = the numerator is equal to or greater than the denominator</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? Why does that matter?”</li><li>“Keep the whole number. Now add only the fractions.”</li><li>“Start on the mixed number, then jump forward.”</li><li>“Do you have an improper fraction? Write it as a mixed number.”</li></ul>
<h4>Routine</h4><p>Read, model, say the structure, solve, explain. Say “one and three sevenths”, not “one three sevenths”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add a fraction to a whole number (1 + 2 fifths).</li><li>Add a fraction to a mixed number without crossing a whole (bars).</li><li>Cross a whole on a number line: start on the mixed number; break apart the fraction to make the next whole.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding the whole number to the numerator:</b> “The 1 is 1 whole, not 1 tenth.”</li><li><b>Counting forward from 0:</b> “Start on the mixed number, then jump.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “Keep the whole”; partner B adds the fractions; swap.</p>
<h4>Watch for</h4><ul><li><b>Leaving an improper fraction:</b> “6 fifths is more than 1 whole: 1 and 1 fifth.”</li><li><b>Adding the denominators:</b> “The parts are still fifths.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Does the whole change: yes or no?” Then smaller numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips and a number line on the tables.</p>
<h4>Assessment formats practiced</h4><p>True or false equations (★ 2), “Explain why” (★★ 4), multiple choice (★★ 5 and We Do 2), a 2-step word problem with a working grid (★★★ 7).</p>
<h4>Skip if overloaded</h4><p>Protect: fraction + whole number, then fraction + mixed number without crossing a whole. Leave the number line crossing and ★★★ until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1 and 4 fifths + 3 fifths = 2 and 2 fifths. Shows: crossing a whole and regrouping.</li><li>2 and 3 tenths + 6 tenths = 2 and 9 tenths. Shows: adding to a mixed number, no crossing.</li></ul>
<h4>Show call</h4><p>Wafa: 1 and 2 fifths + 1 fifth = 4 fifths. “What mistake has Wafa made?” (Wafa added the whole number to the numerator; the total is 1 and 3 fifths.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The denominators are the same, so I add the numerators.” · “I can break apart ___ into ___ and ___.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
warm_text(L, "money (last term), multiply facts (fluency), column addition (last term), a 2-step problem (last month)")
L["warm_guide"] = warm_guide("Play QR notes for box 1; a multiplication chart for box 2; grid paper for box 3; 3 cups of 8 counters for box 4.")
L["learn_guide"] = _gd(intro="In this lesson we will add a fraction to a whole number or to a mixed number.",
                       point="Keep the whole; add only the fractions; regroup when the fractions make a whole. The denominator names the size of the parts, so it stays the same.",
                       ell="Pre-teach 3 words only: mixed number, break apart, improper fraction. Say “one and two sixths”: stress the word “and”.",
                       student="“The denominators are the same, so I add the numerators.” · “I can break apart ___ into ___ and ___.”",
                       tier2="Model before procedure: lay fraction strips so students see the whole stay and the fractions join. Keep the strips out all lesson.")

for p, g in zip(L["prereq"], [
    _gd(point="A mixed number is a whole number and a fraction: 3 and 2 fifths is 3 wholes and 2 fifths more.", say="“Split it into the whole number and the fraction.”",
        ell="Point to the 3 and say “whole number”; point to the fraction and say “fraction”. Frame: “3 and 2 fifths is 3 and ___.”",
        tier2="Give 3 whole strips and 2 fifth pieces; students push the wholes to one side and the fifths to the other.",
        watch="Writing 3 and 5. Response: “The whole number is 3. The fraction keeps its numerator and its denominator: 2 fifths.”",
        stuck="Gate: run the instructional assistant pre-teach part-whole model before the lesson."),
    _gd(point="Same-size parts: add how many parts. 2 fifths + 2 fifths = 4 fifths, because the parts are still fifths.", say="“Which number stays the same? Why?”",
        ell="Pre-teach numerator (how many parts) and denominator (parts in 1 whole) with a point. Frame: “2 fifths + 2 fifths = ___ fifths.”",
        tier2="Shade 2, then 2 more, on one fifths strip and count the shaded parts.",
        watch="Writing 4 tenths (adding the denominators). Response: “The parts are still fifths. Only count how many.”"),
    _gd(point="5 fifths make 1 whole, so 7 fifths = 1 and 2 fifths.", say="“How many fifths make 1 whole? What is left?”",
        ell="Gesture: hands around a circle for “1 whole”. Frame: “7 fifths is 1 whole and ___ fifths.”",
        tier2="Fill one fifths strip with 5 pieces, put the extra 2 on a second strip.",
        watch="Writing 1 and 7 fifths. Response: “Take 5 fifths out to make the whole. What is left?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Whole number + fraction: the fraction sits next to the whole. 1 + 2 fifths = 1 and 2 fifths, because the full bar is 1 whole.",
        say="“1 whole bar and 2 fifths more: 1 and 2 fifths.”", steps="1. Point to the full bar: 1. 2. Point to the 2 yellow fifths. 3. Write 1, then 2 over 5.",
        ell="Say “1 and 2 fifths”; students echo twice. Stress the word “and”.",
        tier2="Hold up one full strip and 2 fifth pieces; place them side by side, not on top of each other.",
        watch="Writing 3 fifths (adding 1 to the numerator). Response: “The 1 is a whole bar, not a fifth.”"),
    _gd(point="Keep the whole; add the sevenths: 3 sevenths + 3 sevenths = 6 sevenths. The full bar did not change, so the 1 stays.",
        say="“Keep the 1. Add the sevenths.”", student="“1 and 3 sevenths + 3 sevenths = 1 and 6 sevenths.”",
        steps="1. Keep the whole: write 1. 2. Add the numerators: 3 + 3 = 6. 3. Keep sevenths. 4. Write 1 and 6 sevenths.",
        ell="Point to the whole bar: “keep”; point to the sevenths: “add”. Choral: “Keep the whole. Add the fractions.”",
        tier2="Cover the whole bar with a card so only the sevenths show; add 3 + 3, then uncover the whole.",
        watch="Writing 4 sevenths or 6 fourteenths. Response: “Did the whole change? Are the parts still sevenths?”"),
    _gd(point="Crossing a whole: start on 2 and 6 eighths. 2 more eighths make 3, so break apart 5 eighths into 2 eighths and 3 eighths: 3 and 3 eighths.",
        say="“2 more eighths make 3. Then 3 more.”", student="“I can break apart 5 eighths into 2 eighths and 3 eighths.”",
        steps="1. Put a finger on 2 and 6 eighths. 2. Jump 2 eighths to 3 (orange). 3. Jump the last 3 eighths (green). 4. Write 3 and 3 eighths.",
        ell="Pre-teach “break apart” with a hand chop: split 5 eighths into two jumps. Students repeat the stem.",
        tier2="Keep the number line visible; jump with a finger and say each eighth aloud.",
        watch="Leaving 2 and 11 eighths. Response: “11 eighths is more than 1 whole. Make the next whole first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Keep the 3 wholes; add the eighths: 3 + 2 = 5. 3 and 5 eighths.", say="“How many whole bars? Keep them.”",
        ell="Partners say the stem together: “The denominators are the same, so I add the numerators.”",
        tier2="Cover the 3 full bars; students count only the colored eighths on the last bar.",
        watch="Adding 3 to the numerator (8 eighths). Response: “The 3 is 3 whole bars. Keep them.”"),
    _gd(point="Multiple choice: keep the 1, add 1 fifth + 3 fifths = 4 fifths, so 1 and 4 fifths (a).", say="“Which choice kept the whole and the fifths?”",
        ell="Read the 4 choices aloud. Frame: “The answer is ___ because I kept the ___.”",
        tier2="Cross out the choices that lost the whole (b) or changed the denominator (c) first.",
        watch="Circling c (adding the denominators) or b (losing the whole). Response: “Are the parts still fifths? Where is the 1 whole?”"),
    _gd(point="1 and 4 sevenths needs 3 sevenths to reach 2, so break apart 6 sevenths into 3 sevenths and 3 sevenths: 2 and 3 sevenths.",
        say="“How many sevenths to get to 2?”", steps="1. Count the jumps from 1 and 4 sevenths to 2: 3. 2. 6 sevenths = 3 sevenths + 3 sevenths. 3. Write 3 sevenths over each jump. 4. Jump 3 more past 2: 2 and 3 sevenths.",
        ell="Frame on the board: “I can break apart 6 sevenths into ___ and ___.” Partners say it before writing.",
        tier2="Use bars: fill the second bar first, then put the sevenths that are left on the next bar.",
        watch="One big jump that miscounts across the whole. Response: “Stop at 2 first. How many jumps are left?”",
        stuck="Use the bars: fill the second bar first."),
    _gd(point="Explain why: Wafa added the whole number to the numerator. The 1 is 1 whole, so the total is 1 and 6 ninths.",
        student="“Wafa is not right because the 1 is 1 whole, not 1 ninth.”",
        ell="Pre-teach “right” and “not right” with thumbs up and down. Frame: “Wafa is not right because ___.”",
        tier2="Build 1 and 4 ninths with strips, add 2 ninths, and compare with Wafa's 7 ninths.",
        watch="Agreeing with Wafa. Response: “What does the 1 mean? Is it 1 ninth or 1 whole?”",
        reveals="Understands the whole number in a mixed number."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Keep the whole, add the eighths: 1 + 5 = 6, so 1 and 6 eighths. The blue bar is the whole: it does not change.",
        steps="1. Keep the whole: write 1. 2. Add the numerators: 1 + 5 = 6. 3. Keep the denominator 8. 4. Write 1 and 6 eighths.",
        tell="“Look at the blue whole bar. It stays. Only add the eighths.”",
        ell="Point to “whole” and “eighths” on the bars. Frame: “1 and ___ eighths.”",
        tier2="Count the yellow parts on from the blue ones.",
        watch="Writing 6 eighths and losing the whole. Response: “Is the full bar still there? Write the 1.”"),
    _gd(point="★ Whole number + fraction: 2 + 3 fourths = 2 and 3 fourths. Nothing joins the 2; the fraction sits next to it.",
        steps="1. Write the whole number: 2. 2. Write the fraction next to it: 3 over 4. 3. Read it: “2 and 3 fourths.”",
        tell="“There is nothing to add to the 2. Write the fraction next to it.”",
        ell="Say “2 and 3 fourths” together; point to the word “and”.",
        tier2="2 full fourths strips and 3 fourth pieces on the table; say it as you place them.",
        watch="Writing 5 fourths or 2 fourths. Response: “The 2 is 2 whole bars. Keep it as a whole number.”"),
    _gd(point="★ True or false: check each total. Row 2 is false: 3 + 1 sixth = 3 and 1 sixth, not 4 sixths.",
        steps="1. Read one row. 2. Keep the whole; add the fractions. 3. Same as the right side: circle True. 4. Not the same: circle False.",
        tell="“Check every row. Look out for a whole number added to the numerator.”",
        ell="Teach True = right, False = not right. Frame: “It is false because ___.”",
        tier2="Cover two rows with a card; check one row at a time with strips.",
        watch="Circling True for row 2. Response: “Is 3 a numerator or 3 wholes? 3 wholes and 1 sixth.”"),
    _gd(point="★★ Shade 2 whole bars, then 4 eighths, then 3 more: 2 and 7 eighths. Shading shows why the whole number stays.",
        steps="1. Shade 2 full bars. 2. Shade 4 eighths on the third bar. 3. Shade 3 more eighths. 4. Count: 2 and 7 eighths.",
        tell="“A whole bar is all 8 parts. Shade 2 whole bars first.”",
        ell="Point to “shade” and do the coloring gesture. Frame: “I shaded ___ bars and ___ eighths.”",
        tier2="Shade the 2 full bars with the student first.",
        watch="Shading 4 parts in each bar. Response: “2 means 2 whole bars. Color every part of them.”"),
    _gd(point="★★★ Jump to 2 first: 1 and 7 ninths needs 2 ninths. Break apart 5 ninths into 2 ninths and 3 ninths: 2 and 3 ninths.",
        steps="1. Put a finger on 1 and 7 ninths. 2. Jump 2 ninths to 2. 3. Jump the last 3 ninths. 4. Write 2 ninths and 3 ninths over the jumps. 5. Write 2 and 3 ninths.",
        tell="“Start on 1 and 7 ninths, not on 1. Stop at 2, then keep jumping.”",
        ell="Frame: “I can break apart 5 ninths into ___ and ___.” Say it to a partner first.",
        tier2="Draw each jump as an arc and count the arcs aloud; stop at 5.",
        watch="Starting at 0 or at 1. Response: “Put your finger on 1 and 7 ninths first. Jump from there.”", reveals="Starts on the mixed number and regroups."),
    _gd(point="★★ Multiple choice: 3 sixths + 5 sixths = 8 sixths = 1 and 2 sixths, so 4 + 1 and 2 sixths = 5 and 2 sixths (b).",
        steps="1. Keep the 4. 2. Add the sixths: 8 sixths. 3. 6 sixths make 1 whole: 8 sixths = 1 and 2 sixths. 4. Add the whole to the 4: circle b.",
        tell="“Look out: the fractions make more than 1 whole. Add that whole to the 4.”",
        ell="Read the 4 choices aloud. Frame: “8 sixths is 1 whole and ___ sixths.”",
        tier2="Two sixths strips: fill the first with 6 sixths, put the extra 2 on the second.",
        watch="Circling a (adding the denominators) or c (losing the new whole). Response: “Did 8 sixths make a whole? Where did it go?”",
        reveals="Regroups the improper part."),
    _gd(point="★★ Explain why: 13 tenths is more than 1 whole. 10 tenths make 1 whole, so 13 tenths = 1 and 3 tenths, and the answer is 6 and 3 tenths.",
        student="“13 tenths is more than 1 whole because 10 tenths make 1 whole.”",
        steps="1. Look at 13 tenths. 2. 10 tenths make 1 whole. 3. 13 tenths = 1 and 3 tenths. 4. 5 + 1 and 3 tenths = 6 and 3 tenths.",
        tell="“Ahmed's answer is not wrong, but the fraction is more than 1 whole. Make a whole from it.”",
        ell="Pre-teach “finished”: nothing more to do. Frame: “13 tenths is more than 1 whole because ___.”",
        tier2="Give 13 tenth pieces; build a full strip of 10 and count what is left.",
        watch="Writing 5 and 3 tenths (dropping the new whole). Response: “Where did the whole from 13 tenths go?”",
        reveals="Regroups and explains with the size of a whole."),
    _gd(point="★★★ 2-step word problem: add the fractions first (2 + 3 + 4 = 9 sixths = 1 and 3 sixths), then add the whole: 2 and 3 sixths km.",
        steps="1. Underline the 3 amounts. 2. Keep the whole number 1. 3. Add the sixths: 9 sixths. 4. 6 sixths make 1 whole: 1 and 3 sixths. 5. 1 + 1 and 3 sixths = 2 and 3 sixths.",
        tell="“Use the grid. Write each step. Check: is your fraction more than 1 whole?”",
        ell="Pre-teach “in all” = add them all. Frame: “Sara walks ___ km in all.”",
        tier2="Give sixths strips; build the 3 amounts, then join them.",
        watch="Adding only 2 amounts, or writing 1 and 9 sixths. Response: “How many days? Is 9 sixths more than 1 whole?”",
        reveals="Adds 3 fractions with a mixed number and regroups. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Keep the whole: 2 and 3 tenths + 6 tenths = 2 and 9 tenths.",
        ell="Read the problem aloud once. Point to “add”.", tier2="Fraction strips stay on the table; no adult prompting.",
        watch="Writing 9 tenths or 2 and 9 twentieths. Note who loses the whole or adds the denominators.",
        reveals="Keeps the whole number."),
    _gd(point="Cross a whole: 1 and 4 fifths + 1 fifth = 2, then 2 fifths more: 2 and 2 fifths.",
        ell="Read the problem aloud once. Students may say “Start on 1 and 4 fifths” in their head.",
        tier2="Allow a number line or fraction strips. Do not prompt the way to break apart.",
        watch="Writing 1 and 7 fifths. Note it; that student needs the regrouping step again.",
        reveals="Crosses a whole and regroups."),
]): p["guide"] = g

add_intros(L,
    prereq=["In this problem we split a mixed number.", "In this problem we add 2 fractions.", "In this problem we write a mixed number."],
    ido=["In this problem we add a whole number and a fraction.", "In this problem we add a fraction to a mixed number.",
         "In this problem we jump to the next whole on a number line."],
    wedo=["In this problem we add to a mixed number with 3 wholes.", "In this problem we choose the right total.",
          "In this problem we break apart a fraction to jump to the next whole.", "In this problem we check Wafa's answer and explain why."],
    youdo=["In this problem we keep the whole and add the eighths.", "In this problem we add a whole number and a fraction.",
           "In this problem we check if each equation is true.", "In this problem we shade the bars and add.",
           "In this problem we jump to 2 on the number line.", "In this problem we choose the right total.",
           "In this problem we explain why Ahmed's answer is not finished.", "In this problem we find how far Sara walks in 3 days."],
    exit=["In this problem we add a fraction to a mixed number.", "In this problem we add and make a whole."])
add_tools(L, "prereq", [[fbar(5, 17, 4)], [fbar(5, 4)], [fbar(5, 7, 2)]])
add_tools(L, "ido", [[fbar(5, 7, 2)], [fbar(7, 13, 2)], [ntool(8, 2, 4, 6, [(2.75, 3), (3, 3.375)]), fbar(8, 27, 4)]])
add_tools(L, "wedo", [[fbar(8, 29, 4)], [fbar(5, 9, 2)], [ntool(7, 1, 3, 4, [(11 / 7, 2), (2, 17 / 7)]), fbar(7, 17, 3)],
                      [fbar(9, 15, 2)]])
add_tools(L, "youdo", [[fbar(8, 14, 2)], [fbar(4, 11, 3)], [fbar(5, 9, 2)], [fbar(8, 23, 3)], [ntool(9, 1, 3, 7, [(16 / 9, 2), (2, 21 / 9)]), fbar(9, 21, 3)],
                       [fbar(6, 32, 6)], [fbar(10, 63, 7)], [fbar(6, 15, 3), {"k": "grid", "cols": 16, "rows": 10}]])
add_tools(L, "exit", [[fbar(10, 29, 3)], [ntool(5, 1, 3, 4, [(1.8, 2), (2, 2.4)]), fbar(5, 12, 3)]])
big_boxes(L)
fix_prompts(L)

# ---------- Visual / concrete support card for every problem (QA 27 Nov), in the def order above ----------
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_SUP = {
    "prereq": [
        S(["Make 3 and 2 fifths: 3 whole strips and 2 fifth pieces.", "Push the 3 wholes to one side: 3.", "Push the 2 fifths to the other side: 2 fifths."],
          ["Draw 3 full bars and 1 bar with 2 of 5 parts shaded.", "Ring the full bars: the whole number.", "Ring the 2 parts: the fraction."],
          "“A mixed number is a whole number and a fraction. 3 and 2 fifths is 3 and 2 fifths more.”", "Start with 1 and 2 fifths.", [fbar(5, 17, 4)]),
        S(["Take a fifths strip.", "Put 2 fifth pieces on it, then 2 more.", "Count the pieces: 4 fifths."], ["Draw a bar in 5 parts.", "Shade 2 parts, then 2 more in a new color.", "Count the shaded parts."],
          "“The parts are fifths. We count how many fifths: 2 + 2 = 4.”", "Say it in words: 2 fifths and 2 fifths is 4 fifths.", [fbar(5, 4)]),
        S(["Take 7 fifth pieces.", "Fill a fifths strip with 5 pieces: 1 whole.", "Put the 2 pieces left on a new strip."], ["Draw 2 bars in 5 parts.", "Shade 7 parts: fill the first bar first.", "Read it: 1 whole and 2 fifths."],
          "“5 fifths make 1 whole. 7 fifths is 1 whole and 2 fifths.”", "Count the pieces aloud: 1 fifth ... 5 fifths is 1 whole.", [fbar(5, 7, 2)]),
    ],
    "ido": [
        S(["Put 1 whole strip on the table.", "Put 2 fifth pieces next to it.", "Say: 1 and 2 fifths."], ["Draw 1 full bar.", "Draw a bar with 2 of 5 parts shaded.", "Write 1, then 2 over 5."],
          "“The 1 is a whole bar. The 2 fifths sit next to it. Nothing joins the 1.”", "Hold up the whole, then the fifths: “1 ... and 2 fifths.”", [fbar(5, 7, 2)]),
        S(["Make 1 and 3 sevenths with strips.", "Add 3 more seventh pieces.", "Count the sevenths: 6. The whole stays."], ["Draw 1 full bar and 1 bar in 7 parts.", "Shade 3 parts, then 3 more.", "Write 1 and 6 sevenths."],
          "“Keep the whole. Add only the sevenths: 3 + 3 = 6.”", "Cover the whole bar with a card while you add the sevenths.", [fbar(7, 13, 2)]),
        S(["Make 2 and 6 eighths with strips.", "Add 2 eighth pieces: the bar is full. That is 3.", "Add the last 3 eighths on a new strip."], ["Draw the number line from 2 to 4 in eighths.", "Jump 2 eighths to 3.", "Jump 3 more eighths: 3 and 3 eighths."],
          "“2 more eighths make a whole. We split 5 eighths into 2 and 3.”", "Count each jump aloud: 7 eighths, 8 eighths is 3.", [ntool(8, 2, 4, 6, [(2.75, 3), (3, 3.375)])]),
    ],
    "wedo": [
        S(["Make 3 whole strips and 3 eighth pieces.", "Add 2 eighth pieces.", "Count the eighths: 5. The 3 wholes stay."], ["Draw 3 full bars and a bar in 8 parts.", "Shade 3 parts, then 2 more.", "Write 3 and 5 eighths."],
          "“The 3 is 3 whole bars. We only add the eighths: 3 + 2 = 5.”", "Cover the 3 full bars. Count only the eighths.", [fbar(8, 29, 4)]),
        S(["Make 1 and 1 fifth with strips.", "Add 3 fifth pieces.", "Count: 1 whole and 4 fifths."], ["Draw 1 full bar and a bar in 5 parts.", "Shade 1 part, then 3 more.", "Find the choice that matches the bars."],
          "“Keep the 1. Add the fifths: 1 + 3 = 4 fifths. The parts are still fifths.”", "Cross out each choice that lost the whole or changed the fifths.", [fbar(5, 9, 2)]),
        S(["Make 1 and 4 sevenths with strips.", "Add 3 sevenths: the bar is full. That is 2.", "Add the last 3 sevenths on a new strip."], ["Draw the number line from 1 to 3 in sevenths.", "Jump 3 sevenths to 2.", "Jump 3 more sevenths: 2 and 3 sevenths."],
          "“How many sevenths to make the next whole? 3. Then 3 more.”", "Fill the second bar first, then use the next bar.", [ntool(7, 1, 3, 4, [(11 / 7, 2), (2, 17 / 7)])]),
        S(["Make 1 and 4 ninths with strips.", "Add 2 ninth pieces.", "Compare with Wafa: 7 ninths is less than 1 whole."], ["Draw 1 full bar and a bar in 9 parts.", "Shade 4 parts, then 2 more.", "Write 1 and 6 ninths. Compare with 7 ninths."],
          "“The 1 is 1 whole bar, not 1 ninth. Wafa added it to the ninths.”", "Ask: is 7 ninths more or less than 1 whole?", [fbar(9, 15, 2)]),
    ],
    "youdo": [
        S(["Make 1 and 1 eighth with strips.", "Add 5 eighth pieces.", "Count the eighths: 6. The whole stays."], ["Draw 1 full bar and a bar in 8 parts.", "Shade 1 part, then 5 more.", "Write 1 and 6 eighths."],
          "“The whole bar stays. Add only the eighths: 1 + 5 = 6.”", "Count the eighths aloud as you add each piece.", [fbar(8, 14, 2)]),
        S(["Put 2 whole fourths strips on the table.", "Put 3 fourth pieces next to them.", "Say: 2 and 3 fourths."], ["Draw 2 full bars.", "Draw a bar with 3 of 4 parts shaded.", "Write 2, then 3 over 4."],
          "“The 2 is 2 whole bars. The 3 fourths sit next to them.”", "Hold up the wholes, then the fourths: “2 ... and 3 fourths.”", [fbar(4, 11, 3)]),
        S(["Build each left side with strips.", "Add the pieces.", "Does it match the right side? Circle True or False."], ["Draw bars for one row.", "Shade the whole bars and the parts.", "Compare the bars with the right side."],
          "“3 + 1 sixth keeps 3 wholes: 3 and 1 sixth, not 4 sixths.”", "Check one row at a time. Cover the other rows.", [fbar(6, 19, 4), fbar(5, 9, 2)]),
        S(["Make 2 whole eighths strips.", "Put 4 eighth pieces on a third strip, then 3 more.", "Count: 2 and 7 eighths."], ["Shade 2 full bars.", "Shade 4 parts of the third bar, then 3 more.", "Count the shaded eighths in the third bar: 7."],
          "“2 means 2 whole bars. Shade every part of them first.”", "Shade the 2 full bars together with the student.", [fbar(8, 23, 3)]),
        S(["Make 1 and 7 ninths with strips.", "Add 2 ninths: the bar is full. That is 2.", "Add the last 3 ninths on a new strip."], ["Draw the number line from 1 to 3 in ninths.", "Jump 2 ninths to 2.", "Jump 3 more ninths: 2 and 3 ninths."],
          "“Start on 1 and 7 ninths. 2 ninths make 2. Then 3 more.”", "Count each jump aloud. Stop at 5 jumps.", [ntool(9, 1, 3, 7, [(16 / 9, 2), (2, 21 / 9)])]),
        S(["Make 4 and 3 sixths with strips.", "Add 5 sixth pieces: fill the bar with 3, that is 5.", "Put the last 2 sixths on a new strip: 5 and 2 sixths."], ["Draw 2 bars in 6 parts.", "Shade 3 parts, then 5 more: fill the first bar first.", "Count: 1 more whole and 2 sixths."],
          "“8 sixths is more than 1 whole. Add that whole to the 4.”", "Do 3 sixths + 5 sixths first. Then add the 4.", [fbar(6, 32, 6)]),
        S(["Take 13 tenth pieces.", "Fill a tenths strip with 10: 1 whole.", "3 pieces are left: 1 and 3 tenths. Add it to the 5."], ["Draw 2 bars in 10 parts.", "Shade 13 parts: fill the first bar.", "Write 5 + 1 and 3 tenths = 6 and 3 tenths."],
          "“10 tenths make 1 whole. 13 tenths has 1 whole in it.”", "Ask: is 13 tenths more than 10 tenths?", [fbar(10, 13, 2), fbar(10, 63, 7)]),
        S(["Make each day with sixths strips: 1 and 2 sixths, 3 sixths, 4 sixths.", "Put all the sixth pieces together: 9 sixths.", "Fill a strip with 6: 1 whole. 3 are left.", "Add the 1 whole from Sunday: 2 and 3 sixths."],
          ["Draw a bar in 6 parts for each day.", "Shade 2, then 3, then 4 parts.", "Fill whole bars first. Count the wholes and the sixths."],
          "“Add the sixths first: 2 + 3 + 4 = 9 sixths. 6 sixths make 1 whole.”", "Add 2 days first, then the third day.", [fbar(6, 15, 3)]),
    ],
    "exit": [
        S(["Make 2 and 3 tenths with strips.", "Add 6 tenth pieces.", "Count the tenths: 9. The 2 wholes stay."], ["Draw 2 full bars and a bar in 10 parts.", "Shade 3 parts, then 6 more.", "Write 2 and 9 tenths."],
          "“Keep the whole. Add the tenths: 3 + 6 = 9.”", "Exit ticket: support only after the student tries alone.", [fbar(10, 29, 3)]),
        S(["Make 1 and 4 fifths with strips.", "Add 1 fifth: the bar is full. That is 2.", "Add the last 2 fifths on a new strip."], ["Draw the number line from 1 to 3 in fifths.", "Jump 1 fifth to 2.", "Jump 2 more fifths: 2 and 2 fifths."],
          "“1 more fifth makes a whole. Then 2 more fifths.”", "Exit ticket: support only after the student tries alone.", [ntool(5, 1, 3, 4, [(1.8, 2), (2, 2.4)])]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p.get("guide", "") + _gd(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd(intro="In this box we find the total of the QR notes.", steps=["Find the QR 5 note.", "Count on QR 1, then QR 1: 6, 7.", "Write QR 7."],
        point="Start with the biggest note, then count on. QR 5 + QR 1 + QR 1 = QR 7.", ell="Frame: “The total is QR ___.”", tier2="Give play QR notes: QR 5 and 2 × QR 1.",
        watch="Writing QR 3 (counting the notes). Response: “Count the value on each note, not the notes.”",
        tools=[{"k": "coins", "bills": [5, 1, 1], "grade": "Grade 3", "total": False}],
        support=dict(concrete=["Put down play notes: QR 5, QR 1, QR 1.", "Touch the QR 5 and say 5.", "Touch each QR 1 and count on: 6, 7."],
                     visual=["Draw 3 rectangles: 5, 1, 1.", "Draw jumps on a number line: 5, then +1, +1."],
                     say="“Start with the biggest note. Count on the rest.”", ideas="Swap the order: QR 1 + QR 1 + QR 5 is still QR 7.",
                     tools=[{"k": "coins", "bills": [5, 1, 1], "grade": "Grade 3", "total": False}])),
    _gd(intro="In this box we multiply 7 × 6.", steps=["Read 7 × 6: 7 groups of 6.", "Use 5 × 6 = 30.", "Add 2 more 6s: 30 + 12 = 42."],
        point="7 × 6 is 7 groups of 6. 5 groups of 6 is 30, and 2 more groups is 12, so 42.", ell="Frame: “7 × 6 = ___.”", tier2="Give a multiplication chart, 6s column.",
        watch="Writing 13 (7 + 6). Response: “× means groups. 7 groups of 6.”", tools=[{"k": "multchart", "col": 6, "hit": [7, 6]}, {"k": "array", "rows": 7, "cols": 6, "split": 5}],
        support=dict(concrete=["Make 7 cups with 6 counters in each.", "Count in 6s: 6, 12 ... 42."], visual=["Draw an array: 7 rows of 6 dots.", "Draw a line after 5 rows: 30 and 12."],
                     say="“7 × 6 is 5 sixes and 2 more sixes: 30 + 12.”", ideas="Use 6 × 6 = 36, then 1 more 6.", tools=[{"k": "array", "rows": 7, "cols": 6, "split": 5}])),
    _gd(intro="In this box we add 356 + 248.", steps=["Write the numbers in columns.", "Ones: 6 + 8 = 14. Write 4, exchange 1 ten.", "Tens: 5 + 4 + 1 = 10. Write 0, exchange 1 hundred.", "Hundreds: 3 + 2 + 1 = 6. Answer: 604."],
        point="When a column makes 10 or more, we exchange 10 for 1 in the next column.", ell="Frame: “356 + 248 = ___.”", tier2="Give base 10 blocks and a place value chart.",
        watch="Writing 594 (forgets the exchanged ten). Response: “Did you add the 1 you exchanged?”", tools=[{"k": "column", "op": "+", "a": 356, "b": 248}],
        support=dict(concrete=["Build 356 and 248 with base 10.", "Put the ones together: 14. Exchange 10 ones for 1 ten.", "Put the tens together: 10 tens. Exchange for 1 hundred.", "Count: 6 hundreds, 0 tens, 4 ones."],
                     visual=["Draw a place value chart H T O.", "Write both numbers.", "Show each exchange with a small 1."],
                     say="“10 ones make 1 ten. 10 tens make 1 hundred.”", ideas="Estimate first: 350 + 250 = 600.", tools=[{"k": "column", "op": "+", "a": 356, "b": 248}, {"k": "pvchart", "digits": 604, "cols": ["H", "T", "O"]}])),
    _gd(intro="In this box we solve a 2-step problem about dates.", steps=["Find all the dates: 3 × 8 = 24.", "Ali eats 5: 24 − 5 = 19.", "Write 19 dates."],
        point="2 steps: multiply to find all the dates, then subtract the dates Ali eats.", ell="Pre-teach “bag” and “eats”. Frame: “___ dates are left.”", tier2="Give 3 cups and 24 counters.",
        watch="Writing 24 (stops after step 1). Response: “Read again: Ali eats 5. What is left?”",
        tools=[{"k": "equalgroups", "groups": 3, "each": 8, "total": 24, "item": "dates"}, {"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [5, "?"], "answer": 19}],
        support=dict(concrete=["Put 8 counters in each of 3 cups.", "Count all: 24.", "Take away 5 counters. Count what is left: 19."],
                     visual=["Draw 3 bags with 8 dots in each.", "Cross out 5 dots.", "Count the dots left."],
                     say="“First find all the dates. Then take away the dates Ali eats.”", ideas="Act it out: one student is Ali and eats 5 counters.",
                     tools=[{"k": "equalgroups", "groups": 3, "each": 8, "total": 24, "item": "dates"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# You Do order: the first ★, ★★ (explain why) and ★★★ (word problem with a working grid) always stay on the sheet
L["youdo"] = [L["youdo"][i] for i in (0, 2, 1, 6, 5, 3, 7, 4)]
L["youdo"][3]["stars"] = 2      # explain why (Ahmed): the first ★★ stays on the sheet
L["youdo"][7]["stars"] = 3      # crossing a whole on the number line
L["exit"] = L["exit"][::-1]     # crossing a whole first: only the first exit problem fits in half a page

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Adding fractions and mixed numbers is Grade 4 (4.NF.B.3a, c)."
