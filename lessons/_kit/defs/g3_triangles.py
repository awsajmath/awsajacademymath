"""Grade 3 · Triangles (3.G.A.1).
Sources: WRM Y4 Summer Block 4 (Shape) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A triangle is a closed 2D shape with 3 straight sides and 3 vertices; it is
named by its equal sides (equilateral, isosceles, scalene) and can also be right-angled. Pictures redrawn: triangles
with equal-side marks and lengths in cm, turned triangles, non-examples (a curved side, an open shape, 4 sides).
CCSS test types added: draw 2 different right triangles (G test Q8), circle all that apply, 3-option multiple choice,
true or false with "Explain why". Year build yb53 (24 Nov)."""
import svg
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, tri, row, F, INK, FILL, W, nc)
from defs._yb48 import angle

EQ = [(0, 1.732), (2, 1.732), (1, 0)]
EQD = [(0, 0), (2, 0), (1, 1.732)]                  # turned upside down
ISO = [(0, 2.4), (2, 2.4), (1, 0)]
SCA = [(0, 2), (3, 2), (0.8, 0)]
RT = [(0, 0), (0, 2), (2.6, 2)]
RISO = [(0, 0), (0, 2.2), (2.2, 2.2)]
SQ = [(0, 0), (2, 0), (2, 2), (0, 2)]
S2D = lambda *n: {"k": "shapes2d", "shapes": list(n)}


