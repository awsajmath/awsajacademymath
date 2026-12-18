"""Grade 5 · Area of a triangle (counting squares).
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 3 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Count the full squares, then pair the half squares (2 halves make 1 square);
when a side cuts squares unevenly, estimate: count squares more than half as 1, leave squares less than half.
A right triangle is half of a rectangle. Most triangles here have sides that cut squares exactly in half, so counts
are exact for SPED / ELL students; one estimate item shows why answers can be estimates. CCSS 3.MD.C.6. Test formats:
"circle all", "Explain". Pictures are our own: triangles on 1 cm squared paper. Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows,
                        lines, yes_no, finish, grid_shape, rect, row_of, labeled)

GR = lambda c=8, r=6: {"k": "grid", "cols": c, "rows": r}
SQ = fr("Area = {B} square&nbsp;cm")
FH = frs("{B} full squares", "{B} half squares") + SQ


def rt(x, y, k, corner="bl"):
    """an isosceles right triangle with legs k, its right angle at the corner (bl, br, tl, tr) of the k by k square at (x, y)."""
    P = {"bl": [(x, y + k), (x + k, y + k), (x, y)], "br": [(x, y + k), (x + k, y + k), (x + k, y)],
         "tl": [(x, y), (x + k, y), (x, y + k)], "tr": [(x, y), (x + k, y), (x + k, y + k)]}
    return P[corner]


def peak(x, y, h):
    """a triangle with a base of 2h and its top in the middle, height h (both sides cut squares in half)."""
    return [(x, y + h), (x + 2 * h, y + h), (x + h, y)]


G = lambda cols, rows, pts, fill="o", **k: grid_shape(cols, rows, [(pts, fill)], cell=36, on_top=True, **k)
# picture fixes (G5): problem grids print large on the sheet (they were about 3 cm in a big card)
from defs._yb56 import big_pic  # noqa: E402
GB = lambda *a, **k: big_pic(G(*a, **k), 4.5)

WARM4 = [
    calc("9 × 8 =", "72", "Multiplication", "fluency"),
    Wm(wq("Find the area.", rect(6, 3, "6 cm", "3 cm", unit=30), "{B} square&nbsp;cm"), "18", "Area of a 6 cm by 3 cm rectangle", "Area", "last week"),
    Wm(wq("Round 3,650 to the nearest thousand.", None, "3,650 ≈ {B}"), "4,000", "Round 3,650 to the nearest thousand.", "Rounding", "last month"),
    calc("1,248 ÷ 4 =", "312", "Division", "last term"),
]

L = dict(
    id="G5_Area_of_a_triangle_counting_squares", warm_h=30, check_h=46,
    tools=["grid", "shapes2d", "fractionbar"],
    grade="Grade 5",
    title="Area of a triangle (counting squares)",
    ican="I can find the area of a triangle by counting full and half squares.",
    ccss="3.MD.C.6",
    wrm="WRM Year 6 · Spring Block 5 · Step 3",
    prereq=[
        dict(q=wq("Count the squares.", G(5, 4, [(0, 0), (4, 0), (4, 3), (0, 3)], "b", key=False), "{B} squares"), a="12", slide="How many squares are inside the rectangle?"),
        dict(q=big("2 half squares = {B} square"), a="1", slide="2 half squares make ___ whole square."),
        dict(q=big("Half of 16 = {B}"), a="8", slide="Half of 16 is ___"),
    ],
    intro=dict(
        vocab=[("triangle", "a shape with 3 straight sides"), ("full square", "a whole square inside the shape"), ("half square", "a square cut in half by a side")],
        svg=G(6, 5, rt(1, 0, 4)),
        rule="Count the full squares. Count the half squares. 2 half squares make 1 full square. Add.",
        stem="There are ___ full squares and ___ half squares. The area is ___ square cm.",
    ),
    ido=[
        dict(prompt="Count the squares. Find the area.", svg=GB(6, 5, rt(1, 0, 4)), work=FH, a="6 full and 4 half squares. 6 + 2 = 8 square cm.",
             notes="Mark each full square with a dot: 6. Mark each half square with a line: 4. 4 halves make 2 full. 6 + 2 = 8."),
        dict(prompt="Count the squares. Find the area.", svg=GB(8, 4, peak(1, 0, 3), "g"), work=FH, a="6 full and 6 half squares. 6 + 3 = 9 square cm.",
             notes="Both sloping sides cut squares exactly in half. 6 full; 6 halves make 3 full. 9 square cm."),
        dict(wide=True, prompt="The triangle is half of the square. Find the area of the square. Then find the area of the triangle.",
             svg=grid_shape(6, 5, [([(1, 0), (5, 0), (5, 4), (1, 4)], "#ffffff"), (rt(1, 0, 4), "o")], cell=36, on_top=True),
             work=fr("Square:") + big("4 × 4 = {B}") + fr("Triangle:") + big("16 ÷ 2 = {B}"), a="16 square cm. 8 square cm.",
             notes="The diagonal cuts the square into 2 equal triangles, so the triangle is half: 16 ÷ 2 = 8. Same answer as counting."),
    ],
    wedo=[
        dict(prompt="Count the squares. Find the area.", svg=GB(8, 7, rt(1, 0, 6, "br"), "p"), work=FH, a="15 full and 6 half squares. 15 + 3 = 18 square cm.",
             notes="Count full squares row by row: 0, 1, 2, 3, 4, 5. That is 15. 6 halves make 3. 18. Check: half of 6 × 6 = 18."),
        dict(prompt="Count the squares. Find the area.", svg=GB(6, 4, rt(2, 1, 2, "tl"), "y"), work=FH, a="1 full and 2 half squares. 1 + 1 = 2 square cm.",
             notes="1 full, 2 halves make 1. 2 square cm. Half of the 2 by 2 square (4)."),
        dict(wide=True, prompt="The sides cut some squares unevenly. Estimate the area. Count a square if more than half is inside.",
             svg=GB(7, 5, [(0, 4), (5, 4), (2, 0)], "v"), work=fr("The area is about {B} square&nbsp;cm"), a="about 10 square cm (9 to 11)",
             notes="Count full squares. Then count parts more than half as 1. Leave parts less than half. We get about 10: an estimate."),
        dict(wide=True, prompt="Eman says: “The area is about 15 square cm.” Is Eman right? Explain.", svg=GB(8, 6, [(1, 5), (7, 5), (4, 0)], "b"),
             work=yes_no() + fr("I know because ___.") + lines(1), a="Yes. The triangle is half of a 6 by 5 rectangle (30): about 15 square cm.",
             notes="Draw the rectangle around it: 6 by 5 = 30. The triangle is half of it: 15. Eman is right."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the squares. Find the area.", svg=GB(6, 5, rt(1, 0, 4, "tr"), "g"), work=FH, a="6 full and 4 half squares. 8 square cm."),
        dict(stars=1, prompt="Count the squares. Find the area.", svg=GB(6, 3, peak(1, 0, 2), "y"), work=FH, a="2 full and 4 half squares. 4 square cm."),
        dict(stars=1, prompt="Complete.", work=fr("3 full squares and 4 half squares.") + SQ, a="3 + 2 = 5 square cm"),
        dict(stars=2, prompt="Count the squares. Find the area.", svg=GB(8, 7, rt(1, 0, 6, "tl"), "o"), work=FH, a="15 full and 6 half squares. 18 square cm."),
        dict(stars=2, wide=True, prompt="Count the squares. Find the area.", svg=GB(10, 5, peak(1, 0, 4), "p"), work=FH, a="12 full and 8 half squares. 16 square cm."),
        dict(stars=2, wide=True, prompt="Circle all the triangles with an area of 8 square cm.",
             svg=labeled([G(5, 5, rt(0, 0, 4), "o", key=False), G(9, 5, peak(0, 0, 4), "g", key=False), G(5, 5, rt(0, 0, 4, "tr"), "b", key=False)], gap=40),
             a="A and C (B is 16 square cm)"),
        dict(stars=3, wide=True, prompt="Draw a triangle with an area of 8 square cm.", svg=grid_shape(12, 6, [], cell=36, write=True),
             a="e.g. a right triangle with 2 sides of 4 cm, or a base of 8 cm and a height of 2 cm"),
        dict(stars=3, wide=True, prompt="1. Estimate the area. 2. Explain why it is an estimate.", svg=GB(8, 6, [(0, 5), (6, 5), (4, 0)], "v"),
             work=fr("The area is about {B} square&nbsp;cm") + fr("It is an estimate because ___.") + lines(1),
             a="About 15 square cm. Some squares are cut into parts that are not halves."),
    ],
    exit=[
        dict(wide=True, prompt="Count the squares. Find the area.", svg=GB(6, 5, rt(1, 0, 4, "br"), "y"), work=FH, a="6 full and 4 half squares. 8 square cm."),
        dict(wide=True, prompt="Count the squares. Find the area.", svg=GB(8, 4, peak(1, 0, 3), "o"), work=FH, a="6 full and 6 half squares. 9 square cm."),
    ],
)
L["student_intro"] = "In this lesson we will find the area of triangles. We count full squares and half squares."
finish_warm(L, WARM4, "Multiplication chart for box 1; squared paper for box 2; a number line 3,000 to 4,000 for box 3; place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 3 · Area of a triangle – counting squares"
L["guide_url"] = "https://drive.google.com/file/d/1Q4Gcw_-37vFAH4A9RISe-SedmJzyByhW/view"
L["guide"] = guide(
    one="The area of a triangle on squared paper is found by counting full squares and pairing half squares: “There are 6 full squares and 4 half squares. The area is 8 square cm.”",
    dnm="mark each square as you count it (dot for full, line for half). 2 halves make 1. When parts are not halves, the answer is an estimate.",
    model="A triangle on 1 cm squared paper with full squares dotted and half squares marked.",
    avoid="The formula (next steps). Counting parts of squares as whole squares.",
    strands=["multiplication (fluency)", "area (last week)", "rounding (last month)", "division (last term)"],
    checks=["Counts 12 squares in a rectangle.", "2 halves make 1.", "Half of 16 is 8."],
    gate="if 2 halves make 1 is not secure, stop: cut paper squares in half and join them.",
    vocab=[("triangle", "a shape with 3 straight sides"), ("full square", "a whole square inside the shape"), ("half square", "a square cut in half by a side")],
    words=["“Dot the full squares. Line the half squares.”", "“How many halves make 1 square?”", "“Is this part more or less than half?”",
           "“The triangle is half of the rectangle.”"],
    routine="Dot full squares → count → mark half squares → count → halve that number → add → write square cm.",
    route=["Right triangle: 6 full, 4 half: 8.", "Peak triangle: 6 full, 6 half: 9.", "The triangle is half of the square: 16 ÷ 2 = 8.",
           "Uneven parts: estimate (more than half counts as 1).", "Check an estimate with half of the rectangle."],
    ido_watch=["<b>Counts half squares as full:</b> “Is it a whole square? Pair the halves.”", "<b>Counts a square twice:</b> “Dot each square as you count.”"],
    talk="Partner A dots full squares; partner B marks half squares. Together: add.",
    wedo_watch=["<b>Wants an exact answer for uneven parts:</b> “Some parts are not halves. We estimate.”", "<b>Misses squares on the edge:</b> “Go row by row.”"],
    stuck="Give a copy with the full squares already shaded; count the halves only.",
    indep="Check every student's first ★ problem within 2 minutes. Colored pencils to mark squares.",
    skip="Protect: count full and half squares. Leave drawing and estimating (★★★) until counting is secure.",
    exits=["Right triangle: 8 square cm.", "Peak triangle: 9 square cm: pairs half squares."],
    show="Show a student who wrote 10 for the first triangle (counted halves as full). “What happened?”",
    stems="“There are ___ full squares and ___ half squares.” “2 half squares make 1 square.” “The area is ___ square cm.”",
    support="1 cm squared paper, colored pencils, paper squares to cut, geoboard.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: triangle, full square, half square.",
                      point="A sloping side cuts squares in half; 2 halves cover the same space as 1 full square, so we pair them before adding.",
                      ell="Point and say: “full square”, “half square”. Students point and echo. Frame: “2 halves make 1.”",
                      student="“There are 6 full squares and 4 half squares. The area is 8 square cm.” Choral, partner, alone.",
                      tier2="Cut a paper square on the diagonal; join 2 halves into 1 square.",
                      watch="Students who count every touched square as 1. Response: “Is it full or half?”")

attach(L, {
    "prereq": [
        N("In this problem we count squares.", "3 rows of 4 = 12.", ["Count 1 row: 4.", "3 rows: 12."], "Frame: “There are 12 squares.”", "Dot each square.",
          "Counting lines. Response: “Count squares inside.”", tools=[GR(5, 4)]),
        N("In this problem we join halves.", "2 halves make 1 whole square.", ["Join 2 halves.", "1 square."], "Frame: “2 halves make 1.”", "Cut a paper square.",
          "Writing 2. Response: “Put the 2 halves together.”", tools=[{"k": "fractionbar", "den": 2, "shaded": 2}]),
        N("In this problem we halve.", "Half of 16 is 8 because 8 + 8 = 16.", ["8 + 8 = 16.", "8."], "Frame: “Half of 16 is 8.”", "16 cubes in 2 groups.",
          "Writing 32. Response: “Half means share into 2.”", stuck="Gate: if halves are not secure, cut and join paper squares first.", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "total": 16}]),
    ],
    "ido": [
        N("In this problem we count full and half squares.", "The sloping side cuts squares exactly in half; 2 halves cover 1 square, so 6 + 2 = 8.",
          ["Dot full squares: 6.", "Mark half squares: 4.", "4 halves = 2 squares.", "6 + 2 = 8."], "Point: “full”, “half”. Echo.", "Paper halves to join.",
          "Writing 10. Response: “Are the half squares full?”", say="“Dot the full squares. Line the half squares.”", student="“6 full and 4 half squares.”", tools=[GR(6, 5)]),
        N("In this problem both sides slope.", "Each sloping side cuts squares in half: 6 full, 6 halves = 3 full, area 9.",
          ["Full: 6.", "Half: 6.", "6 halves = 3.", "9."], "Frame: “6 halves make 3 squares.”", "Mark halves in a color.",
          "Writing 12. Response: “Pair the halves.”", tools=[GR(8, 4)]),
        N("In this problem we use half a square.", "A diagonal cuts the square into 2 equal triangles, so the triangle is half: 8.",
          ["Square: 4 × 4 = 16.", "Half: 8.", "Same as counting."], "Frame: “The triangle is half of the square.”", "Fold a paper square on the diagonal.",
          "Writing 16. Response: “How many triangles fit in the square?”", reveals="Links counting to half of a rectangle.", tools=[GR(6, 5)]),
    ],
    "wedo": [
        N("In this problem we count a bigger triangle.", "15 full, 6 halves = 3: 18 square cm. Half of 6 × 6.", ["Rows: 0, 1, 2, 3, 4, 5 = 15.", "6 halves = 3.", "18."],
          "Partner A dots; B marks halves.", "Count row by row.", "Missing a row. Response: “Go row by row.”", tools=[GR(8, 7)]),
        N("In this problem we count a small triangle.", "1 full, 2 halves: 2 square cm.", ["Full: 1.", "Halves: 2 = 1.", "2."], "Frame: “1 full and 2 half squares.”",
          "Paper halves.", "Writing 3. Response: “Pair the halves.”", tools=[GR(6, 4)]),
        N("In this problem we estimate.", "Parts are not halves, so we count parts more than half as 1 and leave the small ones: about 10.",
          ["Count full squares.", "More than half: count 1.", "Less than half: leave.", "About 10."], "Frame: “The area is about ___.”", "Shade the counted parts.",
          "Trying to add every small part. Response: “Estimate: more than half counts.”", tools=[GR(7, 5)]),
        N("In this problem we check Eman.", "A rectangle around the triangle is 6 by 5 = 30; the triangle is half: about 15. Eman is right.",
          ["Draw the rectangle: 6 by 5.", "30.", "Half: 15.", "Yes."], "Frame: “Yes, because ___.”", "Draw the rectangle in color.",
          "Saying no (cannot count exactly). Response: “Estimate with half the rectangle.”", reveals="Checks an estimate.", tools=[GR(8, 6)]),
    ],
    "youdo": [
        N("In this problem we count full and half squares.", "6 full, 4 halves: 8 square cm.", ["Dot full: 6.", "Halves: 4 = 2.", "8."], "Frame: “6 full and 4 half squares.”",
          "Mark in 2 colors.", "Writing 10. Response: “Pair the halves.”", tell="“Dot full squares first.”", tools=[GR(6, 5)]),
        N("In this problem both sides slope.", "2 full, 4 halves: 4 square cm.", ["Full: 2.", "Halves: 4 = 2.", "4."], "Frame: “4 halves make 2.”",
          "Mark in 2 colors.", "Writing 6. Response: “Pair the halves.”", tell="“2 halves make 1.”", tools=[GR(6, 3)]),
        N("In this problem there is no picture.", "4 halves make 2: 3 + 2 = 5.", ["4 halves = 2.", "3 + 2 = 5."], "Frame: “4 halves make 2 squares.”",
          "Draw 4 half squares.", "Writing 7. Response: “Is a half a full square?”", tell="“Halve the number of halves.”", tools=[GR(4, 4)]),
        N("In this problem we count a big triangle.", "15 full, 6 halves: 18.", ["Row by row: 15.", "6 halves = 3.", "18."], "Frame: “The area is 18 square cm.”",
          "Count row by row.", "Getting 21. Response: “Pair the halves.”", tell="“Go row by row.”", tools=[GR(8, 7)]),
        N("In this problem we count a wide triangle.", "12 full, 8 halves = 4: 16.", ["Full: 2 + 4 + 6 = 12.", "Halves: 8 = 4.", "16."], "Frame: “12 full and 8 half squares.”",
          "Mark each row.", "Missing the bottom row. Response: “Check every row.”", tell="“Count each row.”", tools=[GR(10, 5)]),
        N("In this problem we circle all that fit.", "A 8, B 16, C 8: circle A and C.", ["Count A.", "Count B.", "Count C.", "Circle every 8."], "Read: “circle ALL”.",
          "Mark in 2 colors.", "Circling only A. Response: “Check every triangle.”", tell="“There can be more than 1 answer.”", tools=[GR(9, 5)]),
        N("In this problem we draw a triangle.", "Half of a 4 by 4 square is 8, so draw its diagonal.", ["Draw a 4 by 4 square lightly.", "Draw a diagonal.", "Count: 8."],
          "Frame: “My triangle is half of a ___ square.”", "Start from a rectangle of 16.", "Drawing a 4 by 4 square (16). Response: “Half of it.”",
          tell="“Think: half of what is 8?”", reveals="Reverses the idea. Skip if overloaded.", tools=[GR(12, 6)]),
        N("In this problem we estimate and explain.", "Parts are not all halves, so we estimate: about 15 (half of 6 × 5).", ["Count full squares.", "Add parts more than half.", "About 15.", "Explain."],
          "Frame: “It is an estimate because ___.”", "Draw the rectangle around it.", "Saying it is exact. Response: “Are all the parts halves?”",
          tell="“Check with half of a rectangle.”", reveals="Knows why it is an estimate. Skip if overloaded.", tools=[GR(8, 6)]),
    ],
    "exit": [
        N("In this problem we count alone.", "8 square cm.", ["6 full, 4 halves."], "Read aloud.", "Read aloud; no prompting.", "Writing 10. Note it.", reveals="Pairs half squares."),
        N("In this problem we count a peak triangle.", "9 square cm.", ["6 full, 6 halves."], "Read aloud.", "Read aloud.", "Writing 12. Note it for tomorrow.", reveals="Pairs half squares on 2 sides."),
    ],
})
finish(L)


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _cs(full, half, c, r, rect_=None):
    """support for counting full and half squares: paper squares cut on the diagonal; a half of a rectangle check."""
    A = full + half // 2
    chk = [f"Check: the triangle is half of a {rect_[0]} by {rect_[1]} rectangle: {rect_[0] * rect_[1]} ÷ 2 = {A}."] if rect_ else []
    return _sup([f"Cover the full squares with {full} paper squares.", f"Cover the half squares with {half} paper half squares (cut on the diagonal).",
                 f"Join the halves in pairs: {half // 2} squares. {full} + {half // 2} = {A}."],
                ["Dot each full square. Draw a line in each half square.", f"Count: {full} dots, {half} lines."] + chk,
                "“2 half squares cover the same space as 1 full square.”",
                [GR(c, r), {"k": "fractionbar", "den": 2, "shaded": half, "bars": half // 2}])


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s_ in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s_)


_add_support(L, {
    "prereq": [
        _sup(["Cover the rectangle with square tiles: 3 rows of 4.", "Count: 12."], ["Draw 3 rows of 4 squares.", "4, 8, 12."],
             "“Count the squares inside, row by row.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, GR(5, 4)]),
        _sup(["Cut a paper square on the diagonal: 2 halves.", "Put them back together: 1 square."], ["Draw a square with a diagonal. Shade both halves.", "2 halves fill it."],
             "“2 halves make 1 whole square.”", [{"k": "fractionbar", "den": 2, "shaded": 2}]),
        _sup(["Make 16 cubes. Share them into 2 equal groups.", "Each group has 8."], ["Bar model: 16 split into 2 equal parts.", "8 and 8."],
             "“Half means 2 equal parts.”", [{"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}]),
    ],
    "ido": [
        _cs(6, 4, 6, 5, (4, 4)), _cs(6, 6, 8, 4, (6, 3)),
        _sup(["Cut out a 4 by 4 paper square (16 squares).", "Fold it on the diagonal: 2 equal triangles.", "Each triangle is 16 ÷ 2 = 8 squares."],
             ["Draw the square and its diagonal.", "Shade 1 triangle: half of 16 is 8."], "“The diagonal cuts the square in half.”",
             [GR(6, 5), {"k": "array", "rows": 4, "cols": 4, "showTotal": True}]),
    ],
    "wedo": [
        _cs(15, 6, 8, 7, (6, 6)), _cs(1, 2, 6, 4, (2, 2)),
        _sup(["Lay paper squares on the full squares.", "For a cut square, ask: more than half inside? Count 1. Less than half? Leave it.", "Total: about 10."],
             ["Shade full squares in one color, big parts in another.", "Cross out the small parts. Count the shaded: about 10."],
             "“When the parts are not halves, we estimate.”", [GR(7, 5)]),
        _sup(["Lay a 6 by 5 rectangle of paper over the triangle.", "Cut the rectangle on the lines of the triangle: the 2 side pieces fill the triangle.", "Half of 30 = 15."],
             ["Draw the 6 by 5 rectangle around the triangle.", "6 × 5 = 30. Half: 15."], "“The triangle is half of the rectangle around it.”",
             [GR(8, 6), {"k": "array", "rows": 5, "cols": 6, "showTotal": True}]),
    ],
    "youdo": [
        _cs(6, 4, 6, 5, (4, 4)), _cs(2, 4, 6, 3, (4, 2)),
        _sup(["Take 3 paper squares and 4 paper half squares.", "Join the halves in pairs: 2 squares.", "3 + 2 = 5."], ["Draw 3 squares and 4 half squares.", "Ring the halves in pairs."],
             "“4 halves make 2 squares.”", [GR(4, 4), {"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}]),
        _cs(15, 6, 8, 7, (6, 6)), _cs(12, 8, 10, 5, (8, 4)),
        _sup(["Count each triangle with paper squares and half squares.", "A: 8. B: 16. C: 8.", "Circle every 8."], ["Dot full squares, line half squares on each.", "A and C are halves of a 4 by 4 square."],
             "“Check every triangle. More than 1 can be right.”", [GR(9, 5)]),
        _sup(["Make a 4 by 4 square with 16 tiles.", "Lay a ruler on the diagonal: each side is 8.", "Draw that triangle."], ["Draw a 4 by 4 square lightly, then its diagonal.", "Or a rectangle 8 by 2 and its diagonal."],
             "“Think: half of 16 is 8.”", [GR(12, 6), {"k": "array", "rows": 4, "cols": 4, "showTotal": True}]),
        _sup(["Lay a 6 by 5 rectangle around the triangle: 30.", "Half is 15.", "Count full squares and big parts: about 15."], ["Shade full squares; cross out small parts.", "Some parts are not halves: estimate."],
             "“The parts are not all halves, so the answer is an estimate.”", [GR(8, 6)]),
    ],
    "exit": [_cs(6, 4, 6, 5, (4, 4)), _cs(6, 6, 8, 4, (6, 3))],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 8.", steps=["Find 10 × 8 = 80.", "Take away 1 eight: 72.", "Write 72."],
         point="9 × 8 is 1 group of 8 less than 10 × 8.", ell="Frame: “9 times 8 is 72.”",
         tier2="Multiplication chart: read down the 9s column to 8.", watch="Writing 81 or 64. Response: “10 eights take away 1 eight.”",
         tools=[{"k": "multchart", "col": 9, "row": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}],
         support=_sup(["Make 10 rows of 8 counters: 80.", "Take away 1 row: 72."], ["Draw a 9 by 8 array.", "80 − 8 = 72."],
                      "“9 eights is 1 eight less than 10 eights.”", [{"k": "array", "rows": 9, "cols": 8, "showTotal": True}])),
    _gd0(intro="In this box we find the area of a 6 cm by 3 cm rectangle.", steps=["Count 1 row: 6 squares.", "3 rows: 6 × 3 = 18.", "Write 18 square cm."],
         point="Area counts the squares inside: 3 rows of 6.", ell="Frame: “The area is 18 square cm.”",
         tier2="Squared paper: draw it and count.", watch="Writing 18 cm or 9. Response: “Count the squares inside.”",
         tools=[{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, GR(6, 3)],
         support=_sup(["Cover a 6 by 3 rectangle with square tiles.", "Count: 6, 12, 18."], ["Draw it on grid paper. Shade it.", "3 rows of 6 = 18."],
                      "“Area is the squares that cover it.”", [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}])),
    _gd0(intro="In this box we round 3,650 to the nearest thousand.", steps=["Find the thousands before and after: 3,000 and 4,000.", "The middle is 3,500. 3,650 is past it.", "Write 4,000."],
         point="3,650 is between 3,000 and 4,000 and past the middle, so it is closer to 4,000.", ell="Frame: “3,650 is closer to 4,000.”",
         tier2="Number line 3,000 to 4,000: mark 3,500.", watch="Writing 3,000 or 3,700. Response: “Which thousand is closer?”",
         tools=[{"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3650]}],
         support=_sup(["Build 3,650 with place value counters.", "Look at the hundreds: 6 hundreds is more than 5.", "Round up: 4,000."],
                      ["Number line 3,000 to 4,000. Mark 3,500 and 3,650.", "3,650 is past the middle."], "“Past the middle, so it rounds up.”",
                      [{"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3650]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,650"}])),
    _gd0(intro="In this box we divide 1,248 by 4.", steps=["Share 12 hundreds: 3 hundreds each.", "Share 4 tens: 1 ten each.", "Share 8 ones: 2 each. Write 312."],
         point="Division shares each place equally into 4 groups: 1,200 ÷ 4 = 300, 40 ÷ 4 = 10, 8 ÷ 4 = 2.", ell="Frame: “1,248 shared into 4 is 312.”",
         tier2="Place value counters shared into 4 rows.", watch="Writing 302 or 3,12. Response: “How many tens in each group?”",
         tools=[{"k": "column", "op": "÷", "a": "1,248", "b": 4, "layout": "short"}],
         support=_sup(["Build 1,248 with counters. Exchange 1 thousand for 10 hundreds.", "Share into 4 groups: 3 hundreds, 1 ten, 2 ones each."],
                      ["Bar model: 1,248 split into 4 equal parts.", "Each part: 312."], "“Share each place equally.”",
                      [{"k": "barmodel", "mode": "share", "total": 1248, "groups": 4, "each": "?", "answer": 312}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# geoboard grid array fractionbar (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 8, "b": 9, "split": [[8], [5, 4]]}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 3}, {"k": "multchart", "col": 6, "hit": [3, 6]}],
        [{"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3650]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,650"}, {"k": "zoomline", "n": "3500", "round": "1000"}],
        [{"k": "column", "op": "÷", "a": "1,248", "b": 4, "layout": "short"}, {"k": "barmodel", "mode": "share", "total": 1248, "groups": 4, "each": "?", "answer": 312}, {"k": "pvchart", "digits": "1,248", "cols": ["Th", "H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [0, 4]]], "show": ["area"]}, {"k": "grid", "cols": 5, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
        [{"k": "fractionbar", "den": 2, "shaded": 2}, {"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "2/2", "show": "?", "answer": "2/2"}]}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "total": 16}, {"k": "barbuilder", "story": "Half of 16 =", "target": {"mode": "equal", "groups": 2, "total": 16, "k": "barmodel"}}],
    ],
    "ido": [
        [{"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [0, 5]]], "show": ["area"]}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 4]]], "show": ["area"]}, {"k": "grid", "cols": 8, "rows": 4}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}],
        [{"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [0, 5]]], "show": ["area"]}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 7]]], "show": ["area"]}, {"k": "grid", "cols": 8, "rows": 7}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
        [{"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [0, 4]]], "show": ["area"]}, {"k": "grid", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
        [{"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [0, 5]]], "show": ["area"]}, {"k": "grid", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}],
        [{"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 6]]], "show": ["area"]}, {"k": "grid", "cols": 8, "rows": 6}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
    ],
    "youdo": [
        [{"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [0, 5]]], "show": ["area"]}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [0, 3]]], "show": ["area"]}, {"k": "grid", "cols": 6, "rows": 3}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [0, 4]]], "show": ["area"]}, {"k": "grid", "cols": 4, "rows": 4}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}],
        [{"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 7]]], "show": ["area"]}, {"k": "grid", "cols": 8, "rows": 7}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
        [{"k": "geoboard", "size": 11, "shapes": [[[0, 0], [10, 0], [0, 5]]], "show": ["area"]}, {"k": "grid", "cols": 10, "rows": 5}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}],
        [{"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [0, 5]]], "show": ["area"]}, {"k": "grid", "cols": 9, "rows": 5}, {"k": "array", "rows": 5, "cols": 9, "showTotal": True}],
        [{"k": "grid", "cols": 12, "rows": 6}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "perimeter", "sides": [12, 6, 12, 6], "show": "both", "units": True}],
        [{"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 6]]], "show": ["area"]}, {"k": "grid", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
    ],
    "exit": [
        [{"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [0, 5]]], "show": ["area"]}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 4]]], "show": ["area"]}, {"k": "grid", "cols": 8, "rows": 4}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}),
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "grid", "cols": 6, "rows": 3}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,650"}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3650]}),
        ({"k": "barmodel", "mode": "share", "total": 1248, "groups": 4, "each": "?", "answer": 312}, {"k": "column", "op": "÷", "a": "1,248", "b": 4, "layout": "short"}),
    ],
    "prereq": [
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 5, "rows": 4}),
        ({"k": "fractionbar", "den": 2, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "2/2", "show": "?", "answer": "2/2"}]}),
        ({"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 8, "rows": 4}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "grid", "cols": 6, "rows": 5}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 8, "rows": 7}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
        ({"k": "counters", "n": 30, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 4, "rows": 4}, {"k": "grid", "cols": 4, "rows": 4}),
        ({"k": "areatiles", "cols": 8, "rows": 7}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "areatiles", "cols": 10, "rows": 5}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}),
        ({"k": "areatiles", "cols": 9, "rows": 5}, {"k": "grid", "cols": 9, "rows": 5}),
        ({"k": "areatiles", "cols": 12, "rows": 6}, {"k": "grid", "cols": 12, "rows": 6}),
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 8, "rows": 4}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}),
    ],
})
