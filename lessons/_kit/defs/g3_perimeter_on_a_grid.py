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
    tick marks: a red tally mark on every unit of the outline (count each side once)."""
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
    calc("3 × 7 =", "21", "Multiplication", "fluency"),
    calc("500 dh − 150 dh =", "350 dh", "Money", "last year"),
    Wm(wq("What fraction is shaded?", rect_parts([1, 1, 1, 1], shaded=(0, 1, 2), w=240, h=70), None) + frl("{a}", a=("{S}", "{S}")), "3/4",
       "What fraction is shaded?", "Fractions", "last month"),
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
             slide="Each square is 1 cm. How long is the strip?"),
        dict(q="<p>Add the 4 numbers.</p>" + big("8 + 2 + 8 + 2") + fr("= {B}"), a="20", slide="8 + 2 + 8 + 2 = ___"),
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
        dict(prompt="Badr counts the squares around the edge. Badr says the perimeter is 10 cm. Is Badr right?",
             svg=pgrid(rect_cells(4, 3)), work=fr(pick("Yes", "No")) + P(), a="No. 4 + 3 + 4 + 3 = 14 cm.",
             notes="Badr counted squares, not side lengths. The corner squares have 2 sides on the edge. Count the side lengths: 14 cm."),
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
        dict(wide=True, prompt="Each square is 1 cm. Find the perimeter.", svg=pgrid(rect_cells(7, 2)), work=P(), a="7 + 2 + 7 + 2 = 18 cm"),
        dict(wide=True, prompt="Each square is 1 cm. Find the perimeter of the shape.", svg=pgrid(L5), work=P(), a=f"{per_of(L5)} cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of a shape on a grid. We add the length of every side."
finish_warm(L, WARM4, "A multiplication chart for 3 × 7; coins and notes for the money; fraction strips; base-10 blocks for the addition.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 3 · Perimeter on a grid"
L["guide_url"] = "https://drive.google.com/file/d/18A5SvNrvjNKKfBCBdRWngEf2QljqHhj-/view"
L["guide"] = guide(
    one="The perimeter is the distance all the way around a shape: we read each side from the grid and add every side: “Perimeter = ___ cm + ___ cm + ___ cm + ___ cm = ___ cm.”",
    dnm="add EVERY side, going around once. Count side lengths, not squares.",
    model="A shape on a 1 cm grid with a red tally mark on each unit of the outline as it is counted.",
    avoid="Counting the squares inside or along the edge. Adding only 1 length and 1 width. Multiplying (that is area). Leaving off cm.",
    strands=["multiplication (fluency)", "money (last year)", "fractions (last month)", "addition (last term)"],
    checks=["A line along 5 squares is 5 cm.", "8 + 2 + 8 + 2 = 20.", "Perimeter is the distance around."],
    gate="if a student cannot read a side length from the grid, stop: run the instructional assistant pre-teach (a labeled rectangle, then the same rectangle with no labels).",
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
    exits=["18 cm: adds all 4 sides of a rectangle, with the unit.", f"{per_of(L5)} cm: counts every side of a rectilinear shape."],
    show="Show Badr's 4 by 3 rectangle: “Badr says 10 cm. Do you agree?” Count the side lengths together: 14 cm.",
    stems="“Perimeter = ___ cm + ___ cm + ___ cm + ___ cm = ___ cm.” “The width is ___ cm and the length is ___ cm.” “I add all the sides, not just 2.”",
    support="1 cm grid paper, colored pencils for tally marks, string to lay around a shape, a number line for adding.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, side length, rectilinear shape.",
                      point="Perimeter is a length: how far it is all the way around. On a 1 cm grid each square side is 1 cm, so we count along each side and add.",
                      ell="Walk around the edge of a table: “perimeter”. Run a finger along one edge: “side length”. Point to the square corners: “rectilinear”. Students echo.",
                      student="“6 + 3 + 6 + 3 = 18. The perimeter is 18 cm.” Choral, partner, alone.",
                      tier2="Lay a string around the shape, then straighten it on a ruler: the perimeter is the string's length.")


NLA = lambda to, jumps, step=1: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "ends" if step == 1 else "all",
                                 "jumps": [[a, b, f"+{b - a}"] for a, b in jumps]}
SP = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
STEPS_R = ["Trace the shape with a finger.", "Count the squares along each side.", "Mark each side.", "Add all 4 sides. Write cm."]
attach(L, {
    "prereq": [
        N("In this problem we read a length on a grid.", "Each square is 1 cm, so a line along 5 squares is 5 cm.", ["Put a finger at the start.", "Count the squares: 5.", "5 cm."],
          "Frame: “The line is ___ cm.”", "Count with a finger, square by square.", "Counting the lines (6). Response: “Count the squares, not the lines.”",
          stuck="Gate: if reading a length on the grid is not secure, run the instructional assistant pre-teach first.", tools=[GRID(5, 1), RUL(5)],
          support=SP(["Line up 5 cubes of 1 cm along the strip.", "Count the cubes: 5.", "Check with a ruler from 0: 5 cm."],
                     ["Draw the strip.", "Write 1, 2, 3, 4, 5 in the squares.", "The last number is the length: 5 cm."],
                     "“Each square is 1 cm long, so 5 squares in a line are 5 cm.”", "Start with a strip of 2 squares.", [RUL(5), GRID(5, 1)])),
        N("In this problem we add 4 numbers.", "Add in pairs: 8 + 8 = 16, 2 + 2 = 4, 16 + 4 = 20.", ["8 + 8 = 16.", "2 + 2 = 4.", "16 + 4 = 20."],
          "Frame: “The total is 20.”", "Use a number line.", "Adding only 8 + 2 = 10. Response: “Add all 4 numbers.”",
          tools=[NLA(20, [(0, 8), (8, 10), (10, 18), (18, 20)])],
          support=SP(["Make 8, 2, 8 and 2 with cubes.", "Put the two 8s together: 16.", "Put the two 2s together: 4.", "Join them: 20."],
                     ["Draw a number line from 0 to 20.", "Jump 8, 2, 8, 2.", "Land on 20."],
                     "“We add every number once. Doubles help: 8 + 8 and 2 + 2.”", "Start with 2 + 1 + 2 + 1.", [NLA(20, [(0, 8), (8, 10), (10, 18), (18, 20)])])),
        N("In this problem we choose the meaning of perimeter.", "Perimeter is the distance around; area is the space inside.", ["Read both choices.", "Trace around a book.", "Circle “the distance around”."],
          "Gesture: a finger around the edge for perimeter, a flat hand inside for area.", "Walk around a table edge.", "Circling “the space inside”. Response: “That is area. Perimeter goes around.”",
          tools=[GRID(4, 3)],
          support=SP(["Lay a string all the way around a book.", "Straighten the string: that length is the perimeter.", "Put a hand flat on the book: that is the space inside."],
                     ["Draw a rectangle.", "Trace around the edge in red: perimeter.", "Color inside in blue: the space inside."],
                     "“Perimeter is a length. We walk around the edge.”", "Walk around the edge of a rug with the class.", [GRID(4, 3)])),
    ],
    "ido": [
        N("In this problem we find the perimeter of a rectangle with labels.", "A rectangle has 4 sides. We add all of them: 9 + 3 + 9 + 3 = 24 cm.",
          ["Trace the outline.", "Read: 9 cm, 3 cm, 9 cm, 3 cm.", "Add: 9 + 9 = 18, 3 + 3 = 6.", "18 + 6 = 24 cm."],
          "Point to each side as you say its length. Frame: “Perimeter = 9 cm + 3 cm + 9 cm + 3 cm = 24 cm.”", "Give a string to lay around the shape.",
          "Adding only 9 + 3. Response: “How many sides? Add them all.”", say="“Add every side, not just 2.”", student="“The perimeter is 24 cm.”",
          tools=[GRID(11, 5), NLA(24, [(0, 9), (9, 12), (12, 21), (21, 24)])],
          support=SP(["Make the rectangle with straws: 2 of 9 cm and 2 of 3 cm.", "Put the 4 straws end to end in a line.", "Measure the line: 24 cm."],
                     ["Write the length on each of the 4 sides.", "Check off each side as you add it.", "9 + 3 + 9 + 3 = 24 cm."],
                     "“The perimeter is all 4 sides put in one line: 24 cm.”", "Partner A says each side, partner B checks it.",
                     [NLA(24, [(0, 9), (9, 12), (12, 21), (21, 24)]), GRID(11, 5)])),
        N("In this problem there are no labels.", "Each square is 1 cm, so each side is the number of squares along it: 4, 2, 4, 2.",
          ["Count the top: 4.", "Count the side: 2.", "The bottom is 4, the other side 2.", "4 + 2 + 4 + 2 = 12 cm."],
          "Frame: “The width is ___ cm and the length is ___ cm.”", "Make a red tally mark on each square side as you count.",
          "Counting the squares inside (8). Response: “That is area. Count along the edge.”", say="“Mark each side as you count.”", tools=[GRID(6, 4), RUL(4)],
          support=SP(["Build a 4 by 2 rectangle with square tiles.", "Put a 1 cm cube on each edge of the outline.", "Count the cubes: 12."],
                     ["Draw a red tally on each square side of the edge.", "Count the tallies: 4, 2, 4, 2.", "Add: 12 cm."],
                     "“We count the edges of the squares, not the squares.”", "Compare: 8 squares inside, 12 cm around.", [GRID(6, 4), RUL(4)])),
        N("In this problem the shape has 6 sides.", "Same method: every side is part of the distance around. Go around once and add: 14 cm.",
          ["Start at the top left corner.", "Go around: 1, 3, 2, 1, 3, 4.", "Mark each side.", "Add: 14 cm."],
          "Pre-teach “rectilinear”: only square corners.", "Number the sides 1 to 6 before adding.", "Missing the short side. Response: “Count the sides first: 6.”",
          student="“The perimeter is 14 cm because I added every side.”", tools=[GRID(5, 6), NLA(14, [(0, 1), (1, 4), (4, 6), (6, 7), (7, 10), (10, 14)])],
          support=SP(["Build the L with 6 square tiles.", "Put a counter at the top left corner.", "Walk the counter around the edge, counting each 1 cm: 14."],
                     ["Number the 6 sides.", "Write each length: 1, 3, 2, 1, 3, 4.", "Add them: 14 cm."],
                     "“The L has 6 sides. The perimeter adds all 6, once each.”", "Start with a 3 by 1 rectangle, then add squares.",
                     [GRID(5, 6), NLA(14, [(0, 1), (1, 4), (4, 6), (6, 7), (7, 10), (10, 14)])])),
    ],
    "wedo": [
        N("In this problem we find the perimeter of a 5 by 2 rectangle.", "Opposite sides are equal: 5, 2, 5, 2. 5 + 2 + 5 + 2 = 14 cm.",
          ["Count the top: 5.", "Count a side: 2.", "5 + 2 + 5 + 2 = 14 cm."], "Partner A top and bottom, B the sides.", "Tally marks.",
          "Writing 7 cm. Response: “That is 2 sides. Add the other 2.”", tools=[GRID(7, 4), NLA(14, [(0, 5), (5, 7), (7, 12), (12, 14)])],
          support=SP(["Build a 5 by 2 rectangle with tiles.", "Lay 1 cm cubes along all 4 edges.", "Count the cubes: 14."],
                     ["Tally each side: 5, 2, 5, 2.", "Add the 5s: 10. Add the 2s: 4.", "10 + 4 = 14 cm."],
                     "“Opposite sides of a rectangle are the same length.”", "Partners: one counts top and bottom, one counts the sides.",
                     [GRID(7, 4), NLA(14, [(0, 5), (5, 7), (7, 12), (12, 14)])])),
        N("In this problem Badr counts squares.", "Badr counted 10 squares on the edge. A corner square has 2 sides on the edge, so the side lengths make 14 cm.",
          ["Count the side lengths: 4, 3, 4, 3.", "4 + 3 + 4 + 3 = 14.", "Circle No. Write 14 cm."],
          "Thumbs up or down, then the frame: “No, because ___.”", "Mark the corner square: show its 2 edges.", "Agreeing with Badr. Response: “Count side lengths, not squares.”",
          tools=[GRID(6, 5)],
          support=SP(["Build a 4 by 3 rectangle with tiles.", "Point to a corner tile: it has 2 edges on the outside.", "Count every outside edge: 14."],
                     ["Draw the 4 by 3 rectangle.", "Tally each edge, 2 tallies on each corner square.", "Count the tallies: 14, not 10."],
                     "“The perimeter counts edges. A corner square has 2 edges outside, so we count it twice.”",
                     "Try a 2 by 2 square: 4 squares, but 8 cm around.", [GRID(6, 5)])),
        N("In this problem we find the perimeter of an L shape.", "6 sides, each counted once: 14 cm.", ["Mark the start.", "Count each side, all the way around.", "Add: 14 cm."],
          "Frame: “There are ___ sides.”", "Number the sides.", "Counting a side twice. Response: “Mark each side once.”",
          tools=[GRID(5, 6), NLA(14, [(0, 3), (3, 5), (5, 7), (7, 9), (9, 10), (10, 14)])],
          support=SP(["Build the L with 8 square tiles.", "Put a counter on a corner as the start.", "Move it around the edge, counting each 1 cm: 14."],
                     ["Number the 6 sides.", "Write each length: 3, 2, 2, 2, 1, 4.", "Add: 14 cm."],
                     "“We stop when we are back at the start, so we count each side once.”", "Color each side a different color.",
                     [GRID(5, 6), NLA(14, [(0, 3), (3, 5), (5, 7), (7, 9), (9, 10), (10, 14)])])),
    ],
    "youdo": [
        N("In this problem we find the perimeter of a square.", "All 4 sides are 3 cm: 3 + 3 + 3 + 3 = 12 cm.", STEPS_R,
          "Frame: “Perimeter = ___ cm.”", "Tally marks on each side.", "Writing 9 (squares inside). Response: “Go around, not inside.”",
          tell="“Count along the edge. Add all 4 sides.”", tools=[GRID(5, 5), NLA(12, [(0, 3), (3, 6), (6, 9), (9, 12)])],
          support=SP(["Build a 3 by 3 square with tiles.", "Lay 1 cm cubes along the edges.", "Count the cubes: 12."],
                     ["Tally each side: 3, 3, 3, 3.", "Count in 3s: 3, 6, 9, 12.", "12 cm."],
                     "“A square has 4 equal sides, so we add 3 four times.”", "Compare: 9 squares inside, 12 cm around.",
                     [GRID(5, 5), NLA(12, [(0, 3), (3, 6), (6, 9), (9, 12)])])),
        N("In this problem we find the perimeter of a 6 by 2 rectangle.", "6 + 2 + 6 + 2 = 16 cm.", STEPS_R,
          "Frame: “The width is ___ cm and the length is ___ cm.”", "Tally marks.", "Writing 8 cm. Response: “Add the other 2 sides.”",
          tell="“Opposite sides are the same length.”", tools=[GRID(8, 4), NLA(16, [(0, 6), (6, 8), (8, 14), (14, 16)])],
          support=SP(["Make the rectangle with straws: 2 of 6 cm, 2 of 2 cm.", "Lay the 4 straws end to end.", "Measure: 16 cm."],
                     ["Write 6 and 2 on the sides you see.", "Write 6 and 2 on the opposite sides.", "6 + 6 + 2 + 2 = 16 cm."],
                     "“The perimeter uses all 4 sides: 2 long sides and 2 short sides.”", "Do a 3 by 2 rectangle first.",
                     [GRID(8, 4), NLA(16, [(0, 6), (6, 8), (8, 14), (14, 16)])])),
        N("In this problem there is no grid.", "The labels give 2 sides; the opposite sides are the same: 7 + 4 + 7 + 4 = 22 cm.",
          ["Read the 2 labels.", "Write the other 2 sides.", "Add: 7 + 4 + 7 + 4.", "22 cm."],
          "Frame: “7 cm + 4 cm + 7 cm + 4 cm = ___ cm.”", "Write a number on all 4 sides first.", "Writing 11 cm. Response: “A rectangle has 4 sides.”",
          tell="“Write all 4 side lengths first.”", tools=[RUL(7), NLA(22, [(0, 7), (7, 11), (11, 18), (18, 22)])],
          support=SP(["Cut 2 strips of 7 cm and 2 strips of 4 cm.", "Make the rectangle with them.", "Lay them end to end and measure: 22 cm."],
                     ["Write 7 cm and 4 cm on the 2 sides with no label.", "Add the 7s: 14. Add the 4s: 8.", "14 + 8 = 22 cm."],
                     "“Opposite sides of a rectangle are equal, so we know all 4 sides.”", "Draw it on 1 cm grid paper to check.",
                     [NLA(22, [(0, 7), (7, 11), (11, 18), (18, 22)]), GRID(9, 6)])),
        N("In this problem we check a claim and explain.", "7 cm is only 2 sides (5 + 2). All 4 sides: 14 cm. So it is false.",
          ["Write all 4 sides.", "5 + 2 + 5 + 2 = 14.", "Circle False.", "Write: “It is 14 cm.”"],
          "Frame: “It is false because the perimeter is ___ cm.”", "Point to each side and count it.", "Circling True. Response: “Is 7 all 4 sides?”",
          tell="“Work it out. Then decide.”", tools=[GRID(7, 4), NLA(14, [(0, 5), (5, 7), (7, 12), (12, 14)])],
          support=SP(["Make the rectangle with straws: 5, 2, 5, 2.", "Lay 2 straws end to end: 7 cm.", "Add the other 2 straws: 14 cm."],
                     ["Write a length on every side.", "Ring the 2 sides that make 7.", "Add the other 2: 14 cm."],
                     "“7 cm is only half the way around. The perimeter goes all the way around.”", "Walk a finger around and stop halfway: 7.",
                     [NLA(14, [(0, 5), (5, 7), (7, 12), (12, 14)]), GRID(7, 4)])),
        N("In this problem we find the perimeter of a bigger L shape.", f"6 sides, each counted once: {per_of(L2)} cm.",
          ["Mark the start.", "Count each side and write it.", "Go back to the start.", "Add all 6."],
          "Frame: “There are 6 sides. Perimeter = ___ cm.”", "Number the sides 1 to 6.", "Missing a short side. Response: “Count the sides first.”",
          tell="“Count the sides first: how many?”", tools=[GRID(7, 6), NLA(18, [(0, 2), (2, 4), (4, 7), (7, 9), (9, 14), (14, 18)])],
          support=SP(["Build the L with 14 square tiles.", "Put a counter on the top left corner.", "Walk it around the edge, counting each 1 cm: 18."],
                     ["Number the 6 sides.", "Write each length: 2, 2, 3, 2, 5, 4.", "Add: 18 cm."],
                     "“Every side is part of the way around, so we add all 6.”", "Color the long sides first, then the short ones.",
                     [GRID(7, 6), NLA(18, [(0, 2), (2, 4), (4, 7), (7, 9), (9, 14), (14, 18)])])),
        N("In this problem we choose the perimeter.", f"The C shape has 8 sides. Adding all of them gives {per_of(L3)} cm.",
          ["Mark the start.", "Count each side and write it.", "Go all the way around: 8 sides.", "Add. Circle the answer."],
          "Read each choice aloud.", "Tally marks on every unit of the outline, then count the marks.", "Circling 11 (counts squares). Response: “Count the marks on the edge.”",
          tell="“Work it out first. Then circle.”", tools=[GRID(6, 6), NLA(22, [(0, 4), (4, 5), (5, 8), (8, 10), (10, 13), (13, 14), (14, 18), (18, 22)])],
          support=SP(["Build the C with 10 square tiles.", "Lay 1 cm cubes along every outside edge, inside the gap too.", "Count the cubes: 22."],
                     ["Number the 8 sides.", "Write each length: 4, 1, 3, 2, 3, 1, 4, 4.", "Add: 22 cm."],
                     "“The edges inside the gap are part of the perimeter too.”", "Compare with a 4 by 4 square: 16 cm. The gap adds 6 cm.",
                     [GRID(6, 6), NLA(22, [(0, 4), (4, 5), (5, 8), (8, 10), (10, 13), (13, 14), (14, 18), (18, 22)])])),
        N("In this problem we solve a word problem.", "8 equal sides of 4 cm: add 4 eight times, or 8 × 4 = 32 cm.",
          ["Read: 8 sides, each 4 cm.", "Draw 8 marks or count in 4s.", "4, 8, 12, 16, 20, 24, 28, 32.", "32 cm."],
          "Pre-teach “octagon” (8 sides) and “equal”. Frame: “The perimeter is ___ cm.”", "Count in 4s on a number line.",
          "Writing 12 (8 + 4). Response: “8 sides, each 4 cm. Add 4 eight times.”", tell="“How many sides? How long is each side?”",
          reveals="Uses perimeter in a word problem with no grid.",
          tools=[{"k": "numberline", "from": 0, "to": 32, "step": 4, "labels": "all", "jumps": [[4 * i, 4 * i + 4, "+4"] for i in range(8)]},
                 {"k": "shapes2d", "shape": "octagon", "show": ["sides"]}],
          support=SP(["Lay 8 straws of 4 cm in an octagon.", "Put the 8 straws end to end in a line.", "Count in 4s along the line: 32 cm."],
                     ["Draw an octagon and write 4 on each of the 8 sides.", "Count in 4s around it: 4, 8, ... 32.", "32 cm."],
                     "“8 equal sides of 4 cm is 8 groups of 4: 8 × 4 = 32.”", "Start with a square: 4 sides of 4 cm is 16 cm.",
                     [{"k": "numberline", "from": 0, "to": 32, "step": 4, "labels": "all", "jumps": [[4 * i, 4 * i + 4, "+4"] for i in range(8)]},
                      {"k": "equalgroups", "groups": 8, "each": 4, "total": 32, "item": "cm"}])),
        N("In this problem we draw a shape that is not a rectangle.", "Any closed shape with square corners whose sides add to 12 cm, for example a staircase.",
          ["Draw along the grid lines.", "Make an L or a staircase.", "Count every side.", "Change it until the total is 12."],
          "Frame: “My shape has ___ sides. They add to 12 cm.”", "Show a 3 by 3 square, then cut a corner square out: still 12 cm.",
          "Drawing 12 squares inside. Response: “Count around, not inside.”", tell="“Use the grid lines. Check by adding.”",
          reveals="Reasons about perimeter. Skip if overloaded.", tools=[GRID(9, 5)],
          support=SP(["Build a 3 by 3 square with 9 tiles: 12 cm around.", "Take away 1 corner tile.", "Count the edges again: still 12 cm."],
                     ["Draw a 3 by 3 square on the grid.", "Cut off a corner square: an L.", "Tally the edges: 2, 1, 1, 2, 3, 3 = 12 cm."],
                     "“Taking a corner square away moves 2 edges in, so the perimeter stays 12 cm.”", "Try a staircase: 1, 2, 3 squares in rows.",
                     [GRID(9, 5)])),
    ],
    "exit": [
        N("In this problem we find the perimeter of a rectangle.", "7 + 2 + 7 + 2 = 18 cm.", ["Count each side.", "Add all 4."], "Read the question aloud.", "Read aloud.",
          "Writing 14 (area). Note it; do not correct now.", reveals="Adds all 4 sides, with the unit.", tools=[GRID(9, 4), NLA(18, [(0, 7), (7, 9), (9, 16), (16, 18)])],
          support=SP(["Build a 7 by 2 rectangle with tiles.", "Lay 1 cm cubes along all 4 edges.", "Count the cubes: 18."],
                     ["Tally each side: 7, 2, 7, 2.", "7 + 7 = 14, 2 + 2 = 4.", "14 + 4 = 18 cm."],
                     "“Add all 4 sides: 2 long and 2 short.”", "After the exit ticket, check with a string.", [GRID(9, 4)])),
        N("In this problem we find the perimeter of an L shape.", f"6 sides: {per_of(L5)} cm.", ["Mark each side.", "Add all 6."], "Read the question aloud.", "Read aloud.",
          "Missing a side. Note it for tomorrow.", reveals="Counts every side of a rectilinear shape.", tools=[GRID(6, 5), NLA(14, [(0, 2), (2, 4), (4, 6), (6, 7), (7, 11), (11, 14)])],
          support=SP(["Build the L with 8 square tiles.", "Walk a counter around the edge from a corner.", "Count each 1 cm: 14."],
                     ["Number the 6 sides.", "Write each length: 2, 2, 2, 1, 4, 3.", "Add: 14 cm."],
                     "“Each side counts once. We stop back at the start.”", "Color each side as it is counted.", [GRID(6, 5)])),
    ],
})

from lessons import _gd
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 3 × 7.", point="3 × 7 is 3 groups of 7, or 7 groups of 3: 21.",
        steps=["Find column 3 on the multiplication chart.", "Read down to row 7: 21."], ell="Frame: “3 times 7 is 21.”",
        tier2="Count in 3s on fingers: 3, 6, 9, 12, 15, 18, 21.", watch="Writing 24 or 18. Response: “Count in 3s seven times.”",
        tools=[{"k": "multchart", "col": 3, "row": 7, "hit": [7, 3]}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}],
        support=dict(concrete=["Make 7 rows of 3 counters.", "Count the rows in 3s: 3, 6, 9, 12, 15, 18, 21."],
                     visual=["Draw 7 rows of 3 dots.", "Ring 5 rows: 15. Add 2 more rows: 21."],
                     say="“5 threes are 15. 2 more threes make 21.”", ideas="Start from 3 × 5 = 15.",
                     tools=[{"k": "array", "rows": 7, "cols": 3, "split": 2, "showTotal": True}])),
    _gd(intro="In this box we take away money in dirhams.", point="500 dh take away 150 dh: take away 100 dh, then 50 dh: 350 dh.",
        steps=["Start at 500 dh.", "Take away 100 dh: 400 dh.", "Take away 50 dh: 350 dh."], ell="Frame: “500 dh − 150 dh = 350 dh.”",
        tier2="Give 5 notes of QR 1. Each note is 100 dh. Exchange one note for two 50 dh coins.",
        watch="Writing 450 dh (took away only 100 dh) or 300 dh. Response: “Take away 100 dh, then 50 dh.”",
        tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1], "price": "150 dh", "grade": 3}],
        support=dict(concrete=["Put out 5 notes of QR 1. Each note is 100 dh.", "Take away 1 note: 400 dh.", "Exchange 1 note for two 50 dh coins. Take away 1 coin: 350 dh."],
                     visual=["Draw a number line from 300 to 500.", "Jump back 100, then 50.", "Land on 350."],
                     say="“We exchange QR 1 for 100 dirhams so we can take away 50 dirhams.”", ideas="First do 500 − 100.",
                     tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1], "price": "150 dh", "grade": 3},
                            {"k": "numberline", "from": 300, "to": 500, "step": 50, "jumps": [[500, 400, "−100"], [400, 350, "−50"]]}])),
    _gd(intro="In this box we name the shaded fraction.", point="The bar has 4 equal parts and 3 are shaded: 3 quarters.",
        steps=["Count all the equal parts: 4. Write 4 at the bottom.", "Count the shaded parts: 3. Write 3 at the top."],
        ell="Frame: “3 of the 4 equal parts are shaded.”", tier2="Give a fraction strip of quarters; color 3 parts.",
        watch="Writing 3 over 1 (shaded over not shaded). Response: “The bottom number is all the equal parts.”",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}],
        support=dict(concrete=["Fold a paper strip into 4 equal parts.", "Color 3 parts.", "Say: 3 quarters."],
                     visual=["Draw a bar with 4 equal parts.", "Shade 3.", "Write 3 over 4."],
                     say="“The denominator tells how many equal parts make the whole. The numerator tells how many we shaded.”",
                     ideas="First show 1 quarter shaded, then 2, then 3.", tools=[{"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}])),
    _gd(intro="In this box we add 356 + 128 with the column method.", point="Line up the places. 6 + 8 = 14: exchange 10 ones for 1 ten.",
        steps=["Add the ones: 6 + 8 = 14. Exchange 10 ones.", "Add the tens: 5 + 2 + 1 = 8.", "Add the hundreds: 3 + 1 = 4.", "Write 484."],
        ell="Frame: “The total is 484.”", tier2="Use place value counters on a chart and exchange 10 ones.",
        watch="Writing 474 (the exchanged ten is not added). Response: “Add the ten you exchanged: 5 + 2 + 1.”",
        tools=[{"k": "column", "op": "+", "a": 356, "b": 128}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 356}],
        support=dict(concrete=["Make 356 and 128 with place value counters.", "Put the ones together: 14. Exchange 10 ones for 1 ten.", "Count: 4 hundreds, 8 tens, 4 ones."],
                     visual=["Draw a place value chart.", "Draw dots for each number.", "Ring 10 ones and move them to the tens.", "Read 484."],
                     say="“Each place holds only 9, so 10 ones become 1 ten.”", ideas="First add 56 + 28.",
                     tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 356}, {"k": "column", "op": "+", "a": 356, "b": 128}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [7]}, {"k": "multchart", "col": 3, "row": 7, "hit": [7, 3]}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1], "price": "150 dh", "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "dh"}, "pairs": [[5, "?"]], "answers": [500]}, {"k": "barmodel", "mode": "partwhole", "whole": 500, "parts": [150, "?"], "answer": 350}],
        [{"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?"}]}],
        [{"k": "base10", "a": 356, "b": 128, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 356, "b": 128}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 356}],
    ],
    "prereq": [
        [{"k": "perimeter", "sides": [5, 1, 5, 1], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 1}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 1], [0, 1]]], "show": ["area", "perimeter"]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 8, "+8"], [8, 10, "+2"], [10, 18, "+8"], [18, 20, "+2"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 2, 8, 2], "answer": 20}],
        [{"k": "perimeter", "sides": [4, 3, 4, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
    "ido": [
        [{"k": "perimeter", "sides": [11, 5, 11, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 11, "rows": 5}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 9, "+9"], [9, 12, "+3"], [12, 21, "+9"], [21, 24, "+3"]]}],
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "perimeter", "sides": [5, 6, 5, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 6}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [5, 0], [5, 6], [0, 6]]], "show": ["area", "perimeter"]}],
    ],
    "wedo": [
        [{"k": "perimeter", "sides": [7, 4, 7, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 4}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "perimeter", "sides": [5, 6, 5, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 6}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [5, 0], [5, 6], [0, 6]]], "show": ["area", "perimeter"]}],
    ],
    "youdo": [
        [{"k": "perimeter", "sides": [5, 5, 5, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 5}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "perimeter", "sides": [8, 4, 8, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 8, "rows": 4}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7}, {"k": "numberline", "from": 0, "to": 22, "step": 1, "labels": "ends", "jumps": [[0, 7, "+7"], [7, 11, "+4"], [11, 18, "+7"], [18, 22, "+4"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 7, 4], "answer": 22}],
        [{"k": "perimeter", "sides": [7, 4, 7, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 4}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 6}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 6], [0, 6]]], "show": ["area", "perimeter"]}],
        [{"k": "perimeter", "sides": [6, 6, 6, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 6}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 6], [0, 6]]], "show": ["area", "perimeter"]}],
        [{"k": "numberline", "from": 0, "to": 32, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"], [28, 32, "+4"]]}, {"k": "barmodel", "mode": "group", "total": 32, "groups": 8, "each": 4}, {"k": "countingstick", "step": 4}],
        [{"k": "perimeter", "sides": [9, 5, 9, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 9, "rows": 5}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 5], [0, 5]]], "show": ["area", "perimeter"]}],
    ],
    "exit": [
        [{"k": "perimeter", "sides": [9, 4, 9, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 9, "rows": 4}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 5], [0, 5]]], "show": ["area", "perimeter"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1], "price": "150 dh", "grade": 3}, {"k": "numberline", "from": 300, "to": 500, "step": 50, "jumps": [[500, 400, "−100"], [400, 350, "−50"]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 356}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 356}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5}, {"k": "grid", "cols": 5, "rows": 1}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 8, "+8"], [8, 10, "+2"], [10, 18, "+8"], [18, 20, "+2"]]}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 8, "+8"], [8, 10, "+2"], [10, 18, "+8"], [18, 20, "+2"]]}),
        ({"k": "perimeter", "sides": [4, 3, 4, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 4, "rows": 3}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 9, "+9"], [9, 12, "+3"], [12, 21, "+9"], [21, 24, "+3"]]}, {"k": "perimeter", "sides": [11, 5, 11, 5], "show": "perimeter", "units": "cm"}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "perimeter", "sides": [6, 4, 6, 4], "show": "perimeter", "units": "cm"}),
        ({"k": "areatiles", "cols": 5, "rows": 6}, {"k": "perimeter", "sides": [5, 6, 5, 6], "show": "perimeter", "units": "cm"}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 7, "rows": 4}, {"k": "perimeter", "sides": [7, 4, 7, 4], "show": "perimeter", "units": "cm"}),
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}),
        ({"k": "areatiles", "cols": 5, "rows": 6}, {"k": "perimeter", "sides": [5, 6, 5, 6], "show": "perimeter", "units": "cm"}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 5, "rows": 5}, {"k": "perimeter", "sides": [5, 5, 5, 5], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [8, 4, 8, 4], "show": "perimeter", "units": "cm"}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7}, {"k": "numberline", "from": 0, "to": 22, "step": 1, "labels": "ends", "jumps": [[0, 7, "+7"], [7, 11, "+4"], [11, 18, "+7"], [18, 22, "+4"]]}),
        ({"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [7, 4, 7, 4], "show": "perimeter", "units": "cm"}),
        ({"k": "areatiles", "cols": 7, "rows": 6}, {"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}),
        ({"k": "areatiles", "cols": 6, "rows": 6}, {"k": "perimeter", "sides": [6, 6, 6, 6], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shape": "octagon", "show": ["sides"]}),
        ({"k": "areatiles", "cols": 9, "rows": 5}, {"k": "grid", "cols": 9, "rows": 5}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 9, "rows": 4}, {"k": "perimeter", "sides": [9, 4, 9, 4], "show": "perimeter", "units": "cm"}),
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('youdo', 4)], 46, 150)
