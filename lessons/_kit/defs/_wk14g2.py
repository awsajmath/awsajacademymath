"""Shared drawings for the G2 W14 length lessons (WRM Y3 Spring Block 2 Steps 1 to 4): centimeter rulers with
millimeter marks, an object or a line lying on a ruler, a drawing space above a ruler, a zoomed-in centimeter,
a millimeter number line with arrows, a meter stick plus a ruler (meters and centimeters) and a unit ladder.
Not a lesson (the leading underscore keeps it from auto-loading). Every picture uses svg._svg (width, height, viewBox)."""
import svg
from defs._cc_b2 import thing

F = 'font-family="Andika, sans-serif"'
INK, RED, BLUE, GRN, PUR = "#222", "#d12f2f", "#1f4e8c", "#2e8b3e", "#7b3fa8"
RULER = "#fdf3c4"
WR = lambda s: s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)


def T(x, y, t, fs=22, w="400", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def ruler_body(x0, y, n, ppu, mm=True, labels="cm", h=58, unit=True, fs=None):
    """a ruler from 0 to n cm; x0 = the 0 mark, y = top edge. mm=True draws the millimeter marks.
    labels: "cm" (0, 1, 2 ...), "mm" (0, 10, 20 ...) or "none". unit=True writes the unit in the corner."""
    pad, lp = 14, (30 if unit else 14)
    fs = fs or min(24, ppu * 0.5 if labels == "mm" else ppu * 0.6)
    b = f'<rect x="{x0-lp}" y="{y}" width="{n*ppu+pad+lp:.1f}" height="{h}" rx="4" fill="{RULER}" stroke="{INK}" stroke-width="2"/>'
    for i in range(n * 10 + 1 if mm else n + 1):
        if mm:
            x = x0 + i * ppu / 10
            ln, sw = (h * 0.42, 2.2) if i % 10 == 0 else (h * 0.30, 1.4) if i % 5 == 0 else (h * 0.2, 1.1)
        else:
            x, ln, sw = x0 + i * ppu, h * 0.42, 2.2
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y+ln:.1f}" stroke="{INK}" stroke-width="{sw}"/>'
    if labels != "none":
        for i in range(n + 1):
            x = x0 + i * ppu
            b += T(x, y + h * 0.42 + fs + 1, str(i * 10 if labels == "mm" else i), fs, "700")
    if unit:
        b += T(x0 - lp + 4, y + 18, "mm" if labels == "mm" else "cm", 15, "700", INK, "start")
    return b


def on_ruler(length, start=0, n=None, ppu=48, kind="line", color=RED, mm=True, labels="cm", guides=True, oh=26):
    """an object (or a line, kind="line") from `start` to `start + length` cm above a ruler (lengths may be decimals,
    e.g. 7.5 = 7 cm and 5 mm). Dashed guide lines drop from both ends to the ruler."""
    n = n or int(start + length + 1.999)
    x0 = 46
    oy = 10
    ry = oy + oh + 16
    a, b_ = x0 + start * ppu, x0 + (start + length) * ppu
    if kind == "line":
        body = f'<line x1="{a:.1f}" y1="{oy+oh/2:.1f}" x2="{b_:.1f}" y2="{oy+oh/2:.1f}" stroke="{color}" stroke-width="6" stroke-linecap="butt"/>'
    else:
        body = thing(kind, a, b_, oy, h=oh)
    if guides:
        for x in (a, b_):
            body += f'<line x1="{x:.1f}" y1="{oy-4:.1f}" x2="{x:.1f}" y2="{ry}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += ruler_body(x0, ry, n, ppu, mm=mm, labels=labels)
    return svg._svg(x0 + n * ppu + 30, ry + 64, body)


def draw_on(n=10, ppu=48, mm=True, labels="cm", room=70):
    """a ruler with a start dot above its 0 and room above to draw a line (students write in it)."""
    x0 = 46
    ry = room + 10
    body = f'<circle cx="{x0}" cy="{ry-24}" r="6" fill="{INK}"/>'
    body += f'<line x1="{x0}" y1="{ry-24}" x2="{x0}" y2="{ry}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += ruler_body(x0, ry, n, ppu, mm=mm, labels=labels)
    return WR(svg._svg(x0 + n * ppu + 30, ry + 64, body))


