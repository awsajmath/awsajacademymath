"""Grade 5 · Angles in polygons.
Sources: WRM Y6 Summer Block 1 (Shape) Step 8 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Split a polygon into triangles with lines from ONE vertex (no crossing lines): the number of
triangles is the number of sides minus 2, so the sum of the interior angles is triangles × 180° (pentagon 3 × 180° =
540°, hexagon 4 × 180° = 720°). A regular polygon has equal angles: one angle = sum ÷ number of sides (540° ÷ 5 =
108°). A missing angle in an irregular polygon = sum − the known angles. Every shape is drawn to its true angles.
CCSS 4.MD.C.7 (angle measure is additive), 5.G.B.3. Test formats: 4-option multiple choice, circle one and "Explain",
True / False with "Explain", a table to complete, 2-step items with a working grid (multistep=True).
Simplified for Grade 5 (SPED / ELL). Pictures are our own. Year build yb59. The site lists this title in G5 W27."""
from defs._yb59_ang import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, poly, polys_row,
                            square_tris, ttable)
from defs._yb56 import big_pic  # picture fixes (G5): the meeting-point picture prints large

AN = lambda d: {"k": "angle", "deg": d}
SH = lambda *k: {"k": "shapes2d", "shapes": list(k)}
REG = lambda n, side=1.2, s=120, **k: poly([(n - 2) * 180 / n] * n, [side] * (n - 2), s=s, **k)
PENT = [96, 128, 135, 109, 72]
HEX = [111, 147, 82, 140, 132, 108]

WARM4 = [
    calc("9 × 12 =", "108", "Multiplication facts", "fluency"),
    Wm(wq("A triangle has angles 50° and 60°. Find the third angle.", None, "{B}°"), "70", "Triangle: 50°, 60° and ?", "Angles in a triangle", "last week"),
    Wm(wq("Convert 2 kg 500 g to grams.", None, "{B} g"), "2,500", "2 kg 500 g = ___ g", "Measurement", "last month"),
    calc("1,456 + 2,789 =", "4,245", "Column addition", "last term"),
]

