"""Shared helpers for year batch yb04 (G3 W11: number line, partition, represent numbers to 1,000, subtract from mixed numbers
and whole amounts, multiply three numbers, divide by 10, informal written methods for multiplication, multiply a 3-digit
number by a 1-digit number; G4: multi-step addition and subtraction problems).
Not a lesson (the leading underscore keeps it from auto-loading). Big, plain, uncluttered pictures for SPED / ELL students.
Every picture uses svg._svg (width, height, viewBox)."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX, _gd as _gd0  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
ORANGE = "#e07b00"
BLUE = "#2f6fd1"
PVF = {"Th": "#e8def8", "H": "#d9ecf9", "T": "#dff2d8", "O": "#fff3c4"}
PVC = {k: _PV[k] for k in ("Th", "H", "T", "O")}
PVN = {"Th": "Thousands", "H": "Hundreds", "T": "Tens", "O": "Ones"}
PVV = {"Th": "1,000", "H": "100", "T": "10", "O": "1"}


# ---------------------------------------------------------------- teacher notes
class G(str):
    """a Guide D note (html) that remembers its fields, so a later upgrade can add intro, steps and tools."""
    kw = {}


def gd(**k):
    s = G(_gd0(**k))
    s.kw = dict(k)
    return s


def upgrade(L, extra, warm4, student_intro, warm_tier2, learn=None):
    """bring an older lesson to the 24 Nov design: 4-box spaced warm-up, student line, and intro / steps / tools (plus any
    changed field) on every problem's note. extra = {"prereq": [dict, ...], "ido": [...], ...}, one dict per problem."""
    for sec, lst in extra.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, e in zip(L[sec], lst):
            kw = dict(getattr(p.get("guide"), "kw", {}) or {})
            kw.update(e)
            p["guide"] = gd(**kw)
    L["warm4"] = warm4
    L["warm"] = [dict(low=w, high=w) for w in warm4]
    L["warm_domains"] = [w["strand"] for w in warm4]
    L["student_intro"] = student_intro
    L["warm_guide"] = warm_guide([w["strand"] for w in warm4], warm_tier2)
    g = L.get("guide")
    if isinstance(g, dict):
        g["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Read every box aloud. Rotate: "
                        + ", ".join(w["strand"].lower() for w in warm4) + ".</p>")
        if "Sheet" in g:
            g["Sheet"] = g["Sheet"].replace("warm-up (one side)", "the 4 warm-up boxes")
    if learn:
        kw = dict(getattr(L.get("learn_guide"), "kw", {}) or {})
        kw.update(learn)
        L["learn_guide"] = gd(**kw)
    return L


def finish(L, notes):
    """attach the Guide D notes to a new lesson: notes = {"prereq": [dict, ...], ...}; keeps an old-style `warm` too."""
    for sec, lst in notes.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, g in zip(L[sec], lst):
            p["guide"] = gd(**g)
    L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
    L["warm_domains"] = [w["strand"] for w in L["warm4"]]
    return L


def N(intro, point, steps, ell, tier2, watch, tell=None, tools=None, **kw):
    d = dict(intro=intro, point=point, steps=steps, ell=ell, tier2=tier2, watch=watch)
    if tell: d["tell"] = tell
    if tools: d["tools"] = tools
    d.update(kw)
    return d


