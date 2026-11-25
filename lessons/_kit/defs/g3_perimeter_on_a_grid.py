"""Grade 3 · Perimeter on a grid (3.MD.D.8).
Sources: WRM Year 4 Spring Block 2 (Length and perimeter) Step 3 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Pictures redrawn: rectangles and rectilinear shapes on a
square grid (each square 1 cm), side lengths and tally marks, a blank grid to draw on, a regular octagon.
CCSS test formats added (MD test Q10): a perimeter word problem (octagon, 8 equal sides of 4 cm) with a working grid,
3-option multiple choice, true or false with "Explain", and "draw a shape with a perimeter of ___ cm".
Every perimeter answer is computed from the drawn shape (per_of), so the answers match the pictures. Year build yb44."""
import math
import svg
from lessons import lines
from defs._yb19 import (frl, gd, N, attach, finish_warm, guide, big, fr, frs, pick, wq, Wm, calc, TF, choices, rect_parts)
from defs._yb18 import W, nc, INK, F

SHADE = "#bfe0f5"
RED = "#d62828"


# ---------------------------------------------------------------- shapes on a grid
def rect_cells(w, h, x=0, y=0):
    return {(x + c, y + r) for r in range(h) for c in range(w)}


def sides(cells):
    """the straight sides of the shape (merged unit edges): list of (x1, y1, x2, y2, out) with out the outside
    direction ('n', 's', 'w', 'e')."""
    e = {"n": {}, "s": {}, "w": {}, "e": {}}
    for (x, y) in cells:
        if (x, y - 1) not in cells: e["n"].setdefault(y, []).append(x)
        if (x, y + 1) not in cells: e["s"].setdefault(y + 1, []).append(x)
        if (x - 1, y) not in cells: e["w"].setdefault(x, []).append(y)
        if (x + 1, y) not in cells: e["e"].setdefault(x + 1, []).append(y)
    out = []
    for d, rows in e.items():
        for k, vs in rows.items():
            vs = sorted(vs)
            a = vs[0]
            for i in range(1, len(vs) + 1):
                if i == len(vs) or vs[i] != vs[i - 1] + 1:
                    b = vs[i - 1] + 1
                    out.append((a, k, b, k, d) if d in "ns" else (k, a, k, b, d))
                    if i < len(vs): a = vs[i]
    return out


def per_of(cells):
    return sum(abs(x2 - x1) + abs(y2 - y1) for x1, y1, x2, y2, _ in sides(cells))


def pgrid(cells=(), gw=None, gh=None, s=34, labels=False, ticks=False, unit="cm", write=True, margin=1, fs=22, fill=SHADE):
    """a square grid (each square 1 unit) with a shaded shape. labels: write each side length outside it;
    ticks: a red tally mark on every unit of the outline (count each side once)."""
    cells = set(cells)
    if cells:
        xs = [x for x, _ in cells]; ys = [y for _, y in cells]
        cells = {(x - min(xs) + margin, y - min(ys) + margin) for x, y in cells}
        gw = gw or max(xs) - min(xs) + 1 + 2 * margin
        gh = gh or max(ys) - min(ys) + 1 + 2 * margin
    pad = 44 if labels else 6
    X = lambda v: pad + v * s
    b = ""
    for (x, y) in cells:
        b += f'<rect x="{X(x)}" y="{X(y)}" width="{s}" height="{s}" fill="{fill}" data-cell="0"/>'
    for i in range(gw + 1):
        b += f'<line x1="{X(i)}" y1="{X(0)}" x2="{X(i)}" y2="{X(gh)}" stroke="#9aa5b1" stroke-width="1.3"/>'
    for j in range(gh + 1):
        b += f'<line x1="{X(0)}" y1="{X(j)}" x2="{X(gw)}" y2="{X(j)}" stroke="#9aa5b1" stroke-width="1.3"/>'
    for x1, y1, x2, y2, d in sides(cells):
        b += f'<line x1="{X(x1)}" y1="{X(y1)}" x2="{X(x2)}" y2="{X(y2)}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        n = abs(x2 - x1) + abs(y2 - y1)
        if ticks:
            for k in range(n):
                if d in "ns":
                    cx, cy = X(x1 + k + 0.5), X(y1)
                    b += f'<line x1="{cx}" y1="{cy - 7}" x2="{cx}" y2="{cy + 7}" stroke="{RED}" stroke-width="3"/>'
                else:
                    cx, cy = X(x1), X(y1 + k + 0.5)
                    b += f'<line x1="{cx - 7}" y1="{cy}" x2="{cx + 7}" y2="{cy}" stroke="{RED}" stroke-width="3"/>'
        if labels:
            mx, my = (X(x1) + X(x2)) / 2, (X(y1) + X(y2)) / 2
            off = {"n": (0, -10), "s": (0, fs + 6), "w": (-8, fs * .36), "e": (8, fs * .36)}[d]
            anc = {"w": "end", "e": "start"}.get(d, "middle")
            # labels sit on the grid's outer side when the side is inside the grid: a white backing keeps them clear
            t = f"{n} {unit}"
            tw = len(t) * fs * 0.55
            bx = mx + off[0] - (tw if anc == "end" else 0 if anc == "start" else tw / 2)
            b += (f'<rect x="{bx - 2:.1f}" y="{my + off[1] - fs * .9:.1f}" width="{tw + 4:.1f}" height="{fs * 1.1:.1f}" fill="white" data-cell="0"/>'
                  f'<text x="{mx + off[0]:.1f}" y="{my + off[1]:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="{anc}">{t}</text>')
    out = nc(svg._svg(2 * pad + gw * s, 2 * pad + gh * s, b))
    return W(out) if write else out