L = dict(
    id="G5_Angles_in_polygons", warm_h=30, check_h=46,
    tools=["shapes2d", "angle", "protractor", "barmodel"],
    grade="Grade 5",
    title="Angles in polygons",
    ican="I can find the sum of the angles in a polygon.",
    ccss="4.MD.C.7, 5.G.B.3",
    wrm="WRM Year 6 · Summer Block 1 · Step 8",
    prereq=[
        dict(q=wq("The angles in a triangle sum to", None, "{B}°"), a="180", slide="Angles in a triangle sum to ___°"),
        dict(q=wq("The angles in a quadrilateral sum to", None, "{B}°"), a="360", slide="Angles in a quadrilateral sum to ___°"),
        dict(q='<p class="big">180 × 3 =</p>', a="540", slide="180 × 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("polygon", "a closed shape with straight sides"), ("regular polygon", "all sides equal and all angles equal"),
               ("interior angle", "an angle inside a shape, at a vertex")],
        svg=REG(5, diags=0),
        rule="Draw lines from 1 vertex to split the polygon into triangles. Triangles = sides − 2. Sum of the angles = triangles × 180°.",
        stem="A ___ has ___ sides, so ___ triangles. ___ × 180° = ___°.",
    ),
    ido=[
        dict(prompt="Find the sum of the angles in the pentagon.", svg=REG(5, diags=0),
             work=frs("{B} triangles", "{B} × 180° = {B}°"), a="3; 3, 540",
             notes="Lines from 1 vertex make 3 triangles. Each triangle is 180°. 3 × 180 = 540."),
        dict(prompt="Find the sum of the angles in the hexagon.", svg=REG(6, side=1.0, diags=0),
             work=frs("6 − 2 = {B} triangles", "{B} × 180° = {B}°"), a="4; 4, 720",
             notes="6 sides, so 6 − 2 = 4 triangles. 4 × 180 = 720."),
        dict(prompt="This is a regular pentagon. Find angle a.", svg=REG(5, labels=["a"] + [None] * 4, ticks=[(0, 1, 2, 3, 4)]),
             work=fr("540° ÷ 5 = {B}°"), a="108", notes="Regular: the 5 angles are equal. They share 540: 540 ÷ 5 = 108."),
    ],
    wedo=[
        dict(wide=True, prompt="Complete the table.",
             svg=ttable(["Polygon", "Sides", "Triangles", "Angle sum"],
                        [["pentagon", 5, 3, "540°"], ["heptagon", 7, None, None], ["octagon", 8, None, None]],
                        w0=220, w=200, rh=66, fs=34),
             work="", a="heptagon: 5, 900°; octagon: 6, 1,080°"),
        dict(prompt="Eman says: “I drew lines from the center. 5 triangles, so the pentagon is 5 × 180° = 900°.” Circle True or False. Explain.",
             svg=None, work=TF + fr("From 1 vertex: {B} triangles. {B}°."), a="False. Lines from the center add 360° extra. From 1 vertex: 3 triangles, 540°."),
        dict(prompt="A pentagon has angles 96°, 128°, 135°, 109° and p. Find p.", multistep=True,
             svg=poly([96, 128, 135, 109, 72], [1.2, 1.0, 1.1], labels=[96, 128, 135, 109, "p"], s=150, fs=34),
             work=fr("p = {B}°"),
             a="96 + 128 + 135 + 109 = 468; 540 − 468 = 72"),
        dict(prompt="Circle the sum of the angles in a hexagon.", svg=None, work=mc(["540°", "720°", "1,080°", "360°"]), a="b) 720°"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw lines from A to split the hexagon into triangles. Write the number of triangles.",
             svg=REG(6, side=1.0, s=170, vlabels=["A", "", "", "", "", ""], write=True, vdots=True), work=fr("{B} triangles"), a="4"),
        dict(stars=1, prompt="Find the sum of the angles in a heptagon (7 sides).", svg=None,
             work=frs("7 − 2 = {B} triangles", "{B} × 180° = {B}°"), a="5; 5, 900"),
        dict(stars=1, prompt="This is a regular hexagon. The angles sum to 720°. Find angle y.", svg=REG(6, side=1.0, labels=["y"] + [None] * 5, ticks=[tuple(range(6))]),
             work=fr("720° ÷ 6 = {B}°"), a="120"),
        dict(stars=2, prompt="A regular decagon has 10 sides. Find one angle.", svg=None, work=True, multistep=True,
             a="10 − 2 = 8 triangles; 8 × 180 = 1,440; 1,440 ÷ 10 = 144"),
        dict(stars=2, prompt="Find angle q.", svg=poly(HEX, [1.0, 1.1, 0.9, 1.0], labels=HEX[:5] + ["q"], s=210),
             work=frs("The 5 angles sum to {B}°.", "720° − {B}° = {B}°"), a="612; 612, 108"),
        dict(stars=2, wide=True, prompt="A is a regular pentagon. B is not regular. Circle the angle you can find: a or b. Explain.",
             svg=polys_row([REG(5, labels=["a"] + [None] * 4, ticks=[(0, 1, 2, 3, 4)]), poly(PENT, [1.2, 1.1, 1.0], labels=["b"] + [None] * 4, s=120)]),
             work=choices(["a", "b"]) + fr("a = 540° ÷ 5 = {B}°"), a="a; 108 (A is regular: equal angles)"),
        dict(stars=3, prompt="A square and 2 equilateral triangles meet at a point. Find angle x.", svg=big_pic(square_tris(s=210, fs=46, lr=62), 5),
             work=fr("360° − {B}° = {B}°"), a="210, 150 (90 + 60 + 60 = 210)"),
        dict(stars=3, prompt="Dalal says: “A decagon has 10 sides, so its angles sum to 10 × 180° = 1,800°.” Explain why Dalal is wrong.", svg=None,
             work=fr("Triangles = sides − 2 = {B}.") + fr("{B} × 180° = {B}°"), a="8; 8, 1,440"),
    ],
    exit=[
        dict(wide=True, prompt="Find the sum of the angles in an octagon (8 sides).", svg=None, work=frs("8 − 2 = {B} triangles", "{B} × 180° = {B}°"), a="6; 6, 1,080"),
        dict(wide=True, prompt="This is a regular octagon. The angles sum to 1,080°. Find angle a.", svg=REG(8, side=0.6, labels=["a"] + [None] * 7),
             work=fr("1,080° ÷ 8 = {B}°"), a="135"),
    ],
)
L["student_intro"] = "In this lesson we will find the sum of the angles in a polygon. We split it into triangles."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a paper triangle for box 2, a conversion table for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 8 · Angles in polygons"
L["guide_url"] = "https://drive.google.com/file/d/1K3hMUmsgGdHdBxQvaUGwIka7OOKdA5P9/view"
L["guide"] = guide(
    one="Lines from one vertex split a polygon into (sides − 2) triangles, so the angles sum to triangles × 180°: “A ___ has ___ sides, so ___ triangles. ___ × 180° = ___°.”",
    dnm="draw from ONE vertex only (no crossing lines, not from the center); it is triangles × 180°, not sides × 180°. Regular: one angle = sum ÷ sides.",
    model="A polygon split into triangles from one vertex, next to a table: sides · triangles · angle sum.",
    avoid="Measuring with a protractor (calculate). Lines from the center or from several vertices. Sides × 180°.",
    strands=["multiplication facts (fluency)", "angles in a triangle (last week)", "measurement (last month)", "column addition (last term)"],
    checks=["Triangle: 180°.", "Quadrilateral: 360°.", "180 × 3 = 540."],
    gate="if students cannot say triangle 180° and quadrilateral 360°, draw the line that splits a quadrilateral into 2 triangles first.",
    vocab=[("polygon", "a closed shape with straight sides"), ("regular polygon", "all sides and angles equal"), ("interior angle", "an angle inside a shape")],
    words=["“Pick 1 vertex. Draw lines to the other vertices.”", "“Triangles = sides − 2.”", "“Sum = triangles × 180°.”",
           "“Regular: the angles are equal, so divide the sum by the number of sides.”"],
    routine="Count the sides, take away 2 for the triangles, times 180, then (regular) divide by the sides or (missing angle) subtract the known angles.",
    route=["Recall: triangle 180°, quadrilateral 2 triangles 360°.", "Pentagon: lines from 1 vertex make 3 triangles, 540°.", "Hexagon: 4 triangles, 720°; the pattern: sides − 2.",
           "Complete the table to an octagon.", "Regular polygon: one angle = sum ÷ sides (108°).", "Irregular: missing angle = sum − known angles; shapes at a point: 360°."],
    ido_watch=["<b>Draws lines from the center:</b> “Those make extra angles in the middle. Start at 1 vertex.”",
               "<b>Does sides × 180°:</b> “Count the triangles you drew. Is it 5 or 3?”"],
    talk="Partner A draws the lines from 1 vertex and counts the triangles; partner B says the angle sum and fills the table.",
    wedo_watch=["<b>Agrees with Eman (900°):</b> “The angles at the center make a full turn: 360° extra. 900 − 360 = 540.”",
                "<b>Adds all the angles and stops:</b> “That is the known part. Now take it from 540.”"],
    stuck="Use the table: sides, then sides − 2, then × 180. Draw on a paper polygon and color each triangle.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. The table from We Do stays on the board.",
    skip="Protect: lines from 1 vertex, triangles = sides − 2, × 180°. Leave the shapes at a point and Dalal (★★★) until the table method is secure.",
    exits=["1,080°: 8 − 2 = 6 triangles; 6 × 180 = 1,080.", "135°: 1,080 ÷ 8 = 135."],
    show="Show a hexagon. “How many triangles from 1 vertex? What is the angle sum?” (4 triangles, 720°.)",
    stems="“A ___ has ___ sides, so ___ triangles.” “___ × 180° = ___°.” “It is regular, so each angle is ___ ÷ ___ = ___°.”",
    support="Paper polygons and rulers to draw the lines, the table on a card, colored pencils for the triangles.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: polygon, regular polygon, interior angle.",
                      point="Every polygon splits into triangles from one vertex; each triangle holds 180°, so the triangles tell us the angle sum.",
                      ell="Trace the straight sides: “polygon”. Show equal tick marks and equal arcs: “regular”. Point inside a corner: “interior angle”.",
                      student="“A pentagon has 5 sides, so 3 triangles. 3 × 180° = 540°.” Rehearse: choral, partner, on your own.",
                      tier2="Cut a paper pentagon along the lines from 1 vertex: 3 triangles. Tear their corners: they fill the pentagon's angles.",
                      watch="Students who think more sides means sides × 180. Response: “Count the triangles you can draw.”")

