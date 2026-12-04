"""Shared drawings for the G5 order-of-operations / expressions lessons: colour-coded brackets (each nesting layer its
own colour, with a tinted band behind it), numbered step badges under the operations in the order they are done,
and step-by-step "ladders". Not a lesson (the leading underscore stops auto-loading).

Layer colours: ( ) blue, [ ] green, { } purple. The same colours are used on every page and slide."""
import re
from fractions import Fraction
from svg import _svg

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
LAYER = {"(": ("#1f63c6", "#e3edfb"), "[": ("#1d8a3a", "#e2f4e5"), "{": ("#8a3ab3", "#f1e6f8")}
CLOSE = {")": "(", "]": "[", "}": "{"}
OPEN = {"(": ")", "[": "]", "{": "}"}
STEP = "#e07b00"          # step badges (order of steps)
OPS = "+−×÷"


def _w(s, blank):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if blank else s


# ---------------------------------------------------------------- parsing and evaluating
def tokens(s):
    """'2 × (3 + 4)' → ['2', '×', '(', '3', '+', '4', ')']. A '?' or '□' is a blank."""
    s = s.replace("*", "×").replace("/", "÷").replace("-", "−")
    return re.findall(r"\d[\d,]*(?:\.\d+)?|[+−×÷()\[\]{}=]|[?□]", s)


def _num(t):
    return Fraction(t.replace(",", ""))


def parse(toks):
    """AST: ('n', value) or ('o', op, left, right, bracket, op_token_index). bracket = '(' '[' '{' or None."""
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def atom():
        t = peek()
        if t in OPEN:
            pos[0] += 1
            e = add()
            assert peek() == OPEN[t], (toks, pos[0])
            pos[0] += 1
            if e[0] == 'o':
                e = e[:4] + (t, e[5])
            else:
                e = ('n', e[1], t)
            return e
        pos[0] += 1
        return ('n', _num(t))

    def mul():
        e = atom()
        while peek() in ("×", "÷"):
            i = pos[0]; op = toks[i]; pos[0] += 1
            e = ('o', op, e, atom(), None, i)
        return e

    def add():
        e = mul()
        while peek() in ("+", "−"):
            i = pos[0]; op = toks[i]; pos[0] += 1
            e = ('o', op, e, mul(), None, i)
        return e

    e = add()
    assert pos[0] == len(toks), toks
    return e


def value(e):
    if e[0] == 'n':
        return e[1]
    a, b = value(e[2]), value(e[3])
    return {"+": a + b, "−": a - b, "×": a * b, "÷": a / b}[e[1]]


def order(s):
    """the operator token indexes of s in the order they are worked out."""
    out = []

    def post(e):
        if e[0] == 'o':
            post(e[2]); post(e[3]); out.append(e[5])
    post(parse(tokens(s)))
    return out


def fmt(v):
    v = Fraction(v)
    if v.denominator == 1:
        n = int(v)
        return f"{n:,}" if abs(n) >= 10000 else str(n)
    return str(float(v))


def ev(s):
    """the value of an expression string, as text."""
    return fmt(value(parse(tokens(s))))


def _render(e, top=True):
    if e[0] == 'n':
        return fmt(e[1])
    br = e[4]
    inner = f"{_render(e[2], False)} {e[1]} {_render(e[3], False)}"
    return f"{br}{inner}{OPEN[br]}" if br else inner


def ladder(s):
    """every line of working: [s, after step 1, after step 2, ...] (one operation per step)."""
    e = parse(tokens(s))
    lines = [_render(e)]

    def step(e):
        if e[0] == 'n':
            return e, False
        if e[2][0] == 'n' and e[3][0] == 'n':
            return ('n', value(e)), True
        l, done = step(e[2])
        if done:
            return ('o', e[1], l, e[3], e[4], e[5]), True
        r, done = step(e[3])
        return ('o', e[1], e[2], r, e[4], e[5]), done
    while e[0] == 'o':
        e, _ = step(e)
        lines.append(_render(e))
    return lines


# ---------------------------------------------------------------- drawing
def _tw(t, fs):
    if t in OPEN or t in CLOSE:
        return fs * 0.42
    if t in OPS or t == "=":
        return fs * 1.15
    if t in "?□":
        return fs * 1.5
    return fs * (0.58 * len(t.replace(",", "")) + 0.25 * t.count(",") + 0.12)


