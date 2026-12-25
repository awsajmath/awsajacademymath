"""Grade 3 · Calculate the perimeter of rectilinear shapes.
Sources: WRM Y4 Spring Block 2 (Length and perimeter) Step 7 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). The perimeter is the distance all the way around: trace the outline, label
every side, find any missing sides first (opposite sides, part and whole), then add every side once and write the unit;
for a rectangle, add the length and the width, then double. No area and no formula to memorize. Simplified for Grade 3
(SPED / ELL). CCSS 3.MD.D.8. Test formats practised: perimeter word problems with no picture (a rectangle in meters and
feet, and the MD test's regular octagon with 4-inch sides), True / False, "Explain why"; every multi-step problem has
grid paper beside it. Pictures are our own labeled shapes. Year build yb47."""
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, nc,
                        lsh, rect, rshape, clock)

GR = {"k": "grid", "cols": 12, "rows": 8}
RU = {"k": "ruler", "unit": "cm", "length": 15}
PW = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "cm"}
COL = lambda nums: {"k": "column", "op": "+", "a": nums[0], "b": nums[1]}
WORK = dict(multistep=True)
SB = lambda sides, u="cm": {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": sides, "unit": u, "answer": sum(sides)}
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
P = lambda u="cm": fr("Perimeter = {B} " + u)


def ushape():
    """a U shape 9 wide, 7 tall, a 3 by 4 notch in the top middle. Sides from the top left, clockwise:
    3, 4, 3, 4, 3, 7, 9, 7 (the second 4 is not labeled)."""
    pts = [(0, 0), (3, 0), (3, 4), (7, 4), (7, 0), (10, 0), (10, 7), (0, 7)]      # the notch drawn a little wider so labels fit
    return rshape(pts, [3, 4, 3, None, 3, 7, 9, 7], s=30, at={1: .25})


WARM4 = [
    calc("7 × 3 =", "21", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(10, 22, r=96), "{B}"), "10:22", "What time does the clock show?", "Time to the minute", "last month"),
    calc("468 + 357 =", "825", "Add 3-digit numbers", "last term"),
    Wm(wq("Write the number.", None, "100 more than 562 = {B}"), "662", "100 more than 562 = ___", "Place value", "last week"),
]