def warm_guide(strands, tier2):
    return gd(intro="In this warm-up we practice 4 skills from before.",
              steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
              point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder. Rotate: " + ", ".join(strands) + ".",
              ell="Read each box aloud once. Point to the key word.", tier2=tier2,
              watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")


def guide(one, dnm, model, avoid, strands, checks, gate, vocab, words, routine, route, ido_watch, talk, wedo_watch,
          stuck, indep, skip, exits, show, stems, support):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return {
        "Title": f"<h4>Lesson in one sentence</h4><p>{one}</p><div class=\"dnm\"><b>Do not miss:</b> {dnm}</div>"
                 f"<h4>Key model</h4><p>{model}</p><h4>Avoid</h4><p>{avoid}</p>",
        "Warm-up": f"<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Read every box aloud. Rotate: {', '.join(strands)}.</p>",
        "Check": f"<h4>Prerequisite check</h4><ul>{li(checks)}</ul><div class=\"dnm\"><b>Gate:</b> {gate}</div>",
        "Learn": f"<h4>Teach 3 words only</h4><ul>{li(f'<b>{w}</b> = {m}' for w, m in vocab)}</ul>"
                 f"<h4>Teacher words</h4><ul>{li(words)}</ul><h4>Routine</h4><p>{routine}</p>",
        "I Do": f"<h4>Teaching route</h4><ol>{li(route)}</ol><h4>Watch for</h4><ul>{li(ido_watch)}</ul>",
        "We Do": f"<h4>Partner talk</h4><p>{talk}</p><h4>Watch for</h4><ul>{li(wedo_watch)}</ul><h4>If stuck</h4><p>{stuck}</p>",
        "You Do": f"<h4>Independent work</h4><p>{indep}</p><h4>Skip if overloaded</h4><p>{skip}</p>",
        "Exit": f"<h4>Exit ticket (about 4 minutes)</h4><ul>{li(exits)}</ul><h4>Show call</h4><p>{show}</p>",
        "Sheet": (f'<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, '
                  f'You Do from ★, and the exit ticket alone.</p><h4>Sentence stems</h4><p>{stems}</p><h4>Support</h4><p>{support}</p>'),
    }


# ---------------------------------------------------------------- warm-up and sheet bits
def calc(q, a, slide=None, **kw):
    """a bare calculation: option A grid cell (no answer box)."""
    d = dict(q=f'<p class="big">{q}</p>', a=a, slide=slide or q + " ___", calc=True)
    d.update(kw)
    return d


def W(q, a, slide, strand, when, calc=False):
    return dict(q=q, a=a, slide=slide, strand=strand, when=when, calc=calc)


def vis(s):
    return f'<div class="vis">{s}</div>'


def fr(s):
    return f'<p class="frame">{s}</p>'


def big(s):
    return f'<p class="big">{s}</p>'


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def WR(s):
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


# ---------------------------------------------------------------- pictures
def arr_groups(c, a, b, r=11, gap=28, pad=12, sep=22, color=BLUE, label=False):
    """c copies of an a-row by b-column dot array, each in its own box: (a × b) × c."""
    w1 = 2 * pad + (b - 1) * gap + 2 * r
    h1 = 2 * pad + (a - 1) * gap + 2 * r
    body, x = "", 4
    top = 34 if label else 4
    for k in range(c):
        body += f'<rect x="{x}" y="{top}" width="{w1}" height="{h1}" rx="10" fill="#f4f8fd" stroke="#555" stroke-width="2"/>'
        for i in range(a):
            for j in range(b):
                body += f'<circle cx="{x + pad + r + j * gap}" cy="{top + pad + r + i * gap}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.3"/>'
        if label:
            body += T(x + w1 / 2, 26, f"{a} × {b}", 22)
        x += w1 + sep
    return svg._svg(x - sep + 4, top + h1 + 4, body)


def cuboid(l, w, h, s=30):
    """a block of cubes l long, w deep, h high, drawn in a simple oblique view (each cube outlined)."""
    dx, dy = s * 0.5, s * 0.4
    W = l * s + w * dx + 8
    H = h * s + w * dy + 8
    ox, oy = 4, 4 + w * dy
    b = ""
    # front faces
    for i in range(l):
        for j in range(h):
            b += f'<rect x="{ox + i * s}" y="{oy + j * s}" width="{s}" height="{s}" fill="#9cc3ee" stroke="{INK}" stroke-width="1.4"/>'
    # top faces
    for i in range(l):
        for k in range(w):
            x0, y0 = ox + i * s + k * dx, oy - k * dy
            b += (f'<polygon points="{x0},{y0} {x0 + s},{y0} {x0 + s + dx},{y0 - dy} {x0 + dx},{y0 - dy}" '
                  f'fill="#cfe2f8" stroke="{INK}" stroke-width="1.4"/>')
    # side faces
    for j in range(h):
        for k in range(w):
            x0, y0 = ox + l * s + k * dx, oy + j * s - k * dy
            b += (f'<polygon points="{x0},{y0} {x0 + dx},{y0 - dy} {x0 + dx},{y0 - dy + s} {x0},{y0 + s}" '
                  f'fill="#6fa3dc" stroke="{INK}" stroke-width="1.4"/>')
    return svg._svg(round(W), round(H), b)


def cards(vals, w=78, h=96, fs=46, gap=22):
    b, x = "", 4
    for v in vals:
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
              + T(x + w / 2, 4 + h / 2 + fs * .36, v, fs))
        x += w + gap
    return svg._svg(x - gap + 4, h + 8, b)


