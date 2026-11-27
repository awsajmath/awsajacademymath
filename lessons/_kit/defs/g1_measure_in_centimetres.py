"""G1 · Measure in centimetres (WRM Year 2 · Spring Block 3 · Step 1; CCSS 1.MD.A.2, 2.MD.A.1).
Sources: the WRM teaching slides, worksheet, answers, true or false, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Simplified for SPED/ELL: whole centimeters only (no millimeter marks), every ruler starts at 0
with each centimeter labeled and "cm" written beside it, objects lie exactly from their start mark to their end mark
with red dashed lines down to the ruler. Pictures are not true size: students measure real objects with a real ruler
too. All pictures are drawn in this file (helpers below) from defs._cc_b2 objects and ruler marks."""
import svg
from lessons import _gd as _gd0


class _G(str):
    pass


def _gd(**k):
    """lessons._gd that keeps its fields (so the support card can be added later in this def)."""
    s = _G(_gd0(**k))
    s.kw = dict(k)
    return s


gd = _gd
from defs._cc_b1 import w4, fr, big, choices, vis, W as WR
from defs._cc_b2 import thing, ruler_body, poly, F, INK, QRED

PPU = 50          # pixels per centimeter in every horizontal picture
BLUE = "#1f5fbf"


def _cm_label(x, y):
    return f'<text x="{x:.0f}" y="{y:.0f}" {F} font-size="24" font-weight="700" fill="#444">cm</text>'


def _obj(kind, a, b, y, h, color=None):
    if kind == "line":
        return f'<line x1="{a:.1f}" y1="{y + h / 2:.1f}" x2="{b:.1f}" y2="{y + h / 2:.1f}" stroke="{BLUE}" stroke-width="7"/>'
    return thing(kind, a, b, y, h=h, color=color)


def _box(x, y, w=64, h=50):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'


def ans_row(parts, x, y, big=False):
    """one answer line drawn in the picture: parts are words or None (a write-in box), "|" a gap. Returns (svg, width).
    big: larger box and words (a picture for a half-width cell, so its box still prints at the number size)."""
    fs, bw, bh = (50, 126, 84) if big else (30, 76, 50)
    out, cx = "", x
    for t in parts:
        if t is None:
            out += _box(cx, y, bw, bh)
            cx += bw + 12
        elif t == "|":
            cx += 40
        else:
            out += f'<text x="{cx:.1f}" y="{y + bh / 2 + fs * 0.36:.1f}" {F} font-size="{fs}">{t}</text>'
            cx += len(t) * fs * 0.5 + 12
    return out, cx - x


ROWS = {"len": ["The length is", None, "cm."], "sub": [None, "−", None, "=", None, "cm"], "box": [None, "cm"],
        "line": ["My line is", None, "cm."]}


def _with_row(body, Wd, Hh, ask, x0=26, big=False):
    """add the answer line under a picture; mark it as a picture students write in."""
    if not ask: return svg._svg(Wd, Hh, body)
    parts = ROWS[ask] if isinstance(ask, str) else ask
    _, w = ans_row(parts, 0, 0, big)
    r, w = ans_row(parts, max(x0, (Wd - w) / 2), Hh + 8, big)                  # centered under the picture
    return WR(svg._svg(max(Wd, x0 + w + 10), Hh + (100 if big else 64), body + r))


def hm(kind, length, start=0, n=None, ppu=PPU, h=28, guides=True, color=None, ask=None, big=False):
    """one object (or a drawn line) above a cm ruler 0..n. It lies exactly from `start` to `start + length` cm."""
    n = n or max(10, start + length + 2)
    x0, oy = 26, 4
    ry = oy + h + 6
    a, b = x0 + start * ppu, x0 + (start + length) * ppu
    body = _obj(kind, a, b, oy, h, color)
    if guides:
        for x in (a, b):
            body += f'<line x1="{x:.1f}" y1="{oy + h / 2:.1f}" x2="{x:.1f}" y2="{ry}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
    body += ruler_body(x0, ry, n, ppu, "cm", h=52, fs=27)
    body += _cm_label(x0 + n * ppu + 22, ry + 34)
    return _with_row(body, x0 + n * ppu + 70, ry + 56, ask, big=big)


def hset(items, n, ppu=PPU, h=28, gap=12, ask=None):
    """objects A, B ... in rows, all starting at 0 above one cm ruler. items: [(letter, kind, length)]."""
    x0 = 56
    ry = 8 + len(items) * (h + gap)
    body = f'<line x1="{x0}" y1="6" x2="{x0}" y2="{ry}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
    for i, (lt, kind, ln) in enumerate(items):
        y = 8 + i * (h + gap)
        body += f'<text x="8" y="{y + h * 0.8:.1f}" {F} font-size="28" font-weight="700">{lt}</text>'
        body += _obj(kind, x0, x0 + ln * ppu, y, h)
        xe = x0 + ln * ppu
        body += f'<line x1="{xe:.1f}" y1="{y + h / 2:.1f}" x2="{xe:.1f}" y2="{ry}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
    body += ruler_body(x0, ry, n, ppu, "cm", h=52, fs=27)
    body += _cm_label(x0 + n * ppu + 22, ry + 34)
    return _with_row(body, x0 + n * ppu + 70, ry + 56, ask, x0=8)


