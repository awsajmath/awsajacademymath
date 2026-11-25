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

AN = lambda d: {"k": "angle", "deg": d}
SH = lambda *k: {"k": "shapes2d", "shapes": list(k)}
REG = lambda n, side=1.2, s=120, **k: poly([(n - 2) * 180 / n] * n, [side] * (n - 2), s=s, **k)
PENT = [96, 128, 135, 109, 72]
HEX = [111, 147, 82, 140, 132, 108]

WARM4 = [
    calc("9 × 12 =", "108", "Multiplication facts", "fluency"),
    Wm(wq("A triangle has angles 50° and 60°. Find the third angle.", None, "{B}°"), "70", "Triangle: 50°, 60° and ?", "Angles in a triangle", "last week"),
    Wm(wq("Convert 2.5 kg to grams.", None, "{B} g"), "2,500", "2.5 kg = ___ g", "Measurement", "last month"),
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
        dict(prompt="Tiny says: “I drew lines from the center. 5 triangles, so the pentagon is 5 × 180° = 900°.” Circle True or False. Explain.",
             svg=None, work=TF + fr("From 1 vertex: {B} triangles. {B}°."), a="False. Lines from the center add 360° extra. From 1 vertex: 3 triangles, 540°."),
        dict(prompt="A pentagon has angles 96°, 128°, 135°, 109° and p. Find p.", svg=None, work=True, multistep=True,
             a="96 + 128 + 135 + 109 = 468; 540 − 468 = 72"),
        dict(prompt="Circle the sum of the angles in a hexagon.", svg=None, work=mc(["540°", "720°", "1,080°", "360°"]), a="b) 720°"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw lines from A to split the hexagon into triangles. Write the number of triangles.",
             svg=REG(6, side=1.0, vlabels=["A", "", "", "", "", ""], write=True), work=fr("{B} triangles"), a="4"),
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
        dict(stars=3, prompt="A square and 2 equilateral triangles meet at a point. Find angle x.", svg=square_tris(s=120, fs=40),
             work=fr("360° − {B}° = {B}°"), a="210, 150 (90 + 60 + 60 = 210)"),
        dict(stars=3, prompt="Dani says: “A decagon has 10 sides, so its angles sum to 10 × 180° = 1,800°.” Explain why Dani is wrong.", svg=None,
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
    wedo_watch=["<b>Agrees with Tiny (900°):</b> “The angles at the center make a full turn: 360° extra. 900 − 360 = 540.”",
                "<b>Adds all the angles and stops:</b> “That is the known part. Now take it from 540.”"],
    stuck="Use the table: sides, then sides − 2, then × 180. Draw on a paper polygon and color each triangle.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. The table from We Do stays on the board.",
    skip="Protect: lines from 1 vertex, triangles = sides − 2, × 180°. Leave the shapes at a point and Dani (★★★) until the table method is secure.",
    exits=["1,080°: 8 − 2 = 6 triangles; 6 × 180 = 1,080.", "135°: 1,080 ÷ 8 = 135."],
    show="Show a hexagon. “How many triangles from 1 vertex? What is the angle sum?” (4 triangles, 720°.)",
    stems="“A ___ has ___ sides, so ___ triangles.” “___ × 180° = ___°.” “It is regular, so each angle is ___ ÷ ___ = ___°.”",
    support="Paper polygons and rulers to draw the lines, the table on a card, colored pencils for the triangles.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: polygon, regular polygon, interior angle.",
                      point="Every polygon splits into triangles from one vertex; each triangle holds 180°, so the triangles tell us the angle sum.",
                      ell="Trace the straight sides: “polygon”. Show equal ticks and equal arcs: “regular”. Point inside a corner: “interior angle”.",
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
          tools=[{"k": "barmodel", "mode": "share", "total": 540, "groups": 5, "each": "?"}]),
    ],
    "wedo": [
        N("In this problem we complete the table.", "Each extra side adds 1 triangle (180°): heptagon 5 triangles 900°, octagon 6 triangles 1,080°.",
          ["Sides − 2 = triangles.", "Triangles × 180.", "Fill each row."], "Frame: “7 sides, so 5 triangles. 5 × 180° = 900°.”", "Read the pattern down the column.",
          "Writing 7 triangles. Response: “Sides − 2.”", tools=[SH("pentagon", "hexagon")]),
        N("In this problem we check Tiny.", "Lines from the center make 5 triangles, but the angles at the center are extra (a full turn, 360°): 900 − 360 = 540.",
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
          tools=[{"k": "barmodel", "mode": "share", "total": 720, "groups": 6, "each": "?"}]),
        N("In this problem there are 3 steps.", "10 − 2 = 8 triangles; 8 × 180 = 1,440; 1,440 ÷ 10 = 144°.", ["1. 10 − 2 = 8.", "2. 8 × 180 = 1,440.", "3. 1,440 ÷ 10 = 144."],
          "Frame: “Each angle is 1,440° ÷ 10 = 144°.”", "Write each step on the grid.", "Stopping at 1,440. Response: “That is all 10 angles.”", tell="“3 steps: triangles, sum, share.”",
          tools=[{"k": "column", "op": "x", "a": 180, "b": 8}]),
        N("In this problem we find a missing angle.", "A hexagon is 720°. The 5 known angles sum to 612; 720 − 612 = 108°.", ["1. Sum: 720°.", "2. Add the 5 known angles: 612.", "3. 720 − 612 = 108."],
          "Frame: “The angles I know sum to 612°.”", "Tick each angle as you add it.", "Using 540. Response: “Count the sides: 6.”", tell="“Tick each angle you add.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 720, "parts": [111, 147, 82, 140, 132, "?"], "answer": 108}]),
        N("In this problem we choose and explain.", "A is regular, so its 5 angles are equal: a = 540 ÷ 5 = 108°. B's angles are not equal, so b is unknown.",
          ["1. Which shape is regular? A.", "2. Equal angles share 540.", "3. 540 ÷ 5 = 108."], "Frame: “I can find a because A is regular.”", "Compare the tick marks.",
          "Circling b. Response: “Are B's angles equal?”", tell="“Regular means equal angles.”", tools=[SH("pentagon")]),
        N("In this problem shapes meet at a point.", "Around the point is 360°. Square 90°, 2 triangles 60° each: 210. 360 − 210 = 150°.",
          ["1. Square corner: 90°.", "2. Equilateral triangle: 60° each.", "3. 360 − 210 = 150."], "Frame: “The angles around the point sum to 360°.”",
          "Put paper shapes around a dot.", "Using 180. Response: “Around a point is 360.”", tell="“Find each angle at the point first.”",
          reveals="Links polygon angles and angles around a point. Skip if overloaded.", tools=[AN(150)]),
        N("In this problem Dani is wrong.", "Dani used sides × 180. A decagon makes 10 − 2 = 8 triangles: 8 × 180 = 1,440°.", ["1. Triangles = 10 − 2 = 8.", "2. 8 × 180.", "3. Write 1,440."],
          "Frame: “Dani is wrong because a decagon makes 8 triangles, not 10.”", "Draw a decagon and the lines from 1 vertex.", "Agreeing with Dani. Response: “Count the triangles.”",
          tell="“Explain with the word triangles.”", reveals="Explains the sides − 2 rule. Skip if overloaded.", tools=[SH("decagon")]),
    ],
    "exit": [
        N("In this problem we find an octagon's angle sum.", "8 − 2 = 6 triangles; 6 × 180 = 1,080°.", ["Triangles, then × 180."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 8 × 180. Note it.", reveals="Uses sides − 2."),
        N("In this problem the octagon is regular.", "1,080 ÷ 8 = 135°.", ["Share the sum."], "Read the question aloud.", "Read aloud.", "Writing 1,080. Note it.",
          reveals="Finds one angle of a regular polygon."),
    ],
})