def zoom_cm(n=2, ppu=230, line=None, show=True):
    """a zoomed-in ruler 0 to n cm: every millimeter space is big. show=True labels one space "1 mm" and the first
    centimeter "1 cm = 10 mm". line = a length in cm (e.g. 1.4) drawn above."""
    x0, y = 46, 70 if show else 40
    h = 70
    b = ""
    if line:
        b += f'<line x1="{x0}" y1="{y-22}" x2="{x0+line*ppu:.1f}" y2="{y-22}" stroke="{RED}" stroke-width="7"/>'
    if show:
        b += (f'<path d="M{x0},{y-12} L{x0},{y-30} L{x0+ppu},{y-30} L{x0+ppu},{y-12}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
              + T(x0 + ppu / 2, y - 40, "1 cm = 10 mm", 24, "700", BLUE))
        a1, a2 = x0 + ppu * 1.5, x0 + ppu * 1.6
        b += (f'<path d="M{a1:.1f},{y+h+6} L{a1:.1f},{y+h+16} L{a2:.1f},{y+h+16} L{a2:.1f},{y+h+6}" fill="none" stroke="{RED}" stroke-width="2.4"/>'
              + f'<line x1="{a1:.1f}" y1="{y}" x2="{a1:.1f}" y2="{y+h}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="3 3"/>'
              + f'<line x1="{a2:.1f}" y1="{y}" x2="{a2:.1f}" y2="{y+h}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="3 3"/>'
              + T((a1 + a2) / 2, y + h + 40, "1 mm", 22, "700", RED))
    b = f'<rect x="{x0-30}" y="{y}" width="{n*ppu+46}" height="{h}" rx="4" fill="{RULER}" stroke="{INK}" stroke-width="2"/>' + b
    for i in range(n * 10 + 1):
        x = x0 + i * ppu / 10
        ln, sw = (h * 0.45, 2.6) if i % 10 == 0 else (h * 0.32, 1.8) if i % 5 == 0 else (h * 0.22, 1.6)
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y+ln:.1f}" stroke="{INK}" stroke-width="{sw}"/>'
    for i in range(n + 1):
        b += T(x0 + i * ppu, y + h - 8, str(i), 26, "700")
    b += T(x0 - 27, y + 18, "cm", 15, "700", INK, "start")
    return svg._svg(x0 + n * ppu + 34, y + h + (44 if show else 10), b)


def mm_line(lo, hi, arrows, ppu=26, cm_labels=True):
    """a number line in millimeters from lo to hi (tick every 1 mm, long ticks every 10 mm, labels "0 mm", "10 mm" ...;
    cm_labels also writes "0 cm", "1 cm" above). arrows = [(letter, mm)] drawn above, pointing down."""
    x0 = 46
    X = lambda v: x0 + (v - lo) * ppu
    y = 112
    b = f'<line x1="{x0-10}" y1="{y}" x2="{X(hi)+10:.1f}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for v in range(lo, hi + 1):
        x = X(v)
        t = 18 if v % 10 == 0 else 12 if v % 5 == 0 else 8
        b += f'<line x1="{x:.1f}" y1="{y-t}" x2="{x:.1f}" y2="{y+t}" stroke="{INK}" stroke-width="{2.6 if v % 10 == 0 else 1.6}"/>'
        if v % 10 == 0:
            b += T(x, y + 46, f"{v} mm", 22, "700")
            if cm_labels:
                b += T(x, y - 26, f"{v // 10} cm", 20, "700", BLUE)
    for lt, v in arrows:
        x = X(v)
        b += (T(x, 26, lt, 24, "700", RED)
              + f'<line x1="{x:.1f}" y1="34" x2="{x:.1f}" y2="{y-24}" stroke="{RED}" stroke-width="3"/>'
              + f'<polygon points="{x-7:.1f},{y-30} {x+7:.1f},{y-30} {x:.1f},{y-18}" fill="{RED}"/>')
    return svg._svg(X(hi) + 46, y + 58, b)


