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
P = lambda u="cm": fr("Perimeter = {B} " + u)


def ushape():
    """a U shape 9 wide, 7 tall, a 3 by 4 notch in the top middle. Sides from the top left, clockwise:
    3, 4, 3, 4, 3, 7, 9, 7 (the second 4 is not labeled)."""
    pts = [(0, 0), (3, 0), (3, 4), (7, 4), (7, 0), (10, 0), (10, 7), (0, 7)]      # the notch drawn a little wider so labels fit
    return rshape(pts, [3, 4, 3, None, 3, 7, 9, 7], s=30, at={1: .25})


WARM4 = [
    calc("7 × 3 =", "21", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(10, 22, r=96), "{B}"), "10:22", "What time does the clock show?", "Time to the minute", "last month"),
    dict(q='<p class="big">2,468 + 1,357</p>', a="3,825", slide="2,468 + 1,357 = ___ (column method)", strand="Add 4-digit numbers",
         when="last term", calc=True),
    Wm(wq("Find the missing side.", lsh(9, 6, 5, 2, show=(0, 1, 3, 4, 5), hide=(2,), size=240), "{B} cm"), "4", "Bottom 9 cm, top 5 cm: the step is ___", "Missing lengths", "last week"),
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
        dict(q=wq("Circle what perimeter means.", None, None) + choices(["the distance all the way around", "the space inside"]),
             a="the distance all the way around", slide="Perimeter is ___"),
        dict(q=wq("Find the missing side.", lsh(10, 7, 7, 3, show=(0, 1, 3, 4, 5), hide=(2,), size=240), "{B} cm"), a="3", slide="Bottom 10, top 7: step ___"),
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
        dict(prompt="Tiny says: “The perimeter is 19 cm.” Explain why Tiny is wrong.", svg=lsh(8, 6, 5, 2, show=(0, 1, 3, 4)),
             work=fr("Tiny forgot {B} sides.") + P(), a="2; 28 cm", **WORK,
             notes="Tiny added only the labeled sides: 5 + 2 + 4 + 8 = 19. The step is 3 cm and the left side is 6 cm: 28 cm."),
    ],
    wedo=[
        dict(prompt="Find the perimeter.", svg=lsh(10, 8, 6, 3, show=(0, 1, 4, 5)), work=P(), a="36 cm (6 + 3 + 4 + 5 + 10 + 8)", **WORK),
        dict(prompt="Find the perimeter.", svg=rect(15, 12), work=fr("15 + 12 = {B}") + fr("{B} × 2 = {B} cm"), a="27; 27 × 2 = 54 cm", **WORK),
        dict(prompt="Perimeter is the number of squares inside a shape. Circle True or False.", svg=None, work=TF, a="False. Perimeter is the distance around."),
        dict(prompt="A garden is a rectangle. It is 9 m long and 6 m wide. Find the perimeter.", svg=None, work=P("m"), a="30 m (9 + 6 + 9 + 6)", multistep=False),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter.", svg=rect(6, 4), work=P(), a="20 cm", multistep=False),
        dict(stars=1, prompt="All sides are 5 cm. Find the perimeter.", svg=rect(5, 5, show=(0,)), work=P(), a="20 cm", multistep=False),
        dict(stars=1, prompt="Find the perimeter.", svg=lsh(9, 7, 4, 3), work=P(), a="32 cm (4 + 3 + 5 + 4 + 9 + 7)", multistep=False),
        dict(stars=2, prompt="Find the perimeter.", svg=lsh(12, 8, 7, 5, show=(0, 1, 2, 4, 5)), work=P(), a="40 cm (right side 3 cm)", **WORK),
        dict(stars=2, prompt="Find the perimeter.", svg=lsh(11, 10, 5, 4, show=(0, 1, 4, 5)), work=P(), a="42 cm (step 6 cm, right side 6 cm)", **WORK),
        dict(stars=2, prompt="A rug is a rectangle. It is 8 feet long and 5 feet wide. Find the perimeter.", svg=None, work=P("feet"), a="26 feet", multistep=False),
        dict(stars=3, prompt="Find the perimeter.", svg=ushape(), work=P(), a="40 cm (3 + 4 + 3 + 4 + 3 + 7 + 9 + 7)", **WORK),
        dict(stars=3, prompt="A sign has 8 equal sides. Each side is 4 inches. Find the perimeter.", svg=None, work=P("inches"), a="32 inches (8 × 4)", multistep=False),
    ],
    exit=[
        dict(wide=True, prompt="Find the perimeter.", svg=lsh(10, 8, 7, 3, hide=(2,)), work=P(), a="36 cm (missing side 3 cm)", **WORK),
        dict(wide=True, prompt="A rectangle is 7 cm long and 5 cm wide. Find the perimeter.", svg=None, work=P(), a="24 cm", multistep=False),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of shapes. We find the missing sides, then add all the sides."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and a bar model card for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 7 · Calculate the perimeter of rectilinear shapes"
L["guide_url"] = "https://drive.google.com/file/d/1Sr9UsmRT874it1LxwVyDqYK5ouoV0M8y/view"
L["guide"] = guide(
    one="The perimeter is the total distance all the way around a shape, so we find any missing sides first and then add every side once: “Perimeter is the distance around. I add all the sides.”",
    dnm="every side counts, even when it has no number: find it first (opposite sides, part and whole). Tick each side as you add it, go around in order, and write the unit.",
    model="A labeled shape: trace the outline with a finger, write each length on its side, tick it as you add.",
    avoid="Teaching (length + width) × 2 as a rule before students can add all the sides; mixing perimeter with area (squares inside).",
    strands=["multiply (fluency)", "time to the minute (last month)", "add 4-digit numbers (last term)", "missing lengths (last week)"],
    checks=["8 + 5 + 8 + 5 = 26.", "Perimeter is the distance around.", "Finds a missing side (10 − 7)."],
    gate="if students cannot find a missing side, go back to part and whole: the 2 parts make the whole side.",
    vocab=[("perimeter", "the distance all the way around a shape"), ("side", "a straight edge of a shape"),
           ("rectilinear shape", "a shape with straight sides and right angles")],
    words=["“Trace the perimeter: start here and go all the way around.”", "“Which sides do we not know yet? How can we find them?”",
           "“Don't forget the unit: is it cm or m?”"],
    routine="Read it, trace it, label every side, add the sides in order, say the total with the unit.",
    route=["Trace the outline with a finger: that path is the perimeter.", "Label every side you know.", "Find the missing sides (opposite sides, part and whole).",
           "Add all the sides in order around the shape.", "Tick each side as you add it; write the unit.", "Then rectangles: length + width, then double."],
    ido_watch=["<b>Adds only the labeled numbers:</b> “Which sides have no number? Find them first.”",
               "<b>Counts the squares inside:</b> “Perimeter is the outline. Area is the inside.”"],
    talk="Partner A traces the shape and says each side, partner B ticks it and keeps the running total.",
    wedo_watch=["<b>Adds 15 + 12 and stops:</b> “That is 2 sides. A rectangle has 4.”",
                "<b>Forgets the unit (30):</b> “30 what? Meters.”"],
    stuck="Give the missing side, or smaller numbers. Add in pairs on grid paper. Use the column method for big totals.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper beside every problem. Read each question aloud.",
    skip="Protect: find missing sides, add every side once, write the unit. Leave the U shape and the octagon until the L shapes are secure.",
    exits=["36 cm: finds the missing side, then adds all 6 sides.", "24 cm: adds 4 sides of a rectangle with no picture."],
    show="Show Tiny's 19 cm shape. “Is 19 cm right? Which sides did Tiny forget?” (The step and the left side: 28 cm.)",
    stems="“Perimeter is the distance all the way around.” “The missing side is ___ because ___.” “I add all the sides: ___ = ___ cm.”",
    support="Grid paper, a ruler, string to go around a shape, a colored pencil to tick sides, a column method card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, side, rectilinear shape.",
                      point="The perimeter is a length (cm, m), the path all the way around, so we add the lengths of all the sides, once each.",
                      ell="Walk around the edge of a rug: “perimeter”. Touch one edge: “side”. Students echo and trace.",
                      student="“Perimeter is the distance all the way around.” Rehearse: choral, partner, on your own.",
                      tier2="Students lay string around a shape, then straighten it and measure it with a ruler.",
                      watch="Students who count squares inside. Response: “Perimeter is the outside path, a length.”")

attach(L, {
    "prereq": [
        N("In this problem we add 4 numbers.", "Add in pairs: 8 + 5 = 13, 13 + 13 = 26.", ["Add 8 + 5 = 13.", "Add the other 8 + 5 = 13.", "13 + 13 = 26."],
          "Frame: “8 + 5 + 8 + 5 = 26.”", "Use a number line.", "Writing 13. Response: “Add all 4 numbers.”", tools=[GR]),
        N("In this problem we say what perimeter is.", "Perimeter is the distance around the edge, a length.", ["Trace a shape on your desk.", "Circle the first one."],
          "Frame: “Perimeter is the distance all the way around.”", "Walk a finger around the desk edge.", "Circling the space inside. Response: “That is area.”"),
        N("In this problem we find a missing side.", "The bottom (10) is the whole; the top (7) is a part: 10 − 7 = 3 cm.", ["Whole: 10.", "Part: 7.", "10 − 7 = 3."],
          "Frame: “It is a part, so I subtract.”", "Use 2 paper strips.", "Writing 17. Response: “Part or whole?”", tools=[PW(10, [7, "?"])]),
    ],
    "ido": [
        N("In this problem we find the perimeter of a rectangle.", "Opposite sides are equal, so the sides are 8, 5, 8 and 5; all 4 added is 26 cm.", ["Label all 4 sides.", "Add 8 + 5 + 8 + 5.", "Write 26 cm."],
          "Frame: “I add all the sides: 8 + 5 + 8 + 5 = 26 cm.”", "Trace the rectangle and say each side.", "Adding 8 + 5 = 13 only. Response: “A rectangle has 4 sides.”",
          say="“Trace the perimeter: start here and go all the way around.”", tools=[GR]),
        N("In this problem 1 side is missing.", "Find it first: 10 − 7 = 3 cm. Then add all 6 sides: 38 cm.", ["1. Missing side: 10 − 7 = 3.", "2. Add all 6 sides in order.", "Tick each side: 38 cm."],
          "Frame: “The missing side is 3 cm. The perimeter is 38 cm.”", "Tick each side with a colored pencil.", "Leaving out the missing side (35). Response: “Count the sides: 6.”", tools=[PW(10, [7, "?"]), GR]),
        N("In this problem Tiny forgot sides.", "Tiny added only the labeled sides; the step (3) and the left side (6) still count: 28 cm.", ["Count the sides: 6.", "Find the 2 missing sides.", "Add all 6: 28 cm."],
          "Frame: “Tiny forgot 2 sides. The perimeter is 28 cm.”", "Tick the labeled sides, then find the others.", "Agreeing with Tiny. Response: “Did Tiny go all the way around?”",
          student="“Every side counts.”", tools=[GR]),
    ],
    "wedo": [
        N("In this problem 2 sides are missing.", "Step = 10 − 6 = 4; right = 8 − 3 = 5; then add all 6 sides: 36 cm.", ["1. Find the step: 10 − 6 = 4.", "2. Find the right side: 8 − 3 = 5.", "3. Add all 6 sides: 36 cm."],
          "Frame: “The perimeter is 36 cm.”", "Write each missing length on the shape first.", "Adding only 4 sides. Response: “How many sides does it have?”", tools=[GR]),
        N("In this problem we use opposite sides.", "Length + width = 27; the other 2 sides are the same, so 27 × 2 = 54 cm.", ["Add the length and width: 27.", "Double it: 27 × 2.", "Write 54 cm."],
          "Frame: “15 + 12 = 27, and 27 × 2 = 54 cm.”", "Show the 2 matching pairs in 2 colors.", "Writing 27. Response: “That is half the way around.”", tools=[COL(["15", "12"]), GR]),
        N("In this problem we check a statement.", "Squares inside is area; perimeter is the distance around.", ["Think: around or inside?", "Circle False."],
          "Frame: “Perimeter is the distance around, so it is false.”", "Trace the edge, then shade the inside.", "Circling True. Response: “Squares inside is area.”"),
        N("In this problem there is no picture.", "Draw a rectangle: 9, 6, 9, 6; add all 4: 30 m.", ["Draw and label a rectangle.", "Add 9 + 6 + 9 + 6.", "Write 30 m."],
          "Frame: “The perimeter is 30 m.”", "Sketch the rectangle on grid paper.", "Writing 15 or 54. Response: “Draw it. How many sides?”", tools=[GR]),
    ],
    "youdo": [
        N("In this problem we find a rectangle's perimeter.", "6 + 4 + 6 + 4 = 20 cm.", ["Label all 4 sides.", "Add them.", "Write 20 cm."],
          "Frame: “I add all the sides: 20 cm.”", "Trace and say each side.", "Writing 10. Response: “4 sides.”", tell="“A rectangle has 4 sides.”", tools=[GR]),
        N("In this problem all sides are equal.", "4 sides of 5 cm: 5 + 5 + 5 + 5 = 20 cm.", ["4 sides, each 5.", "Add or 4 × 5.", "Write 20 cm."],
          "Frame: “4 × 5 = 20 cm.”", "Tick each side.", "Writing 5. Response: “How many sides?”", tell="“All 4 sides are 5 cm.”", tools=[GR]),
        N("In this problem all sides are labeled.", "Add all 6 sides in order: 4 + 3 + 5 + 4 + 9 + 7 = 32 cm.", ["Start at the top left.", "Add each side in order.", "Write 32 cm."],
          "Frame: “The perimeter is 32 cm.”", "Tick each side.", "Missing a side (28). Response: “Tick as you add.”", tell="“Tick each side as you add it.”", tools=[GR]),
        N("In this problem 1 side is missing.", "Right side = 8 − 5 = 3 cm; then all 6 sides: 40 cm.", ["1. Missing side: 8 − 5 = 3.", "2. Add all 6 sides.", "Write 40 cm."],
          "Frame: “The missing side is 3 cm. The perimeter is 40 cm.”", "Write the 3 on the shape first.", "37 (left out a side). Response: “Find every side first.”", tell="“Find the missing side first.”", tools=[PW(8, [5, "?"]), GR]),
        N("In this problem 2 sides are missing.", "Step = 11 − 5 = 6; right = 10 − 4 = 6; all 6 sides: 42 cm.", ["1. Step: 11 − 5 = 6.", "2. Right side: 10 − 4 = 6.", "3. Add all 6 sides: 42 cm."],
          "Frame: “The perimeter is 42 cm.”", "Write each missing side on the shape.", "Adding only 4 sides. Response: “Count the sides.”", tell="“Find both missing sides first.”", tools=[GR]),
        N("In this problem there is no picture.", "Draw a rectangle 8 by 5; 8 + 5 + 8 + 5 = 26 feet.", ["Draw and label it.", "Add all 4 sides.", "Write 26 feet."],
          "Frame: “The perimeter is 26 feet.”", "Sketch on grid paper.", "Writing 40 (8 × 5, area). Response: “Around, not inside.”", tell="“Draw it first. Write feet.”", tools=[GR]),
        N("In this problem the shape has 8 sides.", "The unlabeled inner side matches the other inner side (4); all 8 sides: 40 cm.", ["Find the missing inner side: 4.", "Add all 8 sides in order.", "Write 40 cm."],
          "Frame: “The perimeter is 40 cm.”", "Tick each side with a pencil.", "Missing the inner sides (29). Response: “Trace inside the U too.”",
          tell="“Trace into the U and out again.”", reveals="Adds many sides. Skip if overloaded.", tools=[GR]),
        N("In this problem the sides are equal.", "8 equal sides of 4 inches: 8 × 4 = 32 inches.", ["8 sides.", "Each is 4 inches.", "8 × 4 = 32."],
          "Frame: “8 × 4 = 32 inches.”", "Count in 4s 8 times.", "Writing 12 (8 + 4). Response: “8 sides, each 4.”",
          tell="“Draw it. Count the sides.”", reveals="Solves a perimeter word problem. Skip if overloaded.", tools=[GR]),
    ],
    "exit": [
        N("In this problem 1 side is missing.", "10 − 7 = 3; all 6 sides: 36 cm.", ["Missing side.", "Add all sides."], "Read the question aloud.",
          "Read aloud; no prompting.", "33 (left out a side). Note it.", reveals="Finds a missing side, then adds all sides."),
        N("In this problem there is no picture.", "7 + 5 + 7 + 5 = 24 cm.", ["Draw it.", "Add 4 sides."], "Read the question aloud.",
          "Read aloud.", "Writing 12 or 35. Note it.", reveals="Uses equal opposite sides."),
    ],
})
