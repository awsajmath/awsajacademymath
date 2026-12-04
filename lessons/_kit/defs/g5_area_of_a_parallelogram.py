"""G5 · Area of a parallelogram. Lesson (G5 W23), CCSS 3.MD.C.7.
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 6 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are our own: parallelograms on a 1 cm grid with
the end triangle cut off and moved over to make a rectangle, and labelled parallelograms (not to scale) with the
dashed perpendicular height in red and the slant side in black. Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (para_grid, para_lab, rect_lab, blank_grid, lettered, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes,
                        finish, N, attach, finish_warm, guide, gd, nc, mc, sf)

GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}
P2 = {"k": "shapes2d", "shape": "parallelogram"}
MX = lambda: {"k": "multchart"}
MUL = lambda b, h: fr(f"{b} × {h} = {{B}} cm²")
EQ = fr("{B} × {B} = {B} cm²")

WARM4 = [
    calc("8 × 7 =", "56", "Multiply", "fluency"),
    Wm(big("3 ft = {B} in"), "36", "3 feet = ___ inches", "Convert units", "last week"),
    calc("2,645 + 1,378 =", "4,023", "Add", "last term"),
    Wm(big(sf(2, 3) + " × 6 = {B}"), "4", "2 thirds × 6 = ___", "Fractions", "last month"),
]

L = dict(
    id="G5_Area_of_a_parallelogram", warm_h=30, check_h=46,
    tools=["grid", "shapes2d", "multchart", "timer"],
    grade="Grade 5",
    title="Area of a parallelogram",
    ican="I can find the area of a parallelogram: base × perpendicular height.",
    ccss="3.MD.C.7, 6.G.A.1",
    wrm="WRM Year 6 · Spring Block 5 · Step 6",
    prereq=[
        dict(q=f'Find the area.{vis(rect_lab(6, 4, w=240, hpx=150))}{big("{B} cm²")}', a="24 cm²", slide="A rectangle is 6 cm by 4 cm. Find the area."),
        dict(q='<p class="big">9 × 4 =</p>', a="36", slide="9 × 4 = ___", calc=True),
        dict(q=big("6 × {B} = 24"), a="4", slide="6 × ___ = 24"),
    ],
    intro=dict(
        vocab=[("parallelogram", "4 sides; opposite sides are parallel"), ("base", "the side the shape stands on"),
               ("perpendicular height", "the distance straight up from the base, at a right angle")],
        svg=para_grid(5, 3, 2, cut=True, show_h=True, cell=36),
        rule="Cut off the triangle. Move it to the other end. It makes a rectangle. Area = base × perpendicular height.",
        stem="The base is ___ cm. The height is ___ cm. The area is ___ × ___ = ___ cm².",
    ),
    ido=[
        dict(prompt="Move the yellow triangle to the dashed place. Find the area of the rectangle.", svg=para_grid(5, 3, 2, cut=True, cell=40),
             work=EQ, a="5 × 3 = 15 cm²"),
        dict(prompt="Find the area. Use the perpendicular height, not the slant side.", svg=para_lab(6, 5, slant=7), work=EQ, a="6 × 5 = 30 cm² (not 7)"),
        dict(prompt="The area is 12 cm². The base is 3 cm. Find the perpendicular height.", svg=para_lab(3, None, ask="height", w=200, hpx=150),
             work=fr("3 × {B} = 12"), a="4 cm (3 × 4 = 12)"),
    ],
    wedo=[
        dict(prompt="Find the area.", svg=para_grid(4, 3, 1, show_h=True, cell=40), work=EQ, a="4 × 3 = 12 cm²"),
        dict(prompt="Find the area.", svg=para_lab(8, 4, slant=5), work=EQ, a="8 × 4 = 32 cm²"),
        dict(prompt="Tiny says the area is 9 × 6 = 54 cm². Is Tiny right? Explain.", svg=para_lab(9, 5, slant=6), work=yes_no() + lines(1),
             a="No. 6 cm is the slant side. Use the perpendicular height: 9 × 5 = 45 cm²."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area.", svg=para_grid(6, 2, 2, show_h=True, cell=36), work=EQ, a="6 × 2 = 12 cm²"),
        dict(stars=1, prompt="Find the area.", svg=para_lab(7, 4), work=EQ, a="7 × 4 = 28 cm²"),
        dict(stars=1, prompt="Circle the calculation that finds the area.", svg=para_lab(10, 6, slant=8), work=mc(["10 × 8", "10 × 6", "6 × 8"]),
             a="b) 10 × 6 = 60 cm²"),
        dict(stars=2, prompt="Find the area.", svg=para_lab(12, 5, slant=7, unit="m"), work=fr("{B} × {B} = {B} m²"), a="12 × 5 = 60 m²"),
        dict(stars=2, prompt="The area is 48 cm². The perpendicular height is 6 cm. Find the base.", svg=para_lab(None, 6, ask="base", w=260),
             work=fr("{B} × 6 = 48"), a="8 cm (8 × 6 = 48)"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("Base 5 cm, height 4 cm: the area is 20 cm².", "Multiply the base by the slant side.",
                          "A 6 by 3 rectangle and a parallelogram with base 6 and height 3 have the same area."),
             a="True. False (use the perpendicular height). True."),
        dict(stars=3, prompt="Draw 2 different parallelograms. Each has an area of 12 cm².", svg=blank_grid(12, 6, cell=34),
             a="Any 2, e.g. base 4 and height 3; base 6 and height 2 (base × height = 12)."),
        dict(stars=3, work=True, multistep=True,
             prompt="A flag is a parallelogram. The base is 8 cm. The perpendicular height is 5 cm. A square flag is 6 cm by 6 cm. Which flag has the greater area? How much greater?",
             a="Parallelogram: 8 × 5 = 40 cm². Square: 6 × 6 = 36 cm². The parallelogram flag is 4 cm² greater."),
    ],
    exit=[
        dict(wide=True, prompt="Find the area.", svg=para_lab(6, 5, slant=7), work=EQ, a="6 × 5 = 30 cm²"),
        dict(wide=True, prompt="The area is 12 cm². The base is 3 cm. Find the perpendicular height.", work=fr("height = {B} cm"), a="4 cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the area of a parallelogram. We multiply the base by the perpendicular height."

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 6 · Area of a parallelogram"
L["guide_url"] = "https://drive.google.com/file/d/1ZTHaZ9lGU39wCUe8bnhzwCPsY6WKgurG/view"
L["guide"] = guide(
    one="A parallelogram can be cut and moved into a rectangle with the same base and height, so its area = base × perpendicular height: “The height is the distance straight up, not the slant side.”",
    dnm="Cut the end triangle off and move it: the shape is now a rectangle, so nothing is lost. Use the perpendicular height (dashed, right angle), never the slant side.",
    model="A paper parallelogram cut along the dashed height and moved to make a rectangle; then the same move on a 1 cm grid.",
    avoid="Multiplying the two side lengths. A formula with no picture of why.",
    strands=["multiply (fluency)", "convert units (last week)", "add (last term)", "fractions (last month)"],
    checks=["Area of a 6 cm by 4 cm rectangle: 24 cm².", "9 × 4 = 36.", "6 × ___ = 24: 4."],
    gate="if the area of a rectangle is not secure, stay here. Run the instructional assistant pre-teach: count squares in rectangles, then cut a paper parallelogram into a rectangle.",
    vocab=[("parallelogram", "4 sides; opposite sides are parallel"), ("base", "the side the shape stands on"),
           ("perpendicular height", "the distance straight up from the base, at a right angle")],
    words=["“Where can we cut to make a rectangle?”", "“Has the area changed? How do you know?”", "“Which length is the perpendicular height?”",
           "“Why do we not use the slant side?”"],
    routine="Find the base, find the dashed height (right angle mark), multiply, write cm².",
    route=["Recap: area of a rectangle.", "Cut a paper parallelogram along the height; move the triangle: a rectangle.", "Same on a grid: base × height.",
           "Labeled shapes: ignore the slant side.", "Work backwards: area ÷ base = height."],
    ido_watch=["<b>Uses the slant side:</b> “Is that line at a right angle to the base? Find the dashed line.”",
               "<b>Thinks the area changed:</b> “Did we lose any squares? We only moved them.”"],
    talk="Partner A points to the base and says it. Partner B points to the perpendicular height. Together say “Area = ___ × ___ = ___ cm².” Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Which line makes a right angle with the base?”", "<b>Adds base + height:</b> “Area is squares: rows × columns, so multiply.”"],
    stuck="Give a paper parallelogram and scissors: cut along the dashed line and make the rectangle.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper, paper parallelograms and scissors on the tables. Read each question aloud. The ★★★ problem has grid paper.",
    skip="Protect: base × perpendicular height, not the slant. Leave the missing lengths and the ★★★ problems until the formula with the picture is secure.",
    exits=["6 × 5 = 30 cm²: ignores the 7 cm slant side.", "Height 4 cm: works backwards from the area."],
    show="Show the Tiny problem. “Tiny used 9 × 6. Which length is the height? How do you know?” (5 cm, the dashed line at a right angle.)",
    stems="“The base is ___ cm.” “The perpendicular height is ___ cm.” “Area = ___ × ___ = ___ cm².” “I do not use the slant side because ___.”",
    support="Paper parallelograms and scissors, 1 cm grid paper, a right-angle checker (a folded paper corner).",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; a ruler in inches for box 2; place value chart or the column method for box 3; fraction bars for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: parallelogram, base and perpendicular height.",
                      point="Cut the yellow triangle off one end and move it to the other: the parallelogram becomes a rectangle with the same base and height, so area = base × perpendicular height.",
                      ell="Trace the base with a finger: “base.” Trace the dashed line: “perpendicular height, straight up.” Students echo with the gesture.",
                      student="“The base is 5 cm. The height is 3 cm. The area is 5 × 3 = 15 cm².” Choral, partner, alone.",
                      tier2="Cut a paper parallelogram along the dashed line and move the triangle. Count the squares before and after.",
                      watch="Calling the slant side the height. Response: “Is it straight up? Check with the right-angle mark.”")

attach(L, {
    "prereq": [
        N("In this problem we find the area of a rectangle.", "4 rows of 6 squares: 6 × 4 = 24 cm².", ["Find the length: 6 cm.", "Find the width: 4 cm.", "Multiply: 24 cm²."],
          "Frame: “The area is 24 cm².”", "Draw it on grid paper.", "Adding 6 + 4. Response: “Area is squares: multiply.”", tools=[GR(6, 4)]),
        N("In this problem we multiply.", "9 groups of 4 is 36.", ["Count in 4s or use 10 × 4 − 4."], "Frame: “9 times 4 is 36.”", "Use a multiplication chart.",
          "Writing 13. Response: “Times, not plus.”", tools=[MX()]),
        N("In this problem we find a missing factor.", "6 times what makes 24? 24 ÷ 6 = 4.", ["Think: 6 × ___ = 24.", "Count in 6s to 24: 4 times."],
          "Frame: “6 times 4 is 24.”", "Use a multiplication chart row.", "Writing 18. Response: “6 times, not 6 plus.”",
          stuck="Gate: if rectangle area is not secure, run the instructional assistant pre-teach first.", tools=[MX()]),
    ],
    "ido": [
        N("In this problem we turn a parallelogram into a rectangle.", "Moving the yellow triangle keeps every square, so the area stays the same: the rectangle is 5 by 3, 15 cm².",
          ["Cut off the yellow triangle.", "Move it to the dashed place.", "Now it is a rectangle: 5 by 3.", "5 × 3 = 15 cm²."],
          "Frame: “It is a rectangle. The area is 15 cm².”", "Cut a paper copy and move the triangle.", "Thinking the area changed. Response: “Did we lose any squares?”",
          say="“Has the area changed? How do you know?”", student="“The area is the same because we only moved the triangle.”", tools=[GR(9, 5), P2]),
        N("In this problem we use the perpendicular height.", "The dashed red line makes a right angle with the base: that is the height of the rectangle we can make. 6 × 5 = 30 cm²; 7 cm is the slant.",
          ["Find the base: 6 cm.", "Find the dashed height: 5 cm.", "Ignore the slant side: 7 cm.", "6 × 5 = 30 cm²."], "Frame: “I do not use 7 because it is the slant side.”",
          "Cover the 7 cm label with a finger.", "Writing 6 × 7 = 42. Response: “Is 7 straight up? Find the right-angle mark.”",
          say="“Which length is the perpendicular height?”", tools=[P2, MX()]),
        N("In this problem we find a missing height.", "Area = base × height, so 3 × height = 12. 3 × 4 = 12: the height is 4 cm.",
          ["Write 3 × ___ = 12.", "Count in 3s to 12: 4.", "The height is 4 cm."], "Frame: “3 times 4 is 12, so the height is 4 cm.”",
          "Draw 12 squares in rows of 3.", "Writing 9 (12 − 3). Response: “Base times height is 12. Times, not minus.”", tools=[GR(3, 4)]),
    ],
    "wedo": [
        N("In this problem we find the area on a grid.", "Base 4 squares, height 3 squares: 4 × 3 = 12 cm².", ["Count the base: 4.", "Count the dashed height: 3.", "Multiply: 12 cm²."],
          "Frame: “Area = 4 × 3 = 12 cm².”", "Cut and move the triangle in your mind.", "Counting the slant edge. Response: “Count the dashed line.”", tools=[GR(7, 5)]),
        N("In this problem we find the area together.", "Base 8 cm, perpendicular height 4 cm: 8 × 4 = 32 cm². 5 cm is the slant.",
          ["Point to the base.", "Point to the dashed height.", "Multiply.", "Write cm²."], "Frame: “The base is 8. The height is 4.”",
          "Cross out the slant side label.", "Using 5. Response: “Is 5 at a right angle to the base?”", tools=[P2, MX()]),
        N("In this problem we check what Tiny says.", "Tiny used the slant side. The height must be at a right angle to the base: 9 × 5 = 45 cm².",
          ["Find the right-angle mark.", "The height is 5 cm.", "9 × 5 = 45.", "Tiny is not right."], "Frame: “Tiny is not right because ___.”",
          "Lay a ruler along the slant side, then along the dashed line.", "Agreeing with Tiny. Response: “Which line is straight up?”", tools=[P2]),
    ],
    "youdo": [
        N("In this problem we find the area on a grid.", "★ Base 6, height 2: 12 cm².", ["Count the base.", "Count the dashed height.", "Multiply."],
          "Frame: “Area = ___ × ___ = ___ cm².”", "Cut and move the triangle.", "Counting slant squares. Response: “Count the dashed line.”",
          tell="“Base times the dashed height.”", tools=[GR(10, 4)]),
        N("In this problem we find the area.", "★ 7 × 4 = 28 cm².", ["Find the base: 7.", "Find the height: 4.", "Multiply."], "Frame: “Area = 7 × 4 = 28 cm².”",
          "Point to each label.", "Adding 7 + 4. Response: “Area: multiply.”", tell="“Multiply. Write cm².”", tools=[MX()]),
        N("In this problem we choose the calculation.", "★ Base × perpendicular height: 10 × 6. 8 is the slant.", ["Find the base.", "Find the dashed height.", "Circle the one with both."],
          "Read each choice aloud.", "Cover the slant label.", "Circling 10 × 8. Response: “Is 8 the dashed line?”", tell="“Look for the right-angle mark.”", tools=[P2]),
        N("In this problem the lengths are in meters.", "★★ 12 × 5 = 60 m². 7 m is the slant.", ["Find the base and the height.", "Multiply.", "Write m²."],
          "Frame: “The area is 60 square meters.”", "Underline the base and height labels.", "Writing cm². Response: “The lengths are meters.”",
          tell="“Check the unit: m² this time.”", tools=[MX()]),
        N("In this problem we find a missing base.", "★★ Base × 6 = 48, and 8 × 6 = 48, so the base is 8 cm.", ["Write ___ × 6 = 48.", "Count in 6s to 48: 8.", "The base is 8 cm."],
          "Frame: “8 times 6 is 48, so the base is 8 cm.”", "Use a multiplication chart, row 6.", "Writing 42. Response: “Times 6 makes 48.”",
          tell="“Think: what times 6 is 48?”", tools=[MX()]),
        N("In this problem we check 3 sentences.", "★★ 5 × 4 = 20 is true; the slant side is not used; same base and height = same area.",
          ["Read one sentence.", "Picture the shape.", "Circle True or False."], "Teach True = right, False = not right.", "Draw each one.",
          "Calling sentence 2 true. Response: “Is the slant side at a right angle?”", tell="“Think of cutting and moving the triangle.”", tools=[P2]),
        N("In this problem we draw 2 parallelograms.", "★★★ Any base × height = 12: 4 and 3, 6 and 2, 12 and 1.", ["Find 2 factor pairs of 12.", "Draw the base.", "Go up the height. Slide the top along.", "Join."],
          "Frame: “My base is ___. My height is ___. ___ × ___ = 12.”", "Draw a 4 by 3 rectangle first, then slide the top.", "Drawing 12 squares that are not a parallelogram. Response: “Opposite sides parallel.”",
          tell="“Base times height must be 12.”", reveals="Reasons with the formula. Skip if overloaded.", tools=[GR(12, 6)]),
        N("In this problem we solve a 2-step problem.", "★★★ 8 × 5 = 40; 6 × 6 = 36; 40 − 36 = 4 cm² greater.", ["Find the parallelogram area.", "Find the square area.", "Compare.", "Subtract."],
          "Frame: “The ___ flag is ___ cm² greater.”", "Draw both on grid paper.", "Adding all the numbers. Response: “Find each area first.”",
          tell="“Step 1: both areas. Step 2: subtract.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[GR(10, 6)]),
    ],
    "exit": [
        N("In this problem we find the area.", "6 × 5 = 30 cm².", ["Base × height."], "Read the question aloud.", "Read aloud.",
          "Writing 42 (6 × 7). Note it; reteach the perpendicular height.", reveals="Ignores the slant side."),
        N("In this problem we find a missing height.", "4 cm.", ["3 × ___ = 12."], "Read the question aloud.", "Read aloud.",
          "Writing 9. Note it for tomorrow.", reveals="Works backwards from the area."),
    ],
})
big_boxes(L)
finish(L)


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
def _par(b, h, slant=None, u="cm"):
    sl = f" Put the {slant} {u} slant side away: it is not the height." if slant else ""
    return S([f"Cut a paper parallelogram with base {b} and height {h} squares (1 cm grid).", "Cut along the dashed height. Move the triangle to the other end.",
              f"It is now a {b} by {h} rectangle. Count the squares: {b * h}." + sl],
             [f"Draw a {b} by {h} rectangle (an array): {h} rows of {b}.", f"{h} × {b} = {b * h} {u}²."],
             "“We only moved a piece, so the area stays the same. Rows times squares in a row.”", [AR(h, b), GR(b + 3, h + 1)])
def _miss(known, area, ans, what):
    return S([f"Take {area} square tiles.", f"Lay them in rows of {known}.", f"Count the rows: {ans}. That is the {what}."],
             [f"Draw a rectangle with {known} along one side and {area} cm² inside.", f"Count in {known}s to {area}: {ans} times."],
             f"“The area is {known} times the {what}. What times {known} makes {area}?”", [AR(ans, known) if what == "height" else AR(known, ans), {"k": "multchart", "col": known}])
_support(L, {
    "prereq": [S(["Cover a 6 cm by 4 cm card with 1 cm squares.", "Count the rows of 6: 4 rows, 24 squares."], ["Draw a 6 by 4 array.", "4 × 6 = 24 cm²."],
                 "“Area counts the squares inside. Rows times squares in a row.”", [AR(4, 6)]),
               S(["Make 9 groups of 4 counters.", "Count in 4s: 36."], ["Draw a 9 by 4 array.", "Split it: 5 × 4 = 20 and 4 × 4 = 16; 20 + 16 = 36."],
                 "“9 fours is 5 fours and 4 more fours.”", [AR(9, 4), {"k": "multchart", "col": 4}]),
               _miss(6, 24, 4, "missing factor")],
    "ido": [_par(5, 3), _par(6, 5, 7), _miss(3, 12, 4, "height")],
    "wedo": [_par(4, 3), _par(8, 4, 5), _par(9, 5, 6)],
    "youdo": [_par(6, 2), _par(7, 4), _par(10, 6, 8), _par(12, 5, 7, "m"), _miss(6, 48, 8, "base"),
              S(["Make a paper parallelogram, base 5, height 4. Cut and move the triangle: 20 squares.", "Measure the slant side: it is longer than the height."],
                ["Draw the parallelogram and the rectangle it makes.", "Same base, same height: same area."],
                "“The height goes straight up from the base, at a right angle.”", [AR(4, 5), P2]),
              S(["Take 12 square tiles.", "Make a 4 by 3 rectangle, then a 6 by 2 rectangle.", "Slide the top row along: each becomes a parallelogram."],
                ["On grid paper draw base 4, height 3.", "Then base 6, height 2. Both are 12 cm²."], "“Base times height must make 12.”", [AR(3, 4), AR(2, 6), GR(12, 6)]),
              S(["Build the flag as an 8 by 5 rectangle of tiles: 40.", "Build the square flag 6 by 6: 36.", "Line them up: 4 tiles more."],
                ["Draw both rectangles on grid paper.", "Bar model: 40 and 36; the difference is 4."], "“Find each area first. Then compare.”",
                [AR(5, 8), AR(6, 6), {"k": "barmodel", "mode": "compare", "bars": [{"label": "parallelogram", "value": 40}, {"label": "square", "value": 36}], "diff": "?"}])],
    "exit": [_par(6, 5, 7), _miss(3, 12, 4, "height")],
}, [
    dict(intro="In this box we multiply 8 by 7.", point="8 × 7 is 8 groups of 7. Double 4 × 7 = 28: 56.", steps=["Find 4 × 7 = 28.", "Double it: 56."],
         ell="Frame: “8 times 7 is ___.”", tier2="Give the multiplication chart: read down the 7 column.", watch="Saying 54 or 63. Response: “Double 28.”",
         tools=[AR(8, 7)], support=S(["Make 8 rows of 7 cubes.", "Split into 4 rows and 4 rows: 28 + 28 = 56."], ["Draw an 8 by 7 array split in half.", "28 + 28 = 56."],
                                     "“8 sevens is double 4 sevens.”", [{"k": "array", "rows": 8, "cols": 7, "split": 4}])),
    dict(intro="In this box we change feet to inches.", point="1 foot is 12 inches, so 3 feet is 3 groups of 12: 36 inches.", steps=["1 ft = 12 in.", "3 × 12 = 36."],
         ell="Frame: “3 feet is ___ inches.”", tier2="Lay 3 rulers end to end and count on in 12s.", watch="Writing 15 (12 + 3). Response: “3 rulers of 12.”",
         tools=[{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}],
         support=S(["Put 3 foot rulers end to end.", "Count the inches in 12s: 12, 24, 36."], ["Draw a bar of 3 equal parts, 12 in each.", "12 + 12 + 12 = 36."],
                   "“Each foot is 12 inches. 3 feet is 3 twelves.”", [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}])),
    dict(intro="In this box we add two 4-digit numbers.", point="Add each place: 5 + 8 = 13 ones, so 1 ten is regrouped; 40 + 70 + 10 = 120, so 1 hundred is regrouped.",
         steps=["Ones: 5 + 8 = 13. Write 3, regroup 1 ten.", "Tens: 4 + 7 + 1 = 12. Write 2, regroup 1 hundred.", "Hundreds: 6 + 3 + 1 = 10. Write 0, regroup 1 thousand.", "Thousands: 2 + 1 + 1 = 4."],
         ell="Frame: “The total is ___.”", tier2="Use place value counters on a chart.", watch="Not regrouping. Response: “13 ones: is that more than 9?”",
         tools=[{"k": "column", "op": "+", "a": "2,645", "b": "1,378"}],
         support=S(["Put 2,645 and 1,378 as counters on a place value chart.", "Join each column. Swap 10 ones for 1 ten, 10 tens for 1 hundred, 10 hundreds for 1 thousand."],
                   ["Draw the column method.", "Write each regrouped 1 above the next column."], "“10 of a place make 1 of the next place.”",
                   [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2,645"}, {"k": "column", "op": "+", "a": "2,645", "b": "1,378"}])),
    dict(intro="In this box we find two thirds of 6.", point="2/3 × 6 means 2 thirds of 6: one third of 6 is 2, so two thirds is 4.",
         steps=["Split 6 into 3 equal groups: 2 each.", "Take 2 groups: 4."], ell="Frame: “2 thirds of 6 is ___.”", tier2="Share 6 counters into 3 cups.",
         watch="Writing 12 (2 × 6) or 18. Response: “Thirds: split into 3 groups first.”", tools=[{"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": 2}],
         support=S(["Share 6 counters into 3 cups: 2 in each.", "Take 2 cups: 4 counters."], ["Draw a bar of 6 split into 3 equal parts.", "Shade 2 parts: 4."],
                   "“Thirds means 3 equal groups. We take 2 of them.”", [{"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": 2}, {"k": "fractionbar", "den": 3, "shaded": 2}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Area of parallelograms is Grade 6 (6.G.A.1)."
