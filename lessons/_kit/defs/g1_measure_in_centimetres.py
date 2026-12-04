"""G1 · Measure length with cubes (was: Measure in centimetres; WRM Year 2 · Spring Block 3 · Step 1; CCSS 1.MD.A.2).
Sources: the WRM teaching slides, worksheet, answers, true or false, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step
measures with a centimetre ruler (Grade 2, 2.MD.A.1); every problem now measures with same-size cubes laid end to end,
no gaps and no overlaps, and the length is the number of cubes (Grade 1, 1.MD.A.2). Same problem types (length,
height, draw a length, two objects, an object that does not start at the first cube, a wrong claim), same objects and
numbers. Title "Measure in centimetres" -> "Measure length with cubes" (slug kept). All pictures are drawn in this
file (helpers below) from defs._cc_b2 objects."""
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
from defs._cc_b2 import thing, poly, F, INK, QRED

PPU = 50          # pixels per cube in every horizontal picture
BLUE = "#1f5fbf"
GREEN, GREY = "#7cc16b", "#ececec"


def _obj(kind, a, b, y, h, color=None):
    if kind == "line":
        return f'<line x1="{a:.1f}" y1="{y + h / 2:.1f}" x2="{b:.1f}" y2="{y + h / 2:.1f}" stroke="{BLUE}" stroke-width="7"/>'
    return thing(kind, a, b, y, h=h, color=color)


def _box(x, y, w=64, h=50):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'


def cube_row(x0, y, first, count, s, total=None):
    """a row of touching cubes, size s: cubes first .. first+count-1 green (under the object); with total, the
    other cubes of a row of `total` are drawn grey (not under the object)."""
    out = ""
    for i in (range(total) if total else range(first, first + count)):
        fill = GREEN if first <= i < first + count else GREY
        out += f'<rect x="{x0 + i * s:.1f}" y="{y:.1f}" width="{s}" height="{s}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>'
    return out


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


ROWS = {"len": ["It is", None, "cubes long."], "box": [None, "cubes"], "line": ["My line is", None, "cubes long."]}


def _with_row(body, Wd, Hh, ask, x0=26, big=False):
    """add the answer line under a picture; mark it as a picture students write in."""
    if not ask: return svg._svg(Wd, Hh, body)
    parts = ROWS[ask] if isinstance(ask, str) else ask
    _, w = ans_row(parts, 0, 0, big)
    r, w = ans_row(parts, max(x0, (Wd - w) / 2), Hh + 8, big)                  # centered under the picture
    return WR(svg._svg(max(Wd, x0 + w + 10), Hh + (100 if big else 64), body + r))


def hm(kind, length, start=0, n=None, ppu=PPU, h=28, guides=True, color=None, ask=None, big=False):
    """one object (or a drawn line) with cubes under it. start = 0: exactly `length` cubes, end to end under it.
    start > 0: a row of n cubes; the object lies over cubes start+1 .. start+length (green), the others grey."""
    n = n or (start + length + 2 if start else length)
    x0, oy = 26, 4
    ry = oy + h + 6
    a, b = x0 + start * ppu, x0 + (start + length) * ppu
    body = _obj(kind, a, b, oy, h, color)
    if guides:
        for x in (a, b):
            body += f'<line x1="{x:.1f}" y1="{oy + h / 2:.1f}" x2="{x:.1f}" y2="{ry}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
    body += cube_row(x0, ry, start, length, ppu, total=n if start else None)
    return _with_row(body, x0 + max(n, start + length) * ppu + 30, ry + ppu + 6, ask, big=big)


def hset(items, n, ppu=PPU, h=28, gap=12, ask=None):
    """objects A, B ... in rows, each with its own cubes under it, all starting at the same red line."""
    x0 = 56
    row = h + 6 + ppu + gap
    body = f'<line x1="{x0}" y1="6" x2="{x0}" y2="{8 + len(items) * row - gap}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
    for i, (lt, kind, ln) in enumerate(items):
        y = 8 + i * row
        body += f'<text x="8" y="{y + h * 0.8:.1f}" {F} font-size="28" font-weight="700">{lt}</text>'
        body += _obj(kind, x0, x0 + ln * ppu, y, h)
        body += cube_row(x0, y + h + 6, 0, ln, ppu)
    return _with_row(body, x0 + n * ppu + 30, 8 + len(items) * row, ask, x0=8)


def draw_on(n=10, ppu=PPU, ask=None):
    """an empty band above a row of n cubes, with a start dot over the first cube: students draw a line in it."""
    x0, band = 26, 58
    ry = band + 8
    body = (f'<rect x="{x0 - 14}" y="4" width="{n * ppu + 28}" height="{band}" rx="8" fill="white" stroke="#999" stroke-width="1.6" stroke-dasharray="7 5"/>'
            f'<line x1="{x0}" y1="{band / 2 + 4}" x2="{x0}" y2="{ry}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
            f'<circle cx="{x0}" cy="{band / 2 + 4}" r="7" fill="{BLUE}"/>')
    body += cube_row(x0, ry, 0, n, ppu)
    return WR(_with_row(body, x0 + n * ppu + 30, ry + ppu + 6, ask))