def expr(s, fs=40, steps=False, step_nums=None, bands=True, blank_answer=False, pad=8):
    """an expression with colour-coded brackets. bands: a tinted band behind each bracket layer.
    steps: numbered orange badges under each operation in the order it is worked out (step_nums: override list
    of (op_token_index, label), label None = blank circle). blank_answer: add '= [box]' at the end."""
    toks = tokens(s)
    xs, x = [], pad
    for t in toks:
        w = _tw(t, fs); xs.append((x, w)); x += w
    W = x + pad
    if blank_answer:
        W += fs * 1.2 + fs * 2.4
    top = pad + (fs * 0.18 if bands else 0)
    base = top + fs * 0.95
    # bracket depth for bands: pair each open with its close
    stack, pairs = [], []
    for i, t in enumerate(toks):
        if t in OPEN:
            stack.append(i)
        elif t in CLOSE:
            j = stack.pop(); pairs.append((j, i, len(stack)))
    body = ""
    if bands:
        for j, i, d in sorted(pairs, key=lambda p: p[2]):
            col, tint = LAYER[toks[j]]
            x0 = xs[j][0]; x1 = xs[i][0] + xs[i][1]
            inset = d * fs * 0.07
            body += (f'<rect x="{x0:.1f}" y="{top - fs*0.12 + inset:.1f}" width="{x1-x0:.1f}" height="{fs*1.24 - 2*inset:.1f}" rx="{fs*0.2:.1f}" '
                     f'fill="{tint}" stroke="{col}" stroke-width="1.4" stroke-opacity="0.55"/>')
    blank = False
    for (x0, w), t in zip(xs, toks):
        cx = x0 + w / 2
        if t in "?□":
            body += f'<rect x="{x0+3:.1f}" y="{top:.1f}" width="{w-6:.1f}" height="{fs*1.05:.1f}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            blank = True
            continue
        col, wt = INK, "400"
        if t in OPEN:
            col, wt = LAYER[t][0], "700"
        elif t in CLOSE:
            col, wt = LAYER[CLOSE[t]][0], "700"
        body += f'<text x="{cx:.1f}" y="{base:.1f}" {_F} font-size="{fs}" font-weight="{wt}" fill="{col}" text-anchor="middle">{t}</text>'
    H = base + fs * 0.32 + pad
    if blank_answer:
        x = xs[-1][0] + xs[-1][1]
        body += f'<text x="{x + fs*0.6:.1f}" y="{base:.1f}" {_F} font-size="{fs}" text-anchor="middle">=</text>'
        body += f'<rect x="{x + fs*1.2:.1f}" y="{top:.1f}" width="{fs*2.3:.1f}" height="{fs*1.05:.1f}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        blank = True
    if steps or step_nums:
        if step_nums is None:
            step_nums = [(i, str(k + 1)) for k, i in enumerate(order(s))]
        r = fs * 0.42
        cy = H + r + 2
        for i, lab in step_nums:
            x0, w = xs[i]; cx = x0 + w / 2
            body += f'<line x1="{cx:.1f}" y1="{H-pad+2:.1f}" x2="{cx:.1f}" y2="{cy-r:.1f}" stroke="{STEP}" stroke-width="2"/>'
            if lab is None:
                body += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#fff" stroke="{STEP}" stroke-width="2.4"/>'
                blank = True
            else:
                body += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{STEP}"/>'
                         f'<text x="{cx:.1f}" y="{cy + r*0.42:.1f}" {_F} font-size="{r*1.25:.0f}" font-weight="700" fill="#fff" text-anchor="middle">{lab}</text>')
        H = cy + r + 4
    return _w(_svg(round(W, 1), round(H, 1), body), blank)


def key(fs=24):
    """the colour key: ( ) inside layer, [ ] middle layer, { } outside layer."""
    body, x = "", 4
    for o, name in (("(", "( ) inside"), ("[", "[ ] middle"), ("{", "{ } outside")):
        col, tint = LAYER[o]
        w = fs * 5.6
        body += (f'<rect x="{x}" y="4" width="{w}" height="{fs*1.5}" rx="{fs*0.3}" fill="{tint}" stroke="{col}" stroke-width="1.6"/>'
                 f'<text x="{x + w/2}" y="{4 + fs*1.08}" {_F} font-size="{fs}" font-weight="700" fill="{col}" text-anchor="middle">{name}</text>')
        x += w + 10
    return _svg(x - 6, fs * 1.5 + 8, body)