def eq(items, fs=40, bw=None, bh=None, gap=16):
    """a number sentence drawn big: items are strings, or None for a write-in box (landscape)."""
    bh = bh or round(fs * 1.5)
    bw = bw or round(bh * 1.6)
    x, b = 4, ""
    cw = fs * 0.6
    for it in items:
        if it is None:
            b += f'<rect data-cell="0" x="{x}" y="4" width="{bw}" height="{bh}" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
            x += bw + gap
        else:
            s = str(it)
            wd = max(cw * len(s), fs * 0.6)
            b += T(x + wd / 2, 4 + bh / 2 + fs * .36, s, fs)
            x += wd + gap
    out = svg._svg(round(x - gap + 4), bh + 8, b)
    return WR(out) if None in items else out


def pv_rows(h, t, o, times, r=15, cw=None, gap=6):
    """an H | T | O chart with the number (h hundreds, t tens, o ones) shown `times` times, one row each, as labeled counters."""
    cols = [("H", h), ("T", t), ("O", o)]
    m = max(h, t, o, 1)
    cw = cw or max(130, m * (2 * r + gap) + 20)
    hh, rh = 34, 2 * r + 12
    W = 3 * cw + 4
    H = hh + times * rh + 10
    b = ""
    for i, (k, n) in enumerate(cols):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{PVF[k]}" stroke="{INK}" stroke-width="1.6"/>'
              + T(x + cw / 2, 2 + hh / 2 + 6, PVN[k], 18, "700")
              + f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{H - hh - 4}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        for rr in range(times):
            cy = 2 + hh + 6 + r + rr * rh
            x0 = x + cw / 2 - (n - 1) * (2 * r + gap) / 2
            for j in range(n):
                cx = x0 + j * (2 * r + gap)
                fs = r * (0.78 if k == "H" else 0.95)
                b += (f'<circle cx="{cx:.1f}" cy="{cy}" r="{r}" fill="{PVC[k]}" stroke="{INK}" stroke-width="1.3"/>'
                      + T(cx, cy + fs * .36, PVV[k], round(fs, 1), "700", "#222" if k == "T" else "#fff"))
    return svg._svg(W, H, b)


