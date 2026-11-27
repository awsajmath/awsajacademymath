"""G4 · Problem solving with coordinates.
Sources: WRM Y5 Summer Block 2 (Position and direction) Step 2 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: rectangles, squares and
triangles on first-quadrant grids (x numbers blue, y numbers red) and on axes with no grid (not to scale) with the
known vertices labeled, and big landscape ( □ , □ ) boxes colored to match the axes."""
from defs._yb13 import (grid_plus, sketch_rect, pbox, pboxes, wline, cards, bubble, eqs, hstack, vstack, finish,
                        sheet_guide, warm_guide, _gd)

GR = lambda n=10: {"k": "grid", "cols": n, "rows": n}
BLU, ORG, GRN, PNK, YEL = "#cfe3f5", "#f6b26b", "#a8d98b", "#f2a7c3", "#fbe38a"


def lab(x, y, t, where):
    """a label at a vertex: where = 'tl', 'tr', 'bl', 'br' (outside the corner)."""
    dx, anc = (-10, "end") if "l" in where else (10, "start")
    dy = -12 if "t" in where else 30
    return (x, y, t, anc, dx, dy)


L = dict(
    id="G4_Problem_solving_with_coordinates", warm_h=30, check_h=48,
    tools=["gridmap", "grid", "numberline", "multchart"],
    grade="Grade 4",
    title="Problem solving with coordinates",
    ican="I can use coordinates I know to find missing coordinates.",
    ccss="4.G.A.1, 5.G.A.1",
    wrm="WRM Year 5 · Summer Block 2 · Step 2",
    student_intro="In this lesson we will use the coordinates we know to find the missing ones.",
    warm4=[
        dict(q='<p class="big">9 × 6 =</p>', a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Round 4,862 to the nearest hundred.<div class="vis">{eqs("{B}", fs=40)}</div>', a="4,900", slide="Round 4,862 to the nearest hundred.",
             strand="Rounding", when="last term"),
        dict(q=f'Find the perimeter of a square with sides of 5&nbsp;cm.<div class="vis">{eqs("{B} cm", fs=40)}</div>', a="20 cm",
             slide="Find the perimeter of a square with sides of 5 cm.", strand="Perimeter", when="earlier grade"),
        dict(q='<p class="big">567 + 285 =</p>', a="852", slide="567 + 285 = ___", strand="Add and subtract", when="earlier grade", calc=True),
    ],
    prereq=[
        dict(q=f'Write the y-coordinate of (6, 8).<div class="vis">{eqs("y = {B}", fs=40)}</div>', a="8", slide="What is the y-coordinate of (6, 8)?"),
        dict(q=f'(2, 5) and (2, 9) have the same …<div class="vis">{eqs("{B}-coordinate", fs=36)}</div>', a="x", slide="(2, 5) and (2, 9) have the same ___-coordinate."),
        dict(q=f'Find the difference.<div class="vis">{eqs("12 − 4 = {B}", fs=40)}</div>', a="8", slide="12 − 4 = ___"),
    ],
    intro=dict(
        vocab=[("vertex", "a corner of a shape (vertices: more than 1)"), ("horizontal", "flat, going across"), ("vertical", "straight up and down")],
        svg=sketch_rect([(6, 8)], poly=[(2, 5), (6, 5), (6, 8), (2, 8)], fill=BLU,
                        labs=[lab(2, 8, "(2, 8)", "tl"), lab(6, 8, "(6, 8)", "tr"), lab(2, 5, "(2, 5)", "bl"), lab(6, 5, "(6, 5)", "br")], w=420, h=300),
        rule="On a horizontal side the y-coordinates are the same. On a vertical side the x-coordinates are the same.",
        stem="This vertex is level with ___, so its y-coordinate is ___. It is above ___, so its x-coordinate is ___.",
    ),
    ido=[
        dict(prompt="A rectangle is drawn. Find the coordinates of D.", svg=hstack(grid_plus(10, 10, cell=30, polys=[([(2, 5), (6, 5), (6, 8), (2, 8)], BLU)],
                                                                                        labels=[(2, 8, "(2, 8)", -2, -10), (6, 8, "(6, 8)", 8, -10), (2, 5, "(2, 5)", -2, 26), (6, 5, "D", 14, 26)]), pbox("D"), gap=30),
             a="D (6, 5)"),
        dict(prompt="Find the other 2 vertices of the rectangle.", svg=hstack(sketch_rect([(12, 10)], poly=[(4, 6), (12, 6), (12, 10), (4, 10)], fill=BLU,
                                                                                            labs=[lab(4, 6, "(4, 6)", "bl"), lab(12, 10, "(12, 10)", "tr"), lab(12, 6, "A", "br"), lab(4, 10, "B", "tl")]),
                                                                                pboxes(["A", "B"]), gap=30),
             a="A (12, 6), B (4, 10)"),
        dict(prompt="Find the length and the width of the rectangle.", svg=hstack(sketch_rect([(10, 8)], poly=[(3, 5), (10, 5), (10, 8), (3, 8)], fill=GRN,
                                                                                                labs=[lab(3, 8, "(3, 8)", "tl"), lab(10, 8, "(10, 8)", "tr"), lab(3, 5, "(3, 5)", "bl"), lab(10, 5, "(10, 5)", "br")]),
                                                                                    vstack(wline(["length =", None]), wline(["width =", None]), gap=20, center=False), gap=30),
             a="length 10 − 3 = 7, width 8 − 5 = 3"),
    ],
    wedo=[
        dict(prompt="A square is drawn. Find the other 2 vertices.", svg=hstack(sketch_rect([(12, 10)], poly=[(4, 2), (12, 2), (12, 10), (4, 10)], fill=YEL,
                                                                                              labs=[lab(4, 10, "(4, 10)", "tl"), lab(12, 2, "(12, 2)", "br"), lab(12, 10, "A", "tr"), lab(4, 2, "B", "bl")]),
                                                                                  pboxes(["A", "B"]), gap=30),
             a="A (12, 10), B (4, 2)"),
        dict(prompt="Which card could be B? Write it.", svg=hstack(vstack(sketch_rect([(8, 9)], poly=[(2, 3), (8, 3), (8, 8), (2, 8)], fill=PNK, w=360, h=260,
                                                                                            labs=[lab(2, 8, "(2, 8)", "tl"), lab(2, 3, "B", "bl"), lab(8, 8, "C", "tr")]),
                                                                               cards(["(8, 6)", "(0, 9)", "(1, 7)", "(2, 1)"], fs=30, ch=60, gap=12), gap=10), pbox("B"), gap=30),
             a="B (2, 1): B is below (2, 8), so its x-coordinate is 2."),
        dict(prompt="A right triangle is drawn. Find the coordinates of M.", svg=hstack(sketch_rect([(6, 4)], poly=[(2, 1), (6, 1), (2, 4)], fill=GRN,
                                                                                                    labs=[lab(2, 4, "(2, 4)", "tl"), lab(6, 1, "(6, 1)", "br"), lab(2, 1, "M", "bl")]),
                                                                                        pbox("M"), gap=30),
             a="M (2, 1): below (2, 4) and level with (6, 1)."),
        dict(prompt="Sara and Omar plot points where x + y = 6. Write who is right.", svg=hstack(grid_plus(6, 6, cell=40, pts=[(0, 6, ""), (6, 0, "")]),
                                                                                           vstack(bubble("Sara", "The line is horizontal."), bubble("Omar", "The line is diagonal."), wline([None, "is right."]), gap=10), gap=30),
             a="Omar: (0, 6), (1, 5), (2, 4) ... make a diagonal line."),
    ],
    youdo=[
        dict(stars=1, prompt="A rectangle is drawn. Write the other 3 vertices.", svg=hstack(grid_plus(10, 10, cell=30, polys=[([(2, 2), (9, 2), (9, 4), (2, 4)], GRN)],
                                                                                                   labels=[(9, 4, "(9, 4)", 6, -12)]), pboxes(["", "", ""]), gap=30),
             a="(2, 4), (2, 2), (9, 2)"),
        dict(stars=1, prompt="A square is drawn. Write the other 2 vertices.", svg=hstack(grid_plus(8, 8, cell=36, polys=[([(2, 3), (6, 3), (6, 7), (2, 7)], YEL)],
                                                                                                labels=[(2, 7, "(2, 7)", -4, -12), (6, 3, "(6, 3)", 14, 28)]), pboxes(["", ""]), gap=30),
             a="(6, 7) and (2, 3)"),
        dict(stars=1, prompt="A rectangle is drawn. Find P and Q.", svg=hstack(sketch_rect([(12, 5)], poly=[(5, 3), (12, 3), (12, 5), (5, 5)], fill=BLU,
                                                                                             labs=[lab(5, 5, "Q", "tl"), lab(12, 5, "(12, 5)", "tr"), lab(5, 3, "(5, 3)", "bl"), lab(12, 3, "P", "br")]),
                                                                                 pboxes(["P", "Q"]), gap=30),
             a="P (12, 3), Q (5, 5)"),
        dict(stars=2, prompt="Find the coordinates of A, B and C.", svg=hstack(sketch_rect([(12, 14)], poly=[(2, 2), (12, 2), (12, 5), (7, 5), (7, 14), (2, 14)], fill=BLU, h=330,
                                                                                             labs=[lab(2, 14, "A", "tl"), lab(7, 14, "(7, 14)", "tr"), lab(7, 5, "C", "tr"), lab(12, 5, "(12, 5)", "tr"),
                                                                                                   lab(2, 2, "(2, 2)", "bl"), lab(12, 2, "B", "br")]), pboxes(["A", "B", "C"]), gap=30),
             a="A (2, 14), B (12, 2), C (7, 5)"),
        dict(stars=2, prompt="The triangle has 2 equal sides. Find M.", svg=hstack(sketch_rect([(18, 16)], poly=[(6, 4), (18, 4), (18, 16)], fill=YEL,
                                                                                                 labs=[lab(18, 16, "(18, 16)", "tr"), lab(18, 4, "(18, 4)", "br"), lab(6, 4, "M", "bl")]), pbox("M"), gap=30),
             a="M (6, 4): the vertical side is 16 − 4 = 12, so M is 12 to the left of 18."),
        dict(stars=2, prompt="The area of the rectangle is 18 square units. Find X and Y.", svg=hstack(sketch_rect([(12, 3)], poly=[(3, 1), (12, 1), (12, 3), (3, 3)], fill=ORG, h=220,
                                                                                                                     labs=[lab(3, 3, "(3, 3)", "tl"), lab(3, 1, "(3, 1)", "bl"), lab(12, 3, "X", "tr"), lab(12, 1, "Y", "br")]),
                                                                                                         pboxes(["X", "Y"]), gap=30),
             a="Width 3 − 1 = 2, so length 18 ÷ 2 = 9. X (12, 3), Y (12, 1)."),
        dict(stars=3, prompt="A rectangle has a perimeter of 20. One vertex is (1, 1). Its sides are horizontal and vertical. Write the other 3 vertices.",
             svg=hstack(grid_plus(10, 10, cell=30, pts=[(1, 1, "")]), pboxes(["", "", ""]), gap=30),
             a="For example 6 by 4: (7, 1), (7, 5), (1, 5). Or 7 by 3: (8, 1), (8, 4), (1, 4)."),
        dict(stars=3, prompt="Which card could be C? Write it. Explain why.", svg=hstack(vstack(sketch_rect([(9, 9)], poly=[(2, 4), (8, 4), (8, 8), (2, 8)], fill=PNK, w=360, h=260,
                                                                                                          labs=[lab(2, 8, "(2, 8)", "tl"), lab(8, 8, "C", "tr")]),
                                                                                             cards(["(7, 2)", "(9, 7)", "(8, 8)", "(2, 10)"], fs=30, ch=60, gap=12), gap=10), pbox("C"), gap=30),
             a="(8, 8): C is level with (2, 8), so its y-coordinate is 8."),
    ],
    exit=[
        dict(wide=True, prompt="A rectangle has vertices (1, 2), (6, 2) and (6, 5). Find the 4th vertex.", svg=hstack(grid_plus(8, 8, cell=34, polys=[([(1, 2), (6, 2), (6, 5), (1, 5)], BLU)],
                                                                                                                       labels=[(1, 2, "(1, 2)", -4, 28), (6, 2, "(6, 2)", 10, 28), (6, 5, "(6, 5)", 10, -12)]), pbox(""), gap=30),
             a="(1, 5)"),
        dict(wide=True, prompt="A square has sides of 4. Its bottom left vertex is (2, 2). Find the top right vertex.", svg=hstack(grid_plus(8, 8, cell=34, pts=[(2, 2, "")]), pbox(""), gap=30),
             a="(6, 6)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 2 · Step 2 · Problem solving with coordinates"
L["guide_url"] = "https://drive.google.com/file/d/1YE3u1T-Dy7CbC-fHSu8d8dK6YZrRWELT/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Use the coordinates we know to find missing ones: points on a horizontal side share the y-coordinate, points on a vertical side share the x-coordinate.</p>
<div class="dnm"><b>Do not miss:</b> sketches are not to scale: work from the numbers, not by measuring. Length = the difference of the x-coordinates; height = the difference of the y-coordinates.</div>
<h4>Key model</h4><p>A rectangle with its 4 vertices labeled; then axes with no grid.</p>
<h4>Avoid</h4><p>Counting squares on a sketch. Other quadrants.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, rounding, perimeter, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The y-coordinate of (6, 8) is 8.</li><li>(2, 5) and (2, 9) share x.</li><li>12 − 4 = 8.</li></ul>
<div class="dnm"><b>Gate:</b> if reading and plotting are not secure, go back to yesterday's lesson first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>vertex</b> = a corner of a shape</li><li><b>horizontal</b> = flat, going across</li><li><b>vertical</b> = straight up and down</li></ul>
<h4>Teacher words</h4><ul><li>“Which vertex is level with this one? Which is above it?”</li><li>“Do horizontal lines share a coordinate?”</li></ul>
<h4>Routine</h4><p>Find the vertex it is level with (same y), find the vertex it is above or below (same x), write (x, y), check with the picture.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Rectangle on a grid: D (6, 5).</li><li>Sketch, 2 opposite vertices known.</li><li>Length and width from coordinates.</li></ol>
<h4>Watch for</h4><ul><li><b>Measuring a sketch:</b> “Not to scale. Use the numbers.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A finds the x-coordinate, B finds the y-coordinate, both check.</p>
<h4>Watch for</h4><ul><li><b>Swapping x and y:</b> “Level with means the same y.”</li><li><b>x + y = 6:</b> plot 3 points before deciding.</li></ul>
<h4>If stuck</h4><p>Draw the sketch on a real grid.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Grids and rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the ★ rectangles and squares and one ★★. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>(1, 5). Shows: uses same x and same y.</li><li>(6, 6). Shows: adds the side length to both coordinates.</li></ul>
<h4>Show call</h4><p>Show (5, 1) for the first one. “Is it a new vertex?”</p>""",
    "Sheet": sheet_guide("“This vertex is level with ___, so its y-coordinate is ___.” “It is above ___, so its x-coordinate is ___.”", "Grids, rulers, a sketch-to-grid card."),
}
L["warm_guide"] = warm_guide(["multiply facts", "rounding", "perimeter", "add"], "Give a multiplication chart for box 1, a number line 4,800 to 4,900 for box 2 and grid paper for box 3.")
L["learn_guide"] = _gd(
    intro="In this lesson we will use the coordinates we know to find the missing ones.",
    point="A horizontal side stays at one height, so its vertices share the y-coordinate; a vertical side stays at one place across, so they share the x-coordinate.",
    ell="Pre-teach vertex, horizontal, vertical with arm gestures. Frame: “This vertex is level with ___, so its y-coordinate is ___.”",
    student="“D is level with (2, 5), so y is 5. D is below (6, 8), so x is 6. D is (6, 5).” Choral, partner, alone.",
    tier2="Trace each side with a finger: across keeps y, up keeps x. Redraw a sketch on a real grid if needed.",
    watch="Measuring or counting on a sketch. Response: “Not to scale. Use the numbers you know.”")

NOTES = {
    "prereq": [
        dict(intro="We find the y-coordinate.", point="The second number: 8.", ell="Frame: “The y-coordinate is ___.”", tier2="Color the second number red.",
             watch="Writing 6. Response: “x first, then y.”"),
        dict(intro="We find what is the same.", point="Both have x = 2: they are on one vertical line.", ell="Frame: “They have the same ___.”", tier2="Plot both on a grid.",
             watch="Writing y. Response: “Which number is the same: the first or the second?”", tools=[GR()]),
        dict(intro="We subtract.", point="12 − 4 = 8. This is how we find a side length from coordinates.", ell="Frame: “12 − 4 = ___.”", tier2="Count on from 4 to 12.",
             watch="Writing 16. Response: “Find the difference: subtract.”", stuck="Gate: if reading coordinates fails, revisit yesterday's lesson first."),
    ],
    "ido": [
        dict(intro="We find vertex D.", point="D is level with (2, 5): y = 5. D is below (6, 8): x = 6. D (6, 5).", steps=["Find the vertex level with D: (2, 5). y = 5.", "Find the vertex above D: (6, 8). x = 6.", "Write (6, 5)."],
             say="“Do horizontal lines share a coordinate?”", student="“D is (6, 5).”", ell="Trace the bottom side, then the right side.",
             tier2="Count on the grid to check.", watch="Writing (5, 6). Response: “x is across: 6.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[2, 5, ""], [6, 5, ""], [6, 8, ""], [2, 8, ""]], "start": [0, 0]}]),
        dict(intro="We find 2 vertices from opposite corners.", point="A is level with (4, 6) and below (12, 10): (12, 6). B is (4, 10).", steps=["A: same y as (4, 6), same x as (12, 10).", "B: same x as (4, 6), same y as (12, 10)."],
             say="“Not to scale. Use the numbers.”", student="“A is (12, 6). B is (4, 10).”", ell="Frame: “A is level with ___.”",
             tier2="Redraw on a grid.", watch="Writing A (6, 12). Response: “Across first: 12.”", tools=[GR(12)]),
        dict(intro="We find the length and the width.", point="Length: 10 − 3 = 7. Width: 8 − 5 = 3.", steps=["Length: subtract the x-coordinates: 10 − 3.", "Width: subtract the y-coordinates: 8 − 5."],
             say="“How far across? How far up?”", student="“The length is 7. The width is 3.”", ell="Frame: “The length is ___ − ___ = ___.”",
             tier2="Count on a number line from 3 to 10.", watch="Adding: 13. Response: “Find the difference.”", tools=[GR()]),
    ],
    "wedo": [
        dict(intro="We find the other 2 vertices of the square.", point="A (12, 10), B (4, 2).", steps=["A: level with (4, 10), above (12, 2).", "B: below (4, 10), level with (12, 2)."],
             ell="Partners: A finds x, B finds y.", tier2="Redraw on a grid.",
             watch="Writing A (10, 12). Response: “x first.”", tools=[GR(12)]),
        dict(intro="We choose a card for B.", point="B is below (2, 8): x must be 2. Only (2, 1) works.", steps=["B is below (2, 8).", "So the x-coordinate is 2.", "Only (2, 1) has x = 2."],
             ell="Frame: “It could be ___ because ___.”", tier2="Cross out cards with x not 2.",
             watch="Choosing (1, 7). Response: “Is B above or level with (2, 8)?”", tools=[GR()]),
        dict(intro="We find M.", point="M is below (2, 4) and level with (6, 1): (2, 1).", steps=["Below (2, 4): x = 2.", "Level with (6, 1): y = 1.", "M (2, 1)."],
             ell="Frame: “M is level with ___.”", tier2="Trace the 2 sides from M.",
             watch="Writing (6, 4). Response: “That is not a corner of the triangle.”", tools=[GR(6)]),
        dict(intro="We test points where x + y = 6.", point="(0, 6), (1, 5), (2, 4), (3, 3) ... go down 1 as they go across 1: a diagonal line. Omar is right.", steps=["List pairs that make 6.", "Plot 3 of them.", "Join: diagonal."],
             say="“Plot before you decide.”", ell="Frame: “The line is ___ because ___.”", tier2="Give the list of pairs.",
             watch="Choosing Sara because (6, 0) is on the x-axis. Response: “Plot (3, 3). Is it on a horizontal line?”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[0, 6, ""], [6, 0, ""]], "start": [0, 0]}]),
    ],
    "youdo": [
        dict(intro="Write the other 3 vertices.", point="(2, 4), (2, 2), (9, 2).", steps=["1. Read the grid at each corner.", "2. Across, then up.", "3. Check: shared x on vertical sides, shared y on horizontal sides."],
             tell="“The top side keeps y = 4.”", ell="Frame: “A vertex is at (___, ___).”", tier2="Count on the grid.",
             watch="Swapping x and y. Response: “Across first.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[2, 2, ""], [9, 2, ""], [9, 4, ""], [2, 4, ""]], "start": [0, 0]}]),
        dict(intro="Write the other 2 vertices of the square.", point="(6, 7) and (2, 3).", steps=["1. Top right: level with (2, 7), above (6, 3).", "2. Bottom left: below (2, 7), level with (6, 3)."],
             tell="“Use the 2 vertices you know.”", ell="Frame: “It is level with ___.”", tier2="Trace the sides with a finger.",
             watch="Writing (7, 6). Response: “x first.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[2, 3, ""], [6, 3, ""], [6, 7, ""], [2, 7, ""]], "start": [0, 0]}]),
        dict(intro="Find P and Q.", point="P (12, 3), Q (5, 5).", steps=["1. P: level with (5, 3), below (12, 5).", "2. Q: above (5, 3), level with (12, 5)."],
             tell="“Not to scale: use the numbers.”", ell="Frame: “P is level with ___.”", tier2="Redraw on a grid.",
             watch="Measuring the sketch. Response: “Use the coordinates you know.”", tools=[GR(12)]),
        dict(intro="Find A, B and C.", point="A (2, 14), B (12, 2), C (7, 5).", steps=["1. A: above (2, 2), level with (7, 14).", "2. B: level with (2, 2), below (12, 5).", "3. C: below (7, 14), level with (12, 5)."],
             tell="“Find one side through each missing vertex.”", ell="Frame: “C is level with ___.”", tier2="Do one vertex at a time.",
             watch="Writing C (5, 7). Response: “x first.”", tools=[GR(14)]),
        dict(intro="Find M.", point="The vertical side is 16 − 4 = 12, so the bottom side is 12 too: 18 − 12 = 6. M (6, 4).", steps=["1. Find the vertical side: 16 − 4 = 12.", "2. 2 equal sides: the bottom side is 12.", "3. M is 12 left of 18: (6, 4)."],
             tell="“2 equal sides: the bottom is as long as the side.”", ell="Frame: “The side is ___ long.”", tier2="Draw the sides on a number line.",
             watch="Writing (4, 6). Response: “Level with (18, 4): y = 4.”", tools=[GR(18)]),
        dict(intro="Find X and Y.", point="Width 3 − 1 = 2. Length 18 ÷ 2 = 9. 3 + 9 = 12: X (12, 3), Y (12, 1).", steps=["1. Width: 3 − 1 = 2.", "2. Length: 18 ÷ 2 = 9.", "3. x of X and Y: 3 + 9 = 12."],
             tell="“Area = length × width.”", ell="Frame: “The length is ___.”", tier2="Draw 18 squares in 2 rows.",
             watch="Writing X (9, 3). Response: “Start at 3. Add 9.”", tools=[GR(12)]),
        dict(intro="Find a rectangle with a perimeter of 20.", point="Length + width = 10, for example 6 and 4: (7, 1), (7, 5), (1, 5).", steps=["1. Length + width = 10.", "2. Choose, for example, 6 and 4.", "3. Add to (1, 1): (7, 1), (7, 5), (1, 5)."],
             tell="“Half the perimeter is length + width.”", ell="Frame: “The length is ___. The width is ___.”", tier2="Give length 6, width 4.",
             watch="Using 20 as length + width. Response: “Each side is used twice.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[1, 1, ""]], "start": [0, 0]}], reveals="Links coordinates with perimeter."),
        dict(intro="Choose a card for C.", point="C is level with (2, 8): y = 8. Only (8, 8) works.", steps=["1. C is level with (2, 8).", "2. So y = 8.", "3. Only (8, 8) has y = 8."],
             tell="“Explain using level with or above.”", ell="Frame: “C is ___ because it is level with ___.”", tier2="Cross out cards with y not 8.",
             watch="Choosing (2, 10). Response: “Is C above (2, 8)?”", tools=[GR()], reveals="Reasons about shared coordinates."),
    ],
    "exit": [
        dict(intro="Find the 4th vertex.", point="(1, 5).", ell="Read aloud. Frame: “It is level with ___.”", tier2="Allow counting on the grid.",
             watch="Writing (5, 1). Response: “x first.”", reveals="Uses same x and same y.", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[1, 2, ""], [6, 2, ""], [6, 5, ""], [1, 5, ""]], "start": [0, 0]}]),
        dict(intro="Find the top right vertex.", point="(2 + 4, 2 + 4) = (6, 6).", ell="Frame: “4 across and 4 up from (2, 2).”", tier2="Allow counting on the grid.",
             watch="Writing (4, 4). Response: “Start at (2, 2).”", reveals="Uses side length with coordinates.", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[2, 2, ""]], "start": [0, 0]}]),
    ],
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; tools pre-loaded with each problem's points
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def CP(pts, n=10, plot=False):
    """coordinate grid with the problem's known points (and the hidden answer points when plot=True)."""
    t = {"k": "coordgrid", "xmax": n, "ymax": n, "points": [list(p) for p in pts]}
    if plot: t["plot"] = True
    return t


NLD = lambda a, b: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "jumps": [[a, b, str(b - a)]]}
SUP = {
    "prereq": [
        S(["Put a counter on (6, 8): walk 6 across, climb 8 up.", "The second number is how far up: 8."], ["Write (6, 8). Color the 6 blue (x) and the 8 red (y)."],
          "“x first, then y. y is the second number.”", [CP([(6, 8, "")])]),
        S(["Put counters on (2, 5) and (2, 9).", "Lay a ruler through both: it is vertical.", "Both are 2 across: same x."], ["Plot both. Join them: a vertical line at x = 2."],
          "“On a vertical line the x-coordinate stays the same.”", [CP([(2, 5, ""), (2, 9, "")])]),
        S(["Make a train of 12 cubes. Take off 4.", "Count what is left: 8."], ["Number line 4 to 12: one jump of 8."],
          "“The difference tells how far apart: 8.”", [NLD(4, 12)]),
    ],
    "ido": [
        S(["Put counters on (2, 8), (6, 8), (2, 5) on a grid.", "Slide a ruler across from (2, 5) and down from (6, 8).", "They meet at D: (6, 5)."],
          ["Trace the bottom side: y stays 5.", "Trace the right side: x stays 6."], "“Level with (2, 5): y = 5. Below (6, 8): x = 6.”",
          [CP([(2, 8, ""), (6, 8, ""), (2, 5, ""), (6, 5, "D")], plot=True)]),
        S(["Plot (4, 6) and (12, 10) on a grid.", "Lay a ruler across from (4, 6) and down from (12, 10): A (12, 6).", "Do the same for B: (4, 10)."],
          ["Sketch the rectangle. Write the x under each vertical side and the y beside each horizontal side."], "“Each vertex takes its x from one corner and its y from the other.”",
          [CP([(4, 6, ""), (12, 10, ""), (12, 6, "A"), (4, 10, "B")], 12, plot=True)]),
        S(["Plot the 4 vertices on a grid.", "Count the squares along the bottom: 7. Up the side: 3."], ["Number line 3 to 10: jump 7.", "Number line 5 to 8: jump 3."],
          "“Length: subtract the x-coordinates. Width: subtract the y-coordinates.”", [NLD(3, 10), NLD(5, 8)]),
    ],
    "wedo": [
        S(["Plot (4, 10) and (12, 2).", "Ruler across from (4, 10) and up from (12, 2): A (12, 10).", "Ruler down from (4, 10) and across from (12, 2): B (4, 2)."],
          ["Sketch the square. Label x on the vertical sides and y on the horizontal sides."], "“A is level with (4, 10) and above (12, 2).”",
          [CP([(4, 10, ""), (12, 2, ""), (12, 10, "A"), (4, 2, "B")], 12, plot=True)]),
        S(["Plot (2, 8). Lay a ruler straight down from it: every point on it has x = 2.", "Put each card's point on the grid. Only (2, 1) is on the ruler."],
          ["Cross out the cards whose x is not 2."], "“B is below (2, 8), so B has x = 2.”", [CP([(2, 8, ""), (2, 1, "B")], plot=True)]),
        S(["Plot (2, 4) and (6, 1).", "Ruler down from (2, 4), ruler across from (6, 1).", "They meet at M (2, 1)."], ["Trace the 2 sides that meet at M."],
          "“Below (2, 4): x = 2. Level with (6, 1): y = 1.”", [CP([(2, 4, ""), (6, 1, ""), (2, 1, "M")], 6, plot=True)]),
        S(["Make pairs of cubes that total 6: 0 and 6, 1 and 5, 2 and 4, 3 and 3.", "Plot each pair as (x, y).", "Lay a ruler on them: it slopes down."],
          ["Table: x 0, 1, 2, 3; y 6, 5, 4, 3. Plot and join."], "“As x goes up 1, y goes down 1: a diagonal line. Omar is right.”",
          [CP([(0, 6, ""), (1, 5, ""), (2, 4, ""), (3, 3, ""), (6, 0, "")], 6),
           {"k": "datatable", "cols": ["x", "y"], "rows": ["", "", "", ""], "data": [[0, 6], [1, 5], [2, 4], [3, 3]]}]),
    ],
    "youdo": [
        S(["Put counters on the 4 corners of the green rectangle.", "Read each: across, then up."], ["Write x under the vertical sides (2 and 9), y beside the horizontal sides (2 and 4)."],
          "“The top side keeps y = 4. The left side keeps x = 2.”", [CP([(9, 4, ""), (2, 4, "?"), (2, 2, "?"), (9, 2, "?")], plot=True)]),
        S(["Put counters on (2, 7) and (6, 3).", "Rulers across and down from each: (6, 7) and (2, 3)."], ["Sketch the square. Label each side with its x or y."],
          "“Use the 2 vertices you know.”", [CP([(2, 7, ""), (6, 3, ""), (6, 7, "?"), (2, 3, "?")], 8, plot=True)]),
        S(["Plot (5, 3) and (12, 5).", "Ruler across from (5, 3), down from (12, 5): P (12, 3).", "Ruler up from (5, 3), across from (12, 5): Q (5, 5)."],
          ["Sketch the rectangle. Write x on the vertical sides and y on the horizontal sides."], "“Not to scale: use the numbers.”",
          [CP([(5, 3, ""), (12, 5, ""), (12, 3, "P"), (5, 5, "Q")], 12, plot=True)]),
        S(["Plot the 3 known points on a big grid.", "Find A: above (2, 2), level with (7, 14).", "Find B and C the same way."],
          ["Trace each side through a missing vertex. Write its shared x or y."], "“One vertex at a time: which side goes through it?”",
          [CP([(2, 2, ""), (7, 14, ""), (12, 5, ""), (2, 14, "A"), (12, 2, "B"), (7, 5, "C")], 14, plot=True)]),
        S(["Make the vertical side with 12 cubes (16 − 4).", "Make the bottom side with 12 cubes too.", "12 left of 18 is 6: M (6, 4)."],
          ["Number line 6 to 18: one jump of 12 back from 18."], "“2 equal sides: the bottom side is 12 long.”",
          [NLD(6, 18), CP([(18, 16, ""), (18, 4, ""), (6, 4, "M")], 18, plot=True)]),
        S(["Make 18 squares in 2 rows: 9 in each row.", "The rectangle is 9 long. Start at x = 3, add 9: x = 12."],
          ["Area model: 2 × ? = 18, so ? = 9.", "X (12, 3), Y (12, 1)."], "“Area = length × width. 18 = 9 × 2.”",
          [{"k": "array", "rows": 2, "cols": 9, "showTotal": True}, CP([(3, 3, ""), (3, 1, ""), (12, 3, "X"), (12, 1, "Y")], 12, plot=True)]),
        S(["Take 20 cm of string. Make a rectangle with it on grid paper: for example 6 by 4.", "Put one corner on (1, 1). Read the other 3 corners."],
          ["Sketch a 6 by 4 rectangle from (1, 1): (7, 1), (7, 5), (1, 5)."], "“Length + width is half the perimeter: 10.”",
          [CP([(1, 1, ""), (7, 1, "?"), (7, 5, "?"), (1, 5, "?")], plot=True), {"k": "grid", "cols": 10, "rows": 10}]),
        S(["Plot (2, 8). Lay a ruler across from it: every point on it has y = 8.", "Put each card's point on the grid. Only (8, 8) is on the ruler."],
          ["Cross out the cards whose y is not 8."], "“C is level with (2, 8), so C has y = 8.”", [CP([(2, 8, ""), (8, 8, "C")], plot=True)]),
    ],
    "exit": [
        S(["Put counters on (1, 2), (6, 2), (6, 5).", "Ruler up from (1, 2), across from (6, 5): (1, 5)."], ["Trace the 2 sides that meet at the 4th vertex."],
          "“Above (1, 2): x = 1. Level with (6, 5): y = 5.”", [CP([(1, 2, ""), (6, 2, ""), (6, 5, ""), (1, 5, "?")], 8, plot=True)]),
        S(["Put a counter on (2, 2).", "Move it 4 across and 4 up: (6, 6)."], ["Sketch the square from (2, 2): add 4 to x and 4 to y."],
          "“A side of 4: 4 across and 4 up.”", [CP([(2, 2, ""), (6, 6, "?")], 8, plot=True)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l):
        _d["support"] = _s
        _t = _d.get("tools") or []
        if not _t or all(t.get("k") in ("grid", "gridmap") for t in _t): _d["tools"] = _s["tools"]   # generic grid -> this problem's points
finish(L, NOTES)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 6.", steps=["Find column 9 on the chart.", "Go down to row 6.", "Write 54."],
        point="9 × 6 is 9 groups of 6. 10 groups of 6 are 60; take away 6: 54.", ell="Frame: “9 times 6 is 54.”",
        tier2="Use 10 × 6 = 60, then take away 6.", watch="Writing 56 or 45. Response: “Count 9 groups of 6.”",
        tools=[{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
        support=S(["Make 10 rows of 6 counters: 60.", "Take 1 row away: 54."], ["Draw a 9 by 6 array. Split after 5 rows: 30 + 24."],
                  "“9 sixes is 10 sixes take away 6.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we round 4,862 to the nearest hundred.", steps=["Find the hundreds before and after: 4,800 and 4,900.", "The middle is 4,850. 4,862 is past it.", "Write 4,900."],
        point="4,862 is between 4,800 and 4,900. It is closer to 4,900, so it rounds up.", ell="Frame: “4,862 is closer to 4,900.”",
        tier2="Mark 4,862 on the number line and look at the 2 ends.", watch="Writing 4,800 or 4,860. Response: “Nearest hundred: which hundred is closer?”",
        tools=[{"k": "numberline", "from": 4800, "to": 4900, "step": 10, "labels": "ends", "marks": [4850, 4862]}],
        support=S(["Build 4,862 with counters.", "Look at the tens: 6 tens. 5 tens or more: closer to 4,900."], ["Number line 4,800 to 4,900. Mark 4,850 and 4,862."],
                  "“Closer to 4,900.”", [{"k": "numberline", "from": 4800, "to": 4900, "step": 10, "labels": "ends", "marks": [4850, 4862]},
                                        {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,862"}])),
    _gd(intro="In this box we find the perimeter of a square with sides of 5 cm.", steps=["A square has 4 equal sides.", "5 + 5 + 5 + 5 = 20.", "Write 20 cm."],
        point="Perimeter is the distance all the way around. A square has 4 sides of the same length, so it is 4 × 5.", ell="Frame: “The perimeter is 20 cm.”",
        tier2="Draw the square on grid paper and count around.", watch="Writing 25 (area) or 10. Response: “Go all the way around: 4 sides.”",
        tools=[{"k": "grid", "cols": 7, "rows": 7}],
        support=S(["Make a square with 4 straws of 5 cm.", "Lay them end to end: 20 cm."], ["Sketch the square. Write 5 on every side. Add."],
                  "“4 equal sides: 4 × 5.”", [{"k": "grid", "cols": 7, "rows": 7}])),
    _gd(intro="In this box we add 567 + 285.", steps=["Ones: 7 + 5 = 12. Exchange 10 ones for 1 ten.", "Tens: 6 + 8 + 1 = 15. Exchange 10 tens for 1 hundred.", "Hundreds: 5 + 2 + 1 = 8. Write 852."],
        point="When a place has 10 or more, we exchange 10 of them for 1 in the next place.", ell="Frame: “567 + 285 = 852.”",
        tier2="Build both numbers with base 10 and exchange.", watch="Writing 7,412 (no exchange). Response: “One digit in each place.”",
        tools=[{"k": "column", "op": "+", "a": 567, "b": 285}],
        support=S(["Build 567 and 285 with base 10.", "Ones: 12. Exchange 10 ones for 1 ten.", "Tens: 15. Exchange 10 tens for 1 hundred. Count: 852."],
                  ["Column method: ones under ones. Write the exchanged 1s small under the line."], "“10 in a place: exchange.”",
                  [{"k": "column", "op": "+", "a": 567, "b": 285}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Coordinates are Grade 5 (5.G.A.1-2)."