def ladder_svg(s, fs=34, blanks=False, show=None):
    """the working, one line per step, each line under the last with '=' at the start.
    blanks: True = every line after the first is a blank box (students write it); show = number of lines to show
    filled before the blanks start."""
    lines = ladder(s)
    parts, y, W = "", 0, 0
    import re as _re
    n_show = len(lines) if not blanks else (show or 1)
    blank = False
    for k, ln in enumerate(lines):
        if k < n_show:
            e = expr(ln, fs=fs, bands=True)
            w = float(_re.search(r'width="([\d.]+)"', e).group(1)); h = float(_re.search(r'height="([\d.]+)"', e).group(1))
            inner = _re.sub(r'^<svg[^>]*>|</svg>$', '', e)
        else:
            w0 = max(fs * 3.2, len(ln) * fs * 0.42)
            h = fs * 1.5; w = w0 + 16
            inner = f'<rect x="8" y="{fs*0.2:.1f}" width="{w0:.1f}" height="{fs*1.15:.1f}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            blank = True
        lead = fs * 1.0
        if k > 0:
            parts += f'<text x="{lead*0.45:.1f}" y="{y + 8 + fs*1.1:.1f}" {_F} font-size="{fs}" text-anchor="middle">=</text>'
        parts += f'<g transform="translate({lead},{y})">{inner}</g>'
        y += h + 4; W = max(W, w + lead)
    return _w(_svg(round(W, 1), round(y - 4, 1), parts), blank)


# ---------------------------------------------------------------- step planner (multi-step word problems)
def planner(steps, answer=None, unit="", fs=24, bw=250):
    """A numbered step planner: one row per step (orange badge + a big box for the calculation, arrows from each
    step to the next), and a red Answer box beside the last step with the unit under it.
    steps: list of None (blank box to write in) or text (shown in the box, e.g. '300 ÷ 25 = 12').
    answer: None = blank box, or text."""
    rh, bh = fs * 2.9, fs * 2.3
    r = fs * 0.62
    body, y = "", fs * 1.1
    blank = False
    x0 = 4 + 2 * r + 10
    for k, st in enumerate(steps):
        cy = y + bh / 2
        body += (f'<circle cx="{4 + r}" cy="{cy}" r="{r}" fill="{STEP}"/>'
                 f'<text x="{4 + r}" y="{cy + r*0.42}" {_F} font-size="{r*1.2:.0f}" font-weight="700" fill="#fff" text-anchor="middle">{k+1}</text>')
        body += f'<rect x="{x0}" y="{y}" width="{bw}" height="{bh}" rx="6" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        if st is None:
            blank = True
        else:
            body += f'<text x="{x0 + 14}" y="{cy + fs*0.36}" {_F} font-size="{fs}" fill="{INK}">{st}</text>'
        if k < len(steps) - 1:
            ax = x0 + bw / 2
            body += (f'<line x1="{ax}" y1="{y+bh+2}" x2="{ax}" y2="{y+rh-6}" stroke="{STEP}" stroke-width="2.4"/>'
                     f'<polygon points="{ax-6},{y+rh-10} {ax},{y+rh-2} {ax+6},{y+rh-10}" fill="{STEP}"/>')
            y += rh
    # answer box beside the last step
    aw = fs * 5
    ax0 = x0 + bw + fs * 1.4
    cy = y + bh / 2
    body += (f'<line x1="{x0 + bw + 4}" y1="{cy}" x2="{ax0 - 6}" y2="{cy}" stroke="#d62828" stroke-width="3"/>'
             f'<polygon points="{ax0-14},{cy-7} {ax0-3},{cy} {ax0-14},{cy+7}" fill="#d62828"/>')
    body += f'<text x="{ax0 + aw/2}" y="{y - 8}" {_F} font-size="{fs*0.8:.0f}" font-weight="700" fill="#d62828" text-anchor="middle">Answer</text>'
    body += f'<rect x="{ax0}" y="{y}" width="{aw}" height="{bh}" rx="6" fill="#fff" stroke="#d62828" stroke-width="2.6"/>'
    if answer is None:
        blank = True
    else:
        body += f'<text x="{ax0 + aw/2}" y="{cy + fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{answer}</text>'
    H = y + bh + 4
    if unit:
        body += f'<text x="{ax0 + aw/2}" y="{y + bh + fs*0.95}" {_F} font-size="{fs*0.85:.0f}" fill="{INK}" text-anchor="middle">{unit}</text>'
        H = y + bh + fs * 1.2
    return _w(_svg(round(ax0 + aw + 4), round(H), body), blank)