def vm(kind, length, n=None, ppu=30, ask=False, big=False):
    """an object standing on the table with a tower of `length` cubes beside it (the tower is the height)."""
    n = n or length + 1
    top = 22
    base = top + n * ppu                     # y of the table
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
    body += f'<line x1="{ox - 10}" y1="{base}" x2="{rx + ppu + 20}" y2="{base}" stroke="{INK}" stroke-width="3"/>'
    if kind != "tower":                      # a tower of cubes beside the object, as tall as it
        body += f'<line x1="{cx:.1f}" y1="{t:.1f}" x2="{rx + ppu}" y2="{t:.1f}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4"/>'
        for i in range(length):
            body += f'<rect x="{rx}" y="{base - (i + 1) * ppu}" width="{ppu}" height="{ppu}" fill="{GREEN}" stroke="{INK}" stroke-width="1.8"/>'
    W0 = rx + ppu + 26
    if not ask: return svg._svg(W0, base + 12, body)
    ax, ay = W0 + 8, (top + base) / 2 - 50
    if big:
        r, w = ans_row([None, "cubes"], ax, ay - 10, big=True)
        return WR(svg._svg(ax + w + 8, base + 12, body + r))
    body += f'<text x="{ax}" y="{ay + 20}" {F} font-size="30">It is</text>'
    r, w = ans_row([None, "cubes tall."], ax, ay + 40)
    return WR(svg._svg(ax + max(w, 190) + 8, base + 12, body + r))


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


def CU(n, obj="object", h=False, color="green"):
    """the cubes tool, pre-loaded: an object measured with n same-size cubes."""
    return {"k": "unitmeasure", "mode": "height" if h else "length", "items": [{"name": obj, "len": n, "color": color}], "unit": "cubes", "units": True}


def NLC(start, n):
    """count the cubes under an object that starts after the first cube: one jump of 1 per cube."""
    return {"k": "numberline", "from": 0, "to": start + n + 1, "labels": "all", "jumps": [[start + i, start + i + 1, ""] for i in range(n)]}



W4, WARM = w4([
    dict(q=big("8 + 5 ="), a="13", slide="8 + 5 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count the sides.{vis(poly(6, r=50))}{fr("{B} sides")}', a="6", slide="Count the sides of the hexagon. ___ sides",
         strand="Shapes", when="last week"),
    dict(q=f'Write the number.{vis(svg.base10(5, 7))}{fr("{B}")}', a="57", slide="5 tens and 7 ones. Write the number.",
         strand="Place value", when="last term"),
    dict(q=big("15 − 7 ="), a="8", slide="15 − 7 = ___", strand="Subtract", when="last month", calc=True),
])

