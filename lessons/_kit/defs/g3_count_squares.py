"""Grade 3 · Count squares.
Sources: WRM Y4 Autumn Block 3 (Area) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub). The area
of a shape is the number of squares inside it: count each square once (mark or number it, row by row); a rectangle
can be counted in rows (3 rows of 5 squares); 2 half squares make 1 whole square. No cm² and no formula yet. CCSS test
type added (gaps_by_lesson.md, 3.MD.C.6 MD Q6): "This is 1 square unit. Find the area of the shaded shape" on an
irregular shape. Test formats: 3-option multiple choice, "circle all", true or false with "Explain". Pictures are our
own: shapes shaded on squared paper, whole and half squares. Year build yb41 (24 Nov)."""
import svg
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, choices, TF, wq, Wm, calc, nc, lines,
                        labeled, area, rect_cells, unit_sq, row_of, INK, RED)

SQ = "The area is {B} squares."


def dots(rows, cols, r=16, gap=12):
    """an array of counters: rows of `cols`."""
    d = 2 * r + gap
    b = "".join(f'<circle cx="{6+r+c*d}" cy="{6+r+j*d}" r="{r}" fill="#2f6fd1" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                for j in range(rows) for c in range(cols))
    return svg._svg(12 + cols * d - gap, 12 + rows * d - gap, b)


def fills(s=34):
    """a rectangle filled with circles (gaps) and one filled with squares (no gaps)."""
    b, n = "", 4
    for i in range(n):
        for j in range(3):
            b += f'<circle cx="{6+s/2+i*s}" cy="{6+s/2+j*s}" r="{s/2-1}" fill="#f8cfca" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    b += f'<rect x="6" y="6" width="{n*s}" height="{3*s}" fill="none" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    A = svg._svg(12 + n * s, 12 + 3 * s, b)
    B = area(4, 3, rect_cells(0, 0, 4, 3), s=s, shade="#d6ecd0")
    return labeled([A, B], gap=50)


def minus(cells, *drop):
    return [c for c in cells if c not in drop]


S13 = [(1, 0), (2, 0), (4, 0), (1, 1), (2, 1), (3, 1), (4, 1), (2, 2), (3, 2), (4, 2), (5, 2), (4, 3), (5, 3)]
S9 = [(1, 0), (1, 1), (2, 1), (3, 1), (1, 2), (2, 2), (3, 2), (4, 2), (3, 3)]
S10 = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (4, 2), (4, 3)]
S18 = [(1, 0), (2, 0), (3, 0)] + rect_cells(1, 1, 5, 1) + rect_cells(1, 2, 6, 1) + rect_cells(3, 3, 4, 1)
S11 = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (4, 2), (4, 3)]
L8 = [(0, 0), (0, 1)] + rect_cells(0, 2, 3, 2)

WARM4 = [
    calc("6 × 3 =", "18", "Multiplication", "fluency"),
    Wm(big("1/2 + 1/2 = {B}"), "1", "1 half + 1 half = ___", "Fractions", "last week"),
    Wm(big("5 + 5 + 5 = {B} × 5"), "3", "5 + 5 + 5 = ___ × 5", "Repeated addition", "last month"),
    calc("456 − 120 =", "336", "Subtraction", "last term"),
]