# ---------------------------------------------------------------- priority pyramid and counter arrays
def pyramid(hi=None, w=250, h=200, labels=True):
    """WRM's priority pyramid: brackets (top) · powers · × ÷ · + − (bottom). hi = level to circle:
    'b', 'p', 'x' or '+'."""
    levels = [("b", "( )", "#cfe0f8", LAYER["("][0]), ("p", "powers", "#fbe3b0", "#8a5a00"),
              ("x", "×  ÷", "#e6d7f3", "#5b2a86"), ("+", "+  −", "#cdeccf", "#1d6b33")]
    x0, y0 = 30, 6
    body = ""
    n = len(levels)
    for i, (k, lab, fill, ink) in enumerate(levels):
        t, b = y0 + h * i / n, y0 + h * (i + 1) / n
        lt, rt = x0 + w / 2 - (w / 2) * i / n, x0 + w / 2 + (w / 2) * i / n
        lb, rb = x0 + w / 2 - (w / 2) * (i + 1) / n, x0 + w / 2 + (w / 2) * (i + 1) / n
        if i == 0:
            pts = f"{x0 + w/2},{t} {lb},{b} {rb},{b}"
        else:
            pts = f"{lt},{t} {rt},{t} {rb},{b} {lb},{b}"
        body += f'<polygon points="{pts}" fill="{fill}" stroke="#333" stroke-width="2"/>'
        fs = 17 if k in ("b", "p") else 24
        ty = (t + b) / 2 + fs * 0.36 + (8 if i == 0 else 0)
        body += f'<text x="{x0 + w/2}" y="{ty}" {_F} font-size="{fs}" font-weight="700" fill="{ink}" text-anchor="middle">{lab}</text>'
        if hi == k:
            body += f'<ellipse cx="{x0 + w/2}" cy="{(t+b)/2 + (6 if i == 0 else 0)}" rx="{w*0.16 + i*10}" ry="{h/n*0.42}" fill="none" stroke="#d62828" stroke-width="3.5"/>'
    if labels:
        body += (f'<text x="{x0 + w + 14}" y="{y0 + 18}" {_F} font-size="16" fill="#333">first</text>'
                 f'<text x="{x0 + w + 14}" y="{y0 + h}" {_F} font-size="16" fill="#333">last</text>'
                 f'<line x1="{x0 + w + 30}" y1="{y0 + 26}" x2="{x0 + w + 30}" y2="{y0 + h - 22}" stroke="#333" stroke-width="2"/>'
                 f'<polygon points="{x0+w+24},{y0+h-30} {x0+w+30},{y0+h-18} {x0+w+36},{y0+h-30}" fill="#333"/>')
    return _svg(x0 + w + 64, y0 + h + 6, body)


def counters(rows, groups, extra=0, r=13, gap=31, crossed=0):
    """an array of counters: `rows` rows, each row made of groups [(count, colour)], a small gap between groups.
    extra = loose counters on their own after the array (blue). crossed = cross out the last n counters of each row."""
    body = ""
    tot = sum(c for c, _ in groups)
    for i in range(rows):
        x = 4 + r
        cy = 4 + r + i * gap
        k = 0
        for c, col in groups:
            for _ in range(c):
                body += f'<circle cx="{x}" cy="{cy}" r="{r}" fill="{col}" stroke="#333" stroke-width="1.4"/>'
                if crossed and k >= tot - crossed:
                    body += f'<line x1="{x-r}" y1="{cy+r}" x2="{x+r}" y2="{cy-r}" stroke="#111" stroke-width="2.4"/>'
                x += gap; k += 1
            x += gap * 0.45
    W = 4 + tot * gap + len(groups) * gap * 0.45
    if extra:
        x = W + gap * 0.4
        for j in range(extra):
            body += f'<circle cx="{x + j*gap}" cy="{4 + r}" r="{r}" fill="#3a6fc4" stroke="#333" stroke-width="1.4"/>'
        W = x + extra * gap
    return _svg(round(W), round(4 + 2 * r + (rows - 1) * gap + 4), body)


RED_C, BLUE_C, YEL_C = "#e0463a", "#3a6fc4", "#f3d23c"