def draw_on(n=10, ppu=PPU, ask=None):
    """an empty band above a cm ruler, with a start dot over 0: students draw a line in it."""
    x0, band = 26, 58
    ry = band + 8
    body = (f'<rect x="{x0 - 14}" y="4" width="{n * ppu + 28}" height="{band}" rx="8" fill="white" stroke="#999" stroke-width="1.6" stroke-dasharray="7 5"/>'
            f'<line x1="{x0}" y1="{band / 2 + 4}" x2="{x0}" y2="{ry}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
            f'<circle cx="{x0}" cy="{band / 2 + 4}" r="7" fill="{BLUE}"/>')
    body += ruler_body(x0, ry, n, ppu, "cm", h=52, fs=27)
    body += _cm_label(x0 + n * ppu + 22, ry + 34)
    return WR(_with_row(body, x0 + n * ppu + 70, ry + 56, ask))


def vm(kind, length, n=None, ppu=30, ask=False, big=False):
    """an object standing on the table next to an upright cm ruler (0 at the bottom). Height = `length` cm."""
    n = n or length + 2
    top = 22
    base = top + n * ppu                     # y of the 0 mark
    ox, ow = 24, 92
    t = base - length * ppu                  # y of the object's top
    cx = ox + ow / 2
    body = ""
    if kind == "tower":
        for i in range(length):
            y = base - (i + 1) * ppu
            body += f'<rect x="{cx - ppu / 2:.1f}" y="{y:.1f}" width="{ppu}" height="{ppu}" fill="#f2a83b" stroke="{INK}" stroke-width="1.8"/>'
            body += f'<circle cx="{cx:.1f}" cy="{y + ppu / 2:.1f}" r="{ppu * 0.22:.1f}" fill="none" stroke="#b25e00" stroke-width="1.6"/>'
    elif kind == "bottle":
        Lp = length * ppu
        cap, neck = Lp * 0.10, Lp * 0.14
        body += (f'<rect x="{cx - 12:.1f}" y="{t:.1f}" width="24" height="{cap:.1f}" rx="3" fill="#1f5fbf" stroke="{INK}" stroke-width="1.8"/>'
                 f'<path d="M{cx - 12:.1f},{t + cap:.1f} L{cx + 12:.1f},{t + cap:.1f} L{cx + 32:.1f},{t + cap + neck:.1f} L{cx + 32:.1f},{base - 4:.1f} '
                 f'Q{cx + 32:.1f},{base:.1f} {cx + 28:.1f},{base:.1f} L{cx - 28:.1f},{base:.1f} Q{cx - 32:.1f},{base:.1f} {cx - 32:.1f},{base - 4:.1f} '
                 f'L{cx - 32:.1f},{t + cap + neck:.1f} Z" fill="#cfe9fb" stroke="{INK}" stroke-width="1.8"/>'
                 f'<rect x="{cx - 32:.1f}" y="{t + cap + neck + Lp * 0.25:.1f}" width="64" height="{Lp * 0.25:.1f}" fill="#7cc16b" stroke="{INK}" stroke-width="1.4"/>')
    elif kind == "plant":
        pot = min(4, length - 2) * ppu
        body += (f'<path d="M{cx - 30:.1f},{base - pot:.1f} L{cx + 30:.1f},{base - pot:.1f} L{cx + 22:.1f},{base:.1f} L{cx - 22:.1f},{base:.1f} Z" fill="#c8733a" stroke="{INK}" stroke-width="1.8"/>'
                 f'<line x1="{cx:.1f}" y1="{base - pot:.1f}" x2="{cx:.1f}" y2="{t + 16:.1f}" stroke="#2e8b3a" stroke-width="5"/>'
                 f'<ellipse cx="{cx - 14:.1f}" cy="{(base - pot + t) / 2:.1f}" rx="16" ry="7" fill="#7cc16b" stroke="{INK}" stroke-width="1.4"/>'
                 f'<ellipse cx="{cx + 14:.1f}" cy="{(base - pot + t) / 2 + 22:.1f}" rx="16" ry="7" fill="#7cc16b" stroke="{INK}" stroke-width="1.4"/>'
                 f'<circle cx="{cx:.1f}" cy="{t + 16:.1f}" r="16" fill="#f2c300" stroke="{INK}" stroke-width="1.8"/>'
                 f'<circle cx="{cx:.1f}" cy="{t + 16:.1f}" r="6" fill="#b25e00"/>')
    rx = ox + ow + 46
    body += f'<line x1="{ox - 10}" y1="{base}" x2="{rx}" y2="{base}" stroke="{INK}" stroke-width="3"/>'
    body += f'<line x1="{cx:.1f}" y1="{t:.1f}" x2="{rx}" y2="{t:.1f}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
    body += f'<rect x="{rx}" y="{top - 12}" width="64" height="{n * ppu + 24}" rx="3" fill="#fdf3c4" stroke="{INK}" stroke-width="1.8"/>'
    for i in range(n + 1):
        y = base - i * ppu
        body += f'<line x1="{rx}" y1="{y}" x2="{rx + 24}" y2="{y}" stroke="{INK}" stroke-width="1.8"/>'
        body += f'<text x="{rx + 44}" y="{y + 8}" {F} font-size="22" text-anchor="middle">{i}</text>'
    body += f'<text x="{rx + 32}" y="{base + 46}" {F} font-size="24" font-weight="700" fill="#444" text-anchor="middle">cm</text>'
    if not ask: return svg._svg(rx + 76, base + 54, body)
    ax, ay = rx + 84, (top + base) / 2 - 50
    if big:
        r, w = ans_row([None, "cm"], ax, ay - 10, big=True)
        return WR(svg._svg(ax + w + 8, base + 54, body + r))
    body += f'<text x="{ax}" y="{ay + 20}" {F} font-size="30">The height is</text>'
    r, w = ans_row([None, "cm."], ax, ay + 40)
    return WR(svg._svg(ax + max(w, 190) + 8, base + 54, body + r))