L = dict(
    id="G3_Calculate_the_perimeter_of_rectilinear_shapes", warm_h=30, check_h=46,
    tools=["grid", "ruler", "column", "barmodel"],
    grade="Grade 3",
    title="Calculate the perimeter of rectilinear shapes",
    ican="I can find the perimeter of a rectilinear shape.",
    ccss="3.MD.D.8",
    wrm="WRM Year 4 · Spring Block 2 · Step 7",
    prereq=[
        calc("8 + 5 + 8 + 5 =", "26", "Add", "check"),
        dict(q=wq("Circle what perimeter means.", None, None) + choices(["the distance around", "the space inside"]),
             a="the distance around", slide="Perimeter is ___"),
        dict(q=wq("Find the missing side.", lsh(10, 7, 7, 3, show=(0, 3, 4, 5), hide=(2,), size=240), "{B} cm"), a="3", slide="Find the missing side."),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around a shape"), ("side", "a straight edge of a shape"),
               ("rectilinear shape", "a shape with straight sides and right angles")],
        svg=lsh(10, 9, 7, 3),
        rule="Find the missing sides first. Then add all the sides, once each. Write the unit.",
        stem="Perimeter is the distance around. I add all the sides: ___ + ___ + ___ ... = ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter.", svg=rect(8, 5), work=P(), a="26 cm (8 + 5 + 8 + 5)", multistep=False,
             notes="Opposite sides are equal, so the 4 sides are 8, 5, 8 and 5. Add: 8 + 5 + 8 + 5 = 26 cm."),
        dict(prompt="Find the perimeter.", svg=lsh(10, 9, 7, 3, hide=(2,)), work=fr("Missing side = {B} cm") + P(), a="3 cm; 38 cm", multistep=False,
             notes="Missing side first: 10 − 7 = 3 cm. Then add all 6 sides: 7 + 3 + 3 + 6 + 10 + 9 = 38 cm."),
        dict(prompt="Asma says: “The perimeter is 19 cm.” Explain why Asma is wrong.", svg=lsh(8, 6, 5, 2, show=(0, 1, 3, 4)),
             work=fr("Asma forgot {B} sides.") + P(), a="2; 28 cm", **WORK,
             notes="Asma added only the labeled sides: 5 + 2 + 4 + 8 = 19. The step is 3 cm and the left side is 6 cm: 28 cm."),
    ],
    wedo=[
        dict(prompt="Find the perimeter.", svg=lsh(10, 8, 6, 3, show=(0, 1, 4, 5)), work=P(), a="36 cm (6 + 3 + 4 + 5 + 10 + 8)", **WORK),
        dict(prompt="Find the perimeter.", svg=rect(15, 12), work=fr("15 + 12 = {B}") + fr("{B} × 2 = {B} cm"), a="27; 27 × 2 = 54 cm", multistep=False),
        dict(prompt="A garden is a rectangle. It is 9 m long and 6 m wide. Find the perimeter.", svg=None, work=P("m"), a="30 m (9 + 6 + 9 + 6)", multistep=False),
        dict(prompt="Perimeter is the number of squares inside a shape. Circle True or False.", svg=None, work=TF, a="False. Perimeter is the distance around."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter.", svg=rect(6, 4), work=P(), a="20 cm", multistep=False),
        dict(stars=1, prompt="All sides are 5 cm. Find the perimeter.", svg=rect(5, 5, show=(0,)), work=P(), a="20 cm", multistep=False),
        dict(stars=1, prompt="Find the perimeter.", svg=lsh(9, 7, 4, 3), work=P(), a="32 cm (4 + 3 + 5 + 4 + 9 + 7)", multistep=False),
        dict(stars=2, prompt="Find the perimeter.", svg=lsh(12, 8, 7, 5, show=(0, 1, 2, 4, 5)), work=P(), a="40 cm (right side 3 cm)", **WORK),
        dict(stars=2, prompt="Find the perimeter.", svg=lsh(11, 10, 5, 4, show=(0, 1, 4, 5)), work=P(), a="42 cm (step 6 cm, right side 6 cm)", **WORK),
        dict(stars=2, prompt="A rug is a rectangle. It is 10 feet long and 4 feet wide. Find the perimeter.", svg=None, work=P("feet"), a="28 feet", multistep=False),
        dict(stars=3, prompt="Find the perimeter.", svg=ushape(), work=P(), a="40 cm (3 + 4 + 3 + 4 + 3 + 7 + 9 + 7)", **WORK),
        dict(stars=3, prompt="A sign has 8 equal sides. Each side is 4 inches. Find the perimeter.", svg=None, work=P("inches"), a="32 inches (8 × 4)", multistep=False),
    ],
    exit=[
        dict(prompt="Find the perimeter.", svg=lsh(11, 8, 7, 2, hide=(2,)), work=P(), a="38 cm (missing side 4 cm)", multistep=False),
        dict(prompt="A rectangle is 7 cm long and 5 cm wide. Find the perimeter.", svg=None, work=P(), a="24 cm", multistep=False),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of shapes. We find the missing sides, then add all the sides."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, base 10 blocks for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 7 · Calculate the perimeter of rectilinear shapes"
L["guide_url"] = "https://drive.google.com/file/d/1Sr9UsmRT874it1LxwVyDqYK5ouoV0M8y/view"
L["guide"] = guide(
    one="The perimeter is the total distance all the way around a shape, so we find any missing sides first and then add every side once: “Perimeter is the distance around. I add all the sides.”",
    dnm="every side counts, even when it has no number: find it first (opposite sides, part and whole). Check off each side as you add it, go around in order, and write the unit.",
    model="A labeled shape: trace the outline with a finger, write each length on its side, check it off as you add.",
    avoid="Teaching (length + width) × 2 as a rule before students can add all the sides; mixing perimeter with area (squares inside).",
    strands=["multiply (fluency)", "time to the minute (last month)", "add 3-digit numbers (last term)", "place value (last week)"],
    checks=["8 + 5 + 8 + 5 = 26.", "Perimeter is the distance around.", "Finds a missing side (10 − 7)."],
    gate="if students cannot find a missing side, go back to part and whole: the 2 parts make the whole side.",
    vocab=[("perimeter", "the distance all the way around a shape"), ("side", "a straight edge of a shape"),
           ("rectilinear shape", "a shape with straight sides and right angles")],
    words=["“Trace the perimeter: start here and go all the way around.”", "“Which sides do we not know yet? How can we find them?”",
           "“Don't forget the unit: is it cm or m?”"],
    routine="Read it, trace it, label every side, add the sides in order, say the total with the unit.",
    route=["Trace the outline with a finger: that path is the perimeter.", "Label every side you know.", "Find the missing sides (opposite sides, part and whole).",
           "Add all the sides in order around the shape.", "Check off each side as you add it; write the unit.", "Then rectangles: length + width, then double."],
    ido_watch=["<b>Adds only the labeled numbers:</b> “Which sides have no number? Find them first.”",
               "<b>Counts the squares inside:</b> “Perimeter is the outline. Area is the inside.”"],
    talk="Partner A traces the shape and says each side, partner B checks it and keeps the running total.",
    wedo_watch=["<b>Adds 15 + 12 and stops:</b> “That is 2 sides. A rectangle has 4.”",
                "<b>Forgets the unit (30):</b> “30 what? Meters.”"],
    stuck="Give the missing side, or smaller numbers. Add in pairs on grid paper. Use the column method for big totals.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper beside every problem. Read each question aloud.",
    skip="Protect: find missing sides, add every side once, write the unit. Leave the U shape and the octagon until the L shapes are secure.",
    exits=["38 cm: finds the missing side (4 cm), then adds all 6 sides.", "24 cm: adds 4 sides of a rectangle with no picture."],
    show="Show Asma's 19 cm shape. “Is 19 cm right? Which sides did Asma forget?” (The step and the left side: 28 cm.)",
    stems="“Perimeter is the distance all the way around.” “The missing side is ___ because ___.” “I add all the sides: ___ = ___ cm.”",
    support="Grid paper, a ruler, string to go around a shape, a colored pencil to check off sides, a column method card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, side, rectilinear shape.",
                      point="The perimeter is a length (cm, m), the path all the way around, so we add the lengths of all the sides, once each.",
                      ell="Walk around the edge of a rug: “perimeter”. Touch one edge: “side”. Students echo and trace.",
                      student="“Perimeter is the distance all the way around.” Rehearse: choral, partner, on your own.",
                      tier2="Students lay string around a shape, then straighten it and measure it with a ruler.",
                      watch="Students who count squares inside. Response: “Perimeter is the outside path, a length.”")

_NOTES = {
    "prereq": [
        N("In this problem we add 4 numbers.", "Add in pairs: 8 + 5 = 13, 13 + 13 = 26.", ["Add 8 + 5 = 13.", "Add the other 8 + 5 = 13.", "13 + 13 = 26."],
          "Frame: “8 + 5 + 8 + 5 = 26.”", "Use a number line.", "Writing 13. Response: “Add all 4 numbers.”", tools=[GR]),
        N("In this problem we say what perimeter is.", "Perimeter is the distance around the edge, a length.", ["Trace a shape on your desk.", "Circle the first one."],
          "Frame: “Perimeter is the distance all the way around.”", "Walk a finger around the desk edge.", "Circling the space inside. Response: “That is area.”", tools=[{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
        N("In this problem we find a missing side.", "The bottom (10) is the whole; the top (7) is a part: 10 − 7 = 3 cm.", ["Whole: 10.", "Part: 7.", "10 − 7 = 3."],
          "Frame: “It is a part, so I subtract.”", "Use 2 paper strips.", "Writing 17. Response: “Part or whole?”", tools=[PW(10, [7, "?"])]),
    ],
    "ido": [
        N("In this problem we find the perimeter of a rectangle.", "Opposite sides are equal, so the sides are 8, 5, 8 and 5; all 4 added is 26 cm.", ["Label all 4 sides.", "Add 8 + 5 + 8 + 5.", "Write 26 cm."],
          "Frame: “I add all the sides: 8 + 5 + 8 + 5 = 26 cm.”", "Trace the rectangle and say each side.", "Adding 8 + 5 = 13 only. Response: “A rectangle has 4 sides.”",
          say="“Trace the perimeter: start here and go all the way around.”", tools=[GR]),
        N("In this problem 1 side is missing.", "Find it first: 10 − 7 = 3 cm. Then add all 6 sides: 38 cm.", ["1. Missing side: 10 − 7 = 3.", "2. Add all 6 sides in order.", "Check off each side: 38 cm."],
          "Frame: “The missing side is 3 cm. The perimeter is 38 cm.”", "Check off each side with a colored pencil.", "Leaving out the missing side (35). Response: “Count the sides: 6.”", tools=[PW(10, [7, "?"]), GR]),
        N("In this problem Asma forgot sides.", "Asma added only the labeled sides; the step (3) and the left side (6) still count: 28 cm.", ["Count the sides: 6.", "Find the 2 missing sides.", "Add all 6: 28 cm."],
          "Frame: “Asma forgot 2 sides. The perimeter is 28 cm.”", "Check off the labeled sides, then find the others.", "Agreeing with Asma. Response: “Did Asma go all the way around?”",
          student="“Every side counts.”", tools=[GR]),
    ],
    "wedo": [
        N("In this problem 2 sides are missing.", "Step = 10 − 6 = 4; right = 8 − 3 = 5; then add all 6 sides: 36 cm.", ["1. Find the step: 10 − 6 = 4.", "2. Find the right side: 8 − 3 = 5.", "3. Add all 6 sides: 36 cm."],
          "Frame: “The perimeter is 36 cm.”", "Write each missing length on the shape first.", "Adding only 4 sides. Response: “How many sides does it have?”", tools=[GR]),
        N("In this problem we use opposite sides.", "Length + width = 27; the other 2 sides are the same, so 27 × 2 = 54 cm.", ["Add the length and width: 27.", "Double it: 27 × 2.", "Write 54 cm."],
          "Frame: “15 + 12 = 27, and 27 × 2 = 54 cm.”", "Show the 2 matching pairs in 2 colors.", "Writing 27. Response: “That is half the way around.”", tools=[COL(["15", "12"]), GR]),
        N("In this problem there is no picture.", "Draw a rectangle: 9, 6, 9, 6; add all 4: 30 m.", ["Draw and label a rectangle.", "Add 9 + 6 + 9 + 6.", "Write 30 m."],
          "Frame: “The perimeter is 30 m.”", "Sketch the rectangle on grid paper.", "Writing 15 or 54. Response: “Draw it. How many sides?”", tools=[GR]),
        N("In this problem we check a statement.", "Squares inside is area; perimeter is the distance around.", ["Think: around or inside?", "Circle False."],
          "Frame: “Perimeter is the distance around, so it is false.”", "Trace the edge, then shade the inside.", "Circling True. Response: “Squares inside is area.”", tools=[{"k": "grid", "cols": 5, "rows": 3}]),
    ],
    "youdo": [
        N("In this problem we find a rectangle's perimeter.", "6 + 4 + 6 + 4 = 20 cm.", ["Label all 4 sides.", "Add them.", "Write 20 cm."],
          "Frame: “I add all the sides: 20 cm.”", "Trace and say each side.", "Writing 10. Response: “4 sides.”", tell="“A rectangle has 4 sides.”", tools=[GR]),
        N("In this problem all sides are equal.", "4 sides of 5 cm: 5 + 5 + 5 + 5 = 20 cm.", ["4 sides, each 5.", "Add or 4 × 5.", "Write 20 cm."],
          "Frame: “4 × 5 = 20 cm.”", "Check off each side.", "Writing 5. Response: “How many sides?”", tell="“All 4 sides are 5 cm.”", tools=[GR]),
        N("In this problem all sides are labeled.", "Add all 6 sides in order: 4 + 3 + 5 + 4 + 9 + 7 = 32 cm.", ["Start at the top left.", "Add each side in order.", "Write 32 cm."],
          "Frame: “The perimeter is 32 cm.”", "Check off each side.", "Missing a side (28). Response: “Check off as you add.”", tell="“Check off each side as you add it.”", tools=[GR]),
        N("In this problem 1 side is missing.", "Right side = 8 − 5 = 3 cm; then all 6 sides: 40 cm.", ["1. Missing side: 8 − 5 = 3.", "2. Add all 6 sides.", "Write 40 cm."],
          "Frame: “The missing side is 3 cm. The perimeter is 40 cm.”", "Write the 3 on the shape first.", "37 (left out a side). Response: “Find every side first.”", tell="“Find the missing side first.”", tools=[PW(8, [5, "?"]), GR]),
        N("In this problem 2 sides are missing.", "Step = 11 − 5 = 6; right = 10 − 4 = 6; all 6 sides: 42 cm.", ["1. Step: 11 − 5 = 6.", "2. Right side: 10 − 4 = 6.", "3. Add all 6 sides: 42 cm."],
          "Frame: “The perimeter is 42 cm.”", "Write each missing side on the shape.", "Adding only 4 sides. Response: “Count the sides.”", tell="“Find both missing sides first.”", tools=[GR]),
        N("In this problem there is no picture.", "Draw a rectangle 10 by 4; 10 + 4 + 10 + 4 = 28 feet.", ["Draw and label it.", "Add all 4 sides.", "Write 28 feet."],
          "Frame: “The perimeter is 28 feet.”", "Sketch on grid paper.", "Writing 40 (10 × 4, area). Response: “Around, not inside.”", tell="“Draw it first. Write feet.”", tools=[GR]),
        N("In this problem the shape has 8 sides.", "The unlabeled inner side matches the other inner side (4); all 8 sides: 40 cm.", ["Find the missing inner side: 4.", "Add all 8 sides in order.", "Write 40 cm."],
          "Frame: “The perimeter is 40 cm.”", "Check off each side with a pencil.", "Missing the inner sides (29). Response: “Trace inside the U too.”",
          tell="“Trace into the U and out again.”", reveals="Adds many sides. Skip if overloaded.", tools=[GR]),
        N("In this problem the sides are equal.", "8 equal sides of 4 inches: 8 × 4 = 32 inches.", ["8 sides.", "Each is 4 inches.", "8 × 4 = 32."],
          "Frame: “8 × 4 = 32 inches.”", "Count in 4s 8 times.", "Writing 12 (8 + 4). Response: “8 sides, each 4.”",
          tell="“Draw it. Count the sides.”", reveals="Solves a perimeter word problem. Skip if overloaded.", tools=[GR]),
    ],
    "exit": [
        N("In this problem 1 side is missing.", "The bottom (11) is the whole and the top (7) is a part: 11 − 7 = 4 cm. Then every side counts once: 38 cm.",
          ["Find the missing side: 11 − 7 = 4.", "Add all 6 sides in order.", "Write 38 cm."], "Read the question aloud.",
          "Read aloud; no prompting.", "34 (left out a side). Note it.", reveals="Finds a missing side, then adds all sides.", tools=[PW(11, [7, "?"]), GR]),
        N("In this problem there is no picture.", "A rectangle has 2 pairs of equal sides: 7 + 5 + 7 + 5 = 24 cm.", ["Draw and label a rectangle.", "Add 4 sides.", "Write 24 cm."], "Read the question aloud.",
          "Read aloud.", "Writing 12 or 35. Note it.", reveals="Uses equal opposite sides.", tools=[GR]),
    ],
}

# Every perimeter problem also opens a bar model with this shape's sides as the parts (the total is the perimeter).
_SIDES = {
    "ido": [[8, 5, 8, 5], [7, 3, 3, 6, 10, 9], [5, 2, 3, 4, 8, 6]],
    "wedo": [[6, 3, 4, 5, 10, 8], [15, 12, 15, 12], ([9, 6, 9, 6], "m"), None],
    "youdo": [[6, 4, 6, 4], [5, 5, 5, 5], [4, 3, 5, 4, 9, 7], [7, 5, 5, 3, 12, 8], [5, 4, 6, 6, 11, 10], ([10, 4, 10, 4], "feet"),
              [3, 4, 3, 4, 3, 7, 9, 7], ([4] * 8, "inches")],
    "exit": [[7, 2, 4, 6, 11, 8], [7, 5, 7, 5]],
}
for _sec, _ls in _SIDES.items():
    for _n, _sd in zip(_NOTES[_sec], _ls):
        if _sd is None: continue
        _sd, _u = _sd if isinstance(_sd, tuple) else (_sd, "cm")
        _n["tools"] = [SB(_sd, _u)] + [t for t in _n.get("tools", []) if t is not GR][:1] + [GR]
_ST = lambda sides, u="cm": [SB(sides, u)]
_RECT = lambda w, h, u="cm": S(["Lay 4 strips of paper as a rectangle: " + f"{w}, {h}, {w}, {h} {u}.", "Walk a finger around and say each side.", "Add the 4 strips: " + f"{2 * (w + h)} {u}."],
                               ["Draw the rectangle on grid paper.", "Write a number on every side.", "Check off each side as you add."],
                               "“Opposite sides are equal. We add all 4 sides.”", f"Add in pairs: {w} + {h} = {w + h}, then double.", _ST([w, h, w, h], u))
_LSH = lambda sides, miss, say: S(["Make the shape with straws or strips, one strip for each side.", "Find the missing side: " + miss + ".", f"Lay all {len(sides)} strips end to end in a line. Measure: {sum(sides)} cm."],
                                  ["Trace the outline with a colored pencil.", "Write the missing length on its side.", "Check off each side as you add: " + " + ".join(map(str, sides)) + "."],
                                  say, "Count the sides first and write the count. Then check you added that many numbers.", _ST(sides))
_SUP = {
    "prereq": [
        S(["Make 8, 5, 8 and 5 with base 10.", "Join 8 and 5: 13. Join the other 8 and 5: 13.", "13 + 13 = 26."], ["Draw a number line.", "Jump 8, 5, 8, 5 from 0."],
          "“Add in pairs: 8 + 5 twice.”", "Make 10: 8 + 2, then 3 more.", [{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 30], "jumps": [[0, 8, "+8"], [8, 13, "+5"], [13, 21, "+8"], [21, 26, "+5"]]}]),
        S(["Walk around the edge of a rug.", "Run a finger around the edge of a book."], ["Draw a rectangle.", "Trace the edge in red: perimeter.", "Shade the inside: not perimeter."],
          "“Perimeter is the distance all the way around.”", "Put string around a book, then straighten it.", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
        S(["Use 2 strips: 10 cm and 7 cm.", "Line them up at one end.", "The extra part is 3 cm."], ["Draw a bar of 10.", "Show a part of 7.", "The other part is 3."],
          "“The bottom is the whole. The top is a part. Part + part = whole.”", "Count on from 7 to 10: 3.", [PW(10, [7, "?"])]),
    ],
    "ido": [
        _RECT(8, 5),
        _LSH([7, 3, 3, 6, 10, 9], "10 − 7 = 3", "“Missing side first. Then every side counts once.”"),
        _LSH([5, 2, 3, 4, 8, 6], "8 − 5 = 3 and 2 + 4 = 6", "“Asma went part of the way around. Perimeter is all the way around.”"),
    ],
    "wedo": [
        _LSH([6, 3, 4, 5, 10, 8], "10 − 6 = 4 and 8 − 3 = 5", "“Find both missing sides. Then add all 6.”"),
        _RECT(15, 12),
        _RECT(9, 6, "m"),
        S(["Make a shape with 6 square tiles.", "Run a finger around the edge: perimeter.", "Touch the tiles inside: area, not perimeter."],
          ["Draw a rectangle on grid paper.", "Trace the edge in red.", "Shade the squares inside in blue."],
          "“Perimeter is around. Squares inside is area.”", "Ask: “Is a length around or inside?”", [{"k": "grid", "cols": 5, "rows": 3}]),
    ],
    "youdo": [
        _RECT(6, 4),
        S(["Lay 4 strips of 5 cm in a square.", "Count in 5s: 5, 10, 15, 20."], ["Draw the square.", "Write 5 cm on every side.", "Add: 5 + 5 + 5 + 5."],
          "“All 4 sides are equal: 4 sides of 5 cm.”", "4 × 5 = 20 is the same as 5 + 5 + 5 + 5.", _ST([5, 5, 5, 5])),
        _LSH([4, 3, 5, 4, 9, 7], "none, every side has a number", "“Go around in order. Check off each side.”"),
        _LSH([7, 5, 5, 3, 12, 8], "8 − 5 = 3", "“The right side and the drop make the left side.”"),
        _LSH([5, 4, 6, 6, 11, 10], "11 − 5 = 6 and 10 − 4 = 6", "“Find both missing sides. Then add all 6.”"),
        _RECT(10, 4, "feet"),
        _LSH([3, 4, 3, 4, 3, 7, 9, 7], "the 2 sides of the U are both 4", "“Go into the U and out again. 8 sides.”"),
        S(["Lay 8 strips of 4 in a ring (8 sides).", "Count in 4s: 4, 8 ... 32."], ["Draw 8 sides.", "Write 4 on each side.", "Count in 4s."],
          "“8 equal sides, each 4 inches: 8 × 4.”", "Use the 4s column of a multiplication chart.", [{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}, {"k": "multchart", "hit": [8, 4]}]),
    ],
    "exit": [
        _LSH([7, 2, 4, 6, 11, 8], "11 − 7 = 4", "Exit ticket: support only after the student tries alone."),
        _RECT(7, 5),
    ],
}
_SUP["exit"][1]["say"] = "Exit ticket: support only after the student tries alone."
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 7 × 3.", "Think 7 groups of 3.", "Count in 3s 7 times.", "Write 21."],
       point="7 × 3 is 7 groups of 3: 3, 6, 9, 12, 15, 18, 21.", ell="Frame: “7 × 3 = ___.”", tier2="Give a multiplication chart, 3s column.",
       watch="Writing 10 (7 + 3). Response: “7 groups of 3, not 7 + 3.”", tools=[{"k": "multchart", "hit": [7, 3]}, {"k": "equalgroups", "groups": 7, "each": 3, "total": 21}],
       support=S(["Make 7 groups of 3 counters.", "Count in 3s: 21."], ["Draw 7 rows of 3 dots.", "Count in 3s."], "“× means groups of.”", "Start with 5 × 3 = 15, then 2 more threes.",
                 [{"k": "equalgroups", "groups": 7, "each": 3, "total": 21}])),
    gd(intro="In this box we read the time.", steps=["Find the hour hand: past 10.", "Count the minutes in 5s: 5, 10, 15, 20.", "Count on 2 more: 22.", "Write 10:22."],
       point="The short hand shows the hour. The long hand shows the minutes: count in 5s, then 1s.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock with movable hands.",
       watch="Writing 4:50 (hands swapped). Response: “The short hand is the hour.”", tools=[{"k": "clock", "time": "10:22"}],
       support=S(["Set a real clock to 10:22.", "Move the long hand from 12, counting in 5s, then 1s."], ["Draw a clock.", "Write 5, 10, 15 ... next to the numbers."],
                 "“Count the minutes in 5s, then in 1s.”", "Read 10:20 first, then 2 more minutes.", [{"k": "clock", "time": "10:22"}])),
    gd(intro="In this box we add 3-digit numbers.", steps=["Write 468 + 357 in columns.", "Ones: 8 + 7 = 15. Exchange 10 ones for 1 ten.", "Tens: 6 + 5 + 1 = 12. Exchange 10 tens for 1 hundred.", "Hundreds: 4 + 3 + 1 = 8: 825."],
       point="We exchange 10 ones for 1 ten and 10 tens for 1 hundred.", ell="Frame: “468 + 357 = ___.”", tier2="Give base 10 blocks and a place value chart.",
       watch="Writing 715 (no exchange). Response: “15 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 468, "b": 357}],
       support=S(["Make 468 and 357 with base 10.", "Put the ones together and exchange.", "Put the tens together and exchange.", "Count: 825."],
                 ["Draw a place value chart.", "Draw both numbers as counters.", "Ring 10 ones, then 10 tens."],
                 "“10 ones make 1 ten. 10 tens make 1 hundred.”", "Try 68 + 57 first.", [{"k": "pvchart", "digits": 468}])),
    gd(intro="In this box we find 100 more.", steps=["Read 100 more than 562.", "Find the hundreds digit: 5.", "1 more hundred: 6 hundreds.", "Write 662."],
       point="100 more changes the hundreds digit. The tens and ones stay the same.", ell="Frame: “100 more than 562 is ___.”", tier2="Give base 10 blocks: 5 hundreds, 6 tens, 2 ones.",
       watch="Writing 563 or 572. Response: “100 is 1 hundred. Which digit is the hundreds?”", tools=[{"k": "pvchart", "digits": 562}],
       support=S(["Make 562 with base 10.", "Add 1 hundred flat.", "Count: 662."], ["Draw a number line from 500 to 700.", "Jump 100 from 562."],
                 "“+ 100 is 1 more hundred.”", "Do 62 + 100 first.", [{"k": "numberline", "from": 500, "to": 700, "step": 10, "labels": [500, 600, 700], "marks": [562], "jumps": [[562, 662, "+100"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "hit": [7, 3]}],
        [{"k": "clock", "time": "10:22"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 22, "show": "?", "answer": 22}], "label": "Minutes past the hour"}],
        [{"k": "base10", "a": 468, "b": 357, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 468, "b": 357}, {"k": "pvchart", "digits": 468}],
        [{"k": "pvchart", "digits": 562}, {"k": "base10", "a": 562, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 562, "split": True}],
    ],
    "prereq": [
        [{"k": "perimeter", "sides": [12, 8, 12, 8], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 12, "rows": 8}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 30], "jumps": [[0, 8, "+8"], [8, 13, "+5"], [13, 21, "+8"], [21, 26, "+5"]]}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [7, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "ends", "jumps": [[0, 7, "+7"], [7, 10, "+3"]], "label": "cm"}, {"k": "column", "op": "-", "a": 10, "b": 7, "mode": "steps"}],
    ],
    "ido": [
        [{"k": "perimeter", "sides": [8, 5, 8, 5], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 5, 8, 5], "unit": "cm", "answer": 26}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [7, 3, 3, 6, 10, 9], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 3, 3, 6, 10, 9], "unit": "cm", "answer": 38}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [5, 2, 3, 4, 8, 6], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 2, 3, 4, 8, 6], "unit": "cm", "answer": 28}, {"k": "grid", "cols": 12, "rows": 8}],
    ],
    "wedo": [
        [{"k": "perimeter", "sides": [6, 3, 4, 5, 10, 8], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 3, 4, 5, 10, 8], "unit": "cm", "answer": 36}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [15, 12, 15, 12], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [15, 12, 15, 12], "unit": "cm", "answer": 54}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [9, 6, 9, 6], "show": "perimeter", "units": "m"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 6, 9, 6], "unit": "m", "answer": 30}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [5, 3, 5, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 3}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
    "youdo": [
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 4, 6, 4], "unit": "cm", "answer": 20}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [5, 5, 5, 5], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 5, 5, 5], "unit": "cm", "answer": 20}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [4, 3, 5, 4, 9, 7], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 3, 5, 4, 9, 7], "unit": "cm", "answer": 32}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [7, 5, 5, 3, 12, 8], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 5, 5, 3, 12, 8], "unit": "cm", "answer": 40}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [5, 4, 6, 6, 11, 10], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 4, 6, 6, 11, 10], "unit": "cm", "answer": 42}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [10, 4, 10, 4], "show": "perimeter", "units": "feet"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 4, 10, 4], "unit": "feet", "answer": 28}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [3, 4, 3, 4, 3, 7, 9, 7], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4, 3, 4, 3, 7, 9, 7], "unit": "cm", "answer": 40}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [4, 4, 4, 4, 4, 4, 4, 4], "show": "perimeter", "units": "inches"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 4, 4, 4, 4, 4, 4, 4], "unit": "inches", "answer": 32}, {"k": "grid", "cols": 12, "rows": 8}],
    ],
    "exit": [
        [{"k": "perimeter", "sides": [7, 2, 4, 6, 11, 8], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 2, 4, 6, 11, 8], "unit": "cm", "answer": 38}, {"k": "grid", "cols": 12, "rows": 8}],
        [{"k": "perimeter", "sides": [7, 5, 7, 5], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 5, 7, 5], "unit": "cm", "answer": 24}, {"k": "grid", "cols": 12, "rows": 8}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": 21}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}),
        ({"k": "clock", "time": "10:22"}, {"k": "clock", "time": "10:22"}),
        ({"k": "pvchart", "digits": 468}, {"k": "pvchart", "digits": 468}),
        ({"k": "base10", "a": 562, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 500, "to": 700, "step": 10, "labels": [500, 600, 700], "marks": [562], "jumps": [[562, 662, "+100"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 30], "jumps": [[0, 8, "+8"], [8, 13, "+5"], [13, 21, "+8"], [21, 26, "+5"]]}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 30], "jumps": [[0, 8, "+8"], [8, 13, "+5"], [13, 21, "+8"], [21, 26, "+5"]]}),
        ({"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [7, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [7, "?"], "unit": "cm"}),
    ],
    "ido": [
        ({"k": "perimeter", "sides": [12, 8, 12, 8], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 12, "rows": 8}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 3, 3, 6, 10, 9], "unit": "cm", "answer": 38}, {"k": "perimeter", "sides": [7, 3, 3, 6, 10, 9], "show": "perimeter", "units": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 2, 3, 4, 8, 6], "unit": "cm", "answer": 28}, {"k": "perimeter", "sides": [5, 2, 3, 4, 8, 6], "show": "perimeter", "units": "cm"}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 3, 4, 5, 10, 8], "unit": "cm", "answer": 36}, {"k": "perimeter", "sides": [6, 3, 4, 5, 10, 8], "show": "perimeter", "units": "cm"}),
        ({"k": "perimeter", "sides": [12, 8, 12, 8], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 12, "rows": 8}),
        ({"k": "perimeter", "sides": [12, 8, 12, 8], "show": "perimeter", "units": "m"}, {"k": "grid", "cols": 12, "rows": 8}),
        ({"k": "areatiles", "cols": 5, "rows": 3}, {"k": "grid", "cols": 5, "rows": 3}),
    ],
    "youdo": [
        ({"k": "perimeter", "sides": [12, 8, 12, 8], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 12, "rows": 8}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 5, 5, 5], "unit": "cm", "answer": 20}, {"k": "perimeter", "sides": [5, 5, 5, 5], "show": "perimeter", "units": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 3, 5, 4, 9, 7], "unit": "cm", "answer": 32}, {"k": "perimeter", "sides": [4, 3, 5, 4, 9, 7], "show": "perimeter", "units": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 5, 5, 3, 12, 8], "unit": "cm", "answer": 40}, {"k": "perimeter", "sides": [7, 5, 5, 3, 12, 8], "show": "perimeter", "units": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 4, 6, 6, 11, 10], "unit": "cm", "answer": 42}, {"k": "perimeter", "sides": [5, 4, 6, 6, 11, 10], "show": "perimeter", "units": "cm"}),
        ({"k": "perimeter", "sides": [12, 8, 12, 8], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 12, "rows": 8}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4, 3, 4, 3, 7, 9, 7], "unit": "cm", "answer": 40}, {"k": "perimeter", "sides": [3, 4, 3, 4, 3, 7, 9, 7], "show": "perimeter", "units": "cm"}),
        ({"k": "shapes2d", "shape": "octagon", "show": ["sides"]}, {"k": "shapes2d", "shape": "octagon", "show": ["sides"]}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 2, 4, 6, 11, 8], "unit": "cm", "answer": 38}, {"k": "perimeter", "sides": [7, 2, 4, 6, 11, 8], "show": "perimeter", "units": "cm"}),
        ({"k": "perimeter", "sides": [12, 8, 12, 8], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 12, "rows": 8}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