def ladder_grid(s, fs=36, per_row=2):
    """the expression on top, then one blank box per step laid out in rows of `per_row` (read left to right,
    top to bottom), each with '=' and a small orange step number. Wider than tall, so it stays big in a cell."""
    lines = ladder(s)
    e = expr(s, fs=fs, steps=False)
    w0 = float(re.search(r'width="([\d.]+)"', e).group(1)); h0 = float(re.search(r'height="([\d.]+)"', e).group(1))
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', e)
    n = len(lines) - 1
    longest = max(len(x) for x in lines[1:]) if n else 1
    bw = max(fs * 3.4, longest * fs * 0.5)
    eq = fs * 1.0
    cell = eq + bw + fs * 0.8
    W = max(w0, per_row * cell)
    body = f'<g transform="translate({(W - w0)/2:.1f},0)">{inner}</g>'
    y = h0 + 6
    bh = fs * 1.35
    r = fs * 0.3
    for k in range(n):
        col, row = k % per_row, k // per_row
        x = col * cell
        yy = y + row * (bh + fs * 0.5)
        body += f'<text x="{x + eq*0.5:.1f}" y="{yy + bh/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">=</text>'
        body += f'<rect x="{x + eq:.1f}" y="{yy:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        body += (f'<circle cx="{x + eq:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="{STEP}"/>'
                 f'<text x="{x + eq:.1f}" y="{yy + r*0.42:.1f}" {_F} font-size="{r*1.25:.0f}" font-weight="700" fill="#fff" text-anchor="middle">{k+1}</text>')
    rows = (n + per_row - 1) // per_row
    H = y + rows * (bh + fs * 0.5) - fs * 0.5 + 4
    return _w(_svg(round(W, 1), round(H, 1), body), n > 0)


def groups(s):
    """the grouping layers of s, innermost first (in the order they close): [(open_symbol, value_text)]."""
    toks = tokens(s)
    st, out = [], []
    for i, t in enumerate(toks):
        if t in OPEN:
            st.append(i)
        elif t in CLOSE:
            j = st.pop()
            out.append((toks[j], ev(" ".join(toks[j + 1:i]))))
    return out


def layer_strip(s, fs=36, show=False):
    """the expression (colour bands), and under it one box per layer, innermost first, each outlined in its
    layer colour and labelled '( ) =', '[ ] =', '{ } =', then a red Answer box. Students write the value of each
    layer. show=True fills the values in (for answers / teacher models)."""
    e = expr(s, fs=fs)
    w0 = float(re.search(r'width="([\d.]+)"', e).group(1)); h0 = float(re.search(r'height="([\d.]+)"', e).group(1))
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', e)
    gs = groups(s) + [("=", ev(s))]
    bw, bh, gap = fs * 2.3, fs * 1.4, fs * 0.55
    Wb = len(gs) * bw + (len(gs) - 1) * gap
    W = max(w0, Wb) + 8
    body = f'<g transform="translate({(W - w0)/2:.1f},0)">{inner}</g>'
    y = h0 + fs * 0.75
    x = (W - Wb) / 2
    for k, (o, v) in enumerate(gs):
        if o == "=":
            col, tint, lab = "#d62828", "#fff", "Answer"
        else:
            col, tint = LAYER[o]; lab = f"{o} {OPEN[o]}"
        body += f'<text x="{x + bw/2:.1f}" y="{y - fs*0.18:.1f}" {_F} font-size="{fs*0.6:.0f}" font-weight="700" fill="{col}" text-anchor="middle">{lab}</text>'
        body += f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="6" fill="{tint if show else "#fff"}" stroke="{col}" stroke-width="3"/>'
        if show:
            body += f'<text x="{x + bw/2:.1f}" y="{y + bh/2 + fs*0.34:.1f}" {_F} font-size="{fs*0.9:.0f}" text-anchor="middle">{v}</text>'
        if k < len(gs) - 1:
            ax = x + bw + 4
            body += (f'<line x1="{ax:.1f}" y1="{y + bh/2:.1f}" x2="{ax + gap - 12:.1f}" y2="{y + bh/2:.1f}" stroke="{STEP}" stroke-width="3"/>'
                     f'<polygon points="{ax + gap - 14:.1f},{y + bh/2 - 6:.1f} {ax + gap - 4:.1f},{y + bh/2:.1f} {ax + gap - 14:.1f},{y + bh/2 + 6:.1f}" fill="{STEP}"/>')
        x += bw + gap
    return _w(_svg(round(W, 1), round(y + bh + 4, 1), body), not show)