def curvy(s=60):
    """a 3-sided shape with one curved side (not a triangle)."""
    b = (f'<path d="M10,{10+2*s} L{10+2*s},{10+2*s} L{10+s},10 Q{10+0.1*s},{10+0.6*s} 10,{10+2*s} Z" fill="{FILL}" '
         f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>')
    return svg._svg(20 + 2 * s, 20 + 2 * s, b)


def opened(s=60):
    """3 straight sides that do not close (not a triangle)."""
    b = (f'<polyline points="{10+0.2*s},{10+1.7*s} {10},{10+2*s} {10+2*s},{10+2*s} {10+s},10 {10+0.35*s},{10+1.2*s}" fill="none" '
         f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    return svg._svg(20 + 2 * s, 20 + 2 * s, f'<g transform="translate(-6,0)">{b}</g>')


WARM4 = [
    calc("8 × 4 =", "32", "Multiplication", "fluency"),
    Wm(big("500 dh − 275 dh =") + big("{B} dh"), "225 dh", "500 dh − 275 dh = ___ dh", "Money", "last week"),
    Wm(wq("Find the perimeter.", tri(SQ, s=40, labels=["5 cm", None, None, None], ticks=[1, 1, 1, 1]), "{B} cm"), "20 cm",
       "Find the perimeter of a square with sides of 5 cm.", "Perimeter", "last month"),
    calc("24 ÷ 3 =", "8", "Division", "last term"),
]

L = dict(
    id="G3_Triangles", warm_h=30, check_h=46,
    tools=["shapes2d", "angle", "grid"],
    grade="Grade 3",
    title="Triangles",
    ican="I can name triangles by their sides and angles.",
    ccss="3.G.A.1",
    wrm="WRM Year 4 · Summer Block 4 · Step 4",
    prereq=[
        dict(q=wq("How many sides does this shape have?", tri(SCA, s=40), "{B}"), a="3", slide="How many sides does a triangle have?"),
        dict(q=wq("Is this a right angle?", angle(90, R=80), pick("yes", "no")), a="yes", slide="Is this a right angle?"),
        dict(q=wq("How many vertices does a square have?", None, "{B}"), a="4", slide="How many vertices does a square have?"),
    ],
    intro=dict(
        vocab=[("equilateral", "3 equal sides"), ("isosceles", "2 equal sides"), ("scalene", "no equal sides")],
        svg=row([tri(EQ, s=60, ticks=[1, 1, 1]), tri(ISO, s=50, ticks=[0, 1, 1]), tri(SCA, s=45)], gap=40),
        rule="A triangle has 3 straight sides and 3 vertices. The marks show equal sides. A: 3 equal sides. B: 2 equal sides. C: no equal sides.",
        stem="This is a ___ triangle because ___ sides are equal.",
    ),
    ido=[
        dict(wide=True, prompt="Circle the triangle. Say why the others are not triangles.", svg=row([curvy(), opened(), tri(SQ, s=55), tri(EQ, s=60)], gap=30),
             work=fr("The triangle is {S}"), a="D", notes="A has a curved side. B is not closed. C has 4 sides. D: closed, 3 straight sides, 3 vertices."),
        dict(prompt="Name the triangle.", svg=tri(ISO, s=60, ticks=[0, 1, 1]), work=fr("It is {B}"), a="isosceles",
             notes="The marks show 2 sides are equal. 2 equal sides: isosceles."),
        dict(prompt="Name the triangle.", svg=tri(SCA, s=55, labels=["7 cm", "5 cm", "4 cm"]), work=fr("It is {B}"), a="scalene",
             notes="7 cm, 5 cm and 4 cm: no 2 sides are the same. No equal sides: scalene."),
    ],
    wedo=[
        dict(prompt="Ron says this is not a triangle because it is upside down. Is Ron right? Name the shape.", svg=tri(EQD, s=60, ticks=[1, 1, 1]),
             work=fr(pick("yes", "no")) + fr("It is {B}"), a="no; equilateral triangle",
             notes="Turning a shape does not change its sides or vertices. 3 equal sides: equilateral."),
        dict(prompt="Name this triangle 2 ways.", svg=tri(RISO, s=55, ticks=[1, 1, 0], right=1), work=fr("{B} and {B}"), a="right-angled and isosceles",
             notes="The square mark shows a right angle. The marks show 2 equal sides. It is right-angled and isosceles."),
        dict(wide=True, prompt="Sort the triangles. Write the letters.",
             svg=row([tri(SCA, s=40), tri(EQ, s=45, ticks=[1, 1, 1]), tri(ISO, s=36, ticks=[0, 1, 1]), tri(RT, s=40, right=1)], gap=26),
             work=fr("equilateral: {S} &nbsp; isosceles: {S} &nbsp; scalene: {S}"), a="equilateral: B; isosceles: C; scalene: A, D",
             notes="Check the marks. B: 3 equal. C: 2 equal. A and D: no marks, no equal sides (D is also right-angled)."),
        dict(prompt="Draw a right-angled triangle on the grid.", multistep=True, a="a triangle with one square corner on the grid",
             notes="Draw a line across and a line down from the same point along grid lines: a right angle. Join the ends."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle all the triangles.", svg=row([tri(SCA, s=36), curvy(s=40), tri(EQD, s=40), tri(SQ, s=38), tri(RT, s=36)], gap=22),
             work=fr("{S}, {S}, {S}"), a="A, C, E"),
        dict(stars=1, prompt="Name the triangle.", svg=tri(EQ, s=60, ticks=[1, 1, 1]), work=fr("It is {B}"), a="equilateral"),
        dict(stars=1, prompt="A triangle has sides of 6 cm, 6 cm and 4 cm. What type is it?", work=mc(["equilateral", "isosceles", "scalene"]), a="b) isosceles"),
        dict(stars=2, prompt="True or false? This shape has 3 sides, so it is a triangle. Explain why.", svg=curvy(),
             work=TF + fr("because") + lines(1), a="False. One side is curved. Triangle sides are straight."),
        dict(stars=2, wide=True, prompt="Circle all the isosceles triangles.",
             svg=row([tri(ISO, s=36, ticks=[0, 1, 1]), tri(SCA, s=36), tri(RISO, s=38, ticks=[1, 1, 0], right=1), tri(EQ, s=40, ticks=[1, 1, 1])], gap=22),
             work=fr("{S}, {S}"), a="A and C (D has 3 equal sides: equilateral)"),
        dict(stars=2, wide=True, prompt="Explain why this is not a triangle.", svg=opened(), work=fr("It is not a triangle because") + lines(1), a="It is not closed."),
        dict(stars=3, prompt="Draw 2 different right triangles on the grid.", multistep=True, a="2 triangles, each with one right angle, different sizes or sides"),
        dict(stars=3, prompt="Draw a triangle.", calc=True, work=big("isosceles"), a="a triangle with 2 equal sides marked"),
    ],
    exit=[
        dict(wide=True, prompt="A triangle has sides of 7 cm, 4 cm and 5 cm. What type is it?", work=mc(["equilateral", "isosceles", "scalene"]), a="c) scalene"),
        dict(wide=True, prompt="True or false? A shape with 3 sides and one curved side is a triangle.", work=TF, a="False. Sides must be straight."),
    ],
)
L["student_intro"] = "In this lesson we will name triangles by their sides and angles."
finish_warm(L, WARM4, "Count in 4s for 8 × 4; count up from 275 dh to 500 dh; add the 4 sides; share 24 into 3 groups.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 4 · Triangles"
L["guide_url"] = "https://drive.google.com/file/d/1S-y1nIUUYkwhq0OhgHrAXHqCs4HR7vNV/view"
L["guide"] = guide(
    one="A triangle is a closed 2D shape with 3 straight sides and 3 vertices, named by its equal sides (equilateral, isosceles, scalene) and sometimes right-angled: “This is a ___ triangle because ___ sides are equal.”",
    dnm="all 4 parts of the definition: closed, 3 straight sides, 3 vertices, 2D. A right-angled triangle can also be isosceles or scalene.",
    model="Triangles with equal-side marks and lengths; the same triangle turned; non-examples (curved side, open, 4 sides).",
    avoid="Naming by how it looks without checking marks or lengths. Thinking a triangle has a “right way up”.",
    strands=["multiplication (fluency)", "money (last week)", "perimeter (last month)", "division (last term)"],
    checks=["A triangle has 3 sides.", "A right angle: yes.", "A square has 4 vertices."],
    gate="if sides, vertices and right angles are not secure, run the instructional assistant pre-teach (count sides and vertices, check corners) first.",
    vocab=[("equilateral", "3 equal sides"), ("isosceles", "2 equal sides"), ("scalene", "no equal sides")],
    words=["“Is it closed? Are the sides straight? How many vertices?”", "“Look at the marks. How many sides are equal?”",
           "“Turn it. Has anything changed?”", "“Is there a right angle too?”"],
    routine="Check it is a triangle, count the equal sides (marks or lengths), name it, check for a right angle.",
    route=["Odd one out: why each non-example is not a triangle.", "Define: 2D, closed, 3 straight sides, 3 vertices.",
           "Equilateral, isosceles, scalene from marks.", "From lengths in cm.", "Right-angled triangles, also isosceles or scalene.", "Draw triangles on grid paper."],
    ido_watch=["<b>Calls the curved shape a triangle:</b> “Are all 3 sides straight?”", "<b>Names by looks (“it looks equal”):</b> “Check the marks or the lengths.”"],
    talk="Partner A points to the equal sides. Partner B names the triangle. Together: “This is a ___ triangle because ___.” Swap.",
    wedo_watch=["<b>Says the upside-down triangle is not a triangle:</b> “Turn it. Are the sides the same?”", "<b>Thinks right-angled is a 4th type only:</b> “It is right-angled and isosceles.”"],
    stuck="Use straws or sticks of 2 lengths to build triangles; count the equal sticks.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and paper corners on the tables. Read each question aloud.",
    skip="Protect: what a triangle is and naming by equal sides. Leave the ★★★ drawing until naming is secure.",
    exits=["scalene: classifies by side lengths.", "False: knows sides must be straight."],
    show="Show an upside-down equilateral triangle. “Is it a triangle? What type?” (Yes, equilateral: turning changes nothing.)",
    stems="“This is a ___ triangle because ___ sides are equal.” “It is not a triangle because ___.”",
    support="Straws of 2 lengths, a paper square corner, dot or grid paper, rulers.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equilateral, isosceles, scalene.",
                      point="We name triangles by how many sides are equal. The small marks show equal sides. Turning a triangle does not change its name.",
                      ell="Touch 3 equal straws: “equilateral”. 2 equal: “isosceles”. All different: “scalene”. Students echo.",
                      student="“This is an isosceles triangle because 2 sides are equal.” Choral, partner, alone.",
                      tier2="Build each triangle with straws: 3 the same, 2 the same, all different.")

attach(L, {
    "prereq": [
        N("In this problem we count sides.", "A triangle has 3 straight sides.", ["Touch each side.", "Count: 3."], "Frame: “It has 3 sides.”",
          "Trace each side with a finger.", "Counting vertices twice (6). Response: “Touch each side once.”", tools=[S2D("triangle")]),
        N("In this problem we check a right angle.", "A right angle is a square corner.", ["Put a paper corner in it.", "It fits: yes."], "Frame: “It is a right angle.”",
          "Use a paper square corner.", "Saying no. Response: “Check with the corner.”", tools=[{"k": "angle", "deg": 90}]),
        N("In this problem we count vertices.", "A vertex is a corner where 2 sides meet. A square has 4.", ["Touch each corner.", "4."], "Frame: “It has 4 vertices.”",
          "Put a counter on each corner.", "Writing 2. Response: “Touch every corner.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[S2D("square")]),
    ],
    "ido": [
        N("In this problem we find the triangle.", "A triangle is closed, with 3 straight sides and 3 vertices. Each other shape breaks one rule.",
          ["A: curved side.", "B: not closed.", "C: 4 sides.", "D: a triangle."], "Point: “closed”, “straight”, “vertex”.", "Trace each shape with a finger.",
          "Circling A (3 sides). Response: “Is every side straight?”", say="“Is it closed? Are the sides straight?”", student="“D is a triangle because ___.”",
          tools=[S2D("triangle", "square")]),
        N("In this problem we name a triangle.", "The 2 marks show 2 equal sides: isosceles.", ["Find the marks.", "2 sides are equal.", "Isosceles."],
          "Frame: “2 sides are equal, so it is isosceles.”", "Build it with 2 long straws and 1 short.", "Saying equilateral. Response: “Count the marked sides.”",
          tools=[S2D("isosceles triangle")]),
        N("In this problem we use lengths.", "7 cm, 5 cm, 4 cm are all different: no equal sides, scalene.", ["Read the 3 lengths.", "No 2 are the same.", "Scalene."],
          "Frame: “No sides are equal, so it is scalene.”", "Use 3 straws of different lengths.", "Saying isosceles (it looks like it). Response: “Read the lengths.”",
          tools=[S2D("scalene triangle")]),
    ],
    "wedo": [
        N("In this problem the triangle is turned.", "Turning does not change the sides or vertices: still a triangle, still equilateral.",
          ["3 straight sides, closed: a triangle.", "3 marks: 3 equal sides.", "Equilateral. Ron is wrong."], "Frame: “It is still a triangle because ___.”",
          "Turn a paper triangle round.", "Agreeing with Ron. Response: “Turn it back. Did anything change?”", tools=[S2D("equilateral triangle")]),
        N("In this problem we use 2 names.", "The square mark shows a right angle; the marks show 2 equal sides. A triangle can be both.",
          ["Square mark: right-angled.", "2 marks: isosceles.", "Right-angled and isosceles."], "Frame: “It is ___ and ___.”",
          "Check the corner with a paper square.", "Giving only one name. Response: “Look for the marks too.”", tools=[S2D("right triangle")]),
        N("In this problem we sort triangles.", "Look at the marks on each: 3, 2 or none.", ["B: 3 marks: equilateral.", "C: 2 marks: isosceles.", "A, D: no marks: scalene."],
          "Frame: “___ goes in ___ because ___.”", "Cover all but one triangle.", "Putting D in its own group. Response: “How many equal sides does D have?”"),
        N("In this problem we draw a right-angled triangle.", "Draw 2 lines from one point along the grid: across and down. They make a right angle. Join the ends.",
          ["Pick a point.", "Draw across 4 squares.", "Draw down 3 squares.", "Join the ends."], "Frame: “My triangle has a right angle.”",
          "Use a ruler and the grid lines.", "Joining with a curve. Response: “Use a ruler: sides are straight.”", tools=[{"k": "grid", "cols": 10, "rows": 6}]),
    ],
    "youdo": [
        N("In this problem we circle all the triangles.", "Check each shape: closed, 3 straight sides.", ["A: yes.", "B: curved side.", "C: yes (turned).", "D: 4 sides.", "E: yes."],
          "Frame: “___ is a triangle.”", "Trace each shape.", "Missing C (upside down). Response: “Turned triangles count.”", tell="“Check: closed, 3 straight sides.”"),
        N("In this problem we name a triangle.", "3 marks: 3 equal sides: equilateral.", ["Count the marks.", "Equilateral."], "Frame: “It is equilateral.”",
          "Use 3 equal straws.", "Saying isosceles. Response: “How many sides are marked?”", tell="“Count the marked sides.”"),
        N("In this problem we use lengths.", "6 cm and 6 cm are equal: 2 equal sides, isosceles.", ["6 = 6.", "2 equal sides.", "Circle b)."],
          "Read each choice aloud.", "Use straws: 2 of 6 cm, 1 of 4 cm.", "Circling scalene. Response: “Are any 2 the same?”", tell="“Find equal lengths.”"),
        N("In this problem we check a statement.", "Triangle sides must be straight; one side here is curved, so it is not a triangle.",
          ["Count: 3 sides.", "One side curves.", "False."], "Frame: “It is false because ___.”", "Lay a ruler on each side.",
          "Circling true. Response: “Are all the sides straight?”", tell="“Check every rule.”"),
        N("In this problem we circle all the isosceles triangles.", "Isosceles has 2 equal sides. Equilateral has 3, so it has its own name here.",
          ["A: 2 marks: yes.", "B: no marks.", "C: 2 marks: yes.", "D: 3 marks: equilateral."], "Frame: “___ is isosceles.”",
          "Count marks on each.", "Missing C (it has a right angle). Response: “Count its marks.”", tell="“Count the marks on each one.”"),
        N("In this problem we explain.", "The sides do not meet: the shape is not closed.", ["Trace it.", "There is a gap.", "Not closed."],
          "Frame: “It is not a triangle because it is not closed.”", "Trace with a finger: can you get back?", "Writing “it has 4 lines”. Response: “Look at the gap.”",
          tell="“Check: is it closed?”"),
        N("In this problem we draw 2 right triangles.", "Each needs a square corner. Different sizes or different side lengths make them different.",
          ["Triangle 1: across 3, down 2, join.", "Triangle 2: across 5, down 4, join.", "Check each corner."], "Frame: “Both have a right angle.”",
          "Use the grid lines for the right angle.", "Drawing the same triangle twice. Response: “Make the sides different.”",
          tell="“Use grid lines for the square corner.”", reveals="Draws right triangles (assessment format).", tools=[{"k": "grid", "cols": 12, "rows": 6}]),
        N("In this problem we draw an isosceles triangle.", "Make 2 sides the same: from a middle top point, go down to 2 points the same distance away.",
          ["Draw a base 4 squares.", "Mark the middle, go up 3.", "Join to both ends.", "Mark the 2 equal sides."], "Frame: “2 sides are equal.”",
          "Count squares left and right.", "Sides not equal. Response: “Count the squares each way.”", tell="“Start from the middle.”",
          reveals="Builds a triangle from its property. Skip if overloaded.", tools=[{"k": "grid", "cols": 10, "rows": 6}]),
    ],
    "exit": [
        N("In this problem we name a triangle.", "c) scalene.", ["No equal sides."], "Read the question aloud.", "Read aloud.",
          "Circling isosceles. Note it; do not correct now.", reveals="Classifies by lengths."),
        N("In this problem we check the rule.", "False.", ["Sides must be straight."], "Read the question aloud.", "Read aloud.",
          "Circling true. Note it for tomorrow.", reveals="Uses the full definition."),
    ],
})
keep_amounts(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, wdiv, SH, ANG, GRID  # noqa: E402

TS = lambda *n: SH(*n, show=("sides", "angles"))
MEAS = "Measure each side with a ruler or a strip of paper. Mark equal sides with the same tick."


def kind(name, shape, why):
    """support card: name a triangle by its sides (or angles)."""
    return S([f"Make the triangle with straws.", MEAS, f"{why} It is {name}."],
             ["Trace the triangle. Mark equal sides with ticks, and a right angle with a small square.", "Read the marks: 3 ticks the same, 2 the same, or none."],
             "“Equilateral: 3 equal sides. Isosceles: 2 equal sides. Scalene: no equal sides.”", [TS(shape)])


def sides(a, b, d):
    s = sorted([a, b, d])
    n = "equilateral" if a == b == d else "isosceles" if len(set([a, b, d])) == 2 else "scalene"
    return S([f"Cut 3 straws: {a} cm, {b} cm and {d} cm. Make the triangle.", "Lay the straws side by side. Which are the same length?", f"It is {n}."],
             [f"Draw 3 lines: {a} cm, {b} cm, {d} cm.", "Put a tick on equal lengths."], "“Count the equal sides.”", [TS({"equilateral": "equilateral triangle", "isosceles": "isosceles triangle", "scalene": "scalene triangle"}[n])])


TRI = S(["Make each shape with straws or string.", "A triangle has 3 straight sides and is closed. Curved sides or a gap: not a triangle."], ["Trace each shape. Tick each straight side.", "Check: 3 straight sides, no gaps."],
        "“3 straight sides, closed.”", [SH("triangle", "square")])

done(L, warm=[
    wmul(8, 4),
    wsub(500, 275, "dh"),
    W("In this box we find the perimeter of a square with sides of 5 cm.", ["A square has 4 equal sides.", "5 + 5 + 5 + 5.", "20 cm."],
      "Perimeter is all the way round. A square has 4 equal sides.", "Frame: “The perimeter is ___ cm.”", "Make a square with 4 straws of 5 cm.",
      "Writing 5 or 25. Response: “How many sides? Add them all.”", [GRID(5, 5)],
      S(["Make a square with 4 straws of 5 cm.", "Lay them end to end: 20 cm."], ["Draw the square. Write 5 on every side.", "Count in 5s: 20."], "“4 equal sides.”", [GRID(5, 5)])),
    wdiv(24, 3),
], sup={
    "prereq": [
        S(["Make a triangle with 3 straws.", "Count the straws: 3."], ["Trace it. Tick each side: 3.", "Tri means 3."], "“A triangle has 3 sides.”", [SH("triangle")]),
        S(["Fold a paper corner: a right angle.", "Put it in the angle. It fits: yes."], ["Draw a small square in the corner.", "A square corner is a right angle."], "“A right angle is a square corner.”", [ANG(90)]),
        S(["Make a square with 4 straws.", "Count the corners: 4 vertices."], ["Draw a square. Put a dot on each corner.", "4 dots."], "“A vertex is a corner.”", [SH("square", show=("vertices",))]),
    ],
    "ido": [
        TRI,
        kind("isosceles", "isosceles triangle", "2 sides are the same length."),
        kind("scalene", "scalene triangle", "7 cm, 5 cm and 4 cm: no sides are the same."),
    ],
    "wedo": [
        S(["Make the triangle with straws. Turn it upside down.", "It still has 3 equal sides: an equilateral triangle."], ["Trace it. Turn the paper.", "The sides do not change when it turns."], "“Turning a shape does not change it.”", [TS("equilateral triangle")]),
        S(["Make the triangle with straws.", "Test the corners: 1 right angle. Measure the sides: 2 are equal."], ["Trace it. Draw a small square in the right angle. Tick the 2 equal sides.", "Right-angled and isosceles."], "“Name it by its angle and by its sides.”", [TS("right triangle")]),
        S(["Make each triangle with straws.", MEAS, "Sort them into equilateral, isosceles and scalene."], ["Trace each triangle. Tick equal sides.", "Write each letter in its group."], "“Count the equal sides.”", [TS("scalene triangle", "equilateral triangle", "isosceles triangle", "right triangle")]),
        S(["Put a paper corner on the grid. Draw along its 2 edges.", "Join the ends with a straight line."], ["Use the grid lines for the square corner.", "Draw a small square in the right angle."], "“Use the grid lines to make a square corner.”", [GRID(10, 6)]),
    ],
    "youdo": [
        S(["Make each shape with straws or string.", "Keep the ones with 3 straight sides that are closed."], ["Trace each shape. Tick each straight side.", "Circle the ones with 3 straight sides."], "“3 straight sides, closed.”", [SH("scalene triangle", "equilateral triangle", "square", "right triangle")]),
        kind("equilateral", "equilateral triangle", "All 3 sides are the same length."),
        sides(6, 6, 4),
        S(["Make the shape with 2 straws and a bent pipe cleaner.", "One side bends: it is curved, not straight."], ["Trace it. Tick the straight sides: only 2.", "A triangle needs 3 straight sides."], "“Triangle sides are straight.”", [SH("triangle")]),
        S(["Make each triangle with straws.", MEAS, "Keep the ones with exactly 2 equal sides."], ["Trace each triangle. Tick equal sides.", "3 equal sides is equilateral, not isosceles."], "“Isosceles: exactly 2 equal sides.”", [TS("isosceles triangle", "scalene triangle", "right triangle", "equilateral triangle")]),
        S(["Make the shape with 3 straws, leaving a gap.", "It is not closed: not a triangle."], ["Trace it. Find the gap.", "Join the gap to make it a triangle."], "“A triangle is closed.”", [SH("triangle")]),
        S(["Put a paper corner on the grid. Draw along its edges.", "Join the ends. Do it again with a different size."], ["Use the grid lines for each square corner.", "Make the 2 triangles different sizes."], "“Each one needs one square corner.”", [GRID(12, 6)]),
        S(["Use 2 straws of the same length and 1 different straw.", "Make the triangle and trace it."], ["Draw the triangle on the grid.", "Mark the 2 equal sides with ticks."], "“2 equal sides: mark them.”", [GRID(10, 6)]),
    ],
    "exit": [
        sides(7, 4, 5),
        S(["Make a shape with 2 straws and a bent pipe cleaner.", "One side is curved: not a triangle."], ["Draw it. Tick the straight sides: only 2.", "A triangle needs 3 straight sides."], "“Triangle sides are straight.”", [SH("triangle")]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [8]}, {"k": "multchart", "col": 4, "hit": [8, 4]}],
        [{"k": "base10", "a": 500, "b": 275, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 500, "b": 275, "mode": "steps"}, {"k": "pvchart", "digits": 500}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 5, "rows": 5}, {"k": "geoboard", "size": 6}],
        [{"k": "barmodel", "mode": "group", "total": 24, "groups": 3, "each": 8}, {"k": "array", "rows": 8, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [8, 3]}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["triangle"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}],
        [{"k": "angle", "deg": 90}, {"k": "geoboard", "size": 6}],
        [{"k": "shapes2d", "shapes": ["square"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["triangle", "square"]}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [4, 0], [2, 3]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["isosceles triangle"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["scalene triangle"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [1, 3]]], "show": ["sides", "angles"]}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": ["equilateral triangle"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["right triangle"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [0, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["scalene triangle", "equilateral triangle", "isosceles triangle", "right triangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 11, "shapes": [[[0, 0], [5, 0], [1, 3]], [[6, 0], [10, 0], [8, 3]]], "show": ["sides", "angles"]}],
        [{"k": "geoboard", "size": 6}, {"k": "grid", "cols": 10, "rows": 6}, {"k": "areatiles", "cols": 10, "rows": 6}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["scalene triangle", "equilateral triangle", "square", "right triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 11, "shapes": [[[0, 0], [5, 0], [1, 3]], [[6, 0], [10, 0], [8, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["equilateral triangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["isosceles triangle", "scalene triangle", "right triangle", "equilateral triangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 11, "shapes": [[[0, 0], [4, 0], [2, 4]], [[5, 0], [10, 0], [6, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}],
        [{"k": "geoboard", "size": 6}, {"k": "grid", "cols": 12, "rows": 6}, {"k": "areatiles", "cols": 12, "rows": 6}],
        [{"k": "geoboard", "size": 6}, {"k": "grid", "cols": 10, "rows": 6}, {"k": "areatiles", "cols": 10, "rows": 6}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["scalene triangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [1, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": 500, "b": 275, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 500}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 5, "rows": 5}),
        ({"k": "equalgroups", "groups": 3, "each": 8, "total": 24}, {"k": "equalgroups", "groups": 3, "each": 8, "total": 24}),
    ],
    "prereq": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["triangle"]}),
        ({"k": "angle", "deg": 90}, {"k": "geoboard", "size": 6}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square"]}),
    ],
    "ido": [
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [4, 0], [2, 3]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["triangle", "square"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["isosceles triangle"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [1, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["scalene triangle"]}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["equilateral triangle"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [0, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["right triangle"]}),
        ({"k": "geoboard", "size": 11, "shapes": [[[0, 0], [5, 0], [1, 3]], [[6, 0], [10, 0], [8, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["scalene triangle", "equilateral triangle", "isosceles triangle", "right triangle"], "show": ["sides", "angles"]}),
        ({"k": "grid", "cols": 10, "rows": 6}, {"k": "grid", "cols": 10, "rows": 6}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 11, "shapes": [[[0, 0], [5, 0], [1, 3]], [[6, 0], [10, 0], [8, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["scalene triangle", "equilateral triangle", "square", "right triangle"], "show": ["sides"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["equilateral triangle"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}),
        ({"k": "geoboard", "size": 11, "shapes": [[[0, 0], [4, 0], [2, 4]], [[5, 0], [10, 0], [6, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["isosceles triangle", "scalene triangle", "right triangle", "equilateral triangle"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}),
        ({"k": "grid", "cols": 12, "rows": 6}, {"k": "grid", "cols": 12, "rows": 6}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 10, "rows": 6}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [1, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["scalene triangle"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}),
    ],
})