def pv_digits(rows, cols=("H", "T", "O"), cw=110, rh=70, fs=42, arrows=False, blank_rows=(), labels=None):
    """a place value chart with rows of digits (each row a dict col -> digit or None for a write-in square).
    arrows=True draws an arrow from every digit in row 0 to one place right in row 1 (dividing by 10)."""
    hh = 36
    lw = 130 if labels else 0
    W = lw + len(cols) * cw + 4
    H = hh + len(rows) * rh + 4 + (34 if arrows else 0)
    b = ""
    for i, k in enumerate(cols):
        x = lw + 2 + i * cw
        b += f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{PVF[k]}" stroke="{INK}" stroke-width="1.6"/>' + T(x + cw / 2, 2 + hh / 2 + 6, PVN[k], 18)
    ys = []
    for ri, row in enumerate(rows):
        y = 2 + hh + ri * rh + (34 if arrows and ri >= 1 else 0)
        ys.append(y)
        if labels:
            b += T(lw - 10, y + rh / 2 + 9, labels[ri], 24, "700", INK, "end")
        for i, k in enumerate(cols):
            x = lw + 2 + i * cw
            b += f'<rect data-cell="0" x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
            v = row.get(k, "")
            if v is None:
                b += f'<rect data-cell="1" x="{x + cw / 2 - rh * .38}" y="{y + rh * .12}" width="{rh * .76}" height="{rh * .76}" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            elif v != "":
                b += T(x + cw / 2, y + rh / 2 + fs * .36, v, fs)
    if arrows and len(rows) >= 2:
        y0, y1 = ys[0] + rh - 6, ys[1] + 4
        for i, k in enumerate(cols[:-1]):
            if rows[0].get(k, "") in ("", None):
                continue
            x0 = lw + 2 + i * cw + cw / 2
            x1 = x0 + cw
            b += (f'<line x1="{x0}" y1="{y0}" x2="{x1 - 6}" y2="{y1 - 8}" stroke="{ORANGE}" stroke-width="3.5"/>'
                  f'<polygon points="{x1},{y1} {x1 - 14},{y1 - 12} {x1 - 2},{y1 - 18}" fill="{ORANGE}"/>')
    return svg._svg(W, H, b)


def jumpline(start, jumps, W=560, fs=24, write=False, show_ends=True):
    """an open number line from `start`, one arc per jump: jumps = [(size, label)], label None = a write-in box above the arc.
    The end points are labeled (None = blank box under the point when write=True)."""
    tot = sum(j for j, _ in jumps)
    x0, x1, y = 44, W - 44, 120
    span = x1 - x0
    ws = [max(j / tot * span, 112) for j, _ in jumps]       # every jump at least 90 wide so the labels never touch
    ws = [w * span / sum(ws) for w in ws]
    pos = {start: x0}
    acc, vv = x0, start
    for (j, _), w in zip(jumps, ws):
        acc += w; vv += j; pos[vv] = acc
    X = lambda v: pos[v]
    b = f'<line x1="{x0 - 16}" y1="{y}" x2="{x1 + 16}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    v = start
    pts = [start]
    for j, lab in jumps:
        a, c = X(v), X(v + j)
        mid = (a + c) / 2
        hgt = min(70, (c - a) * 0.45 + 18)
        b += f'<path d="M{a:.1f},{y - 4} Q{mid:.1f},{y - hgt * 1.6:.1f} {c:.1f},{y - 4}" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
        b += f'<polygon points="{c:.1f},{y - 4} {c - 12:.1f},{y - 14} {c - 3:.1f},{y - 18}" fill="{ORANGE}"/>'
        ty = y - hgt * 0.8 - 18
        if lab is None:
            b += f'<rect x="{mid - 34:.1f}" y="{ty - 26:.1f}" width="68" height="40" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        else:
            b += T(mid, ty, lab, fs - 2)
        v += j
        pts.append(v)
    for i, p in enumerate(pts):
        x = X(p)
        b += f'<line x1="{x:.1f}" y1="{y - 14}" x2="{x:.1f}" y2="{y + 14}" stroke="{INK}" stroke-width="3"/>'
        if i == 0 or (show_ends and not write) or (i < len(pts) - 1 and not write):
            b += T(x, y + 44, f"{p:,}", fs)
        elif write:
            b += f'<rect x="{x - 36:.1f}" y="{y + 18}" width="72" height="42" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    s = svg._svg(W, y + 66, b)
    return WR(s) if write or any(l is None for _, l in jumps) else s