# ---------------------------------------------------------------- words and expressions
def chunks(first, second, fs=24):
    """a words-to-expression card: [first step] --then--> [second step]. The first step is blue (it goes in
    parentheses), the second is grey (it goes outside)."""
    w1 = len(first) * fs * 0.5 + fs * 1.4
    w2 = len(second) * fs * 0.5 + fs * 1.4
    gap = fs * 3.2
    h = fs * 2
    col, tint = LAYER["("]
    body = (f'<rect x="4" y="4" width="{w1:.1f}" height="{h:.1f}" rx="{fs*0.4:.1f}" fill="{tint}" stroke="{col}" stroke-width="2.4"/>'
            f'<text x="{4 + w1/2:.1f}" y="{4 + h/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{first}</text>')
    x2 = 4 + w1 + gap
    body += (f'<line x1="{4 + w1 + 6:.1f}" y1="{4 + h/2:.1f}" x2="{x2 - 10:.1f}" y2="{4 + h/2:.1f}" stroke="{STEP}" stroke-width="3"/>'
             f'<polygon points="{x2-14:.1f},{4 + h/2 - 7:.1f} {x2-2:.1f},{4 + h/2:.1f} {x2-14:.1f},{4 + h/2 + 7:.1f}" fill="{STEP}"/>'
             f'<text x="{4 + w1 + gap/2:.1f}" y="{4 + h/2 - 8:.1f}" {_F} font-size="{fs*0.85:.0f}" font-weight="700" fill="{STEP}" text-anchor="middle">then</text>')
    body += (f'<rect x="{x2:.1f}" y="4" width="{w2:.1f}" height="{h:.1f}" rx="{fs*0.4:.1f}" fill="#eeeeee" stroke="#555" stroke-width="2.4"/>'
             f'<text x="{x2 + w2/2:.1f}" y="{4 + h/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{second}</text>')
    body += (f'<text x="{4 + w1/2:.1f}" y="{4 + h + fs*1.05:.1f}" {_F} font-size="{fs*0.75:.0f}" font-weight="700" fill="{col}" text-anchor="middle">1st: in ( )</text>'
             f'<text x="{x2 + w2/2:.1f}" y="{4 + h + fs*1.05:.1f}" {_F} font-size="{fs*0.75:.0f}" font-weight="700" fill="#555" text-anchor="middle">2nd: outside</text>')
    return _svg(round(x2 + w2 + 4, 1), round(4 + h + fs * 1.4, 1), body)


def bar_copies(inner, n, fs=22, label=None, unit_w=None):
    """compare model: one bar labelled `inner` on top; under it n bars of the same length end to end, with a brace
    labelled (default 'n × (inner)'). Shows 'n times as large' without working anything out."""
    col, tint = LAYER["("]
    bw = unit_w or max(len(inner) * fs * 0.52 + fs * 1.2, fs * 5)
    bh = fs * 1.9
    x0 = 4
    body = (f'<rect x="{x0}" y="4" width="{bw:.1f}" height="{bh:.1f}" fill="{tint}" stroke="{col}" stroke-width="2.2"/>'
            f'<text x="{x0 + bw/2:.1f}" y="{4 + bh/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{inner}</text>')
    y = 4 + bh + fs * 0.8
    for k in range(n):
        x = x0 + k * bw
        body += (f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{tint}" stroke="{col}" stroke-width="2.2"/>'
                 f'<text x="{x + bw/2:.1f}" y="{y + bh/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{inner}</text>')
    by = y + bh + 6
    W = n * bw
    body += (f'<path d="M{x0} {by} L{x0} {by+10} L{x0+W:.1f} {by+10} L{x0+W:.1f} {by}" fill="none" stroke="{STEP}" stroke-width="2.4"/>'
             f'<line x1="{x0 + W/2:.1f}" y1="{by+10}" x2="{x0 + W/2:.1f}" y2="{by+18}" stroke="{STEP}" stroke-width="2.4"/>'
             f'<text x="{x0 + W/2:.1f}" y="{by + 18 + fs*1.0:.1f}" {_F} font-size="{fs}" font-weight="700" fill="{STEP}" text-anchor="middle">{label or f"{n} × ({inner})"}</text>')
    return _svg(round(x0 + W + 4, 1), round(by + 18 + fs * 1.3, 1), body)