L = dict(
    id="G3_Count_squares", warm_h=30, check_h=46,
    tools=["grid", "array", "fractionbar"],
    grade="Grade 3",
    title="Count squares",
    ican="I can find the area of a shape by counting squares.",
    ccss="3.MD.C.6, 2.G.A.2",
    wrm="WRM Year 4 · Autumn Block 3 · Step 2",
    prereq=[
        dict(q=wq("Complete.", dots(3, 4), "4 + 4 + 4 = {B}"), a="12", slide="3 rows of 4 counters: 4 + 4 + 4 = ___"),
        dict(q=wq("Circle the shape that fills the space with no gaps.", fills()) + choices(["A", "B"]), a="B (the squares)",
             slide="Which fills the rectangle with no gaps: circles or squares?"),
        dict(q=wq("What part is shaded?", area(1, 1, halves={(0, 0): "tl"}, s=110)) + choices(["1/2", "1/4"]), a="1/2",
             slide="What part of the square is shaded?"),
    ],
    intro=dict(
        vocab=[("area", "the space inside a shape, in squares"), ("square", "the unit we count"), ("row", "squares in a line across")],
        svg=area(7, 4, S13, s=44, nums={c: i + 1 for i, c in enumerate(sorted(S13, key=lambda t: (t[1], t[0])))}),
        rule="Count each square once. Mark it as you count. The number of squares is the area.",
        stem="There are ___ squares inside the shape. The area is ___ squares.",
    ),
    ido=[
        dict(prompt="Find the area of the rectangle.", svg=area(7, 6, rect_cells(1, 1, 5, 4), s=40), work=fr(SQ), a="20 squares",
             notes="Squares fill the shape with no gaps. Count each one once, row by row: 5, 10, 15, 20. The area is 20 squares."),
        dict(prompt="Number each square. Find the area.", svg=area(7, 4, S13, s=44, write=True), work=fr(SQ), a="13 squares",
             notes="This is not a rectangle, so count. Write 1, 2, 3 in each square, row by row, so no square is missed or counted twice. 13."),
        dict(prompt="Count the squares and the half squares. Find the area.", svg=area(6, 3, [(1, 1), (2, 1), (3, 1)], {(0, 1): "br", (4, 1): "bl"}, s=50),
             work=frs("{B} squares and {B} half squares.", SQ), a="3 squares and 2 half squares. The area is 4 squares.",
             notes="2 half squares fit together to make 1 whole square. 3 + 1 = 4 squares."),
    ],
    wedo=[
        dict(prompt="Count the rows. Find the area.", svg=area(7, 5, rect_cells(1, 1, 5, 3), s=40),
             work=frs("{B} rows of {B} squares.", SQ), a="3 rows of 5 squares. The area is 15 squares.",
             notes="3 rows of 5: 5, 10, 15. Rows work because it is a rectangle."),
        dict(prompt="Find the area of the shape.", svg=area(6, 4, S9, s=44), work=fr(SQ), a="9 squares",
             notes="Number each square: 1 in the top row, 3, 4, 1. 1 + 3 + 4 + 1 = 9."),
        dict(prompt="Circle the shape with an area of 6 squares.",
             svg=labeled([area(3, 3, rect_cells(0, 0, 2, 3), s=36), area(3, 3, [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)], s=36),
                          area(3, 3, minus(rect_cells(0, 0, 3, 3), (2, 0), (2, 1)), s=36)], gap=40),
             work=choices(["A", "B", "C"]), a="A (6 squares). B is 5, C is 7.", notes="Count each shape: A 6, B 5, C 7."),
        dict(prompt="Jassim says: “The area is 5 × 3 = 15 squares.” Circle True or False. Explain.", svg=area(7, 5, minus(rect_cells(1, 1, 5, 3), (4, 1), (5, 1)), s=40),
             work=TF + fr("I know because ___.") + lines(1), a="False. It is not a whole rectangle: 2 squares are missing. The area is 13 squares.",
             notes="Rows only work for a whole rectangle. 2 squares are missing, so count: 3 + 5 + 5 = 13."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area of the rectangle.", svg=area(6, 5, rect_cells(1, 1, 4, 3), s=40), work=fr(SQ), a="12 squares"),
        dict(stars=1, prompt="Number each square. Find the area.", svg=area(6, 4, S10, s=44, write=True), work=fr(SQ), a="10 squares"),
        dict(stars=1, prompt="Count the rows. Find the area.", svg=area(8, 4, rect_cells(1, 1, 6, 2), s=40), work=frs("{B} rows of {B} squares.", SQ),
             a="2 rows of 6 squares. The area is 12 squares."),
        dict(stars=2, prompt="This is 1 square unit. Find the area of the shaded shape.", svg=row_of([unit_sq(40, 24, "= 1 square unit"), area(8, 4, S18, s=48)], 20),
             work=fr("The area is {B} square units."), a="18 square units"),
        dict(wide=True, stars=2, prompt="Count the squares and the half squares. Find the area.", svg=area(7, 4, rect_cells(2, 1, 3, 2), {(1, 1): "br", (5, 2): "tl"}, s=44),
             work=frs("{B} squares and {B} half squares.", SQ), a="6 squares and 2 half squares. The area is 7 squares."),
        dict(stars=2, prompt="Circle all the shapes with an area of 8 squares.",
             svg=labeled([area(4, 4, rect_cells(0, 1, 4, 2), s=34), area(4, 4, L8, s=34), area(4, 4, minus(rect_cells(0, 0, 3, 3), (2, 0), (2, 1)), s=34)], gap=34),
             work=choices(["A", "B", "C"]), a="A and B (C is 7)"),
        dict(stars=3, prompt="Mo says: “A and B have the same area. They both have 6 squares.” Is Mo right? Explain.",
             svg=labeled([area(3, 2, rect_cells(0, 0, 3, 2), s=30), area(3, 2, rect_cells(0, 0, 3, 2), s=56)], gap=50),
             work=choices(["yes", "no"]) + fr("I know because ___.") + lines(1),
             a="No. The squares in B are bigger, so B covers more space. Area must be counted in squares of the same size."),
        dict(stars=3, prompt="Draw 2 different shapes. Each has an area of 6 squares.", svg=area(10, 4, s=34, write=True),
             a="Any 2 different shapes of 6 joined squares, e.g. 2 rows of 3 and a line of 6."),
    ],
    exit=[
        dict(wide=True, prompt="Find the area of the shape.", svg=area(6, 4, S11, s=44), work=fr(SQ), a="11 squares"),
        dict(wide=True, prompt="A rectangle has 3 rows of 4 squares. Find the area.", work=fr(SQ), a="12 squares"),
    ],
)
L["student_intro"] = "In this lesson we will find the area of a shape. We count the squares inside it."
finish_warm(L, WARM4, "Give counters for box 1, fraction strips for box 2, cubes for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 3 · Step 2 · Count squares"
L["guide_url"] = "https://drive.google.com/file/d/1Wwrnd-gwJ0LcBaE8BgNZgKlIHzmBVtx5/view"
L["guide"] = guide(
    one="The area of a shape is the number of unit squares inside it, counted once each, row by row: “There are ___ squares inside the shape, so the area is ___ squares.”",
    dnm="count each square once: mark or number it. Rows (3 rows of 5) only work for a whole rectangle. 2 half squares make 1 square.",
    model="A shape on squared paper; number each square as you count it, row by row.",
    avoid="cm² and the length × width formula (later steps); using rows on a shape that is not a whole rectangle; squares of different sizes.",
    strands=["multiplication (fluency)", "fractions (last week)", "repeated addition (last month)", "subtraction (last term)"],
    checks=["4 + 4 + 4 = 12.", "Squares fill with no gaps.", "Half is shaded."],
    gate="if students cannot say area is the space a shape covers, stop: fill a rectangle with sticky notes in rows and count them before counting on a grid.",
    vocab=[("area", "the space inside a shape, in squares"), ("square", "the unit we count"), ("row", "squares in a line across")],
    words=["“Count the squares to find the area.”", "“How do you know you counted each square once?”", "“How many rows? How many in each row?”",
           "“2 half squares make 1 whole square.”"],
    routine="Mark each square, count row by row, say the area with the unit “squares”.",
    route=["Squares fill with no gaps; circles leave gaps.", "Count a rectangle: the area is 20 squares.", "Number each square of a shape that is not a rectangle.",
           "Rows of squares for a rectangle: 3 rows of 5.", "Half squares: 2 halves make 1 square.", "Rows for rectangles; count for other shapes."],
    ido_watch=["<b>Misses or double-counts:</b> “Number each square as you count it.”", "<b>Counts a half square as 1:</b> “Pair the halves: 2 halves make 1.”"],
    talk="Partner A counts aloud and marks each square. Partner B checks with a different color. Swap.",
    wedo_watch=["<b>Uses 5 × 3 on a shape that is not a rectangle:</b> “Is it a whole rectangle? Count the squares.”", "<b>Says “13” with no unit:</b> “13 what? Say squares.”"],
    stuck="Shade 1 row, count it, then count the rows. Or number every square 1, 2, 3.",
    indep="Check every student's first ★ problem within 2 minutes. Pencils to mark squares. Read each question aloud.",
    skip="Protect: count squares carefully and say the area. Leave half squares and different-sized squares until counting is secure.",
    exits=["11 squares: counts a shape square by square.", "12 squares: 3 rows of 4, no picture."],
    show="Show the 13-square shape. “Jassim says 5 × 3 = 15. Is he right? How do you know?”",
    stems="“There are ___ squares inside the shape.” “The area is ___ squares.” “___ rows of ___ squares.”",
    support="Squared paper, sticky notes, square tiles, colored pencils to mark counted squares.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: area, square, row.",
                      point="Area is the space a shape covers. We measure it by counting equal squares, each one once.",
                      ell="Point and say: “This is 1 square.” Trace a row with a finger: “row”. Students echo each word.",
                      student="“There are 13 squares inside the shape. The area is 13 squares.” Rehearse: choral, partner, on your own.",
                      tier2="Cover the shape with square tiles first, count the tiles, then count the squares on paper.",
                      watch="Students who count grid lines or corners. Response: “Count the squares inside.”")

GR = lambda c=8, r=6: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
attach(L, {
    "prereq": [
        N("In this problem we add equal rows.", "3 rows of 4 is 4 + 4 + 4 = 12.", ["Count 1 row: 4.", "Add the rows: 4, 8, 12.", "Write 12."], "Frame: “3 rows of 4 is 12.”",
          "Use counters in rows.", "Writing 7 (4 + 3). Response: “How many rows? Add 4 each time.”", tools=[AR(3, 4)]),
        N("In this problem we find what fills a space.", "Squares fit together with no gaps; circles leave gaps.", ["Look at A: gaps.", "Look at B: no gaps.", "Circle B."],
          "Frame: “Squares leave no gaps.”", "Try to fill a box with coins, then with square tiles.", "Circling A. Response: “Do you see the gaps?”",
          stuck="Gate: if area is not “the space inside”, fill a rectangle with sticky notes first.", tools=[GR(4, 3)]),
        N("In this problem we find a half.", "The line cuts the square into 2 equal parts: 1 half.", ["Count the parts: 2.", "1 is shaded.", "Circle 1 half."],
          "Frame: “1 half is shaded.”", "Fold a paper square corner to corner.", "Circling 1 quarter. Response: “How many equal parts?”", tools=[{"k": "fractionbar", "den": 2, "shaded": 1}]),
    ],
    "ido": [
        N("In this problem we count a rectangle.", "Area is the number of squares inside; count each once, row by row.", ["Count row 1: 5.", "Count on in 5s: 10, 15, 20.", "The area is 20 squares."],
          "Point to 1 square: “1 square”.", "Cover with square tiles.", "Counting the lines. Response: “Count the squares inside.”",
          say="“Count the squares to find the area.”", student="“The area is 20 squares.”", tools=[GR(7, 6)]),
        N("In this problem the shape is not a rectangle.", "Number each square so none is missed or counted twice.", ["Start top left.", "Write 1, 2, 3 in each square, row by row.", "The last number: 13."],
          "Frame: “There are 13 squares inside the shape.”", "Put a counter on each square.", "Getting 12 or 14. Response: “Did you number every square once?”",
          say="“How do you know you counted each square once?”", tools=[GR(7, 4)]),
        N("In this problem there are half squares.", "2 half squares fit together to make 1 whole square.", ["Count the whole squares: 3.", "Count the halves: 2.", "2 halves = 1 square.", "3 + 1 = 4 squares."],
          "Frame: “2 half squares make 1 square.”", "Cut a paper square in half and join the halves.", "Saying 5 squares. Response: “Is a half a whole square?”", tools=[GR(6, 3)]),
    ],
    "wedo": [
        N("In this problem we count rows.", "A rectangle has equal rows: 3 rows of 5 = 15.", ["Count the rows: 3.", "Count 1 row: 5.", "5, 10, 15."], "Frame: “3 rows of 5 squares.”",
          "Trace each row with a finger.", "Writing 5 rows of 3. Response: “A row goes across.”", tools=[AR(3, 5)]),
        N("In this problem we count a shape.", "Number each square, row by row: 9.", ["Row 1: 1.", "Row 2: 3.", "Row 3: 4. Row 4: 1.", "9 squares."], "Partner A counts, B checks.",
          "Put a counter on each square.", "Missing the 1 square at the bottom. Response: “Check every row.”", tools=[GR(6, 4)]),
        N("In this problem we choose the shape.", "Count each shape and match 6.", ["A: 6.", "B: 5.", "C: 7.", "Circle A."], "Read each letter aloud.",
          "Count with a pencil dot in each square.", "Circling C (looks biggest). Response: “Count, do not guess.”", tools=[GR(3, 3)]),
        N("In this problem we check Jassim.", "5 × 3 is for a whole rectangle; 2 squares are missing, so it is 13.", ["Is it a whole rectangle? No.", "Count: 3 + 5 + 5.", "13: False."],
          "Frame: “False, because ___.”", "Cover the shape with tiles; count them.", "Agreeing with Jassim. Response: “Are all 15 squares shaded?”",
          reveals="Knows rows only work for rectangles.", tools=[GR(7, 5)]),
    ],
    "youdo": [
        N("In this problem we count a rectangle.", "4 squares in a row, 3 rows: 12.", ["Count 1 row: 4.", "Count on: 8, 12.", "12 squares."], "Frame: “The area is 12 squares.”",
          "Mark each square.", "Writing 14 (counts edges). Response: “Count the squares inside.”", tell="“Count each square once.”", tools=[AR(3, 4)]),
        N("In this problem we count a shape.", "Number each square: 10.", ["Start top left.", "Number row by row.", "10 squares."], "Frame: “There are 10 squares.”",
          "Counter on each square.", "Getting 9. Response: “Did you number every square?”", tell="“Write a number in each square.”", tools=[GR(6, 4)]),
        N("In this problem we count rows.", "2 rows of 6 = 12.", ["Rows: 2.", "In each row: 6.", "6, 12."], "Frame: “2 rows of 6 squares.”",
          "Trace each row.", "Writing 6 rows of 2. Response: “A row goes across.”", tell="“How many rows? How many in each row?”", tools=[AR(2, 6)]),
        N("In this problem we find area in square units.", "1 square unit is 1 square; count every shaded square: 18.", ["Look at the key: 1 square unit.", "Number each square.", "18 square units."],
          "Pre-teach “square unit” = 1 square.", "Shade 1 row at a time.", "Getting 17 or 19. Response: “Number each square.”", tell="“Square unit means 1 square.”", tools=[GR(8, 4)]),
        N("In this problem there are half squares.", "6 whole squares and 2 halves; 2 halves make 1: 7.", ["Whole squares: 6.", "Half squares: 2.", "2 halves = 1.", "7 squares."],
          "Frame: “2 halves make 1 square.”", "Cut and join paper halves.", "Saying 8. Response: “Is a half a whole square?”", tell="“Pair the halves.”", tools=[GR(7, 4)]),
        N("In this problem we circle all that fit.", "Count each shape: A 8, B 8, C 7. Circle A and B.", ["Count A.", "Count B.", "Count C.", "Circle every 8."],
          "Read: “circle ALL”.", "Dot each square.", "Circling only A. Response: “Check every shape.”", tell="“There can be more than 1 answer.”", tools=[GR(4, 4)]),
        N("In this problem we check Mo's idea.", "B's squares are bigger, so B covers more space, even with 6 squares each.", ["Both have 6 squares.", "B's squares are bigger.", "No: B has more area."],
          "Frame: “No, because the squares in B are bigger.”", "Lay A on top of B.", "Saying yes (both 6). Response: “Are the squares the same size?”",
          tell="“Look at the size of the squares.”", reveals="Area needs equal squares. Skip if overloaded.", tools=[GR(6, 4)]),
        N("In this problem we draw shapes.", "Any 6 squares joined edge to edge make an area of 6 squares.", ["Shade 6 joined squares.", "Count: 6.", "Draw a different 6."],
          "Frame: “My shape has an area of 6 squares.”", "Build with 6 tiles first.", "Shading 6 squares that do not touch. Response: “Join them edge to edge.”",
          tell="“Count to 6 as you shade.”", reveals="Same area, different shape. Skip if overloaded.", tools=[GR(12, 5)]),
    ],
    "exit": [
        N("In this problem we count a shape.", "11.", ["Number each square.", "11 squares."], "Read the question aloud.", "Read aloud; no prompting.",
          "Getting 10 or 12. Note it.", reveals="Counts squares systematically."),
        N("In this problem there is no picture.", "3 rows of 4: 4, 8, 12.", ["4 in a row.", "3 rows: 12."], "Read the question aloud.", "Read aloud.",
          "Writing 7 (3 + 4). Note it for tomorrow.", reveals="Uses rows to find area."),
    ],
})
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, ARR, GRID, FB, MULT  # noqa: E402


def cover(n, cols, rows, extra=None):
    """support card: count the squares that cover a shape."""
    return S([f"Cover the shape with square tiles. No gaps, no overlaps.", "Move each tile off as you count it.", f"Count the tiles: {n}."],
             ["Draw the shape on grid paper.", "Write 1, 2, 3 … in each square. Check off as you go.", f"The last number is the area: {n} squares."],
             "“Area is how many squares cover the shape.”", [GRID(cols, rows)], extra)


def rows(r, c):
    return S([f"Make {r} rows of {c} square tiles.", f"Count in {c}s, one row at a time: " + ", ".join(str(c * i) for i in range(1, r + 1)) + "."],
             [f"Draw a {r} by {c} rectangle on grid paper.", f"Write {c} at the end of each row. Add the rows."],
             f"“{r} rows of {c} squares.”", [ARR(r, c, showTotal=True), GRID(c, r)])


done(L, warm=[
    wmul(6, 3),
    W("In this box we add 1 half and 1 half.", ["Fold a strip in half. Shade 1 half.", "Shade the other half.", "2 halves make 1 whole."],
      "2 halves make 1 whole.", "Frame: “1 half and 1 half is ___ whole.”", "Fold a paper strip in half and shade both parts.",
      "Writing 2 halves only, or 2. Response: “How many wholes is that?”", [FB(2, 2)],
      S(["Cut a paper circle in half.", "Put the 2 halves together: 1 whole circle."], ["Draw a bar in 2 parts. Shade both.", "The whole bar is shaded: 1."],
        "“2 halves make 1 whole.”", [FB(2, 2)])),
    W("In this box we write 5 + 5 + 5 as 3 × 5.", ["Count the 5s: 1, 2, 3.", "3 lots of 5.", "5 + 5 + 5 = 3 × 5."],
      "Adding the same number again and again is multiplying.", "Frame: “5 + 5 + 5 is ___ lots of 5.”", "Make 3 groups of 5 cubes.",
      "Writing 15 in the box. Response: “How many 5s are there?”", [ARR(3, 5, showTotal=True)],
      S(["Make 3 towers of 5 cubes.", "Count the towers: 3. Each tower is 5."], ["Draw 3 rows of 5 dots.", "Write 5 by each row. 3 rows."],
        "“3 groups of 5 is 3 × 5.”", [ARR(3, 5, showTotal=True), MULT(5, 3)])),
    wsub(456, 120),
], sup={
    "prereq": [
        rows(3, 4),
        S(["Try to cover a rectangle with coins, then with square tiles.", "The coins leave gaps. The squares fit with no gaps."], ["Draw circles in a rectangle: see the gaps.", "Draw squares: no gaps."],
          "“Squares fit together with no gaps.”", [GRID(4, 3)]),
        S(["Fold a paper square in half. Shade 1 part.", "2 equal parts, 1 shaded: 1 half."], ["Draw a square. Split it in 2 equal parts. Shade 1.", "Write 1/2."], "“2 equal parts. 1 is shaded.”", [FB(2, 1)]),
    ],
    "ido": [
        rows(4, 5),
        cover(13, 7, 4),
        S(["Cover the shape with tiles. Cut 2 tiles in half for the half squares.", "Put the 2 halves together: 1 whole square.", "3 squares + 1 square = 4 squares."],
          ["Count the whole squares: 3.", "Pair the half squares: 2 halves = 1 square."], "“2 half squares make 1 whole square.”", [GRID(6, 3)]),
    ],
    "wedo": [
        rows(3, 5),
        cover(9, 6, 4),
        S(["Build each shape with tiles: A, B and C.", "Count the tiles in each: A 6, B 5, C 7."], ["Number the squares in each shape.", "Circle the shape whose last number is 6."],
          "“Count every square once.”", [GRID(3, 3)]),
        S(["Build 5 rows of 3 tiles: 15.", "Take away the 2 missing tiles: 13."], ["Draw the 5 by 3 rectangle. Cross out the 2 missing squares.", "15 − 2 = 13 squares."],
          "“It is not a full rectangle. Count what is there.”", [GRID(7, 5), ARR(5, 3, showTotal=True)]),
    ],
    "youdo": [
        rows(3, 4),
        cover(10, 6, 4),
        rows(2, 6),
        cover(18, 8, 4, "Count the full rows first, then the extra squares."),
        S(["Cover the shape with tiles. Cut 2 tiles in half for the half squares.", "6 whole squares. 2 halves make 1 more: 7 squares."], ["Count the whole squares: 6.", "Pair the half squares: 1 square."],
          "“2 half squares make 1 square.”", [GRID(7, 4)]),
        S(["Build each shape with tiles: A, B and C.", "Count the tiles: A 8, B 8, C 7."], ["Number the squares in each shape.", "Circle each shape whose last number is 8."], "“Count every square once.”", [GRID(4, 4)]),
        S(["Cover shape A with small tiles and shape B with big tiles.", "Lay A on top of B: B covers more space."], ["Draw both shapes on the same grid paper.", "Count B in the small squares."],
          "“We can only compare areas in squares of the same size.”", [GRID(6, 4)]),
        S(["Take 6 square tiles.", "Make 2 different shapes. Each tile touches another along a full side."], ["Shade 6 squares on grid paper: 2 rows of 3.", "Shade 6 more in a new shape: a line of 6."],
          "“Any shape of 6 squares has an area of 6 squares.”", [GRID(12, 5)]),
    ],
    "exit": [cover(11, 6, 4), rows(3, 4)],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [6]}, {"k": "multchart", "col": 3, "hit": [6, 3]}],
        [{"k": "fractionbar", "den": 2, "shaded": 2}, {"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "2/2", "show": "?"}]}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5, "ask": [3]}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "base10", "a": 456, "b": 120, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 456, "b": 120, "mode": "steps"}, {"k": "pvchart", "digits": 456}],
    ],
    "prereq": [
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 1}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}],
    ],
    "ido": [
        [{"k": "grid", "cols": 7, "rows": 6}, {"k": "areatiles", "cols": 7, "rows": 6}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 6], [0, 6]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 7, "rows": 4}, {"k": "areatiles", "cols": 7, "rows": 4}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 3}, {"k": "areatiles", "cols": 6, "rows": 3}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 5, "rows": 3}, {"k": "areatiles", "cols": 5, "rows": 3}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "areatiles", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 3, "rows": 3}, {"k": "areatiles", "cols": 3, "rows": 3}, {"k": "geoboard", "size": 4, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "areatiles", "cols": 7, "rows": 5}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 5], [0, 5]]], "show": ["area", "perimeter"]}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "areatiles", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 2}, {"k": "areatiles", "cols": 6, "rows": 2}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 2], [0, 2]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 8, "rows": 4}, {"k": "areatiles", "cols": 8, "rows": 4}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 7, "rows": 4}, {"k": "areatiles", "cols": 7, "rows": 4}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 4}, {"k": "areatiles", "cols": 4, "rows": 4}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "areatiles", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 12, "rows": 5}, {"k": "areatiles", "cols": 12, "rows": 5}, {"k": "array", "rows": 5, "cols": 12, "showTotal": True}],
    ],
    "exit": [
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "areatiles", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 3, "showTotal": True}, {"k": "array", "rows": 6, "cols": 3, "showTotal": True}),
        ({"k": "fractionbar", "den": 2, "shaded": 2}, {"k": "fractionbar", "den": 2, "shaded": 2}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "base10", "a": 456, "b": 120, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 456}),
    ],
    "prereq": [
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 7, "rows": 6}, {"k": "grid", "cols": 7, "rows": 6}),
        ({"k": "areatiles", "cols": 7, "rows": 4}, {"k": "grid", "cols": 7, "rows": 4}),
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "grid", "cols": 6, "rows": 3}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 5, "rows": 3}, {"k": "grid", "cols": 5, "rows": 3}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "areatiles", "cols": 3, "rows": 3}, {"k": "grid", "cols": 3, "rows": 3}),
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "areatiles", "cols": 6, "rows": 2}, {"k": "grid", "cols": 6, "rows": 2}),
        ({"k": "areatiles", "cols": 8, "rows": 4}, {"k": "grid", "cols": 8, "rows": 4}),
        ({"k": "areatiles", "cols": 7, "rows": 4}, {"k": "grid", "cols": 7, "rows": 4}),
        ({"k": "areatiles", "cols": 4, "rows": 4}, {"k": "grid", "cols": 4, "rows": 4}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "areatiles", "cols": 12, "rows": 5}, {"k": "grid", "cols": 12, "rows": 5}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('wedo', 2), ('youdo', 3)], 46, 150)