L = dict(
    id="G1_Measure_in_centimetres", slug="g1-measure-in-centimetres", warm_h=30, check_h=46,
    tools=["unitmeasure", "cube", "numberline"],
    grade="Grade 1",
    title="Measure length with cubes",
    ican="I can measure length and height with cubes: same size, no gaps, no overlaps.",
    ccss="1.MD.A.2, 1.MD.A.1",
    wrm="WRM Year 2 · Spring Block 3 · Step 1",
    warm_domains=["Add facts", "Shapes", "Place value", "Subtract"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'How many cubes long is the pencil?{vis(cubes_under("pencil", 4, s=52))}{fr("{B}")}', a="4 cubes",
             slide="How many cubes long is the pencil?"),
        dict(q=f'Is the arrow the length or the height? Circle.{vis(tall_arrow())}{choices(["length", "height"])}', a="height",
             slide="The arrow goes from the bottom to the top. Is it the length or the height?"),
        dict(q=f'Write the missing number.{fr("1, 2, 3, 4, {B}, 6, 7")}', a="5", slide="1, 2, 3, 4, ___, 6, 7. Write the missing number."),
    ],
    intro=dict(
        vocab=[("unit", "a same-size thing we count to measure: a cube"), ("no gaps", "the cubes touch, end to end"), ("length", "how long it is (height: how tall)")],
        svg=hm("pencil", 8),
        rule="Line up the first cube with the start. The cubes touch: no gaps, no overlaps. Count the cubes.",
        stem="The ___ is ___ cubes long.",
    ),
    ido=[
        dict(prompt="Ali and Noor measure the same ribbon. Count their cubes. Why are the numbers different?", svg=two_units(),
             work=fr("Ali: {S} cubes. Noor: {S} cubes."),
             a="Ali: 8, Noor: 4. The cubes are not the same size.",
             notes="THINK ALOUD: “Same ribbon. Ali says 8, Noor says 4. Why?” Point to the cubes: “Noor's cubes are bigger.” SAY: “We need units that are all the same size.” Today we all use the same small cubes."),
        dict(wide=True, prompt="How many cubes long is the pencil?", svg=hm("pencil", 8, ask="len"), a="8 cubes",
             notes="DO: Point to the first cube: “It lines up with the start of the pencil.” Touch each cube once: “1, 2 ... 8.” SAY: “The cubes touch: no gaps, no overlaps. The pencil is 8 cubes long.” ASK: “Why must the cubes touch?”"),
        dict(wide=True, prompt="How tall is the tower? Count the cubes.", svg=vm("tower", 5, ask=True), a="5 cubes",
             notes="DO: Count from the table up: “1, 2, 3, 4, 5.” SAY: “The height is 5 cubes.” Each cube is one unit, all the same size."),
    ],
    wedo=[
        dict(prompt="How many cubes long is the crayon?", svg=hm("crayon", 6, ask="box", big=True), a="6 cubes",
             notes="Partners: A points to the first cube at the start, B counts each cube once. Say the stem together: “The crayon is 6 cubes long.”"),
        dict(prompt="How tall is the plant?", svg=vm("plant", 7, ask=True, big=True), a="7 cubes",
             notes="ASK: “Where does the tower start? On the table, like the pot.” Follow the red line from the top of the plant to the tower: 7 cubes."),
        dict(wide=True, prompt="Draw a line 5 cubes long. Start at the dot.", svg=draw_on(10), a="A straight line from the dot along 5 cubes.",
             notes="Model with real cubes: pencil on the dot, draw along the cubes, stop at the end of cube 5. ASK: “Where do you stop?” Partners check each other's line."),
        dict(wide=True, prompt="Tiny says the straw is 11 cubes long. Count only the cubes under the straw.", svg=hm("straw", 9, start=2, n=12, ask="box"), a="9 cubes. Tiny counted cubes that are not under the straw.",
             notes="SAY: “The straw starts over cube 3, not cube 1.” Count only the green cubes, from the start to the end of the straw: 1, 2 ... 9. ASK: “Why is it not 11?”"),
    ],
    youdo=[
        dict(stars=1, prompt="How many cubes long is the eraser?", svg=hm("eraser", 4, ask="box", big=True), a="4 cubes"),
        dict(stars=1, prompt="How tall is the bottle?", svg=vm("bottle", 6, ask=True, big=True), a="6 cubes"),
        dict(stars=1, wide=True, prompt="How many cubes long is the pencil?", svg=hm("pencil", 11, ask="len"), a="11 cubes"),
        dict(stars=2, wide=True, prompt="Draw a line 7 cubes long. Start at the dot.", svg=draw_on(10), a="A straight line from the dot along 7 cubes."),
        dict(stars=2, prompt="Find the length of A and B.", svg=hset([("A", "glue", 3), ("B", "marker", 7)], n=8, ask=["A:", None, "cubes", "|", "B:", None, "cubes"]), a="A: 3 cubes · B: 7 cubes"),
        dict(stars=2, prompt="Kim says the crayon is 6 cubes long. Kim is wrong. Find the length.", svg=hm("crayon", 5, start=1, n=7, ask="box", big=True), a="No. It starts over cube 2, not cube 1. It is 5 cubes long."),
        dict(stars=3, wide=True, prompt="The stick does not start at the first cube. How many cubes long is it?", svg=hm("stick", 7, start=3, n=12, ask="box"),
             a="7 cubes (only the cubes under the stick)."),
        dict(stars=3, wide=True, prompt="Draw a line longer than 5 cubes and shorter than 9 cubes. Write its length.", svg=draw_on(10, ask="line"),
             a="6, 7 or 8 cubes (a line from the dot along 6, 7 or 8 cubes)."),
    ],
    exit=[
        dict(wide=True, prompt="How many cubes long is the marker?", svg=hm("marker", 9, ppu=74, h=24, ask="len"), a="9 cubes"),
        dict(wide=True, prompt="The line starts over cube 3. How many cubes long is it?", svg=hm("line", 6, start=2, n=10, ppu=74, h=24, ask="box"), a="6 cubes (only the cubes under the line)."),
    ],
)
L["student_intro"] = "In this lesson we will measure length and height with cubes. The cubes are the same size and they touch."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Y2 Spring Block 3 Step 1 (adapted: same-size cubes, not a cm ruler)"
L["guide_url"] = "https://drive.google.com/file/d/18s8c-MEjOLiHekRUjp08pxMcp2-kxyV3/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We measure length and height with same-size cubes laid end to end, no gaps and no overlaps, and the number of cubes is the length: “The ___ is ___ cubes long.”</p>
<div class="dnm"><b>Do not miss:</b> line up the first cube with the start. Count only the cubes under the object: when it starts over cube 3, cubes 1 and 2 do not count.</div>
<h4>Key model</h4><p>An object with a row of touching cubes under it. Cubes of 2 sizes first, to show why the units must be the same size.</p>
<h4>Note</h4><p>Measure real classroom objects with real cubes too. Rulers and centimeters are Grade 2 (2.MD.A.1): not in this lesson.</p>
<h4>Avoid</h4><p>Rulers, centimeters and meters. Gaps or overlaps between cubes.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, shapes, place value, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Measure with cubes (touching, no gaps).</li><li>Length or height.</li><li>Count on in 1s: 1 to 7.</li></ul>
<div class="dnm"><b>Gate:</b> if students leave gaps between cubes or count a cube twice, stay here: measure real objects with cubes that touch (WR instructional assistant Pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>unit</b> = a same-size thing we count to measure (here: a cube)</li><li><b>no gaps</b> = the cubes touch, end to end</li><li><b>length</b> = how long it is (<b>height</b> = how tall)</li></ul>
<h4>Teacher words</h4><ul><li>“Line up the first cube with the start.”</li><li>“Do the cubes touch? Any gaps? Any overlaps?”</li><li>“Which cubes are under the object? Count only those.”</li></ul>
<h4>Routine</h4><p>Line it up, count it, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cubes of 2 sizes give 2 answers: the units must be the same size.</li><li>Line up the first cube with the start. Count each cube once. Say the stem.</li><li>Height: a tower of cubes from the table up.</li></ol>
<h4>Watch for</h4><ul><li><b>Gaps or overlaps:</b> “Push the cubes together. Each cube touches the next.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A lines up real cubes along a real object. B counts and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts every cube in the row when the object starts later:</b> “Count only the cubes under the straw.”</li><li><b>Line does not start at the dot or bends:</b> “Pencil on the dot. Draw along the cubes.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep real cubes and classroom objects on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: line up the first cube, count each cube once, write the length. Leave the not-at-the-first-cube problems (★★★) until counting from the start is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Marker: 9 cubes. Shows: counts each cube from the start.</li><li>Line over cubes 3 to 8: 6 cubes. Shows: counts only the cubes under the object.</li></ul>
<h4>Show call</h4><p>Show a crayon over cubes 2 to 6. “Tiny says 6 cubes. Do you agree? Which cubes are under the crayon?” (Only 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ is ___ cubes long.” “The cubes touch: no gaps, no overlaps.” “I count only the cubes under it.”</p>
<h4>Support</h4><p>Real cubes (all the same size), classroom objects to measure (pencils, crayons, glue sticks).</p>""",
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
        stuck="Gate: if gaps appear, practice cubes that touch before the lesson."),
    _gd(intro="In this problem we choose length or height.", steps=["Look at the arrow.", "It goes from the bottom to the top.", "Bottom to top is height. Circle height."],
        tools=[{"k": "unitmeasure", "mode": "height"}],
        point="Length is how long; height is how tall.", say="“Does the arrow go across or up?”", ell="Gesture: hand flat across for length, hand up for height.",
        tier2="Hold a real bottle; run a finger up it: “height”.", watch="Circling length. Response: “The arrow goes up. Up is height.”"),
    _gd(intro="In this problem we find a missing number.", steps=["Count on from 1: 1, 2, 3, 4.", "What comes after 4?", "Write 5."],
        tools=[{"k": "numbertrack", "from": 1, "to": 10, "hide": [5]}],
        point="Counting on in 1s: each number is 1 more. We count cubes the same way.", say="“Point to 1. Count on.”", ell="Choral count 1 to 10.",
        tier2="Count along a row of cubes with a finger.", watch="Writing 6. Response: “Count on from 1 again, one each.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: unit, no gaps and length.",
    point="When every cube is the same size and the cubes touch, everyone gets the same number. The number of cubes is the length.",
    ell="Pre-teach 3 words: unit, no gaps, length. Push 2 cubes together: “no gaps”.",
    student="“The pencil is ___ cubes long.” Rehearse: choral, partner, on your own.",
    tier2="Give each child 12 same-size cubes and a pencil. Line up the first cube with the start before any counting.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem two children measure one ribbon with different cubes.",
        steps=["Count Ali's cubes: 8.", "Count Noor's cubes: 4.", "Compare the cubes: Noor's are bigger.", "Say: “The cubes are not the same size.”"],
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 8, "color": "red"}]}, CU(8, "ribbon", color="red")],
        point="Different units give different numbers, so we measure with units that are all the same size.", say="“Same ribbon. Why 8 and 4?”",
        student="“The cubes are not the same size.”", ell="Gesture big and small with hands.", tier2="Measure one real ribbon with small cubes, then big cubes.",
        watch="Saying one child is wrong. Response: “Both counted well. Their units are different.”"),
    _gd(intro="In this problem we measure a pencil with cubes.",
        steps=["Line up the first cube with the start.", "The cubes touch: no gaps.", "Count each cube once: 8.", "Say: “The pencil is 8 cubes long.”"],
        tools=[CU(8, "pencil", color="yellow")],
        point="The number of same-size cubes from the start to the end is the length.", say="“The first cube lines up with the start.”",
        student="“The pencil is 8 cubes long.”", ell="Point to the start, then each cube, then say the stem.", tier2="Measure a real pencil with real cubes.",
        watch="Leaving a gap or counting a cube twice. Response: “Touch each cube once. Do they touch?”"),
    _gd(intro="In this problem we measure the height of a tower.",
        steps=["Start at the table.", "Count up: 1, 2, 3, 4, 5.", "Say: “The tower is 5 cubes tall.”"],
        tools=[CU(5, "tower", h=True, color="orange")],
        point="Height is measured from the bottom, on the table, to the top.", say="“Where is the bottom? Where is the top?”",
        student="“The tower is 5 cubes tall.”", ell="Hand up: “height, how tall.”", tier2="Build a 5 cube tower and count up.",
        watch="Counting from the top down and losing count. Response: “Start at the table. Count up.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we measure a crayon.", steps=["Check: the first cube lines up with the start.", "Count each cube: 6.", "Write 6."], tools=[CU(6, "crayon", color="red")],
        point="Line up the first cube, count each cube once.", say="“How many cubes from the start to the end?”", student="“The crayon is 6 cubes long.”", ell="Partners say the stem together.",
        tier2="Measure a real crayon with cubes.", watch="Writing 7. Response: “Touch each cube once.”"),
    _gd(intro="In this problem we measure the height of a plant.", steps=["The pot is on the table.", "Follow the red line from the top to the tower.", "Count the cubes: 7.", "Write 7."],
        tools=[CU(7, "plant", h=True)],
        point="Height: from the table to the top.", say="“Does the tower start on the table?”", student="“The plant is 7 cubes tall.”", ell="Hand up: “tall, height.”",
        tier2="Build a tower next to a real cup.", watch="Counting to the top of the pot only. Response: “Measure to the very top.”"),
    _gd(intro="In this problem we draw a line 5 cubes long.", steps=["Put your pencil on the dot.", "Draw along the cubes.", "Stop at the end of cube 5."], tools=[CU(5, "line", color="blue")],
        point="Drawing a length: start at the dot, stop after 5 cubes.", say="“Where do you start? Where do you stop?”", student="“I start at the dot. I stop after 5 cubes.”",
        ell="Frame: “My line is 5 cubes long.”", tier2="Lay 5 real cubes; draw along them.", watch="Stopping after 4 or 6 cubes. Response: “Count the cubes under your line.”"),
    _gd(intro="In this problem the straw starts over cube 3.", steps=["Find the start of the straw: over cube 3.", "Count only the green cubes under it.", "Write 9."],
        tools=[NLC(2, 9), CU(9, "straw")],
        point="The length is the cubes under the object only. Tiny counted 2 cubes that are not under the straw.", say="“Where does the straw start? Count from there.”",
        student="“I count only the cubes under the straw. It is 9 cubes long.”", ell="Frame: “It starts over cube ___. It is ___ cubes long.”", tier2="Cover the gray cubes with a card.",
        watch="Writing 11. Response: “Is cube 1 under the straw?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we measure an eraser.", steps=["Check: the first cube lines up with the start.", "Count: 4.", "Write 4."], tools=[CU(4, "eraser")],
        point="★ Line up the first cube, count each cube.", tell="“Check the first cube is at the start.”", ell="Frame: “The eraser is 4 cubes long.”", tier2="Measure a real eraser with cubes.",
        watch="Writing 5. Response: “Touch each cube once.”"),
    _gd(intro="In this problem we measure the height of a bottle.", steps=["The tower starts on the table.", "Follow the red line from the top.", "Count 6. Write 6."],
        tools=[CU(6, "bottle", h=True, color="blue")],
        point="★ Height from the table up.", tell="“Start at the table. Count up.”", ell="Frame: “The bottle is 6 cubes tall.”", tier2="Build a tower next to a real bottle.",
        watch="Counting from the top and missing a cube. Response: “Start at the table.”"),
    _gd(intro="In this problem we measure a long pencil.", steps=["The first cube is at the start.", "Count to the tip: 11.", "Write 11."], tools=[CU(11, "pencil", color="yellow")],
        point="★ Count past 10 carefully.", tell="“Touch each cube. Say the number.”", ell="Frame: “The pencil is 11 cubes long.”", tier2="Put a counter on each cube as you count.",
        watch="Writing 10 or 12. Response: “Count again, one touch each.”"),
    _gd(intro="In this problem we draw a line 7 cubes long.", steps=["Put your pencil on the dot.", "Draw along the cubes.", "Stop after cube 7."], tools=[CU(7, "line", color="blue")],
        point="★★ Draw a given length.", tell="“Start on the dot. Stop after 7 cubes.”", ell="Frame: “My line is 7 cubes long.”", tier2="Put a sticker on cube 7 as the stop sign.",
        watch="Stopping after 6 or 8 cubes. Response: “Count the cubes under your line.”"),
    _gd(intro="In this problem we measure 2 objects.", steps=["A: count its cubes: 3.", "B: count its cubes: 7.", "Write both lengths."],
        tools=[CU(3, "glue"), CU(7, "marker", color="red")],
        point="★★ Measure more than one object, each from its start.", tell="“Count each row on its own.”", ell="Frame: “A is 3 cubes long. B is 7 cubes long.”", tier2="Cover B while they measure A.",
        watch="Counting both rows together (10). Response: “One object at a time.”"),
    _gd(intro="In this problem Kim says the crayon is 6 cubes long.", steps=["Where does it start? Over cube 2.", "Count only the green cubes: 5.", "Kim counted cube 1 too.", "Write 5."],
        tools=[NLC(1, 5), CU(5, "crayon", color="red")],
        point="★★ Kim counted a cube that is not under the crayon.", tell="“Look at the start first.”", ell="Frame: “Kim is wrong. The crayon is 5 cubes long.”", tier2="Cover the gray cube with a finger.",
        watch="Writing 6 like Kim. Response: “Is cube 1 under the crayon?”"),
    _gd(intro="In this problem the stick starts over cube 4.", steps=["Find the start: over cube 4.", "Count only the green cubes: 7.", "Write 7."],
        tools=[NLC(3, 7), CU(7, "stick")],
        point="★★★ Count only the cubes under the object.", tell="“It does not start at the first cube. Count from where it starts.”", ell="Frame: “It starts over cube ___. It is ___ cubes long.”",
        tier2="Cover the gray cubes with cards.", watch="Writing 10 or 12. Response: “Which cubes are under the stick?”", reveals="Understands length as the units it covers. Skip if overloaded."),
    _gd(intro="In this problem we draw a line longer than 5 cubes and shorter than 9 cubes.", steps=["Choose 6, 7 or 8.", "Start on the dot.", "Draw and stop after your number of cubes.", "Write the length."],
        tools=[CU(7, "line", color="blue")],
        point="★★★ Reason about length: more than 5 and less than 9.", tell="“Pick a number between 5 and 9.”", ell="Frame: “My line is ___ cubes long.”",
        tier2="Shade cubes 6, 7 and 8 first.", watch="Drawing 5 or 9 cubes. Response: “Longer than 5 means not 5.”", reveals="Plans a length. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we measure a marker.", steps=["Check the first cube is at the start.", "Count: 9."], tools=[CU(9, "marker", color="red")],
        point="Line up the first cube, count each cube.", reveals="9 cubes. Counts each cube from the start.", ell="Read the prompt aloud.", tier2="Allow real cubes.",
        watch="Writing 10. Note it for tomorrow."),
    _gd(intro="In this problem the line starts over cube 3.", steps=["Find the start: over cube 3.", "Count only the green cubes: 6."], tools=[NLC(2, 6), CU(6, "line", color="blue")],
        point="Count only the cubes under the object.", reveals="6 cubes. Students who write 8 or 10 need more practice lining up with the start.", ell="Read the prompt aloud.",
        tier2="Read aloud; allow covering the gray cubes.", watch="Writing 8. Note it; do not correct during the exit ticket."),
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
        return SUP([f"Lay a real {obj} over a row of {start + n + 1} cubes, starting over cube {start + 1}.", f"Take away the cubes that are not under it.", f"Count the cubes left: {n}."],
                   [f"Shade the cubes under the {obj} only.", f"Count the shaded cubes: {n}."],
                   f"“Length is the cubes we cover, from the start to the end. The {obj} covers {n} cubes.”",
                   [NLC(start, n), CUBES(n)])
    word = "tall" if h else "long"
    return SUP([f"Stand (or lay) a real {obj} on the table.", f"Put same-size cubes {'in a tower next to it' if h else 'along it'}, touching, no gaps.", f"Count the cubes: {n}."],
               ["Put a finger on the first cube.", f"Touch each cube once to the {'top' if h else 'end'}: {n}."],
               f"“The cubes are the same size and they touch. {n} cubes fit, so it is {n} cubes {word}.”", [CU(n, obj, h=h), CUBES(n)])


def DRAWL(n):
    return SUP(["Lay a row of real cubes on the table.", f"Put the pencil at the start of the first cube.", f"Draw along the cubes. Stop after cube {n}."],
               [f"Put a sticker on cube {n} as the stop sign.", f"Draw from the dot to the sticker."], f"“Start at the dot and stop after {n} cubes, so the line is {n} cubes long.”", [CU(n, "line", color="blue")])


add_support(L, {
    "prereq": [
        SUP(["Lay real cubes along a pencil, touching, no gaps.", "Count the cubes: 4."], ["Tick each cube in the picture as you count."], "“Cubes must touch, so each one is 1 unit.”", [CUBES(4)]),
        SUP(["Hold a bottle. Run a finger from the bottom to the top: height.", "Run a finger across a table: length."], ["Point to the arrow: it goes up. Up is height."],
            "“Across is length. Up from the bottom is height.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 6, "color": "blue"}]}]),
        SUP(["Lay 7 cubes in a row.", "Touch and count: 1, 2, 3, 4, 5, 6, 7."], ["Write the numbers on a strip: 1 to 7.", "Find the gap after 4: 5."],
            "“We count on in 1s: each number is 1 more.”", [{"k": "numbertrack", "from": 1, "to": 10, "hide": [5]}]),
    ],
    "ido": [SUP(["Measure one real ribbon with small cubes, then with big cubes.", "Count each: 8 small, 4 big."], ["Line up the 2 rows of cubes under the ribbon.", "Each big cube covers 2 small ones."],
                "“Bigger units give a smaller number. We need units that are all the same size.”",
                [{"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 8, "color": "red"}], "units": True}, CU(8, "ribbon", color="red")]),
            LEN(8, "pencil"), LEN(5, "tower of 5 cubes", h=True)],
    "wedo": [LEN(6, "crayon"), LEN(7, "plant pot", h=True), DRAWL(5), LEN(9, "straw", start=2)],
    "youdo": [LEN(4, "eraser"), LEN(6, "bottle", h=True), LEN(11, "pencil"), DRAWL(7),
              SUP(["Lay a glue stick and a marker side by side, both starting at the same line.", "Put cubes under each and count: 3 and 7."], ["Count each row of cubes on its own.", "Write the number for each."],
                  "“Each object has its own cubes: A 3 cubes, B 7 cubes.”", [CU(3, "glue"), CU(7, "marker", color="red")]),
              LEN(5, "crayon", start=1), LEN(7, "stick", start=3),
              SUP(["Lay 10 cubes in a row. Shade cubes 6, 7 and 8.", "Pick one. Draw from the dot to it."], ["Draw a number line 0 to 10.", "Ring the numbers after 5 and before 9: 6, 7, 8."],
                  "“Longer than 5 means not 5; shorter than 9 means not 9. So 6, 7 or 8 cubes.”", [CU(7, "line", color="blue"), {"k": "numberline", "from": 0, "to": 10, "marks": [6, 7, 8]}])],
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

# Off-grade audit (27 Nov): restored and adapted (Tim: "as long as it does not add to our CCSS gaps"): same-size cubes
# instead of a cm ruler (1.MD.A.2), back on the Grade 1 calendar (qa/OFFGRADE_27nov.md, "Restored and adapted").


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "marks": [8, 13], "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 57}, {"k": "bundles", "tens": 5, "ones": 7}, {"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 5, "to": 15, "marks": [15, 8], "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}, {"k": "tenframe", "count": 10, "count2": 5}, {"k": "partwhole", "whole": 15, "parts": [7, "?"], "answer": 8}],
    ],
    "prereq": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 4, "color": "yellow"}]}, {"k": "ruler", "unit": "cm", "start": 0, "end": 4, "object": "pencil"}, {"k": "numrods", "rods": [4]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 6, "object": "bottle"}, {"k": "unitmeasure", "mode": "height"}, {"k": "numrods", "rods": [6]}],
        [{"k": "numberline", "from": 1, "to": 10, "marks": [5]}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [5]}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 8, "object": "ribbon"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 8, "color": "red"}]}, {"k": "numrods", "rods": [8]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 8, "color": "yellow"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 8, "object": "pencil"}, {"k": "numrods", "rods": [8]}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "tower", "len": 5, "color": "orange"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 5, "object": "tower"}, {"k": "numrods", "rods": [5]}],
    ],
    "wedo": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "crayon", "len": 6, "color": "red"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 6, "object": "crayon"}, {"k": "numrods", "rods": [6]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 7, "object": "plant"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "plant", "len": 7, "color": "green"}], "unit": "cubes", "units": True}, {"k": "numrods", "rods": [7]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "line", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 5, "object": "line"}, {"k": "numrods", "rods": [5]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "straw", "len": 9, "color": "green"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 9, "object": "straw"}, {"k": "numrods", "rods": [9]}],
    ],
    "youdo": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "eraser", "len": 4, "color": "green"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 4, "object": "eraser"}, {"k": "numrods", "rods": [4]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 6, "object": "bottle"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "numrods", "rods": [6]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 11, "color": "yellow"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 11, "object": "pencil"}, {"k": "cube", "towers": [11]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "line", "len": 7, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 7, "object": "line"}, {"k": "numrods", "rods": [7]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 3, "object": "glue"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "glue", "len": 3, "color": "green"}], "unit": "cubes", "units": True}, {"k": "numrods", "rods": [3]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "crayon", "len": 5, "color": "red"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 5, "object": "crayon"}, {"k": "numrods", "rods": [5]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "stick", "len": 7, "color": "green"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 7, "object": "stick"}, {"k": "numrods", "rods": [7]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 7, "object": "line"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "line", "len": 7, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "numrods", "rods": [7]}],
    ],
    "exit": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "marker", "len": 9, "color": "red"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "start": 0, "end": 9, "object": "marker"}, {"k": "numrods", "rods": [9]}],
        [{"k": "numberline", "from": 0, "to": 9, "labels": "all", "jumps": [[2, 3, ""], [3, 4, ""], [4, 5, ""], [5, 6, ""], [6, 7, ""], [7, 8, ""]]}, {"k": "ruler", "unit": "cm", "start": 0, "end": 6, "object": "line"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "line", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "marks": [8, 13], "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}),
        ({"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 7}),
        ({"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "marks": [15, 8], "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [4]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "object", "len": 4, "color": "red"}], "unit": "cubes", "units": True}),
        ({"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 6, "color": "blue"}]}, {"k": "unitmeasure", "mode": "height"}),
        ({"k": "numbertrack", "from": 1, "to": 10, "hide": [5]}, {"k": "numberline", "from": 1, "to": 10, "marks": [5]}),
    ],
    "ido": [
        ({"k": "cube", "towers": [8]}, {"k": "ruler", "unit": "cm", "start": 0, "end": 8, "object": "ribbon"}),
        ({"k": "cube", "towers": [8]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 8, "color": "green"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [5]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "tower of 5 cubes", "len": 5, "color": "green"}], "unit": "cubes", "units": True}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [6]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "crayon", "len": 6, "color": "green"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [7]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "plant pot", "len": 7, "color": "green"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [5]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "line", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [9]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "object", "len": 9, "color": "red"}], "unit": "cubes", "units": True}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [4]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "eraser", "len": 4, "color": "green"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [6]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 6, "color": "green"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [11]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 11, "color": "green"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [7]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "line", "len": 7, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [3]}, {"k": "cube", "towers": [7]}),
        ({"k": "cube", "towers": [5]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "object", "len": 5, "color": "red"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [7]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "object", "len": 7, "color": "red"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [7]}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 7, 8]}),
    ],
    "exit": [
        ({"k": "cube", "towers": [9]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "marker", "len": 9, "color": "green"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [6]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "object", "len": 6, "color": "red"}], "unit": "cubes", "units": True}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 8, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[56, 57, 58], answer=57, correct_when='Shows 57 (the number cards): 57', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 57}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 7 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 5, 'to': 15, 'marks': [15, 8], 'jumps': [[15, 10, '−5'], [10, 8, '−2']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes long on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cubes', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 4, 'color': 'yellow'}]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['length', 'height'], answer='height', correct_when='Points to or taps height: height', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 6, 'object': 'bottle'}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 1, 'to': 10, 'marks': [5]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Ali: ___ cubes.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Noor: ___ cubes.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 8 and 4 (or holds up the cards): Ali: 8, Noor: 4. The cubes are not the same size.', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 8, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes long on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 cubes', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 8, 'color': 'yellow'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 cubes', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'tower', 'len': 5, 'color': 'orange'}], 'unit': 'cubes', 'units': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes long on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cubes', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'crayon', 'len': 6, 'color': 'red'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 cubes', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 7, 'object': 'plant'}),
        dict(mode='build', prompt='Use cubes to show a line 5 cubes long.', correct_when='Builds it: A straight line from the dot along 5 cubes.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'line', 'len': 5, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 cubes. Tiny counted cubes that are not under the straw.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'straw', 'len': 9, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes long on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cubes', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'eraser', 'len': 4, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cubes', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 6, 'object': 'bottle'}),
        dict(mode='hold_up', card='number', prompt='Show how many cubes long with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11 cubes', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 11, 'color': 'yellow'}], 'unit': 'cubes', 'units': True}),
        dict(mode='build', prompt='Use cubes to show a line 7 cubes long.', correct_when='Builds it: A straight line from the dot along 7 cubes.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'line', 'len': 7, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A: ___ cubes.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'B: ___ cubes.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 3 and 7 (or holds up the cards): A: 3 cubes · B: 7 cubes', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 3, 'object': 'glue'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): No. It starts over cube 2, not cube 1. It is 5 cubes long.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'crayon', 'len': 5, 'color': 'red'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes long on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 cubes (only the cubes under the stick).', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'stick', 'len': 7, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ or ... cubes.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '7 or ___ cubes.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 6, 7 or 8 cubes (a line from the dot along 6, 7 or 8 cubes). (or holds up the cards): 6, 7 or 8 cubes (a ...', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 7, 'object': 'line'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes long on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 cubes', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'marker', 'len': 9, 'color': 'red'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes long on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cubes (only the cubes under the line).', tool={'k': 'numberline', 'from': 0, 'to': 9, 'labels': 'all', 'jumps': [[2, 3, ''], [3, 4, ''], [4, 5, ''], [5, 6, ''], [6, 7, ''], [7, 8, '']]}),
    ],
})