def chunks_v(first, second, fs=26):
    """the word card, stacked: [first step] (blue, '1st: in ( )'), 'then' arrow down, [second step] (grey, '2nd: outside')."""
    col, tint = LAYER["("]
    w = max(len(first), len(second)) * fs * 0.5 + fs * 1.4
    h = fs * 1.8
    gap = fs * 1.25
    lx = 4 + w + 12
    body = (f'<rect x="4" y="4" width="{w:.1f}" height="{h:.1f}" rx="{fs*0.4:.1f}" fill="{tint}" stroke="{col}" stroke-width="2.4"/>'
            f'<text x="{4 + w/2:.1f}" y="{4 + h/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{first}</text>'
            f'<text x="{lx:.1f}" y="{4 + h/2 + fs*0.3:.1f}" {_F} font-size="{fs*0.8:.0f}" font-weight="700" fill="{col}">1st: in ( )</text>')
    y2 = 4 + h + gap
    ax = 4 + w / 2
    body += (f'<line x1="{ax:.1f}" y1="{4 + h + 4:.1f}" x2="{ax:.1f}" y2="{y2 - 8:.1f}" stroke="{STEP}" stroke-width="3"/>'
             f'<polygon points="{ax-7:.1f},{y2-12:.1f} {ax:.1f},{y2-1:.1f} {ax+7:.1f},{y2-12:.1f}" fill="{STEP}"/>'
             f'<text x="{ax + 12:.1f}" y="{4 + h + gap/2 + fs*0.3:.1f}" {_F} font-size="{fs*0.85:.0f}" font-weight="700" fill="{STEP}">then</text>')
    body += (f'<rect x="4" y="{y2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{fs*0.4:.1f}" fill="#eeeeee" stroke="#555" stroke-width="2.4"/>'
             f'<text x="{4 + w/2:.1f}" y="{y2 + h/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{second}</text>'
             f'<text x="{lx:.1f}" y="{y2 + h/2 + fs*0.3:.1f}" {_F} font-size="{fs*0.8:.0f}" font-weight="700" fill="#555">2nd: outside</text>')
    return _svg(round(lx + fs * 5.6, 1), round(y2 + h + 4, 1), body)


def bar_stack(inner, n, fs=24, label=None):
    """compare model, stacked: one bar `inner` on top; under it n copies of the same bar, with a brace on the right
    labelled (default 'n of them'). Shows 'n times as large' without working anything out."""
    col, tint = LAYER["("]
    bw = max(len(inner) * fs * 0.52 + fs * 1.2, fs * 5)
    bh = fs * 1.6
    x0 = fs * 2.6
    body = (f'<text x="{x0 - 10:.1f}" y="{4 + bh/2 + fs*0.36:.1f}" {_F} font-size="{fs*0.85:.0f}" font-weight="700" fill="#333" text-anchor="end">one</text>'
            f'<rect x="{x0:.1f}" y="4" width="{bw:.1f}" height="{bh:.1f}" fill="{tint}" stroke="{col}" stroke-width="2.2"/>'
            f'<text x="{x0 + bw/2:.1f}" y="{4 + bh/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{inner}</text>')
    y0 = 4 + bh + fs * 0.9
    for k in range(n):
        y = y0 + k * bh
        body += (f'<rect x="{x0:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{tint}" stroke="{col}" stroke-width="2.2"/>'
                 f'<text x="{x0 + bw/2:.1f}" y="{y + bh/2 + fs*0.36:.1f}" {_F} font-size="{fs}" text-anchor="middle">{inner}</text>')
    yb = y0 + n * bh
    bx = x0 + bw + 8
    body += (f'<path d="M{bx:.1f} {y0:.1f} L{bx+10:.1f} {y0:.1f} L{bx+10:.1f} {yb:.1f} L{bx:.1f} {yb:.1f}" fill="none" stroke="{STEP}" stroke-width="2.6"/>'
             f'<line x1="{bx+10:.1f}" y1="{(y0+yb)/2:.1f}" x2="{bx+20:.1f}" y2="{(y0+yb)/2:.1f}" stroke="{STEP}" stroke-width="2.6"/>'
             f'<text x="{bx + 26:.1f}" y="{(y0+yb)/2 + fs*0.36:.1f}" {_F} font-size="{fs}" font-weight="700" fill="{STEP}">{label or f"{n} of them"}</text>')
    return _svg(round(bx + 26 + fs * 4.6, 1), round(yb + 4, 1), body)