def split_mult(n, m, show=False, fs=34):
    """partition a 2-digit number into tens and ones, then multiply each part by m: a part-whole tree with
    '× m =' and write-in boxes (show=True fills the answers in)."""
    t, o = n // 10 * 10, n % 10
    W, cx = 460, 230
    b = f'<circle cx="{cx}" cy="44" r="40" fill="#fff8e1" stroke="{INK}" stroke-width="2.5"/>' + T(cx, 44 + fs * .36, n, fs)
    xs = (120, 340)
    for x, v in zip(xs, (t, o)):
        b += f'<line x1="{cx}" y1="84" x2="{x}" y2="122" stroke="{INK}" stroke-width="2.5"/>'
        b += f'<circle cx="{x}" cy="160" r="38" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + T(x, 160 + fs * .36, v, fs)
        b += T(x - 46, 252, f"× {m} =", fs - 4, "700", INK, "middle")
        if show:
            b += T(x + 50, 252, v * m, fs)
        else:
            b += f'<rect x="{x + 8}" y="{222}" width="96" height="48" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    s = svg._svg(W, 282, b)
    return s if show else WR(s)


def bars(rows, unit, h=54, fs=26, lw=110, total=None, total_lab="?", brace_rows=None):
    """bar models, one bar per row: rows = [(row label, [(value, text, fill), ...]), ...]. Bars line up at the left.
    total: draw a bracket on the right of all rows with total_lab (comparison or part-part-whole across rows).
    A text of None draws a write-in box in that part."""
    y, b = 6, ""
    maxw = 0
    for lab, parts in rows:
        if lab:
            b += T(lw - 12, y + h / 2 + 9, lab, 22, "700", INK, "end")
        x = lw
        for v, txt, fill in parts:
            w = v * unit
            b += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            if txt is None:
                b += f'<rect x="{x + w / 2 - 44:.1f}" y="{y + 6}" width="88" height="{h - 12}" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            elif txt != "":
                b += T(x + w / 2, y + h / 2 + fs * .36, txt, fs)
            x += w
        maxw = max(maxw, x)
        y += h + 14
    Wd = maxw + 16
    if total is not None:
        top, bot = 6, y - 14
        bx = maxw + 14
        b += (f'<path d="M{bx},{top} q14,0 14,14 L{bx + 14},{(top + bot) / 2 - 10} q0,10 12,10 q-12,0 -12,10 L{bx + 14},{bot - 14} q0,14 -14,14" '
              f'fill="none" stroke="{INK}" stroke-width="2.5"/>')
        b += T(bx + 34, (top + bot) / 2 + 9, total_lab, fs, "700", INK, "start")
        Wd = bx + 34 + fs * 0.62 * len(str(total_lab)) + 10
    s = svg._svg(round(Wd), y - 6, b)
    return WR(s) if any(t is None for _, ps in rows for _, t, _ in ps) else s


def colwork(top, mult, ans=None, carry=None, op="×", sq=48, fs=34):
    """a printed column calculation on squares: `top` over `op mult`, an answer row (digits, or blanks), and small
    exchange digits under the answer line (carry = {column index from the right: digit})."""
    ts, ms = str(top), str(mult)
    a = str(ans) if ans is not None else ""
    ncol = max(len(ts), len(ms) + 1, len(a)) + 1
    W, H = ncol * sq + 8, 4 * sq + 8
    b = ""
    for i in range(ncol + 1):
        b += f'<line x1="{4 + i * sq}" y1="4" x2="{4 + i * sq}" y2="{4 + 4 * sq}" stroke="#bcd0e6" stroke-width="1.2"/>'
    for j in range(5):
        b += f'<line x1="4" y1="{4 + j * sq}" x2="{4 + ncol * sq}" y2="{4 + j * sq}" stroke="#bcd0e6" stroke-width="1.2"/>'
    def put(row, s, size=fs, fill=INK):
        out = ""
        for k, ch in enumerate(reversed(s)):
            cx = 4 + (ncol - 1 - k) * sq + sq / 2
            out += T(cx, 4 + row * sq + sq / 2 + size * .36, ch, size, "700", fill)
        return out
    b += put(0, ts) + put(1, ms)
    b += T(4 + (ncol - 1 - len(ms)) * sq + sq / 2, 4 + sq + sq / 2 + fs * .36, op, fs)
    b += f'<line x1="4" y1="{4 + 2 * sq}" x2="{4 + ncol * sq}" y2="{4 + 2 * sq}" stroke="{INK}" stroke-width="3"/>'
    if a:
        b += put(2, a)
    b += f'<line x1="4" y1="{4 + 3 * sq}" x2="{4 + ncol * sq}" y2="{4 + 3 * sq}" stroke="{INK}" stroke-width="3"/>'
    for k, d in (carry or {}).items():
        cx = 4 + (ncol - 1 - k) * sq + sq / 2
        b += T(cx, 4 + 3 * sq + sq * 0.62, d, round(fs * 0.6), "700", ORANGE)
    return svg._svg(W, H, b)