def cubes_under(kind, n, s=46):
    """an object with a row of n touching cubes under it (non-standard units)."""
    x0, oy, h = 12, 8, 34
    body = thing(kind, x0, x0 + n * s, oy, h=h)
    y = oy + h + 12
    for i in range(n):
        body += f'<rect x="{x0 + i * s}" y="{y}" width="{s}" height="{s}" fill="#7cc16b" stroke="{INK}" stroke-width="1.8"/>'
    return svg._svg(x0 + n * s + 14, y + s + 8, body)


def two_units():
    """one ribbon measured twice: Ali with 8 small cubes, Noor with 4 big cubes (unit size matters)."""
    x0, s1, s2 = 90, 36, 72
    L = 8 * s1
    body = thing("ribbon", x0, x0 + L, 8, h=30, color="#e04a3a")
    y1 = 52
    body += f'<text x="8" y="{y1 + s1 * 0.75:.0f}" {F} font-size="26" font-weight="700">Ali</text>'
    for i in range(8):
        body += f'<rect x="{x0 + i * s1}" y="{y1}" width="{s1}" height="{s1}" fill="#7cc16b" stroke="{INK}" stroke-width="1.6"/>'
    y2 = y1 + s1 + 16
    body += f'<text x="8" y="{y2 + s2 * 0.62:.0f}" {F} font-size="26" font-weight="700">Noor</text>'
    for i in range(4):
        body += f'<rect x="{x0 + i * s2}" y="{y2}" width="{s2}" height="{s2}" fill="#4f8fd6" stroke="{INK}" stroke-width="1.8"/>'
    return svg._svg(x0 + L + 16, y2 + s2 + 8, body)


def gap_ruler(n=8, blank=5, ppu=34):
    """an upright cm ruler 0..n (0 at the bottom) with one number missing (a red ?)."""
    top, rx = 16, 10
    base = top + n * ppu
    body = f'<rect x="{rx}" y="{top - 12}" width="92" height="{n * ppu + 24}" rx="3" fill="#fdf3c4" stroke="{INK}" stroke-width="1.8"/>'
    for i in range(n + 1):
        y = base - i * ppu
        body += f'<line x1="{rx}" y1="{y}" x2="{rx + 26}" y2="{y}" stroke="{INK}" stroke-width="1.8"/>'
        if i == blank:
            body += f'<text x="{rx + 60}" y="{y + 10}" {F} font-size="30" font-weight="700" fill="{QRED}" text-anchor="middle">?</text>'
        else:
            body += f'<text x="{rx + 60}" y="{y + 9}" {F} font-size="26" text-anchor="middle">{i}</text>'
    body += f'<text x="{rx + 46}" y="{base + 44}" {F} font-size="24" font-weight="700" fill="#444" text-anchor="middle">cm</text>'
    return svg._svg(rx + 104, base + 52, body)


def tall_arrow():
    """a water bottle with an arrow from the bottom to the top beside it (height)."""
    cx, base, t = 70, 186, 30
    body = (f'<rect x="{cx - 12}" y="{t}" width="24" height="16" rx="3" fill="#1f5fbf" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{cx - 12},{t + 16} L{cx + 12},{t + 16} L{cx + 32},{t + 40} L{cx + 32},{base} L{cx - 32},{base} L{cx - 32},{t + 40} Z" fill="#cfe9fb" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="{cx - 32}" y="{t + 80}" width="64" height="40" fill="#7cc16b" stroke="{INK}" stroke-width="1.4"/>'
            f'<line x1="10" y1="{base + 2}" x2="190" y2="{base + 2}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{cx + 70}" y1="{base - 8}" x2="{cx + 70}" y2="{t + 8}" stroke="{QRED}" stroke-width="5"/>'
            f'<path d="M{cx + 70},{t - 4} l-12,18 h24 z" fill="{QRED}"/><path d="M{cx + 70},{base + 2} l-12,-18 h24 z" fill="{QRED}"/>')
    return svg._svg(200, base + 10, body)


def RU(end, start=0, obj="pencil", length=15):
    return {"k": "ruler", "unit": "cm", "length": length, "start": start, "end": end, "object": obj}



W4, WARM = w4([
    dict(q=big("8 + 5 ="), a="13", slide="8 + 5 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count the sides.{vis(poly(6, r=50))}{fr("{B} sides")}', a="6", slide="Count the sides of the hexagon. ___ sides",
         strand="Shapes", when="last week"),
    dict(q=f'Write the number.{vis(svg.base10(5, 7))}{fr("{B}")}', a="57", slide="5 tens and 7 ones. Write the number.",
         strand="Place value", when="last term"),
    dict(q=big("15 − 7 ="), a="8", slide="15 − 7 = ___", strand="Subtract", when="last month", calc=True),
])

