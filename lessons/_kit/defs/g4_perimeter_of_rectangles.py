"""Grade 4 · Perimeter of rectangles.
Sources: WRM Y5 Spring Block 4 (Perimeter and area) Step 1 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Perimeter is the distance around a shape: add all 4 sides. Opposite sides of a
rectangle are equal, so only 2 lengths are needed: 8 + 5 + 8 + 5, or 2 × 8 + 2 × 5, or (8 + 5) × 2. Squares: 4 equal
sides. Missing side from the perimeter (★★★). CCSS test type added (gaps_by_lesson.md, 4.MD.A.3 MD Q4): the
perimeter of a 9 cm by 3 cm rectangle. Test formats: "circle all", true or false, "Explain". Pictures are our own:
labeled rectangles and squares, a centimeter ruler. Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows, TF,
                        lines, yes_no, finish, rect, ruler_cm)

GR = lambda c=10, r=6: {"k": "grid", "cols": c, "rows": r}
RU = {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5}
PER = lambda u="cm": fr("Perimeter = {B} " + u)

WARM4 = [
    calc("6 × 9 =", "54", "Multiplication", "fluency"),
    Wm(big("A right angle is {B}°."), "90", "A right angle is ___ degrees.", "Angles", "last week"),
    calc("250 + 500 =", "750", "Addition", "last month"),
    calc("530 − 147 =", "383", "Subtraction", "last term"),
]

L = dict(
    id="G4_Perimeter_of_rectangles", warm_h=30, check_h=46,
    tools=["grid", "ruler", "barmodel"],
    grade="Grade 4",
    title="Perimeter of rectangles",
    ican="I can find the perimeter of a rectangle by adding all 4 sides.",
    ccss="4.MD.A.3, 3.MD.D.8",
    wrm="WRM Year 5 · Spring Block 4 · Step 1",
    prereq=[
        dict(q=wq("Find the length of the line.", ruler_cm(8, 0, 5, cm=40), "{B} cm"), a="5", slide="Find the length of the blue line."),
        dict(q=wq("Complete.", None, "8 + 3 + 8 + 3 = {B}"), a="22", slide="8 + 3 + 8 + 3 = ___"),
        dict(q=big("2 × 7 = {B}"), a="14", slide="2 × 7 = ___"),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance around a shape"), ("side", "one edge of a shape"), ("opposite", "across from each other")],
        svg=rect(6, 4, "6 cm", "4 cm", unit=40, both=True),
        rule="Perimeter is the distance around. Add all 4 sides. Opposite sides of a rectangle are equal.",
        stem="The sides are ___, ___, ___ and ___. The perimeter is ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter.", svg=rect(8, 5, "8 cm", "5 cm", unit=30), work=big("8 + 5 + 8 + 5 = {B} cm"), a="26 cm",
             notes="Only 2 sides are labeled. Opposite sides are equal, so the other 2 are 8 cm and 5 cm. Add all 4: 26 cm."),
        dict(prompt="Find the perimeter 2 ways.", svg=rect(12, 3, "12 cm", "3 cm", unit=24),
             work=big("12 + 3 + 12 + 3 = {B}") + big("2 × 12 + 2 × 3 = {B}"), a="30 cm both ways",
             notes="There are 2 long sides and 2 short sides: 2 × 12 = 24 and 2 × 3 = 6. 24 + 6 = 30. Same answer as adding."),
        dict(prompt="A square has 4 equal sides. Find the perimeter.", svg=rect(4, 4, "7 cm", None, unit=34), work=big("4 × 7 = {B} cm"), a="28 cm",
             notes="All 4 sides are 7 cm: 7 + 7 + 7 + 7 = 4 × 7 = 28 cm."),
    ],
    wedo=[
        dict(prompt="Find the perimeter.", svg=rect(10, 2, "10 cm", "2 cm", unit=24), work=PER(), a="10 + 2 + 10 + 2 = 24 cm",
             notes="Label the 2 missing sides first: 10 and 2. Then add."),
        dict(prompt="Find the perimeter of the square.", svg=rect(4, 4, "9 m", None, unit=34), work=PER("m"), a="4 × 9 = 36 m",
             notes="4 equal sides of 9 m: 36 m."),
        dict(wide=True, work=True, multistep=True, prompt="The perimeter of a rectangle is 26 cm. The length is 10 cm. Find the width.",
             svg=rect(10, 3, "10 cm", "?", unit=28), a="10 + 10 = 20. 26 − 20 = 6. 6 ÷ 2 = 3. The width is 3 cm.",
             notes="Both lengths: 20 cm. What is left: 6 cm for the 2 widths. 1 width: 3 cm. Check: 10 + 3 + 10 + 3 = 26."),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("5 cm by 3 cm: perimeter 16 cm.", "4 cm by 2 cm: perimeter 6 cm.", "A 6 cm square: perimeter 24 cm."),
             a="True · False (12 cm) · True", notes="Add all 4 sides each time: 5 + 3 + 5 + 3 = 16; 4 + 2 + 4 + 2 = 12; 4 × 6 = 24."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter.", svg=rect(6, 3, "6 cm", "3 cm", unit=34), work=big("6 + 3 + 6 + 3 = {B} cm"), a="18 cm"),
        dict(stars=1, prompt="Find the perimeter of the square.", svg=rect(4, 4, "5 cm", None, unit=34), work=big("4 × 5 = {B} cm"), a="20 cm"),
        dict(stars=1, prompt="Find the perimeter.", svg=rect(4, 2, "4 cm", "2 cm", unit=40), work=PER(), a="4 + 2 + 4 + 2 = 12 cm"),
        dict(stars=2, wide=True, prompt="Find the perimeter of the rectangle.", svg=rect(9, 3, "9 cm", "3 cm", unit=30), work=PER(), a="9 + 3 + 9 + 3 = 24 cm"),
        dict(stars=2, prompt="Find the perimeter.", svg=rect(10, 3, "15 m", "4 m", unit=26), work=PER("m"), a="15 + 4 + 15 + 4 = 38 m"),
        dict(stars=2, wide=True, prompt="Which rectangles have a perimeter of 20 cm? Circle all that apply.",
             work=mc(["6 cm by 4 cm", "8 cm by 2 cm", "5 cm by 5 cm", "10 cm by 10 cm"]), a="a), b) and c)"),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="The perimeter of a square is 100 mm. Find the length of 1 side.",
             a="100 ÷ 4 = 25 mm"),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="Draw 2 different rectangles. Each has a perimeter of 18 cm. Label the sides.",
             a="Any 2 of: 8 by 1, 7 by 2, 6 by 3, 5 by 4 (length + width = 9)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the perimeter.", svg=rect(7, 4, "7 cm", "4 cm", unit=26), work=PER(), a="7 + 4 + 7 + 4 = 22 cm"),
        dict(wide=True, prompt="A square has a perimeter of 36 cm. How long is 1 side?", work=fr("1 side = {B} cm"), a="36 ÷ 4 = 9 cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of rectangles and squares. We add all 4 sides."
finish_warm(L, WARM4, "Multiplication chart for box 1; a paper right angle for box 2; base 10 blocks for box 3; column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 4 · Step 1 · Perimeter of rectangles"
L["guide_url"] = "https://drive.google.com/file/d/1F5GXIUWtAxcn2Noe56Vvz298XqkkSmuG/view"
L["guide"] = guide(
    one="Perimeter is the distance around a shape, so we add all 4 sides; opposite sides of a rectangle are equal: “The sides are 8, 5, 8 and 5. The perimeter is 26 cm.”",
    dnm="label the 2 missing sides before adding, so no side is missed. Perimeter is a length: cm, not square cm.",
    model="A rectangle with 2 sides labeled; students write the 2 opposite sides, then add all 4.",
    avoid="Area (a later step). Rectilinear shapes (next steps).",
    strands=["multiplication (fluency)", "angles (last week)", "addition (last month)", "subtraction (last term)"],
    checks=["Reads a ruler: 5 cm.", "Adds 4 numbers: 22.", "2 × 7 = 14."],
    gate="if students add only the 2 labeled sides, stop: walk a finger around a real rectangle and count the 4 sides.",
    vocab=[("perimeter", "the distance around a shape"), ("side", "one edge of a shape"), ("opposite", "across from each other")],
    words=["“Walk around the shape. How many sides?”", "“Which sides are opposite? They are equal.”", "“Did you add all 4 sides?”", "“2 long sides and 2 short sides.”"],
    routine="Label all 4 sides → add (or 2 × long + 2 × short) → write the unit → check.",
    route=["Walk around a rectangle: 4 sides.", "8 by 5: label the opposite sides, add: 26.", "Short cut: 2 × 12 + 2 × 3 = 30.",
           "Square: 4 × 7 = 28.", "Missing side from the perimeter: work backward."],
    ido_watch=["<b>Adds only 2 sides:</b> “Walk around. How many sides?”", "<b>Writes square cm:</b> “Perimeter is a length: cm.”"],
    talk="Partner A traces around the rectangle saying each side; partner B writes the addition. Swap.",
    wedo_watch=["<b>Halves the wrong amount:</b> “Take away both lengths first.”", "<b>Multiplies length × width:</b> “That is area. Around means add.”"],
    stuck="Write each side length on the picture; check off each side as you add it.",
    indep="Check every student's first ★ problem within 2 minutes. ★★★ problems have grid paper.",
    skip="Protect: label 4 sides and add. Leave the missing side and the drawing problems (★★★) until adding is secure.",
    exits=["7 by 4 = 22 cm: labels and adds 4 sides.", "Square with perimeter 36 cm: side 9 cm: works backward."],
    show="Show “4 cm by 2 cm: perimeter 6 cm”. “Walk around it. What was missed?”",
    stems="“The sides are ___, ___, ___ and ___.” “The perimeter is ___ cm.” “Opposite sides are equal.”",
    support="Ruler, string to go around shapes, squared paper, multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, side, opposite.",
                      point="Perimeter is how far it is all the way around, so every side counts once. A rectangle's opposite sides match, so 2 labels tell us all 4.",
                      ell="Walk a finger around the shape: “perimeter”. Point to 2 sides across: “opposite”. Students echo.",
                      student="“The sides are 6, 4, 6 and 4. The perimeter is 20 cm.” Choral, partner, alone.",
                      tier2="Wrap string around a rectangle, then lay the string on a ruler.",
                      watch="Students who add only the labeled sides. Response: “How many sides does a rectangle have?”")

attach(L, {
    "prereq": [
        N("In this problem we read a ruler.", "The line starts at 0 and ends at 5: 5 cm.", ["Start: 0.", "End: 5.", "5 cm."], "Frame: “The line is 5 cm.”",
          "Finger along the ruler.", "Counting marks (6). Response: “Count the spaces.”", tools=[RU]),
        N("In this problem we add 4 numbers.", "8 + 8 = 16, 3 + 3 = 6, 16 + 6 = 22.", ["Add the 8s.", "Add the 3s.", "Add: 22."], "Frame: “The total is 22.”",
          "Pair equal numbers first.", "Writing 11. Response: “Add all 4 numbers.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 3, 8, 3], "answer": 22}]),
        N("In this problem we double.", "2 × 7 is 7 + 7 = 14.", ["7 + 7.", "14."], "Frame: “Double 7 is 14.”", "Cubes.", "Writing 9. Response: “2 times means double.”",
          stuck="Gate: if adding 4 sides is not secure, walk around a real rectangle first.", tools=[{"k": "multchart", "hit": [2, 7]}]),
    ],
    "ido": [
        N("In this problem we label and add.", "Opposite sides are equal, so the unlabeled sides are 8 and 5. Every side counts once: 26 cm.",
          ["Label the other 2 sides: 8, 5.", "Add: 8 + 5 + 8 + 5.", "26 cm."], "Point and echo: “opposite sides”.", "Write each length on the picture.",
          "Writing 13. Response: “Walk around. 4 sides.”", say="“Did you add all 4 sides?”", student="“The perimeter is 26 cm.”", tools=[GR(8, 5)]),
        N("In this problem we use a short cut.", "2 long sides and 2 short sides: 2 × 12 + 2 × 3 = 30, the same as adding.",
          ["Add: 30.", "2 × 12 = 24.", "2 × 3 = 6.", "24 + 6 = 30."], "Frame: “2 long sides and 2 short sides.”", "Color the long sides one color.",
          "Writing 2 × 12 + 3. Response: “How many short sides?”", tools=[GR(12, 3)]),
        N("In this problem we find a square's perimeter.", "A square has 4 equal sides, so 4 × 7 = 28 cm.", ["4 sides of 7.", "4 × 7 = 28.", "28 cm."],
          "Frame: “4 sides of 7 cm.”", "Count in 7s 4 times.", "Writing 14. Response: “How many sides?”", tools=[GR(7, 7)]),
    ],
    "wedo": [
        N("In this problem we label and add.", "10 + 2 + 10 + 2 = 24 cm.", ["Label 10 and 2.", "Add."], "Partner A labels; B adds.", "Check off each side.",
          "Writing 12. Response: “4 sides.”", tools=[GR(10, 2)]),
        N("In this problem we find a square's perimeter.", "4 × 9 = 36 m.", ["4 sides of 9.", "36 m."], "Frame: “4 sides of 9 m.”", "Count in 9s.",
          "Writing 18. Response: “How many sides?”", tools=[GR(9, 9)]),
        N("In this problem we find a missing width.", "Take away both lengths (20), then share the rest (6) between the 2 widths: 3 cm.",
          ["10 + 10 = 20.", "26 − 20 = 6.", "6 ÷ 2 = 3.", "Check: 26."], "Frame: “The 2 widths are 6, so 1 width is 3.”", "Bar model: 26 split into 10, ?, 10, ?.",
          "Writing 16 (26 − 10). Response: “There are 2 lengths.”", reveals="Works backward.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [10, "?", 10, "?"], "answer": 3, "unit": "cm"}]),
        N("In this problem we decide true or false.", "Add all 4 sides each time: 16, 12, 24.", ["5 + 3 + 5 + 3 = 16: true.", "4 + 2 + 4 + 2 = 12: false.", "4 × 6 = 24: true."],
          "Read each line aloud.", "Sketch each rectangle.", "Marking the second true. Response: “4 + 2 is only 2 sides.”", tools=[GR(6, 6)]),
    ],
    "youdo": [
        N("In this problem we add 4 sides.", "6 + 3 + 6 + 3 = 18 cm.", ["Label the 2 sides.", "Add all 4.", "18 cm."], "Frame: “The perimeter is 18 cm.”",
          "Check off each side.", "Writing 9. Response: “4 sides.”", tell="“Label all 4 sides first.”", tools=[GR(6, 3)]),
        N("In this problem we find a square's perimeter.", "4 × 5 = 20 cm.", ["4 sides of 5.", "20 cm."], "Frame: “4 sides of 5 cm.”", "Count in 5s.",
          "Writing 10. Response: “How many sides?”", tell="“A square has 4 equal sides.”", tools=[GR(5, 5)]),
        N("In this problem we label and add.", "4 + 2 + 4 + 2 = 12 cm.", ["Label.", "Add.", "12 cm."], "Frame: “The sides are 4, 2, 4 and 2.”",
          "Check off each side.", "Writing 8 (4 × 2, area). Response: “Around means add.”", tell="“Around: add.”", tools=[GR(4, 2)]),
        N("In this problem we find the perimeter (assessment question).", "9 + 3 + 9 + 3 = 24 cm.", ["Label 9 and 3.", "Add all 4.", "24 cm."],
          "Frame: “The perimeter is 24 cm.”", "Check off each side.", "Writing 27 (area). Response: “Perimeter: around, add.”", tell="“Write cm, not square cm.”", tools=[GR(9, 3)]),
        N("In this problem the unit is m.", "15 + 4 + 15 + 4 = 38 m.", ["2 × 15 = 30.", "2 × 4 = 8.", "38 m."], "Frame: “2 long and 2 short sides.”",
          "Write the 4 sides.", "Writing 19. Response: “4 sides.”", tell="“Check the unit.”", tools=[GR(15, 4)]),
        N("In this problem we circle all that fit.", "Length + width must be 10: 6 + 4, 8 + 2, 5 + 5. 10 by 10 is 40.", ["Add 4 sides of each.", "Circle every 20."],
          "Read: “circle ALL”.", "Sketch each one.", "Circling only a). Response: “Check every one.”", tell="“There can be more than 1 answer.”", tools=[GR(10, 10)]),
        N("In this problem we find a side of a square.", "4 equal sides make 100, so 1 side is 100 ÷ 4 = 25 mm.", ["4 equal sides.", "100 ÷ 4 = 25.", "25 mm."],
          "Frame: “4 sides of ___ make 100.”", "Bar model of 4 equal parts.", "Writing 50. Response: “How many sides share the 100?”",
          tell="“Share the perimeter between 4 sides.”", reveals="Works backward. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 100, "answer": 25, "unit": "mm"}]),
        N("In this problem we draw rectangles.", "Half the perimeter is length + width: 9. So 5 by 4, 6 by 3, 7 by 2 or 8 by 1.",
          ["Half of 18 is 9.", "Pick 2 numbers that add to 9.", "Draw and label.", "Check: add 4 sides."], "Frame: “___ + ___ = 9.”", "Use an 18-cube string bent into a rectangle.",
          "Making length + width = 18. Response: “Add all 4 sides. Is it 18?”", tell="“Check by adding all 4 sides.”", reveals="Reasons about perimeter. Skip if overloaded.", tools=[GR(12, 8)]),
    ],
    "exit": [
        N("In this problem we find a perimeter alone.", "22 cm.", ["7 + 4 + 7 + 4."], "Read aloud.", "Read aloud; no prompting.", "Writing 11 or 28. Note it.",
          reveals="Adds 4 sides."),
        N("In this problem we work backward.", "9 cm.", ["36 ÷ 4."], "Read aloud.", "Read aloud.", "Writing 32. Note it for tomorrow.", reveals="Uses 4 equal sides."),
    ],
})
finish(L)

# ---- 27 Nov QA (qw5 b05): visual / concrete support cards, warm-up notes and pre-loaded tools
from defs._yb24 import fwords as _fw  # noqa: E402
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas:
        d["ideas"] = ideas
    return (d, ptools)


def _sup(L, d):
    """append the support card to each (plain html) note; ptools adds a tools row on top of a note that had none."""
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (s, pt) in zip(L[sec], lst):
            g = p["guide"]
            if pt is not None:
                g = _gd(tools=pt) + g
            p["guide"] = _fw(g + _gd(support=s))

RUL = lambda n: {"k": "ruler", "unit": "cm", "length": min(max(n + 2, 10), 30), "start": 0, "end": min(n, 28)}
PWB = lambda parts, whole="?", ans=None, u="cm": {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": u, **({"answer": ans} if ans else {})}
R4 = lambda l, w, u="cm": PWB([l, w, l, w], "?", 2 * (l + w), u)
_sup(L, {
    "prereq": [
        S(["Lay a ruler under a 5 cm strip of paper. Start at 0.", "Read the end: 5."], ["Count the spaces between the marks: 5."], "“We count spaces from 0.”", [RU]),
        S(["Make 2 rods of 8 cubes and 2 rods of 3 cubes.", "Put them end to end. Count: 22."], ["Bar: 8, 3, 8, 3 in one bar."], "“Pair the 8s and the 3s: 16 + 6.”",
          [PWB([8, 3, 8, 3], "?", 22, "")]),
        S(["Make 2 towers of 7 cubes.", "Count them all: 14."], ["Draw 2 rows of 7 dots."], "“2 groups of 7 is double 7.”", [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}]),
    ],
    "ido": [
        S(["Make an 8 by 5 rectangle on cm grid paper.", "Lay string all the way around. Measure the string: 26 cm."], ["Bar: 8, 5, 8, 5."],
          "“Every side counts once.”", [GR(8, 5), R4(8, 5)]),
        S(["Make the 12 by 3 rectangle with 4 paper strips.", "Put the 2 long strips together: 24. The 2 short: 6."], ["Bar: 12, 12 then 3, 3."],
          "“2 long sides and 2 short sides.”", [R4(12, 3)]),
        S(["Use 4 straws of 7 cm. Lay them end to end: 28 cm."], ["Bar: 4 equal parts of 7."], "“4 equal sides: 4 × 7.”",
          [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": "?", "answer": 28, "unit": "cm"}]),
    ],
    "wedo": [
        S(["Make a 10 by 2 rectangle on grid paper.", "Count the cm all around: 24."], ["Bar: 10, 2, 10, 2."], "“Label the 2 missing sides first.”", [GR(10, 2), R4(10, 2)]),
        S(["Use 4 equal straws of 9 (1 straw = 1 m).", "Lay them end to end: 36."], ["Bar: 4 equal parts of 9."], "“4 sides of 9 m.”",
          [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 9, "total": "?", "answer": 36, "unit": "m"}]),
        S(["Cut a 26 cm string. Bend it into a rectangle with 10 cm sides.", "Measure the short sides: 3 cm."], ["Bar 26: 10, 10 and 2 equal parts for the widths."],
          "“26 − 20 = 6 for 2 widths, so 3 each.”", [PWB([10, "?", 10, "?"], 26, 3)]),
        S(["Draw each rectangle on grid paper.", "Count the cm all around."], ["Write all 4 sides of each. Add."], "“4 + 2 is only 2 sides.”",
          [R4(5, 3), R4(4, 2), {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "answer": 24, "unit": "cm"}],
          ptools=[GR(5, 3), GR(4, 2), GR(6, 6)]),
    ],
    "youdo": [
        S(["Make a 6 by 3 rectangle on grid paper. Count all around."], ["Bar: 6, 3, 6, 3."], "“18 cm all the way around.”", [GR(6, 3), R4(6, 3)]),
        S(["Use 4 straws of 5 cm end to end."], ["Bar: 4 equal parts of 5."], "“4 × 5 = 20.”", [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "answer": 20, "unit": "cm"}]),
        S(["Make a 4 by 2 rectangle on grid paper. Count all around."], ["Bar: 4, 2, 4, 2."], "“Around means add, not multiply.”", [GR(4, 2), R4(4, 2)]),
        S(["Make a 9 by 3 rectangle on grid paper.", "Lay string around it. Measure: 24 cm."], ["Bar: 9, 3, 9, 3."], "“Perimeter is a length: cm.”", [GR(9, 3), R4(9, 3)]),
        S(["Use paper strips: 2 of 15 and 2 of 4 (1 cm = 1 m).", "Lay them end to end."], ["Bar: 15, 4, 15, 4."], "“2 × 15 + 2 × 4 = 38.”", [R4(15, 4, "m")]),
        S(["Make each rectangle on grid paper.", "Count all around. Circle the ones with 20."], ["Write length + width for each: 10, 10, 10, 20."],
          "“Length + width must be 10.”", [GR(6, 4), GR(8, 2), GR(5, 5), GR(10, 10)], ptools=[GR(6, 4), GR(8, 2), GR(5, 5), GR(10, 10)]),
        S(["Cut 100 mm (10 cm) of string. Fold it into 4 equal parts.", "Measure 1 part: 25 mm."], ["Bar: 100 in 4 equal parts."], "“4 equal sides share the 100.”",
          [{"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 100, "answer": 25, "unit": "mm"}]),
        S(["Bend an 18 cm string into rectangles on grid paper.", "Record each length and width."], ["Bar: 18 split into 2 halves of 9; 9 = length + width."],
          "“Length + width = 9.”", [GR(8, 5), PWB([5, 4, 5, 4], 18, None)], ideas="Make all 4: 8 by 1, 7 by 2, 6 by 3, 5 by 4."),
    ],
    "exit": [
        S(["Make a 7 by 4 rectangle on grid paper. Count all around."], ["Bar: 7, 4, 7, 4."], "“22 cm.”", [GR(7, 4), R4(7, 4)], ptools=[GR(7, 4)]),
        S(["Fold a 36 cm string into 4 equal parts. Measure 1 part."], ["Bar: 36 in 4 equal parts."], "“36 ÷ 4 = 9.”",
          [{"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 36, "answer": 9, "unit": "cm"}],
          ptools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 36, "answer": 9, "unit": "cm"}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 9.", steps=["Think 6 × 10 = 60.", "Take away 1 group of 6.", "Write 54."],
        point="6 × 9 is 6 groups of 9, which is 6 less than 6 groups of 10.", ell="Frame: “6 times 9 is ___.”",
        tier2="Use the multiplication chart: row 6, column 9.", watch="Writing 45 or 56. Response: “Count in 9s 6 times.”",
        tools=[{"k": "multchart", "hit": [6, 9]}],
        support=dict(concrete=["Make 6 rows of 9 counters."], visual=["Draw a 6 by 10 array. Cross out 1 column: 60 − 6 = 54."],
                     say="“6 groups of 9 make 54.”", tools=[{"k": "array", "rows": 6, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we remember a right angle.", steps=["A right angle is a square corner.", "It is a quarter turn.", "Write 90."],
        point="A full turn is 360°, so a quarter turn (a square corner) is 90°.", ell="Frame: “A right angle is ___ degrees.”",
        tier2="Fold a paper corner: a square corner.", watch="Writing 180 or 100. Response: “Is a right angle a straight line?”",
        tools=[{"k": "angle", "deg": 90}],
        support=dict(concrete=["Fold a paper circle in half, then in half again: a square corner.", "4 corners make a full turn."],
                     visual=["Draw a square corner with the right angle mark."], say="“A quarter turn is 90°.”", tools=[{"k": "protractor", "deg": 90, "protractor": True}])),
    _gd(intro="In this box we add 250 + 500.", steps=["Hundreds: 200 + 500 = 700.", "Tens: 50.", "Write 750."],
        point="We add the same places: hundreds with hundreds, tens with tens.", ell="Frame: “250 + 500 = ___.”",
        tier2="Build both with base 10 blocks.", watch="Writing 255 or 300. Response: “500 is 5 hundreds.”",
        tools=[{"k": "column", "op": "+", "a": 250, "b": 500}],
        support=dict(concrete=["Build 250 and 500 with base 10 blocks.", "Count the flats: 7. Rods: 5."], visual=["Number line: jump 500 from 250 to 750."],
                     say="“7 hundreds and 5 tens: 750.”", tools=[{"k": "numberline", "from": 200, "to": 800, "step": 50, "marks": [250, 750], "jumps": [[250, 750, "+ 500"]]}])),
    _gd(intro="In this box we subtract 530 − 147.", steps=["Ones: 0 − 7: exchange 1 ten. 10 − 7 = 3.", "Tens: 2 − 4: exchange 1 hundred. 12 − 4 = 8.", "Hundreds: 4 − 1 = 3. Write 383."],
        point="We exchange so each column has enough; 530 keeps its value.", ell="Frame: “530 − 147 = ___.”",
        tier2="Build 530 with base 10 blocks and exchange.", watch="Writing 417 (took the small digit from the big one). Response: “Can we take 7 from 0? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 530, "b": 147}],
        support=dict(concrete=["Build 530 with base 10 blocks.", "Exchange 1 ten for 10 ones, 1 hundred for 10 tens.", "Take away 147."],
                     visual=["Number line: count on from 147 to 150 (3), to 530 (380). 383."], say="“We exchange so each column has enough.”",
                     tools=[{"k": "column", "op": "-", "a": 530, "b": 147}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [6, 9]}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "9"}],
        [{"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90, "protractor": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "column", "op": "+", "a": 250, "b": 500}, {"k": "base10", "a": 250, "b": 500, "op": "+"}, {"k": "pvchart", "digits": "250"}],
        [{"k": "column", "op": "-", "a": 530, "b": 147}, {"k": "base10", "a": 530, "b": 147, "op": "-"}, {"k": "pvchart", "digits": "530"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 3, 8, 3], "answer": 22}, {"k": "perimeter", "sides": [8, 3, 8, 3], "show": "perimeter"}, {"k": "barbuilder", "story": "Complete. 8 + 3 + 8 + 3 =", "target": {"mode": "partwhole", "whole": "?", "parts": [8, 3, 8, 3], "answer": 22}}],
        [{"k": "multchart", "hit": [2, 7]}, {"k": "grid", "cols": 7, "rows": 2}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}],
    ],
    "ido": [
        [{"k": "grid", "cols": 8, "rows": 5}, {"k": "perimeter", "sides": [8, 5, 8, 5], "show": "perimeter"}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}],
        [{"k": "grid", "cols": 12, "rows": 3}, {"k": "perimeter", "sides": [12, 3, 12, 3], "show": "perimeter"}, {"k": "array", "rows": 3, "cols": 12, "showTotal": True}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "array", "rows": 7, "cols": 7, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": "?", "answer": 28, "unit": "cm"}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 10, "rows": 2}, {"k": "perimeter", "sides": [10, 2, 10, 2], "show": "perimeter"}, {"k": "array", "rows": 2, "cols": 10, "showTotal": True}],
        [{"k": "grid", "cols": 9, "rows": 9}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 9, "total": "?", "answer": 36, "unit": "m"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [10, "?", 10, "?"], "answer": 3, "unit": "cm"}, {"k": "barbuilder", "story": "The perimeter of a rectangle is 26 cm. The length is 10 cm. Find the width.", "target": {"mode": "partwhole", "whole": 26, "parts": [10, "?", 10, "?"], "answer": 3, "unit": "cm"}}],
        [{"k": "grid", "cols": 5, "rows": 3}, {"k": "perimeter", "sides": [5, 3, 5, 3], "show": "perimeter"}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 6, "rows": 3}, {"k": "perimeter", "sides": [6, 3, 6, 3], "show": "perimeter"}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "answer": 20, "unit": "cm"}],
        [{"k": "grid", "cols": 4, "rows": 2}, {"k": "perimeter", "sides": [4, 2, 4, 2], "show": "perimeter"}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}],
        [{"k": "grid", "cols": 9, "rows": 3}, {"k": "perimeter", "sides": [9, 3, 9, 3], "show": "perimeter"}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}],
        [{"k": "grid", "cols": 15, "rows": 4}, {"k": "perimeter", "sides": [15, 4, 15, 4], "show": "perimeter"}, {"k": "array", "rows": 4, "cols": 15, "showTotal": True}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 4}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 100, "answer": 25, "unit": "mm"}, {"k": "barbuilder", "story": "The perimeter of a square is 100 mm. Find the length of 1 side.", "target": {"mode": "equal", "groups": 4, "each": "?", "total": 100, "answer": 25, "unit": "mm"}}],
        [{"k": "grid", "cols": 12, "rows": 8}, {"k": "perimeter", "sides": [5, 4, 5, 4], "show": "perimeter"}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}],
    ],
    "exit": [
        [{"k": "grid", "cols": 7, "rows": 4}, {"k": "perimeter", "sides": [7, 4, 7, 4], "show": "perimeter"}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 36, "answer": 9, "unit": "cm"}, {"k": "barbuilder", "story": "A square has a perimeter of 36 cm. How long is 1 side?", "target": {"mode": "equal", "groups": 4, "each": "?", "total": 36, "answer": 9, "unit": "cm"}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}),
        ({"k": "angle", "deg": 90}, {"k": "angle", "deg": 90}),
        ([{"k": "base10", "a": 250, "b": 500, "op": "+"}, {"k": "pvchart", "digits": "250"}], {"k": "numberline", "from": 200, "to": 800, "step": 50, "marks": [250, 750], "jumps": [[250, 750, "+ 500"]]}),
        ([{"k": "base10", "a": 530, "b": 147, "op": "-"}, {"k": "pvchart", "digits": "530"}], {"k": "numberline", "from": 383, "to": 530, "open": True, "jumps": [[530, 383, "−147"]]}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5]}),
        ([{"k": "base10", "a": 8, "b": 3, "op": "+"}, {"k": "pvchart", "digits": "8"}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 3, 8, 3], "unit": "", "answer": 22}),
        ({"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}),
    ],
    "ido": [
        ({"k": "grid", "cols": 8, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 5, 8, 5], "unit": "cm", "answer": 26}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 3, 12, 3], "unit": "cm", "answer": 30}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 3, 12, 3], "unit": "cm", "answer": 30}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": "?", "answer": 28, "unit": "cm"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": "?", "answer": 28, "unit": "cm"}),
    ],
    "wedo": [
        ({"k": "grid", "cols": 10, "rows": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 2, 10, 2], "unit": "cm", "answer": 24}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 9, "total": "?", "answer": 36, "unit": "m"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 9, "total": "?", "answer": 36, "unit": "m"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [10, "?", 10, "?"], "unit": "cm", "answer": 3}, {"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [10, "?", 10, "?"], "unit": "cm", "answer": 3}),
        ({"k": "grid", "cols": 5, "rows": 3}, {"k": "grid", "cols": 5, "rows": 3}),
    ],
    "youdo": [
        ({"k": "grid", "cols": 6, "rows": 3}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 3, 6, 3], "unit": "cm", "answer": 18}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "answer": 20, "unit": "cm"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "answer": 20, "unit": "cm"}),
        ({"k": "grid", "cols": 4, "rows": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 2, 4, 2], "unit": "cm", "answer": 12}),
        ({"k": "grid", "cols": 9, "rows": 3}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 3, 9, 3], "unit": "cm", "answer": 24}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [15, 4, 15, 4], "unit": "m", "answer": 38}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [15, 4, 15, 4], "unit": "m", "answer": 38}),
        ({"k": "grid", "cols": 6, "rows": 4}, {"k": "grid", "cols": 8, "rows": 2}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 100, "answer": 25, "unit": "mm"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 100, "answer": 25, "unit": "mm"}),
        ({"k": "grid", "cols": 8, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [5, 4, 5, 4], "unit": "cm"}),
    ],
    "exit": [
        ({"k": "grid", "cols": 7, "rows": 4}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 7, 4], "unit": "cm", "answer": 22}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 36, "answer": 9, "unit": "cm"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": "?", "total": 36, "answer": 9, "unit": "cm"}),
    ],
})
# ---- end best tools ----