def b10_groups(tens, ones, times, s=11, per_row=4):
    """the number in base 10 (tens rods, ones cubes) drawn `times` times, each group in its own box, side by side."""
    rod_w, gap = s, 5
    cube_cols = (ones + 4) // 5
    gw = 16 + tens * (rod_w + gap) + (10 if ones else 0) + cube_cols * (s + 3) + 6
    gh = 16 + 10 * s
    b = ""
    for k in range(times):
        ox = 4 + (k % per_row) * (gw + 18)
        oy = 4 + (k // per_row) * (gh + 18)
        b += f'<rect x="{ox}" y="{oy}" width="{gw}" height="{gh}" rx="10" fill="#f4f8fd" stroke="#555" stroke-width="2"/>'
        x = ox + 10
        for _ in range(tens):
            b += f'<rect x="{x}" y="{oy + 8}" width="{rod_w}" height="{10 * s}" fill="#f2c300" stroke="{INK}" stroke-width="1.4"/>'
            for j in range(1, 10):
                b += f'<line x1="{x}" y1="{oy + 8 + j * s}" x2="{x + rod_w}" y2="{oy + 8 + j * s}" stroke="{INK}" stroke-width="0.8"/>'
            x += rod_w + gap
        x += 8
        for i in range(ones):
            cx, cy = x + (i // 5) * (s + 3), oy + 8 + 10 * s - (i % 5 + 1) * (s + 3) + 3
            b += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#d62828" stroke="{INK}" stroke-width="1.2"/>'
    cols = min(times, per_row)
    rows = (times + per_row - 1) // per_row
    return svg._svg(8 + cols * gw + (cols - 1) * 18, 8 + rows * gh + (rows - 1) * 18, b)


def fit(pic, ar=2.0):
    """keep a picture at most `ar` times wider than tall (blank room above and below), so the sheet keeps it in a
    half-width or third-width cell."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', pic)
    if not m: return pic
    W_, H_ = float(m.group(1)), float(m.group(2))
    if W_ / H_ <= ar: return pic
    H2 = W_ / ar
    pad = (H2 - H_) / 2
    pic = pic.replace(m.group(0), f'viewBox="0 {-pad:.1f} {W_:g} {H2:.1f}"', 1)
    return re.sub(r'height="[\d.]+"', f'height="{H2:.1f}"', pic, count=1)


def eqs(*lines, fs=34, bw=72, bh=52, ar=None, split=True):
    """number sentences drawn as one picture (they scale to the cell, never cross its edge): each line is a string with
    tokens split by spaces, "[]" = a landscape write-in box. Example: eqs("328 = [] + 20 + 8", "804 = [] + 4")."""
    rows = []
    for ln in lines:
        t = ln.split()
        if split and len(t) > 5 and "=" in t:            # long sentence: "259 =" on one line, the parts under it
            k = t.index("=") + 1
            rows += [t[:k], t[k:]]
        else:
            rows.append(t)
    pics = [eq([None if x == "[]" else x for x in r], fs=fs, bw=bw, bh=bh).replace(' data-write="1"', '') for r in rows]
    s = pics[0] if len(pics) == 1 else svg.stack(*pics, gap=10)
    return vis(fit(s, ar) if ar else s)