def plain_rect(w, h, s=30, unit="cm", fs=24):
    """a plain rectangle (no grid) with its side lengths."""
    lx, ty = 70, 40
    W_, H_ = w * s, h * s
    b = (f'<rect x="{lx}" y="{ty}" width="{W_}" height="{H_}" fill="{SHADE}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
         f'<text x="{lx + W_ / 2}" y="{ty - 10}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{w} {unit}</text>'
         f'<text x="{lx - 8}" y="{ty + H_ / 2 + fs * .36}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{h} {unit}</text>')
    return svg._svg(lx + W_ + 20, ty + H_ + 14, b)


def octagon(side="4 cm", r=90, fs=24):
    c = r + 50
    pts = [(c + r * math.cos(math.radians(22.5 + 45 * i)), c + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{SHADE}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
    (x1, y1), (x2, y2) = pts[1], pts[2]
    b += f'<text x="{(x1 + x2) / 2:.1f}" y="{(y1 + y2) / 2 + 34:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{side}</text>'
    return svg._svg(2 * c, 2 * c, b)


def labeled(*pics, gap=40, fs=28):
    """pictures side by side with a letter (A, B, C) above each."""
    import re
    x, b, hmax = 4, "", 0
    for i, p in enumerate(pics):
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        w, h = float(m.group(1)), float(m.group(2))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<text x="{x + w / 2}" y="{fs}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{"ABC"[i]}</text>'
        b += f'<g transform="translate({x},{fs + 8})">{inner}</g>'
        x += w + gap
        hmax = max(hmax, h)
    return nc(svg._svg(x - gap + 4, hmax + fs + 12, b))


# ---------------------------------------------------------------- shapes used in the lesson (perimeter computed)
L1 = rect_cells(1, 4) | rect_cells(2, 1, 1, 3)                       # an L: 3 wide, 4 tall
L2 = rect_cells(2, 4) | rect_cells(3, 2, 2, 2)                       # an L: 5 wide, 4 tall
L3 = rect_cells(4, 1) | rect_cells(1, 3, 0, 1) | rect_cells(4, 1, 0, 3)   # a C shape
L4 = rect_cells(3, 2) | rect_cells(1, 2, 0, 2)                       # an L: 3 wide, 4 tall
L5 = rect_cells(2, 3) | rect_cells(2, 1, 2, 2)                       # exit L: 4 wide, 3 tall
STEP = rect_cells(1, 1) | rect_cells(2, 1, 0, 1) | rect_cells(3, 1, 0, 2)  # a staircase
assert [per_of(s) for s in (L1, L2, L3, L4, L5, STEP)] == [14, 18, 22, 14, 14, 12], [per_of(s) for s in (L1, L2, L3, L4, L5, STEP)]

P = lambda: fr("Perimeter = {B} cm")
ADD4 = lambda: fr("{S} + {S} + {S} + {S}") + fr("= {B} cm")
GRID = lambda w, h: {"k": "grid", "cols": w, "rows": h}
RUL = lambda n: {"k": "ruler", "unit": "cm", "length": max(10, n + 2), "start": 0, "end": n}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c}

WARM4 = [
    calc("7 × 6 =", "42", "Multiplication", "fluency"),
    Wm(wq("Find the area. Count the squares.", pgrid(rect_cells(4, 2), margin=0, s=40, write=False), "{B} square units"), "8 square units",
       "Find the area. Count the squares. 4 squares in each row, 2 rows.", "Area", "last week"),
    Wm(wq("What fraction is shaded?", rect_parts([1, 1, 1, 1], shaded=(0, 1, 2), w=240, h=70), None) + frl("{a}", a=("{S}", "{S}")), "3/4",
       "What fraction is shaded? 3 of 4 equal parts.", "Fractions", "last month"),
    calc("356 + 128 =", "484", "Addition", "last term"),
]

L = dict(
    id="G3_Perimeter_on_a_grid", warm_h=30, check_h=46,
    tools=["grid", "ruler", "array", "numberline"],
    grade="Grade 3",
    title="Perimeter on a grid",
    ican="I can find the perimeter of a shape on a grid by adding all its sides.",
    ccss="3.MD.D.8",
    wrm="WRM Year 4 · Spring Block 2 · Step 3",
    prereq=[
        dict(q=wq("Each square is 1 cm. How long is the strip?", pgrid(rect_cells(5, 1), margin=0, s=40, write=False), "{B} cm"), a="5 cm",
             slide="Each square is 1 cm. How long is the strip? It is 5 squares long."),
        dict(q="Add the 4 numbers." + big("9 + 3 + 9 + 3") + fr("= {B}"), a="24", slide="9 + 3 + 9 + 3 = ___"),
        dict(q="Circle the meaning of perimeter." + choices(["the distance around", "the space inside"]), a="the distance around",
             slide="Perimeter means: the distance around, or the space inside?"),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around a shape"), ("side length", "how long one side is"),
               ("rectilinear shape", "a shape with only square corners")],
        svg=pgrid(rect_cells(6, 3), labels=True, ticks=True, write=False),
        rule="Each square is 1 cm. Count the squares along each side. Add all the sides. 6 + 3 + 6 + 3 = 18 cm.",
        stem="Perimeter = ___ cm + ___ cm + ___ cm + ___ cm = ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter of the rectangle.", svg=pgrid(rect_cells(9, 3), labels=True), work=ADD4(), a="9 + 3 + 9 + 3 = 24 cm",
             notes="Trace the outline with a finger. Read each side: 9 cm, 3 cm, 9 cm, 3 cm. Add every side, not just two: 24 cm."),
        dict(prompt="Each square is 1 cm. Find the perimeter.", svg=pgrid(rect_cells(4, 2), ticks=True), work=ADD4(), a="4 + 2 + 4 + 2 = 12 cm",
             notes="No labels. Count the squares along each side and mark it: 4, 2, 4, 2. Add: 12 cm."),
        dict(prompt="Each square is 1 cm. Find the perimeter of the shape.", svg=pgrid(L1, ticks=True, s=40), work=P(),
             a="1 + 3 + 2 + 1 + 3 + 4 = 14 cm",
             notes="This shape has 6 sides. Start at the top. Go around once. Mark each side as you count it. Add them all: 14 cm."),
    ],
    wedo=[
        dict(prompt="Each square is 1 cm. Find the perimeter.", svg=pgrid(rect_cells(5, 2)), work=P(), a="5 + 2 + 5 + 2 = 14 cm",
             notes="Partner A counts the top and bottom (5, 5). Partner B counts the sides (2, 2). Add: 14 cm."),
        dict(prompt="Tiny counts the squares around the edge. Tiny says the perimeter is 10 cm. Is Tiny right?",
             svg=pgrid(rect_cells(4, 3)), work=fr(pick("Yes", "No")) + P(), a="No. 4 + 3 + 4 + 3 = 14 cm.",
             notes="Tiny counted squares, not side lengths. The corner squares have 2 sides on the edge. Count the side lengths: 14 cm."),
        dict(prompt="Each square is 1 cm. Find the perimeter of the shape.", svg=pgrid(L4), work=P(), a=f"{per_of(L4)} cm",
             notes="6 sides: 3, 2, 2, 2, 1, 4. Mark each side. Add: 14 cm."),
    ],
    youdo=[
        dict(stars=1, prompt="Each square is 1 cm. Find the perimeter.", svg=pgrid(rect_cells(3, 3)), work=P(), a="3 + 3 + 3 + 3 = 12 cm"),
        dict(stars=1, prompt="Each square is 1 cm. Find the perimeter.", svg=pgrid(rect_cells(6, 2)), work=ADD4(), a="6 + 2 + 6 + 2 = 16 cm"),
        dict(stars=1, prompt="Find the perimeter of the rectangle.", svg=plain_rect(7, 4), work=ADD4(), a="7 + 4 + 7 + 4 = 22 cm"),
        dict(stars=2, prompt="True or false? The perimeter of this rectangle is 7 cm. Explain.", svg=plain_rect(5, 2),
             work=TF + fr("It is {B} cm."), a="False. 5 + 2 + 5 + 2 = 14 cm. 7 cm is only 2 sides."),
        dict(stars=2, prompt="Each square is 1 cm. Find the perimeter of the shape.", svg=pgrid(L2), work=P(), a=f"{per_of(L2)} cm"),
        dict(stars=2, prompt="Each square is 1 cm. Circle the perimeter of the shape.", svg=pgrid(L3), work=choices(["11 cm", "16 cm", "22 cm"]),
             a=f"{per_of(L3)} cm"),
        dict(stars=3, prompt="An octagon has 8 equal sides. Each side is 4 cm. What is the perimeter?", svg=octagon(),
             work=P(), a="4 + 4 + 4 + 4 + 4 + 4 + 4 + 4 = 32 cm (8 × 4 = 32)", multistep=True),
        dict(stars=3, prompt="Draw a shape with a perimeter of 12 cm. It is not a rectangle.", svg=pgrid(gw=9, gh=5, write=True),
             a="For example a staircase or an L shape with sides that add to 12 cm."),
    ],
    exit=[
        dict(wide=True, prompt="Each square is 1 cm. Find the perimeter.", svg=pgrid(rect_cells(4, 2)), work=P(), a="4 + 2 + 4 + 2 = 12 cm"),
        dict(wide=True, prompt="Each square is 1 cm. Find the perimeter of the shape.", svg=pgrid(L5), work=P(), a=f"{per_of(L5)} cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of a shape on a grid. We add the length of every side."
finish_warm(L, WARM4, "A multiplication chart for 7 × 6; counters on the area squares; fraction strips; base-10 blocks for the addition.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 3 · Perimeter on a grid"
L["guide_url"] = "https://drive.google.com/file/d/18A5SvNrvjNKKfBCBdRWngEf2QljqHhj-/view"
L["guide"] = guide(
    one="The perimeter is the distance all the way around a shape: we read each side from the grid and add every side: “Perimeter = ___ cm + ___ cm + ___ cm + ___ cm = ___ cm.”",
    dnm="add EVERY side, going around once. Count side lengths, not squares.",
    model="A shape on a 1 cm grid with a red tally mark on each unit of the outline as it is counted.",
    avoid="Counting the squares inside or along the edge. Adding only 1 length and 1 width. Multiplying (that is area). Leaving off cm.",
    strands=["multiplication (fluency)", "area (last week)", "fractions (last month)", "addition (last term)"],
    checks=["A line along 5 squares is 5 cm.", "9 + 3 + 9 + 3 = 24.", "Perimeter is the distance around."],
    gate="if a student cannot read a side length from the grid, stop: run the TA pre-teach (a labeled rectangle, then the same rectangle with no labels).",
    vocab=[("perimeter", "the distance all the way around a shape"), ("side length", "how long one side is"),
           ("rectilinear shape", "a shape with only square corners")],
    words=["“Trace all the way around.”", "“Each square is 1 cm. How long is this side?”", "“Mark each side as you count it.”",
           "“Are you counting squares or side lengths?”", "“Add every side. Write cm.”"],
    routine="Trace it, mark each side, say each length, add, write cm.",
    route=["Trace the 9 by 3 rectangle: “How far around?”", "Read the labels: 9 + 3 + 9 + 3 = 24 cm.",
           "Take the labels away: count squares along each side, mark each side.", "A shape with 6 sides: the same method, go around once."],
    ido_watch=["<b>Adds 9 + 3 = 12 only:</b> “How many sides? Add them all.”", "<b>Writes 24, not 24 cm:</b> “24 what? Write cm.”"],
    talk="Partner A says each side length, partner B marks it. Together add. Swap for the next shape.",
    wedo_watch=["<b>Counts squares along the edge (10):</b> “Count side lengths. A corner square has 2 sides on the edge.”",
                "<b>Misses a side on the L shape:</b> “Start at the dot. Mark each side, all the way back to the dot.”"],
    stuck="Give a small 3 by 2 rectangle first. Walk a finger around it and say each side, then return to the shape.",
    indep="Check every student's first ★ problem within 2 minutes. Colored pencils for tally marks, 1 cm grid paper on the tables.",
    skip="Protect: perimeter of a rectangle and an L shape by adding every side. Leave the ★★★ octagon and the draw-a-shape item until adding all sides is secure.",
    exits=["12 cm: adds all 4 sides of a rectangle, with the unit.", f"{per_of(L5)} cm: counts every side of a rectilinear shape."],
    show="Show Tiny's 4 by 3 rectangle: “Tiny says 10 cm. Do you agree?” Count the side lengths together: 14 cm.",
    stems="“Perimeter = ___ cm + ___ cm + ___ cm + ___ cm = ___ cm.” “The width is ___ cm and the length is ___ cm.” “I add all the sides, not just 2.”",
    support="1 cm grid paper, colored pencils for tally marks, string to lay around a shape, a number line for adding.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, side length, rectilinear shape.",
                      point="Perimeter is a length: how far it is all the way around. On a 1 cm grid each square side is 1 cm, so we count along each side and add.",
                      ell="Walk around the edge of a table: “perimeter”. Run a finger along one edge: “side length”. Point to the square corners: “rectilinear”. Students echo.",
                      student="“6 + 3 + 6 + 3 = 18. The perimeter is 18 cm.” Choral, partner, alone.",
                      tier2="Lay a string around the shape, then straighten it on a ruler: the perimeter is the string's length.")

STEPS_R = ["Trace the shape with a finger.", "Count the squares along each side.", "Mark each side.", "Add all 4 sides. Write cm."]
attach(L, {
    "prereq": [
        N("In this problem we read a length on a grid.", "Each square is 1 cm, so a line along 5 squares is 5 cm.", ["Put a finger at the start.", "Count the squares: 5.", "5 cm."],
          "Frame: “The line is ___ cm.”", "Count with a finger, square by square.", "Counting the lines (6). Response: “Count the squares, not the lines.”",
          stuck="Gate: if reading a length on the grid is not secure, run the TA pre-teach first.", tools=[GRID(5, 1), RUL(5)]),
        N("In this problem we add 4 numbers.", "Add in pairs: 9 + 9 = 18, 3 + 3 = 6, 18 + 6 = 24.", ["9 + 9 = 18.", "3 + 3 = 6.", "18 + 6 = 24."],
          "Frame: “The total is 24.”", "Use a number line.", "Adding only 9 + 3 = 12. Response: “Add all 4 numbers.”",
          tools=[{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 30], "jumps": [[0, 9, "+9"], [9, 12, "+3"], [12, 21, "+9"], [21, 24, "+3"]]}]),
        N("In this problem we choose the meaning of perimeter.", "Perimeter is the distance around; area is the space inside.", ["Read both choices.", "Trace around a book.", "Circle “the distance around”."],
          "Gesture: a finger around the edge for perimeter, a flat hand inside for area.", "Walk around a table edge.", "Circling “the space inside”. Response: “That is area. Perimeter goes around.”",
          tools=[GRID(4, 3)]),
    ],
    "ido": [
        N("In this problem we find the perimeter of a rectangle with labels.", "A rectangle has 4 sides. We add all of them: 9 + 3 + 9 + 3 = 24 cm.",
          ["Trace the outline.", "Read: 9 cm, 3 cm, 9 cm, 3 cm.", "Add: 9 + 9 = 18, 3 + 3 = 6.", "18 + 6 = 24 cm."],
          "Point to each side as you say its length. Frame: “Perimeter = 9 cm + 3 cm + 9 cm + 3 cm = 24 cm.”", "Give a string to lay around the shape.",
          "Adding only 9 + 3. Response: “How many sides? Add them all.”", say="“Add every side, not just 2.”", student="“The perimeter is 24 cm.”", tools=[GRID(11, 5)]),
        N("In this problem there are no labels.", "Each square is 1 cm, so each side is the number of squares along it: 4, 2, 4, 2.",
          ["Count the top: 4.", "Count the side: 2.", "The bottom is 4, the other side 2.", "4 + 2 + 4 + 2 = 12 cm."],
          "Frame: “The width is ___ cm and the length is ___ cm.”", "Make a red tally mark on each square side as you count.",
          "Counting the squares inside (8). Response: “That is area. Count along the edge.”", say="“Mark each side as you count.”", tools=[GRID(6, 4), RUL(4)]),
        N("In this problem the shape has 6 sides.", "Same method: every side is part of the distance around. Go around once and add: 14 cm.",
          ["Start at the top left corner.", "Go around: 1, 3, 2, 1, 3, 4.", "Mark each side.", "Add: 14 cm."],
          "Pre-teach “rectilinear”: only square corners.", "Number the sides 1 to 6 before adding.", "Missing the short side. Response: “Count the sides first: 6.”",
          student="“The perimeter is 14 cm because I added every side.”", tools=[GRID(5, 6)]),
    ],
    "wedo": [
        N("In this problem we find the perimeter of a 5 by 2 rectangle.", "Opposite sides are equal: 5, 2, 5, 2. 5 + 2 + 5 + 2 = 14 cm.",
          ["Count the top: 5.", "Count a side: 2.", "5 + 2 + 5 + 2 = 14 cm."], "Partner A top and bottom, B the sides.", "Tally marks.",
          "Writing 7 cm. Response: “That is 2 sides. Add the other 2.”", tools=[GRID(7, 4)]),
        N("In this problem Tiny counts squares.", "Tiny counted 10 squares on the edge. A corner square has 2 sides on the edge, so the side lengths make 14 cm.",
          ["Count the side lengths: 4, 3, 4, 3.", "4 + 3 + 4 + 3 = 14.", "Circle No. Write 14 cm."],
          "Thumbs up or down, then the frame: “No, because ___.”", "Mark the corner square: show its 2 edges.", "Agreeing with Tiny. Response: “Count side lengths, not squares.”",
          tools=[GRID(6, 5)]),
        N("In this problem we find the perimeter of an L shape.", "6 sides, each counted once: 14 cm.", ["Mark the start.", "Count each side, all the way round.", "Add: 14 cm."],
          "Frame: “There are ___ sides.”", "Number the sides.", "Counting a side twice. Response: “Mark each side once.”", tools=[GRID(5, 6)]),
    ],
    "youdo": [
        N("In this problem we find the perimeter of a square.", "All 4 sides are 3 cm: 3 + 3 + 3 + 3 = 12 cm.", STEPS_R,
          "Frame: “Perimeter = ___ cm.”", "Tally marks on each side.", "Writing 9 (squares inside). Response: “Go around, not inside.”",
          tell="“Count along the edge. Add all 4 sides.”", tools=[GRID(5, 5)]),
        N("In this problem we find the perimeter of a 6 by 2 rectangle.", "6 + 2 + 6 + 2 = 16 cm.", STEPS_R,
          "Frame: “The width is ___ cm and the length is ___ cm.”", "Tally marks.", "Writing 8 cm. Response: “Add the other 2 sides.”",
          tell="“Opposite sides are the same length.”", tools=[GRID(8, 4)]),
        N("In this problem there is no grid.", "The labels give 2 sides; the opposite sides are the same: 7 + 4 + 7 + 4 = 22 cm.",
          ["Read the 2 labels.", "Write the other 2 sides.", "Add: 7 + 4 + 7 + 4.", "22 cm."],
          "Frame: “7 cm + 4 cm + 7 cm + 4 cm = ___ cm.”", "Write a number on all 4 sides first.", "Writing 11 cm. Response: “A rectangle has 4 sides.”",
          tell="“Write all 4 side lengths first.”", tools=[GRID(9, 6), RUL(7)]),
        N("In this problem we check a claim and explain.", "7 cm is only 2 sides (5 + 2). All 4 sides: 14 cm. So it is false.",
          ["Write all 4 sides.", "5 + 2 + 5 + 2 = 14.", "Circle False.", "Write: “It is 14 cm.”"],
          "Frame: “It is false because the perimeter is ___ cm.”", "Point to each side and count it.", "Circling True. Response: “Is 7 all 4 sides?”",
          tell="“Work it out. Then decide.”", tools=[GRID(7, 4)]),
        N("In this problem we find the perimeter of a bigger L shape.", f"6 sides, each counted once: {per_of(L2)} cm.",
          ["Mark the start.", "Count each side and write it.", "Go back to the start.", "Add all 6."],
          "Frame: “There are 6 sides. Perimeter = ___ cm.”", "Number the sides 1 to 6.", "Missing a short side. Response: “Count the sides first.”",
          tell="“Count the sides first: how many?”", tools=[GRID(7, 6)]),
        N("In this problem we choose the perimeter.", f"The C shape has 8 sides. Adding all of them gives {per_of(L3)} cm.",
          ["Mark the start.", "Count each side and write it.", "Go all the way around: 8 sides.", "Add. Circle the answer."],
          "Read each choice aloud.", "Tally marks on every unit of the outline, then count the marks.", "Circling 11 (counts squares). Response: “Count the marks on the edge.”",
          tell="“Work it out first. Then circle.”", tools=[GRID(6, 6)]),
        N("In this problem we solve a word problem.", "8 equal sides of 4 cm: add 4 eight times, or 8 × 4 = 32 cm.",
          ["Read: 8 sides, each 4 cm.", "Draw 8 marks or count in 4s.", "4, 8, 12, 16, 20, 24, 28, 32.", "32 cm."],
          "Pre-teach “octagon” (8 sides) and “equal”. Frame: “The perimeter is ___ cm.”", "Count in 4s on a number line.",
          "Writing 12 (8 + 4). Response: “8 sides, each 4 cm. Add 4 eight times.”", tell="“How many sides? How long is each side?”",
          reveals="Uses perimeter in a word problem with no grid.", tools=[{"k": "numberline", "from": 0, "to": 32, "step": 4, "labels": "all"}]),
        N("In this problem we draw a shape that is not a rectangle.", "Any closed shape with square corners whose sides add to 12 cm, for example a staircase.",
          ["Draw along the grid lines.", "Make an L or a staircase.", "Count every side.", "Change it until the total is 12."],
          "Frame: “My shape has ___ sides. They add to 12 cm.”", "Show a 3 by 3 square, then cut a corner square out: still 12 cm.",
          "Drawing 12 squares inside. Response: “Count around, not inside.”", tell="“Use the grid lines. Check by adding.”",
          reveals="Reasons about perimeter. Skip if overloaded.", tools=[GRID(9, 5)]),
    ],
    "exit": [
        N("In this problem we find the perimeter of a rectangle.", "4 + 2 + 4 + 2 = 12 cm.", ["Count each side.", "Add all 4."], "Read the question aloud.", "Read aloud.",
          "Writing 8 (area). Note it; do not correct now.", reveals="Adds all 4 sides, with the unit."),
        N("In this problem we find the perimeter of an L shape.", f"6 sides: {per_of(L5)} cm.", ["Mark each side.", "Add all 6."], "Read the question aloud.", "Read aloud.",
          "Missing a side. Note it for tomorrow.", reveals="Counts every side of a rectilinear shape."),
    ],
})