def m_and_cm(m, cm, kind="ribbon", mpx=500, color=None):
    """`m` meter sticks end to end, then a centimeter ruler (labels every 10 cm, marks every 5 cm) starting at 0 where
    the last stick ends. An object lies above from the start to m meters and cm centimeters, with dashed guides."""
    x0, oy, oh = 26, 12, 28
    ry = oy + oh + 16
    cpx = mpx / 100
    rn = (cm // 10 + 2) * 10                       # ruler length in cm, past the end
    end = x0 + m * mpx + cm * cpx
    body = thing(kind, x0, end, oy, h=oh, color=color)
    for x in (x0, end):
        body += f'<line x1="{x:.1f}" y1="{oy-4}" x2="{x:.1f}" y2="{ry}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    h = 58
    for i in range(m):
        sx = x0 + i * mpx
        body += (f'<rect x="{sx:.1f}" y="{ry}" width="{mpx:.1f}" height="{h}" fill="#cfe3f5" stroke="{INK}" stroke-width="2"/>'
                 + T(sx + mpx / 2, ry + h / 2 + 10, "1 m", 28, "700", BLUE))
    rx = x0 + m * mpx
    body += f'<rect x="{rx:.1f}" y="{ry}" width="{rn*cpx+52:.1f}" height="{h}" fill="{RULER}" stroke="{INK}" stroke-width="2"/>'
    for v in range(0, rn + 1, 5):
        x = rx + v * cpx
        ln = h * 0.42 if v % 10 == 0 else h * 0.26
        body += f'<line x1="{x:.1f}" y1="{ry}" x2="{x:.1f}" y2="{ry+ln:.1f}" stroke="{INK}" stroke-width="{2.2 if v % 10 == 0 else 1.4}"/>'
        if v % 10 == 0:
            body += T(x + (10 if v == 0 else 0), ry + h - 8, str(v), 24, "700")
    body += T(rx + rn * cpx + 22, ry + h - 8, "cm", 18, "700", INK, "start")
    return svg._svg(rx + rn * cpx + 60, ry + h + 8, body)


def tape_v(m, cm, thing_lab="door", mpx=240):
    """a tall object beside an upright tape: meters marked "1 m", "2 m" and every 10 cm marked 10 to 90 inside each meter.
    The object's top is level with m meters and cm centimeters (dashed line)."""
    top_m = m + (1 if cm else 0)
    H = top_m * mpx
    y0 = 20
    yb = y0 + H                                     # floor
    tx = 200
    b = f'<rect x="{tx}" y="{y0}" width="58" height="{H}" fill="{RULER}" stroke="{INK}" stroke-width="2"/>'
    for k in range(top_m * 10 + 1):
        y = yb - k * mpx / 10
        big = k % 10 == 0
        b += f'<line x1="{tx}" y1="{y:.1f}" x2="{tx + (30 if big else 16)}" y2="{y:.1f}" stroke="{INK}" stroke-width="{2.6 if big else 1.4}"/>'
        if big and k:
            b += T(tx + 62, y + 8, f"{k // 10} m", 22, "700", BLUE, "start")
        elif not big:
            b += T(tx + 20, y + 6, str((k % 10) * 10), 17, "700", INK, "start")
    b += T(tx + 62, yb + 6, "0", 22, "700", INK, "start")
    hy = yb - (m * mpx + cm * mpx / 100)
    if thing_lab == "door":
        b += (f'<rect x="40" y="{hy:.1f}" width="120" height="{yb-hy:.1f}" fill="#c8955a" stroke="{INK}" stroke-width="2.2"/>'
              f'<circle cx="140" cy="{(hy+yb)/2:.1f}" r="6" fill="{INK}"/>')
    else:   # a plant in a pot
        b += (f'<rect x="70" y="{yb-60}" width="70" height="60" fill="#c8955a" stroke="{INK}" stroke-width="2"/>'
              f'<line x1="105" y1="{yb-60}" x2="105" y2="{hy+10:.1f}" stroke="{GRN}" stroke-width="6"/>'
              f'<ellipse cx="105" cy="{hy+18:.1f}" rx="30" ry="18" fill="#7cc16b" stroke="{INK}" stroke-width="1.6"/>')
    b += f'<line x1="30" y1="{hy:.1f}" x2="{tx}" y2="{hy:.1f}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>'
    b += f'<line x1="20" y1="{yb}" x2="{tx+110}" y2="{yb}" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(tx + 120, yb + 30, b)


def unit_ladder():
    """the three units: 1 m (a long bar, 100 cm), 1 cm (10 mm) and 1 mm, each with its fact."""
    b = ""
    b += f'<rect x="20" y="16" width="480" height="40" fill="#cfe3f5" stroke="{INK}" stroke-width="2"/>' + T(260, 44, "1 m = 100 cm", 26, "700", BLUE)
    b += f'<rect x="20" y="86" width="140" height="40" fill="{RULER}" stroke="{INK}" stroke-width="2"/>'
    for i in range(1, 10):
        b += f'<line x1="{20+i*14}" y1="86" x2="{20+i*14}" y2="{98 if i != 5 else 104}" stroke="{INK}" stroke-width="1.4"/>'
    b += T(176, 116, "1 cm = 10 mm", 26, "700", INK, "start")
    b += f'<rect x="20" y="156" width="14" height="40" fill="#f4a6b8" stroke="{INK}" stroke-width="2"/>' + T(50, 186, "1 mm", 26, "700", INK, "start")
    return svg._svg(520, 210, b)


def cards(items, w=96, h=52, fs=26):
    """a row of length cards to order or sort."""
    b = ""
    for i, t in enumerate(items):
        x = 6 + i * (w + 18)
        b += f'<rect x="{x}" y="6" width="{w}" height="{h}" rx="8" fill="#fff3c4" stroke="{INK}" stroke-width="2"/>' + T(x + w / 2, 6 + h / 2 + fs * 0.36, t, fs, "700")
    return svg._svg(12 + len(items) * (w + 18) - 18, h + 12, b)


def ruler_start(n=8, ppu=48, labels="cm"):
    """a plain ruler (no object): for "Circle the 0" and similar."""
    return svg._svg(n * ppu + 76, 76, ruler_body(46, 8, n, ppu, labels=labels))


def ruler_intro(n=10, ppu=48):
    """a ruler with the first centimeter bracketed ("1 cm") and an arrow at 0 ("Start at 0")."""
    x0, ry = 46, 70
    b = (f'<path d="M{x0},{ry-6} L{x0},{ry-18} L{x0+ppu},{ry-18} L{x0+ppu},{ry-6}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
         + T(x0 + ppu / 2, ry - 26, "1 cm", 22, "700", BLUE))
    b += (T(x0 + 3 * ppu, 30, "Start at 0", 24, "700", RED)
          + f'<path d="M{x0+3*ppu-70:.1f},26 Q{x0+10},20 {x0},{ry-30}" fill="none" stroke="{RED}" stroke-width="2.6"/>'
          + f'<polygon points="{x0-6},{ry-38} {x0+6},{ry-38} {x0},{ry-26}" fill="{RED}"/>')
    b += ruler_body(x0, ry, n, ppu)
    return svg._svg(x0 + n * ppu + 30, ry + 64, b)


# ---------------------------------------------------------------- Arabic key words (word bank; millimeter is not in it yet)
def _ar(term):
    import wordbank as W
    a, t = W.ar(term), W.translit(term)
    return f"{a} ({t})" if a else None


_EXTRA = {"millimeter": "مليمتر (milimitr)", "meter stick": "مسطرة متر (mistarat mitr)"}   # not in the word bank: flagged for Tim


def arabic(*words):
    """'Arabic: length الطول (at-tul), ...' for the ell line (key words only)."""
    out = []
    for w in words:
        v = _ar(w) or _EXTRA.get(w)
        assert v, f"no Arabic for {w}"
        out.append(f"{w} {v}")
    return "Arabic: " + ", ".join(out) + "."


def learn_note2(words, point, say, student, tier2, watch, ar=()):
    """learn_note (defs/_cc_b5.py) with Arabic from the word bank (and the flagged extras)."""
    from lessons import _gd
    ell = "Say each word. Students repeat. Point to the picture." + (" " + arabic(*ar) if ar else "")
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)