attach(L, {
    "prereq": [
        N("In this problem we recall the triangle sum.", "The 3 corners of a triangle make a straight line: 180°.", ["Think of the torn corners.", "A straight line.", "Write 180."],
          "Frame: “The angles in a triangle sum to 180°.”", "Tear the corners of a paper triangle.", "Writing 360. Response: “That is a quadrilateral.”", tools=[AN(180)]),
        N("In this problem we recall the quadrilateral sum.", "A quadrilateral is 2 triangles: 2 × 180° = 360°.", ["1 line makes 2 triangles.", "2 × 180.", "Write 360."],
          "Frame: “The angles in a quadrilateral sum to 360°.”", "Draw the line on a paper square.", "Writing 180. Response: “How many triangles?”", tools=[SH("square")]),
        N("In this problem we multiply 180.", "180 × 3 = 540: 100 × 3 = 300 and 80 × 3 = 240.", ["100 × 3 = 300.", "80 × 3 = 240.", "300 + 240 = 540."],
          "Frame: “180 × 3 = 540.”", "Use the column method tool.", "Writing 340. Response: “80 × 3 is 240.”", tools=[{"k": "column", "op": "x", "a": 180, "b": 3}]),
    ],
    "ido": [
        N("In this problem we split a pentagon.", "Lines from 1 vertex make 3 triangles, and the triangles fill the angles exactly: 3 × 180° = 540°.",
          ["Pick 1 vertex.", "Draw lines to the far vertices: 3 triangles.", "3 × 180 = 540."], "Frame: “3 triangles. 3 × 180° = 540°.”", "Color each triangle.",
          "Drawing from the center (5 triangles). Response: “Start at a vertex.”", say="“Each triangle is 180°.”", tools=[SH("pentagon")]),
        N("In this problem we split a hexagon.", "6 sides: 6 − 2 = 4 triangles; 4 × 180° = 720°.", ["Count the sides: 6.", "6 − 2 = 4 triangles.", "4 × 180 = 720."],
          "Frame: “6 sides, so 4 triangles. 4 × 180° = 720°.”", "Draw the lines on a paper hexagon.", "Writing 6 × 180. Response: “Count the triangles.”",
          say="“The 2 sides next to the vertex do not make new triangles: sides − 2.”", tools=[SH("hexagon")]),
        N("In this problem the pentagon is regular.", "Regular means the 5 angles are equal, so they share 540°: 540 ÷ 5 = 108°.", ["The sum is 540°.", "5 equal angles.", "540 ÷ 5 = 108."],
          "Frame: “It is regular, so each angle is 540° ÷ 5 = 108°.”", "Share 540 into 5 equal parts with a bar model.", "Writing 540. Response: “That is all 5 angles.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 540, "groups": 5, "each": "?", "answer": 108}]),
    ],
    "wedo": [
        N("In this problem we complete the table.", "Each extra side adds 1 triangle (180°): heptagon 5 triangles 900°, octagon 6 triangles 1,080°.",
          ["Sides − 2 = triangles.", "Triangles × 180.", "Fill each row."], "Frame: “7 sides, so 5 triangles. 5 × 180° = 900°.”", "Read the pattern down the column.",
          "Writing 7 triangles. Response: “Sides − 2.”", tools=[SH("octagon"), {"k": "column", "op": "x", "a": 180, "b": 5}, {"k": "column", "op": "x", "a": 180, "b": 6}]),
        N("In this problem we check Eman.", "Lines from the center make 5 triangles, but the angles at the center are extra (a full turn, 360°): 900 − 360 = 540.",
          ["Lines from 1 vertex: 3 triangles.", "3 × 180 = 540.", "Circle False."], "Frame: “It is false because the angles at the center are extra.”",
          "Draw both ways on 2 paper pentagons.", "Circling True. Response: “Are the center angles inside the pentagon's corners?”", tools=[SH("pentagon")]),
        N("In this problem we find a missing angle.", "A pentagon is 540°. 96 + 128 + 135 + 109 = 468; 540 − 468 = 72°.", ["Sum: 540°.", "Add the 4 known angles on the grid: 468.", "540 − 468 = 72."],
          "Frame: “The angles I know sum to 468°. 540° − 468° = 72°.”", "Bar model: 540 on top.", "Taking from 360. Response: “It has 5 sides: 540.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 540, "parts": [96, 128, 135, 109, "?"], "answer": 72}]),
        N("In this problem we choose the angle sum.", "A hexagon is 4 triangles: 720°.", ["6 − 2 = 4.", "4 × 180 = 720.", "Circle b."],
          "Frame: “A hexagon is 4 triangles, so 720°.”", "Use the table.", "Circling 1,080 (6 × 180). Response: “Triangles, not sides.”", tools=[SH("hexagon")]),
    ],
    "youdo": [
        N("In this problem we draw the triangles.", "From A, 3 lines make 4 triangles.", ["1. Start at A.", "2. Draw a line to each far vertex.", "3. Count the triangles: 4."],
          "Frame: “I drew 3 lines. There are 4 triangles.”", "Use a ruler.", "Lines crossing. Response: “All lines start at A.”", tell="“Every line starts at A.”", tools=[SH("hexagon")]),
        N("In this problem we find a heptagon's angle sum.", "7 − 2 = 5 triangles; 5 × 180° = 900°.", ["1. 7 − 2 = 5.", "2. 5 × 180.", "3. Write 900."],
          "Frame: “5 triangles. 5 × 180° = 900°.”", "Use the table.", "Writing 1,260 (7 × 180). Response: “Triangles = sides − 2.”", tell="“Take away 2 first.”",
          tools=[{"k": "column", "op": "x", "a": 180, "b": 5}]),
        N("In this problem the hexagon is regular.", "6 equal angles share 720°: 720 ÷ 6 = 120°.", ["1. Sum: 720°.", "2. 6 equal angles.", "3. 720 ÷ 6 = 120."],
          "Frame: “Each angle is 720° ÷ 6 = 120°.”", "Bar model: share 720 into 6.", "Writing 720. Response: “That is all 6 angles.”", tell="“Regular: share the sum.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 720, "groups": 6, "each": "?", "answer": 120}]),
        N("In this problem there are 3 steps.", "10 − 2 = 8 triangles; 8 × 180 = 1,440; 1,440 ÷ 10 = 144°.", ["1. 10 − 2 = 8.", "2. 8 × 180 = 1,440.", "3. 1,440 ÷ 10 = 144."],
          "Frame: “Each angle is 1,440° ÷ 10 = 144°.”", "Write each step on the grid.", "Stopping at 1,440. Response: “That is all 10 angles.”", tell="“3 steps: triangles, sum, share.”",
          tools=[{"k": "column", "op": "x", "a": 180, "b": 8}]),
        N("In this problem we find a missing angle.", "A hexagon is 720°. The 5 known angles sum to 612; 720 − 612 = 108°.", ["1. Sum: 720°.", "2. Add the 5 known angles: 612.", "3. 720 − 612 = 108."],
          "Frame: “The angles I know sum to 612°.”", "Check off each angle as you add it.", "Using 540. Response: “Count the sides: 6.”", tell="“Check off each angle you add.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 720, "parts": [111, 147, 82, 140, 132, "?"], "answer": 108}]),
        N("In this problem we choose and explain.", "A is regular, so its 5 angles are equal: a = 540 ÷ 5 = 108°. B's angles are not equal, so b is unknown.",
          ["1. Which shape is regular? A.", "2. Equal angles share 540.", "3. 540 ÷ 5 = 108."], "Frame: “I can find a because A is regular.”", "Compare the tick marks.",
          "Circling b. Response: “Are B's angles equal?”", tell="“Regular means equal angles.”", tools=[SH("pentagon")]),
        N("In this problem shapes meet at a point.", "Around the point is 360°. Square 90°, 2 triangles 60° each: 210. 360 − 210 = 150°.",
          ["1. Square corner: 90°.", "2. Equilateral triangle: 60° each.", "3. 360 − 210 = 150."], "Frame: “The angles around the point sum to 360°.”",
          "Put paper shapes around a dot.", "Using 180. Response: “Around a point is 360.”", tell="“Find each angle at the point first.”",
          reveals="Links polygon angles and angles around a point. Skip if overloaded.", tools=[AN(150)]),
        N("In this problem Dalal is wrong.", "Dalal used sides × 180. A decagon makes 10 − 2 = 8 triangles: 8 × 180 = 1,440°.", ["1. Triangles = 10 − 2 = 8.", "2. 8 × 180.", "3. Write 1,440."],
          "Frame: “Dalal is wrong because a decagon makes 8 triangles, not 10.”", "Draw a decagon and the lines from 1 vertex.", "Agreeing with Dalal. Response: “Count the triangles.”",
          tell="“Explain with the word triangles.”", reveals="Explains the sides − 2 rule. Skip if overloaded.", tools=[{"k": "column", "op": "x", "a": 180, "b": 8}]),
    ],
    "exit": [
        N("In this problem we find an octagon's angle sum.", "8 − 2 = 6 triangles; 6 × 180 = 1,080°.", ["Triangles, then × 180."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 8 × 180. Note it.", reveals="Uses sides − 2.", tools=[SH("octagon"), {"k": "column", "op": "x", "a": 180, "b": 6}]),
        N("In this problem the octagon is regular.", "1,080 ÷ 8 = 135°.", ["Share the sum."], "Read the question aloud.", "Read aloud.", "Writing 1,080. Note it.",
          reveals="Finds one angle of a regular polygon.", tools=[SH("octagon"), {"k": "barmodel", "mode": "share", "total": 1080, "groups": 8, "each": "?", "answer": 135}]),
    ],
})


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
SHARE = lambda t, g, e: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "answer": e}
TEAR = "Cut out a paper triangle. Tear off its 3 corners. Put them side by side: they make a straight line, 180°."
_cards("prereq", [
    _sup(["Cut out a paper triangle.", "Tear off the 3 corners.", "Put the corners side by side: a straight line, 180°."],
         ["Draw a triangle. Color the 3 angles.", "Draw them again next to each other on a straight line."], "“The 3 corners fill a straight line. A straight line is 180°.”",
         [AN(180), SH("triangle")]),
    _sup(["Cut out a paper square.", "Fold or cut it corner to corner: 2 triangles.", "2 triangles: 180° + 180° = 360°."],
         ["Draw a quadrilateral with 1 diagonal.", "Write 180° in each triangle."], "“1 line makes 2 triangles. 2 × 180° = 360°.”",
         [SH("square", "rectangle"), AN(90)]),
    _sup(["Show 180 with place value counters: 1 hundred, 8 tens.", "Make 3 copies: 3 hundreds and 24 tens.", "Exchange 20 tens for 2 hundreds: 540."],
         ["Area model: 100 | 80 by 3.", "300 + 240 = 540."], "“3 groups of 180. 3 hundreds and 3 groups of 80.”",
         [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 180}, COL("x", 180, 3)]),
])
_cards("ido", [
    _sup(["Cut out a paper pentagon.", "Draw 2 lines from 1 vertex and cut: 3 triangles.", "Tear the corners of each: each makes 180°."],
         ["Pentagon with 2 dashed lines from 1 vertex.", "Color the 3 triangles. Write 180° in each."], "“The triangles fill the pentagon's corners exactly. 3 × 180° = 540°.”",
         [SH("pentagon"), COL("x", 180, 3)]),
    _sup(["Cut out a paper hexagon.", "Draw 3 lines from 1 vertex: 4 triangles.", "4 triangles × 180°."],
         ["Hexagon with 3 dashed lines from 1 vertex.", "Count the triangles: 4. 4 × 180° = 720°."], "“The 2 sides next to the vertex give no new triangle. 6 − 2 = 4.”",
         [SH("hexagon"), COL("x", 180, 4)]),
    _sup(["Put 540 as 5 hundreds and 4 tens.", "Share them into 5 equal groups.", "Each group: 1 hundred and 8 ones after exchanging: 108."],
         ["Bar of 540 in 5 equal parts.", "Each part is 108."], "“Regular: 5 equal angles share the 540°.”",
         [SHARE(540, 5, 108), {"k": "shapes2d", "shapes": ["pentagon"], "show": ["angles"]}]),
])
_cards("wedo", [
    _sup(["Use paper polygons: pentagon, hexagon, octagon.", "Draw lines from 1 vertex. Count the triangles: 3, 4, then 6.", "Each new side adds 1 triangle."],
         ["Add a column to the table: + 1 triangle, + 180° each row."], "“1 more side, 1 more triangle, 180° more.”",
         [SH("octagon"), COL("x", 180, 5), COL("x", 180, 6)]),
    _sup(["Draw 2 paper pentagons.", "In one draw lines from the center: 5 triangles. Circle the angles at the center.", "In the other draw lines from 1 vertex: 3 triangles."],
         ["Center angles make a full turn: 360°.", "900° − 360° = 540°."], "“The angles at the center are not corners of the pentagon. Take them away.”",
         [SH("pentagon"), AN(360)]),
    _sup(["Draw the 5 angles as 5 strips on one 540 strip.", "Add the 4 known: 96 + 128 + 135 + 109 = 468.", "The gap is 540 − 468 = 72."],
         ["Bar model: whole 540, parts 96, 128, 135, 109 and ?."], "“All 5 angles make 540°. The missing part fills the gap.”",
         [{"k": "barmodel", "mode": "partwhole", "whole": 540, "parts": [96, 128, 135, 109, "?"], "answer": 72}, COL("+", 224, 244)]),
    _sup(["Use a paper hexagon.", "Draw lines from 1 vertex: 4 triangles.", "4 × 180° = 720°."],
         ["Hexagon split into 4 triangles. Cross out 1,080 (6 triangles)."], "“Count triangles, not sides.”",
         [SH("hexagon"), COL("x", 180, 4)]),
])
_cards("youdo", [
    _sup(["Use a paper hexagon and a ruler.", "Put the ruler on A. Draw to each vertex that is not next to A.", "Count the triangles: 4."],
         ["Number each triangle 1, 2, 3, 4."], "“All lines start at A. They never cross.”",
         [SH("hexagon")]),
    _sup(["Draw a heptagon on dot paper.", "Draw lines from 1 vertex: 5 triangles.", "5 × 180° = 900°."],
         ["Number line in steps of 180: 180, 360, 540, 720, 900."], "“7 sides, take away 2: 5 triangles.”",
         [COL("x", 180, 5), {"k": "numberline", "from": 0, "to": 900, "step": 180, "labels": "all", "marks": [900]}]),
    _sup(["Use 6 equal paper triangles to make a hexagon.", "Each corner of the hexagon is 2 triangle corners: 60° + 60° = 120°.", "6 × 120° = 720°. It checks."],
         ["Bar of 720 in 6 equal parts: 120 each."], "“6 equal angles share 720°.”",
         [SHARE(720, 6, 120), {"k": "patternblocks", "set": "blocks", "pieces": ["triangle"] * 6, "outline": "hexagon"}]),
    _sup(["Draw a decagon. Draw lines from 1 vertex: 8 triangles.", "8 × 180° = 1,440°.", "Share 1,440 into 10 equal angles: 144."],
         ["Bar of 1,440 in 10 equal parts."], "“Triangles, sum, then share. 3 steps.”",
         [COL("x", 180, 8), SHARE(1440, 10, 144)]),
    _sup(["Write each known angle on a card.", "Add them, checking off each card: 612.", "The hexagon has 720°. 720 − 612 = 108."],
         ["Bar model: whole 720, parts 111, 147, 82, 140, 132, ?."], "“6 sides: 4 triangles, 720°. The missing angle fills the gap.”",
         [{"k": "barmodel", "mode": "partwhole", "whole": 720, "parts": [111, 147, 82, 140, 132, "?"], "answer": 108}, COL("-", 720, 612)]),
    _sup(["Cut out a regular and a not regular pentagon.", "Lay the corners of A on top of each other: all equal.", "B's corners are not equal."],
         ["Bar of 540 in 5 equal parts: 108 each.", "B: unequal parts, so we cannot share."], "“Equal angles, so we can share the 540°.”",
         [SHARE(540, 5, 108), SH("pentagon", {"name": "pentagon", "regular": False})]),
    _sup(["Put a paper square and 2 paper equilateral triangles around a dot.", "Their angles: 90° + 60° + 60° = 210°.", "The gap is 360° − 210° = 150°."],
         ["Draw a circle around the point: 360°.", "Bar model: 360 = 90 + 60 + 60 + ?."], "“Around a point is a full turn, 360°.”",
         [AN(150), {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 60, 60, "?"], "answer": 150}]),
    _sup(["Draw a decagon on dot paper.", "Draw lines from 1 vertex. Count: 8 triangles, not 10.", "8 × 180° = 1,440°."],
         ["Table: sides 5, 6, 7, 8, 10. Triangles 3, 4, 5, 6, 8."], "“Dalal counted sides. We count triangles.”",
         [COL("x", 180, 8), COL("x", 180, 10)]),
])
_cards("exit", [
    _sup(["Draw an octagon. Draw lines from 1 vertex: 6 triangles.", "6 × 180° = 1,080°."], ["Table row: 8 sides, 6 triangles, 1,080°."],
         "“8 sides, take away 2: 6 triangles.”", [SH("octagon"), COL("x", 180, 6)]),
    _sup(["Share 1,080 into 8 equal groups.", "1,080 ÷ 8 = 135."], ["Bar of 1,080 in 8 equal parts: 135 each."],
         "“Regular: 8 equal angles share 1,080°.”", [SHARE(1080, 8, 135)]),
])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["9 × 12 is 9 × 10 and 9 × 2.", "90 + 18 = 108."],
        point="12 groups of 9 split into 10 groups and 2 groups, then we add.", ell="Frame: “9 times 12 is ___.”",
        tier2="Multiplication chart: row 9, column 12.", watch="Writing 98 or 118. Ask: “What is 9 × 10? 9 × 2?”",
        tools=[{"k": "multchart", "row": 9, "col": 12, "upTo": 12}],
        support=dict(concrete=["Make 9 rows of 12 counters.", "Split after 10 columns.", "90 + 18 = 108."], visual=["Array 9 by 12 split into 10 and 2."],
                     say="“10 nines and 2 nines.”", tools=[{"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="In this box we find the third angle of a triangle.", steps=["Add the angles we know: 50 + 60 = 110.", "180 − 110 = 70."],
        point="The 3 angles of a triangle always make 180°.", ell="Frame: “The third angle is ___°.”",
        tier2="Bar model: 180 split into 50, 60 and ?.", watch="Writing 110 (only adding).",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [50, 60, "?"], "answer": 70}],
        support=dict(concrete=[TEAR, "Build 180 with strips of 50 and 60.", "The gap is 70."], visual=["Bar of 180: 50, 60 and ?."],
                     say="“3 angles make 180°. What is left?”", tools=[AN(70), {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [50, 60, "?"], "answer": 70}])),
    _gd(intro="In this box we change kilograms to grams.", steps=["1 kg = 1,000 g.", "2 kg = 2,000 g.", "2,000 + 500 = 2,500 g."],
        point="Each kilogram is 1,000 grams, so 2 kg is 2,000 g, and the 500 g is added on.", ell="Frame: “2 kg 500 g is ___ g.”",
        tier2="A conversion table: 1 kg, 2 kg, 3 kg.", watch="Writing 2,005 or 250.",
        tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}],
        support=dict(concrete=["Put 2 bags of 1 kg rice and a 500 g bag on a scale.", "Each 1 kg bag is 1,000 g.", "1,000 + 1,000 + 500 = 2,500 g."],
                     visual=["Number line 0 to 3,000 g in 500s. Mark 2,500."], say="“Each kilogram is 1,000 grams.”",
                     tools=[{"k": "numberline", "from": 0, "to": 3000, "step": 500, "labels": "all", "marks": [2500]}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}])),
    _gd(intro="In this box we add two 4-digit numbers.", steps=["Line up the columns.", "Ones: 6 + 9 = 15: write 5, exchange 10 ones for 1 ten.", "Tens, hundreds, thousands the same way.", "Answer 4,245."],
        point="When a column makes 10 or more, 10 of them make 1 of the next place value.", ell="Frame: “___ ones and ___ ones make ___.”",
        tier2="Place value chart beside the column.", watch="Not adding the carried 1 (4,235).",
        tools=[COL("+", "1,456", "2,789")],
        support=dict(concrete=["Make 1,456 and 2,789 with place value counters.", "Put each column together.", "Exchange 10 ones for 1 ten, and so on."],
                     visual=["Column method with the exchanges written below."], say="“10 ones make 1 ten. We exchange.”",
                     tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,456"}, COL("+", "1,456", "2,789")])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Angle sums of polygons are Grade 8 and beyond (8.G.A.5)."