L = dict(
    id="G1_Measure_in_centimetres", warm_h=30, check_h=46,
    tools=["ruler", "unitmeasure", "cube", "numberline"],
    grade="Grade 1",
    title="Measure in centimetres",
    ican="I can measure length and height in centimeters with a ruler.",
    ccss="1.MD.A.2, 2.MD.A.1",
    wrm="WRM Year 2 · Spring Block 3 · Step 1",
    warm_domains=["Add facts", "Shapes", "Place value", "Subtract"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'How many cubes long is the pencil?{vis(cubes_under("pencil", 4, s=52))}{fr("{B}")}', a="4 cubes",
             slide="How many cubes long is the pencil?"),
        dict(q=f'Is the arrow the length or the height? Circle.{vis(tall_arrow())}{choices(["length", "height"])}', a="height",
             slide="The arrow goes from the bottom to the top. Is it the length or the height?"),
        dict(q=f'Write the missing number.{vis(gap_ruler())}{fr("{B}")}', a="5", slide="A ruler: 0, 1, 2, 3, 4, ___, 6, 7, 8. Write the missing number."),
    ],
    intro=dict(
        vocab=[("centimeter", "a small unit of length: cm"), ("ruler", "a tool to measure length"), ("length", "how long it is (height: how tall)")],
        svg=hm("pencil", 8, n=10),
        rule="Line up the start with 0. Read the number at the end. That number is the length in cm.",
        stem="The start is lined up with 0. The end is lined up with ___. The length is ___ cm.",
    ),
    ido=[
        dict(prompt="Ali and Noor measure the same ribbon. Count their cubes. Why are the numbers different?", svg=two_units(),
             work=fr("Ali: {S} cubes. Noor: {S} cubes."),
             a="Ali: 8, Noor: 4. The cubes are not the same size.",
             notes="THINK ALOUD: “Same ribbon. Ali says 8, Noor says 4. Why?” Point to the cubes: “Noor's cubes are bigger.” SAY: “We need a unit that is the same for everyone: the centimeter.” Show a real ruler."),
        dict(wide=True, prompt="How long is the pencil?", svg=hm("pencil", 8, n=10, ask="len"), a="8 cm",
             notes="DO: Point to 0. SAY: “The start is lined up with 0.” Slide your finger along the pencil to the tip. SAY: “The end is lined up with 8. The length is 8 cm.” ASK: “Why 0, not 1?” (0 means no length yet.)"),
        dict(wide=True, prompt="How tall is the tower?", svg=vm("tower", 5, n=6, ask=True), a="5 cm",
             notes="DO: Stand the ruler up. SAY: “The bottom is lined up with 0.” Follow the red line from the top: 5. SAY: “The height is 5 cm.” Each cube here is 1 cm tall: count them to check."),
    ],
    wedo=[
        dict(prompt="How long is the crayon?", svg=hm("crayon", 6, n=7, ask="box", big=True), a="6 cm",
             notes="Partners: A points to 0, B points to the end. Say the stem together: “The length is 6 cm.”"),
        dict(prompt="How tall is the plant?", svg=vm("plant", 7, n=8, ask=True, big=True), a="7 cm",
             notes="ASK: “Where is the bottom? Is it lined up with 0?” Follow the red line from the top to the ruler: 7."),
        dict(wide=True, prompt="Draw a line 5 cm long. Start at 0.", svg=draw_on(10), a="A straight line from 0 to 5.",
             notes="Model with a real ruler: pencil on 0, draw along the edge, stop at 5. ASK: “Where do you stop?” Partners check each other's line."),
        dict(wide=True, prompt="The straw does not start at 0. How long is it?", svg=hm("straw", 9, start=2, n=12, ask="sub"), a="It starts at 2 and ends at 11. 11 − 2 = 9 cm.",
             notes="SAY: “It starts at 2, not 0.” Count the spaces with a finger: 1, 2 ... 9. Check: 11 − 2 = 9. ASK: “Why is it not 11?”"),
    ],
    youdo=[
        dict(stars=1, prompt="How long is the eraser?", svg=hm("eraser", 4, n=6, ask="box", big=True), a="4 cm"),
        dict(stars=1, prompt="How tall is the bottle?", svg=vm("bottle", 6, n=7, ask=True, big=True), a="6 cm"),
        dict(stars=1, wide=True, prompt="How long is the pencil?", svg=hm("pencil", 11, n=13, ask="len"), a="11 cm"),
        dict(stars=2, wide=True, prompt="Draw a line 7 cm long. Start at 0.", svg=draw_on(10), a="A straight line from 0 to 7."),
        dict(stars=2, prompt="Find the length of A and B.", svg=hset([("A", "glue", 3), ("B", "marker", 7)], n=8, ask=["A:", None, "cm", "|", "B:", None, "cm"]), a="A: 3 cm · B: 7 cm"),
        dict(stars=2, prompt="Kim says the crayon is 6 cm. Kim is wrong. Find the length.", svg=hm("crayon", 5, start=1, n=7, ask="box", big=True), a="No. It starts at 1, not 0. It is 5 cm."),
        dict(stars=3, wide=True, prompt="The stick does not start at 0. How long is it?", svg=hm("stick", 7, start=3, n=12, ask="sub"),
             a="It starts at 3 and ends at 10. 10 − 3 = 7 cm."),
        dict(stars=3, wide=True, prompt="Draw a line longer than 5 cm and shorter than 9 cm. Write its length.", svg=draw_on(10, ask="line"),
             a="6, 7 or 8 cm (a line from 0 to 6, 7 or 8)."),
    ],
    exit=[
        dict(wide=True, prompt="How long is the marker?", svg=hm("marker", 9, n=10, ppu=74, h=24, ask="len"), a="9 cm"),
        dict(wide=True, prompt="The line starts at 2. How long is it?", svg=hm("line", 6, start=2, n=10, ppu=74, h=24, ask="sub"), a="It starts at 2 and ends at 8. 8 − 2 = 6 cm."),
    ],
)
L["student_intro"] = "In this lesson we will measure length and height in centimeters with a ruler."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Y2 Spring Block 3 Step 1"
L["guide_url"] = "https://drive.google.com/file/d/18s8c-MEjOLiHekRUjp08pxMcp2-kxyV3/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We measure length and height in centimeters with a ruler: line up the start with 0 and read the number at the end: “The start is lined up with 0. The end is lined up with ___. The length is ___ cm.”</p>
<div class="dnm"><b>Do not miss:</b> always start from 0, not the edge of the ruler and not 1. When the start is not on 0, the end number is NOT the length: find the difference (11 − 2 = 9).</div>
<h4>Key model</h4><p>An object lined up on a cm ruler (0 to 15). Cubes first, to show why we need one equal unit.</p>
<h4>Note</h4><p>Sheet rulers are not true size. Measure real classroom objects with real rulers too.</p>
<h4>Avoid</h4><p>Meters (next lesson), millimeters and half centimeters.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, shapes, place value, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Measure with cubes (touching, no gaps).</li><li>Length or height.</li><li>Read the numbers 0 to 10 on a ruler.</li></ul>
<div class="dnm"><b>Gate:</b> if students leave gaps between cubes or start counting at 1, stay here: measure with cubes that touch, then meet the ruler (WR TA Pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>centimeter (cm)</b> = a small unit of length</li><li><b>ruler</b> = a tool to measure length</li><li><b>length</b> = how long it is (<b>height</b> = how tall)</li></ul>
<h4>Teacher words</h4><ul><li>“Line up the start with 0, not the edge of the ruler.”</li><li>“Where does the end line up? Read that number.”</li><li>“Is the start on 0? Do you agree?”</li></ul>
<h4>Routine</h4><p>Line it up, read it, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cubes of 2 sizes give 2 answers: we need one equal unit, the cm.</li><li>Line up the start with 0. Read the end. Say the stem.</li><li>Height: stand the ruler up, 0 at the bottom.</li></ol>
<h4>Watch for</h4><ul><li><b>Starts at the ruler's edge or at 1:</b> “Slide it so the start is on 0. Now read again.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A lines up a real object on 0. B reads the end and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Reads the end number when the start is not on 0:</b> “Count the spaces, or find the difference: end − start.”</li><li><b>Line does not start on 0 or bends:</b> “Pencil on 0. Draw along the edge.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep real rulers and cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: line up at 0, read the end, write the length. Leave the not-at-0 problems (★★★) until measuring from 0 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Marker from 0 to 9: 9 cm. Shows: lines up at 0 and reads the end.</li><li>Line from 2 to 8: 6 cm. Shows: finds the difference when the start is not on 0.</li></ul>
<h4>Show call</h4><p>Show a crayon lined up from 2 to 7. “Tiny says 7 cm. Do you agree? What must Tiny do first?” (Line the start up with 0: it is 5 cm.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The start is lined up with 0. The end is lined up with ___. The length is ___ cm.” “It does not start at 0, so I find the difference.”</p>
<h4>Support</h4><p>Real cm rulers, 1 cm cubes, classroom objects to measure (pencils, crayons, glue sticks).</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: make 10 (8 + 2 + 3); touch each side once; count the tens, then the ones; take 5 to make 10, then 2 more.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we measure a pencil with cubes.", steps=["Touch each cube once.", "Count: 1, 2, 3, 4.", "Write 4 cubes."],
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 4, "color": "yellow"}]}],
        point="Measure with equal units that touch, no gaps.", say="“How many cubes long is the pencil?”", ell="Frame: “The pencil is 4 cubes long.”",
        tier2="Lay real cubes along a real pencil.", watch="Counting gaps or overlaps. Response: “Cubes must touch. No gaps.”",
        stuck="Gate: if gaps appear, practice cubes that touch before the ruler."),
    _gd(intro="In this problem we choose length or height.", steps=["Look at the arrow.", "It goes from the bottom to the top.", "Bottom to top is height. Circle height."],
        tools=[{"k": "unitmeasure", "mode": "height"}],
        point="Length is how long; height is how tall.", say="“Does the arrow go across or up?”", ell="Gesture: hand flat across for length, hand up for height.",
        tier2="Hold a real bottle; run a finger up it: “height”.", watch="Circling length. Response: “The arrow goes up. Up is height.”"),
    _gd(intro="In this problem we find a missing number on a ruler.", steps=["Start at 0 at the bottom.", "Count up: 0, 1, 2, 3, 4.", "What comes after 4? Write 5."],
        tools=[{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5}],
        point="A ruler is a number line: it starts at 0 and counts on in 1s.", say="“Point to 0. Count on.”", ell="Choral count 0 to 10.",
        tier2="Count along a real ruler with a finger.", watch="Writing 6. Response: “Count up from 0 again, one mark each.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: centimeter, ruler and length.",
    point="Every centimeter is the same size, so everyone gets the same answer. Start at 0, because 0 means no length yet.",
    ell="Pre-teach 3 words: centimeter, ruler, length. Point to “cm” on the ruler: “cm is short for centimeters.”",
    student="“The start is lined up with 0. The end is lined up with ___. The length is ___ cm.” Rehearse: choral, partner, on your own.",
    tier2="Give each child a real ruler and a pencil. Line the pencil up on 0 before any writing.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem two children measure one ribbon with different cubes.",
        steps=["Count Ali's cubes: 8.", "Count Noor's cubes: 4.", "Compare the cubes: Noor's are bigger.", "Say: “The cubes are not the same size.”"],
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 8, "color": "red"}]}, RU(8, obj="ribbon")],
        point="Different units give different numbers, so we need one equal unit: the centimeter.", say="“Same ribbon. Why 8 and 4?”",
        student="“The cubes are not the same size.”", ell="Gesture big and small with hands.", tier2="Measure one real ribbon with small cubes, then big cubes.",
        watch="Saying one child is wrong. Response: “Both counted well. Their units are different.”"),
    _gd(intro="In this problem we measure a pencil with a ruler.",
        steps=["Line up the start with 0.", "Follow the pencil to the tip.", "Read the end: 8.", "Say: “The length is 8 cm.”"],
        tools=[RU(8)],
        point="Start at 0, read the end. The number at the end tells how many cm fit.", say="“The start is lined up with 0.”",
        student="“The end is lined up with 8. The length is 8 cm.”", ell="Point to 0, then 8, then say the stem.", tier2="Measure a real pencil on a real ruler.",
        watch="Starting at 1. Response: “0 means no length yet. Start at 0.”"),
    _gd(intro="In this problem we measure the height of a tower.",
        steps=["The bottom is lined up with 0.", "Follow the red line from the top.", "Read 5.", "Say: “The height is 5 cm.”"],
        tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "tower", "len": 5, "color": "orange"}]}, RU(5, obj="stick")],
        point="Height is measured from the bottom, at 0, to the top.", say="“Where is the bottom? Where is the top?”",
        student="“The height is 5 cm.”", ell="Hand up: “height, how tall.”", tier2="Build a 5 cube tower; stand a ruler next to it.",
        watch="Reading from the top down. Response: “0 is at the bottom. Read up.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we measure a crayon.", steps=["Check: the start is on 0.", "Read the end: 6.", "Write 6 cm."], tools=[RU(6, obj="crayon")],
        point="Line up at 0, read the end.", say="“Where does the end line up?”", student="“The length is 6 cm.”", ell="Partners say the stem together.",
        tier2="Measure a real crayon.", watch="Writing 7. Response: “Read the mark at the very end.”"),
    _gd(intro="In this problem we measure the height of a plant.", steps=["The pot is on the table, at 0.", "Follow the red line from the top.", "Read 7.", "Write 7 cm."],
        tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "plant", "len": 7, "color": "green"}]}],
        point="Height: from the bottom, at 0, to the top.", say="“Is the bottom lined up with 0?”", student="“The height is 7 cm.”", ell="Hand up: “tall, height.”",
        tier2="Measure a real cup standing up.", watch="Reading the pot top. Response: “Measure to the very top.”"),
    _gd(intro="In this problem we draw a line 5 cm long.", steps=["Put your pencil on 0.", "Draw along the ruler.", "Stop at 5."], tools=[RU(5, obj="ribbon")],
        point="Drawing a length: start at 0, stop at the number.", say="“Where do you start? Where do you stop?”", student="“I start at 0. I stop at 5.”",
        ell="Frame: “My line is 5 cm long.”", tier2="Hold the ruler still for them; they draw.", watch="Starting at 1 (a 4 cm line). Response: “Start on 0.”"),
    _gd(intro="In this problem the straw starts at 2, not 0.", steps=["Start: 2. End: 11.", "Count the spaces: 9.", "Or: 11 − 2 = 9.", "Write 9 cm."],
        tools=[RU(11, start=2, obj="stick"), {"k": "numberline", "from": 0, "to": 12, "jumps": [[2, 11, "9 cm"]]}],
        point="The end number is the length only when the start is on 0. Here we find the difference.", say="“It starts at 2. Count the spaces.”",
        student="“It does not start at 0, so I find the difference.”", ell="Frame: “It starts at 2. It ends at 11.”", tier2="Hop a finger across each space.",
        watch="Writing 11. Response: “It does not start at 0. Count the spaces.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we measure an eraser.", steps=["Check: the start is on 0.", "Read the end: 4.", "Write 4."], tools=[RU(4, obj="stick")],
        point="★ Line up at 0, read the end.", tell="“Check the start is on 0.”", ell="Frame: “The length is 4 cm.”", tier2="Measure a real eraser.",
        watch="Writing 5. Response: “Read the mark at the end.”"),
    _gd(intro="In this problem we measure the height of a bottle.", steps=["The bottom is on 0.", "Follow the red line from the top.", "Read 6. Write 6."],
        tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 6, "color": "blue"}]}],
        point="★ Height from 0 at the bottom.", tell="“0 is at the bottom. Read up.”", ell="Frame: “The height is 6 cm.”", tier2="Stand a ruler next to a real bottle.",
        watch="Writing 1 (reading down from the top). Response: “0 is at the bottom.”"),
    _gd(intro="In this problem we measure a long pencil.", steps=["The start is on 0.", "Follow to the tip.", "Read 11. Write 11."], tools=[RU(11)],
        point="★ Read a 2-digit end number.", tell="“Follow the red line down to the ruler.”", ell="Frame: “The length is 11 cm.”", tier2="Finger along the pencil to the red line.",
        watch="Writing 10 or 12. Response: “Which number is right under the red line?”"),
    _gd(intro="In this problem we draw a line 7 cm long.", steps=["Put your pencil on the dot at 0.", "Draw along the ruler.", "Stop at 7."], tools=[RU(7, obj="ribbon")],
        point="★★ Draw a given length.", tell="“Start on the dot. Stop at 7.”", ell="Frame: “My line is 7 cm long.”", tier2="Put a sticker on 7 as the stop sign.",
        watch="Stopping at 6 or 8. Response: “Look at the number under your line's end.”"),
    _gd(intro="In this problem we measure 2 objects on one ruler.", steps=["A starts at 0. Read the end: 3.", "B starts at 0. Read the end: 7.", "Write both lengths."],
        tools=[RU(3, obj="stick"), RU(7, obj="crayon")],
        point="★★ Measure more than one object.", tell="“Follow each red line to the ruler.”", ell="Frame: “A is 3 cm. B is 7 cm.”", tier2="Cover B while they measure A.",
        watch="Mixing up the red lines. Response: “Put a finger on A's end. Slide straight down.”"),
    _gd(intro="In this problem Kim says the crayon is 6 cm.", steps=["Where does it start? 1.", "Where does it end? 6.", "6 − 1 = 5.", "Write 5."],
        tools=[RU(6, start=1, obj="crayon"), {"k": "numberline", "from": 0, "to": 7, "jumps": [[1, 6, "5 cm"]]}],
        point="★★ Kim read the end, but the start is not on 0.", tell="“Look at the start first.”", ell="Frame: “Kim is wrong. The length is 5 cm.”", tier2="Count the spaces with a finger.",
        watch="Writing 6 like Kim. Response: “Is the start on 0? Count the spaces.”"),
    _gd(intro="In this problem the stick starts at 3.", steps=["Start: 3. End: 10.", "Count the spaces: 7.", "Or: 10 − 3 = 7.", "Write 7 cm."],
        tools=[RU(10, start=3, obj="stick"), {"k": "numberline", "from": 0, "to": 12, "jumps": [[3, 10, "7 cm"]]}],
        point="★★★ Find the difference when the start is not on 0.", tell="“It does not start at 0. Count the spaces.”", ell="Frame: “It starts at 3. It ends at 10.”",
        tier2="Hop a finger across each space.", watch="Writing 10. Response: “10 is where it ends, not how long it is.”", reveals="Understands length as spaces, not the end mark. Skip if overloaded."),
    _gd(intro="In this problem we draw a line longer than 5 cm and shorter than 9 cm.", steps=["Choose 6, 7 or 8.", "Start on 0.", "Draw and stop at your number.", "Write the length."],
        tools=[RU(7, obj="ribbon")],
        point="★★★ Reason about length: more than 5 and less than 9.", tell="“Pick a number between 5 and 9.”", ell="Frame: “My line is ___ cm long.”",
        tier2="Shade 6, 7 and 8 on the ruler first.", watch="Drawing 5 or 9 cm. Response: “Longer than 5 means not 5.”", reveals="Plans a length. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we measure a marker.", steps=["Check the start is on 0.", "Read the end: 9."], tools=[RU(9, obj="stick")],
        point="Line up at 0, read the end.", reveals="9 cm. Lines up at 0 and reads the end.", ell="Read the prompt aloud.", tier2="Allow a real ruler.",
        watch="Writing 10. Note it for tomorrow."),
    _gd(intro="In this problem the line starts at 2.", steps=["Start: 2. End: 8.", "8 − 2 = 6, or count the spaces."], tools=[RU(8, start=2, obj="ribbon"), {"k": "numberline", "from": 0, "to": 10, "jumps": [[2, 8, "6 cm"]]}],
        point="Find the difference when the start is not on 0.", reveals="6 cm. Students who write 8 need more not-at-0 practice.", ell="Read the prompt aloud.",
        tier2="Read aloud; allow counting the spaces.", watch="Writing 8. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)

CUBES = lambda n: {"k": "unitmeasure", "mode": "length", "items": [{"name": "object", "len": n, "color": "red"}], "unit": "cubes", "units": True}


def LEN(n, obj, start=0, h=False):
    if start:
        return SUP([f"Lay a real {obj} on a ruler from {start} to {start + n}.", f"Put 1 cm cube in each space under it: {n} cubes.", f"Slide it to 0: the end is now {n}."],
                   [f"Draw jumps of 1 from {start} to {start + n}.", f"Count the jumps: {n}. Or {start + n} − {start} = {n}."],
                   f"“Length is the spaces we cover, not the end number. It starts at {start}, so {start + n} − {start} = {n} cm.”",
                   [RU(start + n, start=start, obj="stick"), {"k": "numberline", "from": 0, "to": start + n + 1, "jumps": [[start, start + n, f"{n} cm"]]}])
    word = "height" if h else "length"
    return SUP([f"Stand (or lay) a real {obj} next to a ruler, the {'bottom' if h else 'start'} on 0.", f"Put 1 cm cubes along it: {n} cubes.", f"Read the {'top' if h else 'end'} on the ruler: {n}."],
               ["Put a finger on 0.", f"Hop along each cm space to the {'top' if h else 'end'}: {n} hops."],
               f"“Each cm is the same size. {n} cm fit, so the {word} is {n} cm.”", [RU(n, obj="stick"), CUBES(n)])


def DRAWL(n):
    return SUP(["Put a real ruler on the table, pencil on 0.", f"Lay {n} cm cubes along it from 0.", f"Draw along the cubes. Stop at {n}."],
               [f"Put a sticker on {n} as the stop sign.", f"Draw from the dot at 0 to the sticker."], f"“Start at 0 and stop at {n}, so the line covers {n} cm spaces.”", [RU(n, obj="ribbon")])


add_support(L, {
    "prereq": [
        SUP(["Lay real cubes along a pencil, touching, no gaps.", "Count the cubes: 4."], ["Tick each cube in the picture as you count."], "“Cubes must touch, so each one is 1 unit.”", [CUBES(4)]),
        SUP(["Hold a bottle. Run a finger from the bottom to the top: height.", "Run a finger across a table: length."], ["Point to the arrow: it goes up. Up is height."],
            "“Across is length. Up from the bottom is height.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 6, "color": "blue"}]}]),
        SUP(["Hold a real ruler upright, 0 at the bottom.", "Count up the marks: 0, 1, 2, 3, 4, 5."], ["Write the numbers on a strip: 0 to 8.", "Find the gap after 4: 5."],
            "“A ruler is a number line: it counts on in 1s from 0.”", [{"k": "numberline", "from": 0, "to": 8, "marks": [{"at": 5, "show": "?"}], "answer": 5}]),
    ],
    "ido": [SUP(["Measure one real ribbon with small cubes, then with big cubes.", "Count each: 8 small, 4 big."], ["Line up the 2 rows of cubes under the ribbon.", "Each big cube covers 2 small ones."],
                "“Bigger units give a smaller number. We need one equal unit for everyone: the cm.”",
                [{"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 8, "color": "red"}], "units": True}, RU(8, obj="ribbon")]),
            LEN(8, "pencil"), LEN(5, "tower of 5 cubes", h=True)],
    "wedo": [LEN(6, "crayon"), LEN(7, "plant pot", h=True), DRAWL(5), LEN(9, "straw", start=2)],
    "youdo": [LEN(4, "eraser"), LEN(6, "bottle", h=True), LEN(11, "pencil"), DRAWL(7),
              SUP(["Lay a glue stick and a marker on one ruler, both at 0.", "Read each end: 3 and 7."], ["Follow each red line down with a finger.", "Write the number under it."],
                  "“Both start at 0, so each end number is its length: A 3 cm, B 7 cm.”", [RU(3, obj="stick"), RU(7, obj="crayon")]),
              LEN(5, "crayon", start=1), LEN(7, "stick", start=3),
              SUP(["Shade 6, 7 and 8 on a ruler.", "Pick one. Draw from 0 to it."], ["Draw a number line 0 to 10.", "Ring the numbers after 5 and before 9: 6, 7, 8."],
                  "“Longer than 5 means not 5; shorter than 9 means not 9. So 6, 7 or 8 cm.”", [RU(7, obj="ribbon"), {"k": "numberline", "from": 0, "to": 10, "marks": [6, 7, 8]}])],
    "exit": [LEN(9, "marker"), LEN(6, "line", start=2)],
})
L["warm4_guides"] = [
    gd(intro="In this box we add 8 and 5.", steps=["8 needs 2 to make 10.", "Take 2 from 5: 3 left.", "10 + 3 = 13."], point="We make 10 first: 8 + 5 is the same as 10 + 3.",
       ell="Frame: “8 and 5 make 13.”", tier2="8 and 5 counters on 2 ten frames.", watch="Writing 12. Response: “Count on 5 from 8.”", tools=[{"k": "tenframe", "count": 8, "count2": 5}],
       support=SUP(["Put 8 counters on a ten frame and 5 on another.", "Move 2 to fill the first frame.", "10 and 3: 13."], ["Jump from 8: 2 to 10, then 3 to 13."], "“Make 10 first. 10 and 3 is 13.”",
                   [{"k": "numberline", "from": 5, "to": 15, "marks": [8, 13], "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}])),
    gd(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on one side.", "Count each side once.", "Write 6."], point="A side is a straight edge; we count each one once: 6.",
       ell="Frame: “The shape has 6 sides.”", tier2="Lay a straw on each side.", watch="Counting a side twice. Response: “Mark where you start.”",
       tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
       support=SUP(["Use a pattern block hexagon.", "Put a straw on each side.", "Count the straws: 6."], ["Number each side on the picture: 1 to 6."], "“Count each straight side once.”",
                   [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}])),
    gd(intro="In this box we write the number from tens and ones.", steps=["Count the rods in 10s: 50.", "Count on the cubes: 51 to 57.", "Write 57."],
       point="Each rod is 10 and each cube is 1, so 5 rods and 7 cubes is 57.", ell="Frame: “5 tens and 7 ones is 57.”", tier2="Build it with real rods and cubes.",
       watch="Writing 75 or 12. Response: “Count the tens in 10s first.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 57}],
       support=SUP(["Build 5 ten rods and 7 cubes.", "Count the rods: 10 to 50.", "Count on the cubes: 57."], ["Draw 5 lines and 7 dots.", "Count: 50, then on to 57."], "“5 tens is 50. 7 ones more is 57.”",
                   [{"k": "bundles", "tens": 5, "ones": 7}])),
    gd(intro="In this box we subtract 7 from 15.", steps=["Take 5 to get to 10.", "Take 2 more.", "8."], point="7 is 5 and 2, so we take 5 to reach 10, then 2 more: 15 − 7 = 8.",
       ell="Frame: “15 take away 7 is 8.”", tier2="15 counters on 2 ten frames; take away 7.", watch="Writing 22 (added). Response: “Take away.”",
       tools=[{"k": "numberline", "from": 5, "to": 15, "marks": [15, 8], "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}],
       support=SUP(["Put 15 counters on 2 ten frames: 10 and 5.", "Take the 5, then 2 from the full frame.", "8 left."], ["Jump back on a number line: 15 to 10, then 10 to 8."],
                   "“Take 5 to get to 10. Take 2 more. 8 is left.”", [{"k": "tenframe", "count": 10, "count2": 5}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Measuring with a ruler in centimetres is Grade 2 (2.MD.A.1); Grade 1 measures with non-standard units laid end to end (1.MD.A.2)."
