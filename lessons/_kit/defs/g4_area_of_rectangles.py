"""Grade 4 · Area of rectangles.
Sources: WRM Y5 Spring Block 4 (Perimeter and area) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). A rectangle is rows of equal squares, so its area is length × width (rows × squares
in each row), in square units (square cm, square m). From squares on a grid to labeled rectangles. CCSS test types
added (gaps_by_lesson.md, 4.MD.A.3 MD Q4): "Find the area AND the perimeter" of a 9 cm by 3 cm rectangle (We Do and
You Do); the G3 MD Q8 area word problem with no picture (rug 9 feet by 8 feet). Test formats: "circle all", true or
false with "Explain". Pictures are our own: rectangles on squared paper and labeled rectangles. Year build yb51."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows, TF,
                        lines, yes_no, finish, area, rect_cells, rect, angle)

GR = lambda c=8, r=6: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MUL = "{B} × {B} = {B}"
SQ = lambda u: fr("Area = {B} square&nbsp;" + u)

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication", "fluency"),
    Wm(wq("Is a 95° angle acute or obtuse?", angle(95, L=110)) + choices(["acute", "obtuse"]), "obtuse", "Is a 95° angle acute or obtuse?", "Angles", "last week"),
    Wm(big("0.7 = {B} tenths"), "7", "0.7 = ___ tenths", "Decimals", "last month"),
    calc("36 × 4 =", "144", "Multiplication", "last term"),
]

L = dict(
    id="G4_Area_of_rectangles", warm_h=30, check_h=46,
    tools=["grid", "array", "multchart"],
    grade="Grade 4",
    title="Area of rectangles",
    ican="I can find the area of a rectangle: length × width.",
    ccss="4.MD.A.3, 3.MD.C.7",
    wrm="WRM Year 5 · Spring Block 4 · Step 4",
    prereq=[
        dict(q=wq("How many squares are shaded?", area(5, 3, rect_cells(0, 0, 4, 2), s=30), "{B} squares"), a="8", slide="How many squares are shaded?"),
        dict(q=big("6 × 4 = {B}"), a="24", slide="6 × 4 = ___"),
        dict(q=big("3 rows of 5 = {B}"), a="15", slide="3 rows of 5 is ___"),
    ],
    intro=dict(
        vocab=[("area", "the space inside a shape, in squares"), ("length", "how long the rectangle is"), ("width", "how wide the rectangle is")],
        svg=area(8, 5, rect_cells(1, 1, 6, 3), s=40),
        rule="A rectangle is rows of equal squares. Area = length × width. Write the unit: square cm.",
        stem="There are ___ rows of ___ squares. ___ × ___ = ___. The area is ___ square cm.",
    ),
    ido=[
        dict(prompt="Each square is 1 square cm. Find the area.", svg=area(8, 5, rect_cells(1, 1, 6, 3), s=40),
             work=frs("{B} rows of {B} squares.", MUL) + SQ("cm"), a="3 rows of 6. 3 × 6 = 18. 18 square cm.",
             notes="Count 1 row: 6. Count the rows: 3. 3 rows of 6 is 3 × 6 = 18. No need to count every square."),
        dict(prompt="Find the area of the rectangle.", svg=rect(6, 4, "6 cm", "4 cm"), work=fr(MUL) + SQ("cm"), a="6 × 4 = 24. 24 square cm.",
             notes="No squares drawn. Imagine them: 4 rows of 6. Length × width: 6 × 4 = 24 square cm."),
        dict(prompt="Find the area of the rectangle.", svg=rect(6, 2, "12 mm", "4 mm"), work=fr(MUL) + SQ("mm"), a="12 × 4 = 48. 48 square mm.",
             notes="Same rule, new unit: mm. 12 × 4 = 48 square mm."),
    ],
    wedo=[
        dict(prompt="Each square is 1 square cm. Find the area.", svg=area(9, 4, rect_cells(1, 1, 7, 2), s=40), work=fr(MUL) + SQ("cm"),
             a="2 × 7 = 14. 14 square cm.", notes="2 rows of 7: 2 × 7 = 14."),
        dict(prompt="Find the area of the rectangle.", svg=rect(8, 5, "8 cm", "5 cm", unit=28), work=fr(MUL) + SQ("cm"), a="8 × 5 = 40. 40 square cm.",
             notes="Length 8, width 5: 8 × 5 = 40 square cm."),
        dict(prompt="Find the area and the perimeter of the rectangle.", svg=rect(9, 3, "9 cm", "3 cm", unit=34),
             work=fr("Area = {B} square&nbsp;cm") + fr("Perimeter = {B} cm"), a="Area: 9 × 3 = 27 square cm. Perimeter: 9 + 3 + 9 + 3 = 24 cm.",
             notes="Area is the space inside: 9 × 3 = 27 square cm. Perimeter is the distance around: 9 + 3 + 9 + 3 = 24 cm."),
        dict(prompt="Tiny says: “A 4 cm by 3 cm rectangle has an area of 7 square cm.” Circle True or False. Explain.", svg=rect(4, 3, "4 cm", "3 cm", unit=34),
             work=TF + fr("I know because ___.") + lines(1), a="False. Tiny added. 4 × 3 = 12 square cm.",
             notes="3 rows of 4 squares is 12, not 7. Area is length × width, not length + width."),
    ],
    youdo=[
        dict(stars=1, prompt="Each square is 1 square cm. Find the area.", svg=area(6, 5, rect_cells(1, 1, 4, 3), s=40), work=fr(MUL) + SQ("cm"), a="3 × 4 = 12. 12 square cm."),
        dict(stars=1, prompt="Find the area of the rectangle.", svg=rect(5, 2, "5 cm", "2 cm", unit=40), work=fr(MUL) + SQ("cm"), a="5 × 2 = 10. 10 square cm."),
        dict(stars=1, prompt="Complete.", work=fr("3 rows of 6 squares.") + fr(MUL) + fr("The area is {B} squares."), a="3 × 6 = 18. 18 squares."),
        dict(stars=2, prompt="Find the area of the rectangle.", svg=rect(9, 4, "9 m", "4 m", unit=28), work=fr(MUL) + SQ("m"), a="9 × 4 = 36. 36 square m."),
        dict(stars=2, wide=True, prompt="Find the area and the perimeter of the rectangle.", svg=rect(7, 5, "7 cm", "5 cm", unit=30),
             work=fr("Area = {B} square&nbsp;cm") + fr("Perimeter = {B} cm"), a="Area: 7 × 5 = 35 square cm. Perimeter: 7 + 5 + 7 + 5 = 24 cm."),
        dict(stars=2, wide=True, prompt="Which rectangles have an area of 24 square cm? Circle all that apply.",
             work=mc(["6 cm by 4 cm", "12 cm by 2 cm", "5 cm by 5 cm", "8 cm by 3 cm"]), a="a), b) and d)"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Square A has sides of 6 cm. Rectangle B has the same area. B is 9 cm long. 1. Find the area of A. 2. Find the width of B.",
             a="A: 6 × 6 = 36 square cm. B: 9 × ___ = 36, so the width is 4 cm."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A classroom rug is 9 feet long and 8 feet wide. Find the area of the rug.", a="9 × 8 = 72 square feet"),
    ],
    exit=[
        dict(prompt="Find the area of the rectangle.", svg=rect(7, 6, "7 cm", "6 cm", unit=24), work=fr(MUL) + SQ("cm"), a="7 × 6 = 42. 42 square cm."),
        dict(prompt="A garden is 10 m long and 3 m wide. Find the area.", work=fr(MUL) + SQ("m"), a="10 × 3 = 30. 30 square m."),
    ],
)
L["student_intro"] = "In this lesson we will find the area of a rectangle. We multiply the length by the width."
finish_warm(L, WARM4, "Multiplication chart for box 1; a paper right angle for box 2; a tenths strip for box 3; base 10 or grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 4 · Step 4 · Area of rectangles"
L["guide_url"] = "https://drive.google.com/file/d/109WMJygjm0IriCzS3Ghdff1PMXXWzsy5/view"
L["guide"] = guide(
    one="A rectangle is rows of equal squares, so its area is length × width: “There are 3 rows of 6 squares. 3 × 6 = 18. The area is 18 square cm.”",
    dnm="area is squares inside (multiply, square units); perimeter is the distance around (add, cm). Always write the unit.",
    model="A rectangle on squared paper (rows of squares), then the same rectangle with only its side lengths labeled.",
    avoid="Rectilinear shapes and area of triangles (later steps). Adding the length and the width for area.",
    strands=["multiplication (fluency)", "angles (last week)", "decimals (last month)", "multiplication (last term)"],
    checks=["Counts 8 squares.", "6 × 4 = 24.", "3 rows of 5 = 15."],
    gate="if students count squares one by one, stop: build a rectangle with square tiles in rows and count the rows first.",
    vocab=[("area", "the space inside a shape, in squares"), ("length", "how long the rectangle is"), ("width", "how wide the rectangle is")],
    words=["“How many squares in 1 row? How many rows?”", "“Rows times squares in each row.”", "“What is the unit? Square cm.”",
           "“Area is inside. Perimeter is around.”"],
    routine="Find the length → find the width → multiply → write the unit (square cm) → say the stem.",
    route=["Rows of squares on a grid: 3 rows of 6 = 18.", "No squares drawn: 6 cm by 4 cm, 6 × 4 = 24 square cm.", "Other units: 12 mm by 4 mm = 48 square mm.",
           "Area and perimeter of one rectangle: multiply vs add.", "Tiny adds: why area is not length + width."],
    ido_watch=["<b>Counts every square:</b> “Count 1 row. Count the rows. Multiply.”", "<b>Writes cm, not square cm:</b> “Area is squares. Say square cm.”"],
    talk="Partner A points to 1 row and says how many squares; partner B says how many rows and the multiplication. Swap.",
    wedo_watch=["<b>Mixes area and perimeter:</b> “Inside: multiply. Around: add all 4 sides.”", "<b>Adds 4 + 3:</b> “Draw the squares: 3 rows of 4.”"],
    stuck="Draw the grid lines inside a labeled rectangle; count 1 row, then the rows.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on desks. ★★★ problems have grid paper for working.",
    skip="Protect: area = length × width with the unit. Leave the same-area square and the rug word problem (★★★) until the rule is secure.",
    exits=["7 cm by 6 cm = 42 square cm: multiplies and writes the unit.", "Garden 10 m by 3 m = 30 square m: no picture."],
    show="Show Tiny's 7 square cm. “Draw the squares. How many are there really?”",
    stems="“There are ___ rows of ___ squares.” “___ × ___ = ___.” “The area is ___ square cm.” “The perimeter is ___ cm.”",
    support="Square tiles, 1 cm squared paper, multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: area, length, width.",
                      point="Each row of a rectangle has the same number of squares, so rows × squares in a row gives the area: length × width.",
                      ell="Trace the length with a finger: “length”. Trace the width: “width”. Shade the inside: “area”. Students echo.",
                      student="“There are 3 rows of 6 squares. 3 × 6 = 18. The area is 18 square cm.” Choral, partner, alone.",
                      tier2="Build the rectangle with square tiles in rows before using the rule.",
                      watch="Students who add the length and width. Response: “Draw the rows. How many squares?”")

attach(L, {
    "prereq": [
        N("In this problem we count squares.", "Area is the number of squares inside: 2 rows of 4 = 8.", ["Count row 1: 4.", "Count row 2: 4.", "8 squares."],
          "Frame: “There are 8 squares.”", "Put a counter on each square.", "Counting 10 (counts edges). Response: “Count the squares inside.”", tools=[GR(5, 3)]),
        N("In this problem we multiply.", "6 × 4 = 24: 4 groups of 6.", ["Count in 6s 4 times.", "24."], "Frame: “6 times 4 is 24.”", "Multiplication chart.",
          "Writing 10. Response: “Times, not plus.”", tools=[{"k": "multchart", "col": 6}]),
        N("In this problem we use rows.", "3 rows of 5 is 3 × 5 = 15.", ["5, 10, 15.", "15."], "Frame: “3 rows of 5 is 15.”", "Build with cubes.",
          "Writing 8. Response: “3 rows, 5 in each.”", stuck="Gate: if rows are not secure, build rows with square tiles.", tools=[AR(3, 5)]),
    ],
    "ido": [
        N("In this problem we use rows on a grid.", "Every row has 6 squares, so 3 rows is 3 × 6 = 18 square cm, no need to count each one.",
          ["Count 1 row: 6.", "Count the rows: 3.", "3 × 6 = 18.", "18 square cm."], "Point: “row”. Students echo.", "Shade 1 row at a time.",
          "Counting 1 by 1 and losing count. Response: “Count 1 row, then the rows.”", say="“How many squares in 1 row? How many rows?”", student="“3 rows of 6 squares.”", tools=[AR(3, 6), GR(8, 5)]),
        N("In this problem there are no squares.", "The 6 cm side fits 6 squares; the 4 cm side fits 4 rows: 6 × 4 = 24 square cm.",
          ["Length: 6 cm.", "Width: 4 cm.", "6 × 4 = 24.", "24 square cm."], "Frame: “The area is 24 square cm.”", "Draw the grid lines in.",
          "Writing 20 (adds all sides). Response: “That is around. Area is inside.”", tools=[AR(4, 6)]),
        N("In this problem the unit is mm.", "The rule is the same for any unit: 12 × 4 = 48 square mm.", ["12 mm by 4 mm.", "12 × 4 = 48.", "48 square mm."],
          "Say the unit: “square millimeters”.", "Split 12 × 4 = 10 × 4 + 2 × 4.", "Writing cm. Response: “Which unit is on the sides?”", tools=[AR(4, 12)]),
    ],
    "wedo": [
        N("In this problem we use rows.", "2 rows of 7 = 14 square cm.", ["Row: 7.", "Rows: 2.", "14."], "Partner A: row; B: rows.", "Shade 1 row.",
          "Writing 9. Response: “Multiply, not add.”", tools=[AR(2, 7)]),
        N("In this problem we use the rule.", "8 × 5 = 40 square cm.", ["Length 8.", "Width 5.", "40."], "Frame: “8 × 5 = 40.”", "Multiplication chart.",
          "Writing 13. Response: “Area: multiply.”", tools=[AR(5, 8)]),
        N("In this problem we find area and perimeter (assessment question).", "Area is inside, so multiply: 27 square cm. Perimeter is around, so add 4 sides: 24 cm.",
          ["Area: 9 × 3 = 27.", "Perimeter: 9 + 3 + 9 + 3 = 24.", "Units: square cm and cm."], "Frame: “Area is inside. Perimeter is around.”",
          "Trace around with a finger; shade inside.", "Swapping them. Response: “Inside or around?”", reveals="Tells area from perimeter.", tools=[AR(3, 9), GR(11, 5)]),
        N("In this problem we check Tiny.", "4 + 3 is not area. 3 rows of 4 squares = 12 square cm.", ["Draw 3 rows of 4.", "Count: 12.", "False."],
          "Frame: “False, because ___.”", "Build with tiles.", "Agreeing with Tiny. Response: “Draw the squares.”", tools=[AR(3, 4)]),
    ],
    "youdo": [
        N("In this problem we use rows on a grid.", "3 rows of 4 = 12 square cm.", ["Row: 4.", "Rows: 3.", "3 × 4 = 12."], "Frame: “3 rows of 4 squares.”",
          "Shade 1 row.", "Counting edges. Response: “Squares inside.”", tell="“Count 1 row, then the rows.”", tools=[AR(3, 4)]),
        N("In this problem we use length × width.", "5 × 2 = 10 square cm.", ["Length 5.", "Width 2.", "10 square cm."], "Frame: “5 × 2 = 10.”",
          "Draw the squares in.", "Writing 7. Response: “Multiply.”", tell="“Write square cm.”", tools=[AR(2, 5)]),
        N("In this problem there is no picture.", "3 rows of 6 squares is 3 × 6 = 18.", ["Write 3 × 6.", "18."], "Frame: “3 rows of 6 is 18.”",
          "Draw the rows.", "Writing 9. Response: “Rows times squares in a row.”", tell="“Rows times squares in each row.”", tools=[AR(3, 6)]),
        N("In this problem the unit is m.", "9 × 4 = 36 square m.", ["9 × 4.", "36.", "square m."], "Frame: “The area is 36 square m.”", "Multiplication chart.",
          "Writing square cm. Response: “Check the unit.”", tell="“Look at the unit on the sides.”", tools=[AR(4, 9)]),
        N("In this problem we find area and perimeter (assessment question).", "Area 7 × 5 = 35 square cm; perimeter 7 + 5 + 7 + 5 = 24 cm.",
          ["Area: multiply.", "Perimeter: add 4 sides.", "Write both units."], "Frame: “Area is inside. Perimeter is around.”", "Trace and shade.",
          "Writing 12 for the perimeter (2 sides). Response: “How many sides does a rectangle have?”", tell="“Area: multiply. Perimeter: add all 4 sides.”", tools=[AR(5, 7), GR(9, 7)]),
        N("In this problem we circle all that fit.", "6 × 4, 12 × 2 and 8 × 3 all make 24; 5 × 5 = 25.", ["Multiply each.", "Circle every 24."],
          "Read: “circle ALL”.", "Multiplication chart.", "Circling only a). Response: “Check every one.”", tell="“There can be more than 1 answer.”", tools=[AR(4, 6), AR(2, 12), AR(5, 5), AR(3, 8)]),
        N("In this problem we find a missing width.", "Same area means the same number of squares: A is 36, so 9 × ? = 36, the width is 4 cm.",
          ["Area of A: 6 × 6 = 36.", "B: 9 × ___ = 36.", "36 ÷ 9 = 4.", "4 cm."], "Frame: “9 times ___ is 36.”", "36 tiles: make 9 in a row.",
          "Writing 27 (36 − 9). Response: “9 times what is 36?”", tell="“Write each step on the grid.”", reveals="Uses division with area. Skip if overloaded.", tools=[AR(4, 9)]),
        N("In this problem there is no picture (assessment question).", "A rug is a rectangle: 9 × 8 = 72 square feet.", ["Length 9, width 8.", "9 × 8 = 72.", "72 square feet."],
          "Pre-teach “rug”, “feet”.", "Sketch the rug and label it.", "Writing 34 (perimeter). Response: “Area: the space it covers.”", tell="“Sketch it first.”",
          reveals="Area word problem. Skip if overloaded.", tools=[AR(8, 9)]),
    ],
    "exit": [
        N("In this problem we use the rule alone.", "42 square cm.", ["7 × 6 = 42."], "Read aloud.", "Read aloud; no prompting.", "Writing 13 or 26. Note it.",
          reveals="Multiplies length by width.", tools=[AR(6, 7)]),
        N("In this problem there is no picture.", "30 square m.", ["10 × 3 = 30."], "Read aloud.", "Read aloud.", "Writing 26 (perimeter). Note it for tomorrow.",
          reveals="Area from words.", tools=[AR(3, 10)]),
    ],
})
# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


def _ar(l, w, unit="cm", extra=None):
    """support card: area of an l by w rectangle (square tiles, then an array drawing)."""
    sq = "square " + unit
    return _sup([f"Make a rectangle with square tiles: {w} rows of {l} tiles.", f"Count 1 row: {l}. Count the rows: {w}.", f"{w} × {l} = {l * w} tiles: {l * w} {sq}."],
                [f"Draw a {l} by {w} rectangle on squared paper.", "Shade 1 row. Count in " + str(l) + "s for each row."] + ([extra] if extra else []),
                f"“Every row has {l} squares. {w} rows of {l} is {w} × {l}.”", [AR(w, l), GR(max(l + 2, 6), max(w + 2, 4))])


_add_support(L, {
    "prereq": [
        _sup(["Put a counter on each shaded square.", "Count the counters: 8."], ["Shade the squares again row by row: 4, then 4 more."], "“Area counts the squares inside.”", [AR(2, 4)]),
        _sup(["Make 4 rows of 6 counters.", "Count in 6s: 6, 12, 18, 24."], ["Draw a 4 by 6 array."], "“4 rows of 6 is 24.”", [AR(4, 6), {"k": "multchart", "hit": [6, 4]}]),
        _sup(["Make 3 rows of 5 cubes.", "Count in 5s: 5, 10, 15."], ["Draw 3 rows of 5 dots."], "“3 rows of 5 is 3 × 5.”", [AR(3, 5)]),
    ],
    "ido": [_ar(6, 3), _ar(6, 4), _ar(12, 4, "mm", "Split 12 into 10 and 2: 4 × 10 = 40 and 4 × 2 = 8. 48.")],
    "wedo": [_ar(7, 2), _ar(8, 5),
             _sup(["Make 3 rows of 9 tiles: 27 tiles inside.", "Lay a string around the edge: 9 + 3 + 9 + 3 = 24 cm."],
                  ["Shade the inside of the rectangle: area.", "Trace the outside in another color: perimeter."], "“Area is inside: multiply. Perimeter is around: add.”",
                  [AR(3, 9), GR(11, 5)]),
             _ar(4, 3, "cm", "Tiny's 7 is 4 + 3: the sides added, not the squares inside.")],
    "youdo": [_ar(4, 3), _ar(5, 2), _ar(6, 3, "units"), _ar(9, 4, "m"),
              _sup(["Make 5 rows of 7 tiles: 35 inside.", "Walk a finger around the edge: 7 + 5 + 7 + 5 = 24 cm."],
                   ["Shade inside; trace around in another color."], "“Inside: multiply. Around: add all 4 sides.”", [AR(5, 7), GR(9, 7)]),
              _sup(["Try to make each rectangle with 24 tiles.", "6 by 4, 12 by 2 and 8 by 3 use all 24. 5 by 5 needs 25."],
                   ["Draw each rectangle on squared paper and count rows × squares."], "“Same area: the same number of squares.”",
                   [AR(4, 6), AR(2, 12), AR(5, 5), AR(3, 8)]),
              _sup(["Make square A with 36 tiles: 6 rows of 6.", "Rebuild the 36 tiles in rows of 9: 4 rows.", "The width of B is 4 cm."],
                   ["Draw A: 6 by 6. Draw B: 9 long, ? wide.", "9 × ? = 36: count in 9s to 36."], "“Same area: the same tiles in new rows.”", [AR(6, 6), AR(4, 9)]),
              _ar(9, 8, "feet", "Sketch the rug: 9 feet along, 8 feet across.")],
    "exit": [_ar(7, 6), _ar(10, 3, "m")],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 × 8.", steps=["Find 7 × 4 = 28.", "Double it: 56.", "Write 56."],
       point="8 is 2 fours, so 7 × 8 is double 7 × 4: 28 + 28 = 56.", ell="Frame: “7 groups of 8 is 56.”",
       tier2="Multiplication chart: row 7, column 8.", watch="Writing 54 or 63. Response: “Double 28.”",
       tools=[{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}],
       support=_sup(["Make 7 rows of 8 counters.", "Split each row into 4 and 4: 28 and 28.", "56."], ["Draw a 7 by 8 array split down the middle."],
                    "“7 eights is double 7 fours.”", [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    gd(intro="In this box we name a 95° angle.", steps=["Compare it with a right angle (90°).", "95° is more than 90°.", "Circle obtuse."],
       point="An acute angle is less than a right angle; an obtuse angle is more than a right angle and less than a straight line.", ell="Frame: “It is obtuse because it is more than 90°.”",
       tier2="Hold a paper right angle on the angle.", watch="Circling acute. Response: “Is it bigger than the paper corner?”",
       tools=[{"k": "angle", "deg": 95}],
       support=_sup(["Fold a paper corner: a right angle.", "Put it in the angle. The angle opens wider: obtuse."], ["Draw a right angle and the 95° angle from the same point."],
                    "“Wider than a right angle is obtuse.”", [{"k": "angle", "deg": 95, "protractor": True}])),
    gd(intro="In this box we count tenths in 0.7.", steps=["0.7 is 7 tenths.", "Write 7."],
       point="The first digit after the decimal point is the tenths: 0.7 is 7 tenths.", ell="Frame: “0.7 is 7 tenths.”",
       tier2="Shade 7 parts of a tenths strip.", watch="Writing 70. Response: “Tenths, not hundredths.”",
       tools=[{"k": "decimalgrid", "grid": 10, "shaded": 7}],
       support=_sup(["Take a strip cut into 10 equal parts.", "Shade 7 parts: 7 tenths."], ["Place value chart O . t with 0 and 7."],
                    "“Each part is 1 tenth.”", [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}])),
    gd(intro="In this box we multiply 36 × 4.", steps=["30 × 4 = 120.", "6 × 4 = 24.", "120 + 24 = 144."],
       point="36 is 30 and 6. Multiply each part by 4, then add.", ell="Frame: “30 × 4 = 120 and 6 × 4 = 24.”",
       tier2="Base 10: 4 groups of 36.", watch="Writing 1,224 (no exchange). Response: “24 ones: exchange 20 ones for 2 tens.”",
       tools=[{"k": "column", "op": "x", "a": 36, "b": 4}, {"k": "array", "rows": 4, "cols": 36, "split": 30}],
       support=_sup(["Make 4 groups of 36 with base 10.", "12 tens = 120. 24 ones = 2 tens 4 ones.", "144."], ["Area model: 4 by 30 and 4 by 6. 120 + 24."],
                    "“Multiply the tens, multiply the ones, add.”", [{"k": "array", "rows": 4, "cols": 36, "split": 30, "showTotal": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
finish(L)


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "column", "op": "x", "a": "7", "b": "8"}],
        [{"k": "angle", "deg": 95}, {"k": "protractor", "deg": 95}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}, {"k": "fractionbar", "den": 10, "shaded": 7}],
        [{"k": "column", "op": "x", "a": 36, "b": 4}, {"k": "areamodel", "a": 36, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 36, "split": 30}],
    ],
    "prereq": [
        [{"k": "grid", "cols": 5, "rows": 3}, {"k": "areatiles", "cols": 5, "rows": 3}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}],
        [{"k": "multchart", "col": 6}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "grid", "cols": 5, "rows": 3}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 5}, {"k": "grid", "cols": 8, "rows": 5}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}],
        [{"k": "array", "rows": 4, "cols": 12, "showTotal": True}, {"k": "areatiles", "cols": 14, "rows": 6}, {"k": "grid", "cols": 14, "rows": 6}],
    ],
    "wedo": [
        [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 9, "rows": 4}, {"k": "grid", "cols": 9, "rows": 4}],
        [{"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "areatiles", "cols": 10, "rows": 7}, {"k": "grid", "cols": 10, "rows": 7}],
        [{"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "areatiles", "cols": 11, "rows": 5}, {"k": "grid", "cols": 11, "rows": 5}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 5}, {"k": "grid", "cols": 6, "rows": 5}],
    ],
    "youdo": [
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 5}, {"k": "grid", "cols": 6, "rows": 5}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "areatiles", "cols": 7, "rows": 4}, {"k": "grid", "cols": 7, "rows": 4}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 5}, {"k": "grid", "cols": 8, "rows": 5}],
        [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "areatiles", "cols": 11, "rows": 6}, {"k": "grid", "cols": 11, "rows": 6}],
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 9, "rows": 7}, {"k": "grid", "cols": 9, "rows": 7}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}, {"k": "areamodel", "a": 2, "b": 12, "split": "place"}],
        [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 4}, {"k": "multchart", "col": 9, "hit": [4, 9]}],
        [{"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "areatiles", "cols": 11, "rows": 10}, {"k": "grid", "cols": 11, "rows": 10}],
    ],
    "exit": [
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 9, "rows": 8}, {"k": "grid", "cols": 9, "rows": 8}],
        [{"k": "array", "rows": 3, "cols": 10, "showTotal": True}, {"k": "areatiles", "cols": 12, "rows": 5}, {"k": "grid", "cols": 12, "rows": 5}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "angle", "deg": 95, "protractor": True}, {"k": "angle", "deg": 95, "protractor": True}),
        ({"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}),
        ({"k": "array", "rows": 4, "cols": 36, "split": 30, "showTotal": True}, [{"k": "areamodel", "a": 36, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 36, "split": 30}]),
    ],
    "prereq": [
        ({"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 5, "rows": 3}),
        ({"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 8, "rows": 5}, {"k": "grid", "cols": 8, "rows": 5}),
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "areatiles", "cols": 14, "rows": 6}, {"k": "grid", "cols": 14, "rows": 6}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 9, "rows": 4}, {"k": "grid", "cols": 9, "rows": 4}),
        ({"k": "areatiles", "cols": 10, "rows": 7}, {"k": "grid", "cols": 10, "rows": 7}),
        ({"k": "areatiles", "cols": 11, "rows": 5}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}),
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "grid", "cols": 6, "rows": 5}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "grid", "cols": 6, "rows": 5}),
        ({"k": "areatiles", "cols": 7, "rows": 4}, {"k": "grid", "cols": 7, "rows": 4}),
        ({"k": "areatiles", "cols": 8, "rows": 5}, {"k": "grid", "cols": 8, "rows": 5}),
        ({"k": "areatiles", "cols": 11, "rows": 6}, {"k": "grid", "cols": 11, "rows": 6}),
        ({"k": "areatiles", "cols": 9, "rows": 7}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "grid", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "grid", "cols": 9, "rows": 4}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 11, "rows": 10}, {"k": "grid", "cols": 11, "rows": 10}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 9, "rows": 8}, {"k": "grid", "cols": 9, "rows": 8}),
        ({"k": "areatiles", "cols": 12, "rows": 5}, {"k": "grid", "cols": 12, "rows": 5}),
    ],
})
# ---- end best tools ----
