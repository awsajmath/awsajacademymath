"""G2 · Calculate perimeter.
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 12 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub), plus the G3 CCSS Measurement & Data test item (regular octagon, 8 equal sides of 4 inches). Pictures
are redrawn (defs/_yb34.py): rectangles with 2 sides labeled (label the opposite sides), squares with equal-side tick marks,
an L shape (add every side once), a regular octagon. Missing side: subtract the known sides, then halve.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, choices, mc, rect_lab, rpoly, reg_poly,
                        note, attach, guide, gd, finish_warm, GRID, CONV)
from defs._yb18 import labeled
import svg

SQ = {"k": "shapes2d", "shape": "square", "show": ["sides"]}
RC = {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}
OCT = {"k": "shapes2d", "shape": "octagon", "show": ["sides"]}
LSH = [(0, 0), (2, 0), (2, 3), (6, 3), (6, 5), (0, 5)]
LSH2 = [(0, 0), (3, 0), (3, 3), (7, 3), (7, 5), (0, 5)]

L = dict(
    id="G2_Calculate_perimeter", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "convert"],
    grade="Grade 2",
    title="Calculate perimeter",
    ican="I can calculate the perimeter of a shape. I add every side once.",
    ccss="2.MD.B.5, 3.MD.D.8",
    wrm="WRM Year 3 · Spring Block 2 · Step 12",
    prereq=[
        dict(q=f'How many cm is 30 mm?{fr("{B} cm")}', a="3 cm", slide="30 mm = ___ cm"),
        dict(q=big("7 + 7 ="), a="14", slide="7 + 7 = ___", calc=True),
        dict(q=f'Opposite sides of a rectangle are:{choices(["equal", "not equal"])}', a="equal", slide="Opposite sides of a rectangle are equal or not equal?"),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around"), ("opposite sides", "the 2 sides that face each other"),
               ("equal", "the same length")],
        svg=rect_lab(7, 3, "7 cm", "3 cm", None, None),
        rule="Label every side. Opposite sides of a rectangle are equal. Add each side once.",
        stem="Opposite sides are equal. The missing side is ___ cm because ___.",
    ),
    ido=[
        dict(prompt="Find the perimeter of the rectangle.", svg=rect_lab(5, 3.2, "7 cm", "3 cm", None, None, fs=30),
             work=frs("7 + 3 + 7 + 3 = {B} cm"), a="20 cm (or 7 + 7 = 14, 3 + 3 = 6, 14 + 6 = 20)",
             notes="SAY: “Only 2 sides are labeled. Opposite sides are equal: the bottom is 7 cm, the left is 3 cm.” Write them on. Check off each side as you add: 20 cm. Show: 7 + 7 + 3 + 3 is the same."),
        dict(prompt="Each side is 30 mm. Find the perimeter in cm.", svg=rect_lab(3, 3, "30 mm", None, None, None, ticks=[1, 1, 1, 1], maxh=130),
             work=frs("30 mm = {B} cm", "3 + 3 + 3 + 3 = {B} cm"), a="3 cm. 12 cm.",
             notes="ASK: “Which unit does the answer need?” cm. Convert first: 30 mm = 3 cm. 4 equal sides: 3, 6, 9, 12 cm."),
        dict(prompt="Find the perimeter. Add every side once.", svg=rpoly(LSH, ["2 cm", "3 cm", "4 cm", "2 cm", "6 cm", "5 cm"], scale=44, fs=30),
             work=fr("Perimeter = {B} cm"), a="2 + 3 + 4 + 2 + 6 + 5 = 22 cm",
             notes="DO: Start at the top left corner. Check off each side as you add it: 2, 5, 9, 11, 17, 22. “6 sides, 6 tick marks. 22 cm.”"),
    ],
    wedo=[
        dict(prompt="Find the perimeter. Label the sides first.", svg=rect_lab(6, 2, "6 cm", "2 cm", None, None), work=fr("Perimeter = {B} cm"), a="16 cm (6 + 2 + 6 + 2)",
             notes="Partners: A labels the 2 missing sides, B adds with tick marks. 16 cm."),
        dict(wide=True, prompt="Reem says: 6 + 4 = 10, so the perimeter is 10 cm. Eman says it is 20 cm. Who is right? Explain.",
             svg=rect_lab(6, 4, "6 cm", "4 cm", None, None, maxw=220, maxh=140, fs=30),
             work=choices(["Reem", "Eman"]) + lines(1), a="Eman. Reem added only 2 sides. 6 + 4 + 6 + 4 = 20 cm.",
             notes="ASK: “How many sides did Reem add?” 2. “A rectangle has 4 sides.” Eman is right: 20 cm."),
        dict(prompt="An octagon has 8 equal sides. Each side is 4 inches. Find the perimeter.", svg=reg_poly(8, "4 in", r=70),
             work=fr("Perimeter = {B} inches"), a="32 inches (4 + 4 + 4 + 4 + 4 + 4 + 4 + 4, or 8 × 4)",
             notes="ASK: “How many sides? All equal?” 8 sides of 4. Count in 4s: 4, 8, 12 ... 32 inches."),
        dict(prompt="This rectangle has a perimeter of 18 cm. Find side a.", svg=rect_lab(6, 3, "6 cm", None, None, "a"), work=True,
             a="6 + 6 = 12. 18 − 12 = 6. 6 = 3 + 3, so a = 3 cm.",
             notes="SAY: “The 2 long sides are 6 + 6 = 12 cm. 18 − 12 = 6 cm is left for the 2 short sides. Half of 6 is 3. a = 3 cm.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter.", svg=rect_lab(5, 3, "5 cm", "3 cm", None, None), work=fr("Perimeter = {B} cm"), a="16 cm (5 + 3 + 5 + 3)"),
        dict(stars=1, prompt="Add the sides.", work=big("4 + 9 + 4 + 9 ="), a="26", calc=True),
        dict(stars=1, prompt="Each side is 7 m. Find the perimeter.", svg=rect_lab(7, 7, "7 m", None, None, None, ticks=[1, 1, 1, 1], maxh=130),
             work=fr("Perimeter = {B} m"), a="28 m (7 + 7 + 7 + 7)"),
        dict(stars=2, prompt="Find the perimeter. Add every side once.", svg=rpoly(LSH2, ["3 cm", "3 cm", "4 cm", "2 cm", "7 cm", "5 cm"], scale=40, fs=30),
             work=fr("Perimeter = {B} cm"), a="3 + 3 + 4 + 2 + 7 + 5 = 24 cm"),
        dict(stars=2, prompt="A pentagon has 5 equal sides. Each side is 6 cm. Find the perimeter.", svg=reg_poly(5, "6 cm", r=64),
             work=fr("Perimeter = {B} cm"), a="30 cm (6 + 6 + 6 + 6 + 6)"),
        dict(stars=2, wide=True, prompt="Which shapes have a perimeter of 16 cm? Circle all of them.",
             work=mc(["rectangle 8 cm by 2 cm", "square with 4 cm sides", "rectangle 6 cm by 2 cm", "square with 3 cm sides"]),
             a="b) and c) (a is 20 cm, d is 12 cm)"),
        dict(stars=3, prompt="A rectangle has a perimeter of 24 cm. It is 8 cm long. How wide is it?", work=True,
             a="8 + 8 = 16. 24 − 16 = 8. Half of 8 is 4. It is 4 cm wide."),
        dict(stars=3, prompt="A rectangle is 5 cm long and 20 mm wide. Find the perimeter in cm.", work=True,
             a="20 mm = 2 cm. 5 + 2 + 5 + 2 = 14 cm."),
    ],
    exit=[
        dict(wide=True, prompt="A rectangle is 7 cm by 4 cm. Find the perimeter.", svg=rect_lab(7, 4, "7 cm", "4 cm", None, None, maxh=110),
             work=fr("Perimeter = {B} cm"), a="22 cm (7 + 4 + 7 + 4)"),
        dict(wide=True, prompt="An octagon has 8 equal sides. Each side is 5 inches. Find the perimeter.", work=fr("Perimeter = {B} inches"),
             a="40 inches (8 × 5)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 12 · Calculate perimeter"
L["guide_url"] = "https://drive.google.com/file/d/1SSmKeR17yc4dRzVpuQeuwJkrwc9iCpm3/view"
L["guide"] = guide(
    one="The perimeter is the distance all the way around, found by adding every side once: “Opposite sides of a rectangle are equal. The missing side is ___ cm because ___.”",
    dnm="label every side first (opposite sides of a rectangle are equal); same unit first; check off each side as you add it.",
    model="A shape with a length on every side; check off each side as it is added. For a square: 4 equal sides.",
    avoid="A formula like “2 × (l + w)” taught as a rule. Confusing perimeter with the squares inside.",
    strands=[], checks=["30 mm = 3 cm.", "7 + 7 = 14.", "Opposite sides of a rectangle are equal."],
    gate="if sides are in cm and mm, convert to one unit first (30 mm = 3 cm) before adding.",
    vocab=[("perimeter", "the distance all the way around"), ("opposite sides", "the 2 sides that face each other"), ("equal", "the same length")],
    words=["“Label every side. Which sides are equal?”", "“Have I used every side once?”", "“Which unit does the answer need?”"],
    routine="Read it → label every side → same unit? → add each side once, checking off → say the perimeter with its unit.",
    route=["Rectangle with 2 labels: 7 + 3 + 7 + 3 = 20 cm (3 ways, same answer).", "Square of 30 mm: 3 cm each, 12 cm.", "L shape: 6 sides, 22 cm."],
    ido_watch=["<b>Adds only the 2 labeled sides:</b> “How many sides? Label the other 2.”", "<b>Adds 30 + 30 + 30 + 30 in cm:</b> “Convert first: 30 mm = 3 cm.”"],
    talk="A labels the missing sides and says “opposite sides are equal”. B adds with tick marks. Swap.",
    wedo_watch=["<b>Reem's error (6 + 4 = 10):</b> “That is 2 sides. Go all the way around.”", "<b>Missing side: forgets to halve (6 cm):</b> “6 cm is for 2 sides. Share it.”"],
    stuck="Give the shape with every side labeled; then remove one label at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Colored pencils for checking off sides. Grid areas: write each step.",
    skip="Protect: label every side, add once, write the unit. Leave ★★★ 8 (mixed units) for fast finishers.",
    exits=["7 cm by 4 cm: 22 cm. Adds all 4 sides and writes the unit.", "Octagon, 8 sides of 5 inches: 40 inches (the CCSS assessment item type)."],
    show="Show Reem's “6 + 4 = 10”. “What did Reem forget? What is the perimeter?”",
    stems="“Opposite sides are equal.” “The missing side is ___ cm because ___.” “The perimeter is ___ cm.”",
    support="Shape cards with labeled sides, colored pencils for tick marks, rulers, squared paper.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, opposite sides and equal.",
                      point="We add every side once. Opposite sides of a rectangle are equal, so 2 labels tell us all 4 sides.",
                      ell="Gesture: hands facing each other for “opposite”. Frame: “Opposite sides are equal.”",
                      student="“Opposite sides are equal. The perimeter is ___ cm.” Choral, partner, alone.",
                      tier2="Fold a paper rectangle: the opposite sides lie on top of each other.")
finish_warm(L, [
    wcalc("9 + 9 =", "18", "Doubles", "fluency"),
    Wm(fr("40 mm = {B} cm"), "4 cm", "40 mm = ___ cm", "Length", "last week"),
    Wm(big("100 cm − 30 cm = {B} cm"), "70 cm", "100 cm − 30 cm = ___ cm", "Subtract lengths", "last week"),
    Wm(big("Half of 40 = {B}"), "20", "Half of 40 = ___", "Halving", "last month"),
], "A double ten frame for box 1; a ruler for box 2; a meter stick for box 3; base 10 for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we convert mm to cm.", "10 mm = 1 cm, so 30 mm = 3 cm.", "Frame: “30 mm = 3 cm.”", "Count 10, 20, 30 mm on a ruler: 1, 2, 3 cm.",
          "Writing 300. Response: “mm are small. 10 of them make 1 cm.”", tools=[CONV("cm-mm", [1, 2, 3])]),
        N("In this problem we double 7.", "7 + 7 = 14: 2 equal sides.", "Frame: “7 + 7 = 14.”", "Count on 7 from 7 with fingers.",
          "Writing 13. Response: “Start at 7. Count on 7.”", tools=[GRID(8, 4)]),
        N("In this problem we say what is true about opposite sides.", "Opposite sides of a rectangle are equal.", "Gesture: hands facing each other.",
          "Fold a paper rectangle in half both ways.", "Circling not equal. Response: “Fold it: do they match?”",
          stuck="Gate: if units are mixed, convert to one unit before adding.", tools=[RC]),
    ],
    "ido": [
        N("In this problem we find the perimeter with 2 sides labeled.", "Opposite sides are equal: 7, 3, 7, 3. Add once each: 20 cm.", "Frame: “The bottom is also 7 cm.”",
          "Write the missing labels in a color. Check off each side.", "Writing 10 (2 sides). Response: “Label all 4 sides first.”",
          steps="1. Label the bottom: 7 cm. 2. Label the left: 3 cm. 3. Add with tick marks: 20 cm. 4. Check: 7 + 7 + 3 + 3 = 20.",
          student="“Opposite sides are equal.”", tools=[RC]),
        N("In this problem we find the perimeter of a square in mm.", "Convert first: 30 mm = 3 cm. 4 equal sides: 12 cm.", "Frame: “30 mm is the same as 3 cm.”",
          "Ruler: 30 mm ends at 3 cm.", "Writing 120 cm. Response: “Which unit? Convert first.”",
          steps="1. Convert: 30 mm = 3 cm. 2. 4 equal sides. 3. 3 + 3 + 3 + 3 = 12. 4. Write cm.", tools=[CONV("cm-mm", [1, 2, 3]), SQ]),
        N("In this problem we add the 6 sides of an L shape.", "Add every side once: 2 + 3 + 4 + 2 + 6 + 5 = 22 cm.", "Frame: “I used every side once.”",
          "Check off each side in a color as you add it.", "Missing a short side. Response: “Count the tick marks: 6 sides, 6 tick marks.”",
          steps="1. Count the sides: 6. 2. Start at a corner. 3. Add and check: 2, 5, 9, 11, 17, 22. 4. 22 cm.", tools=[GRID(8, 8)]),
    ],
    "wedo": [
        N("In this problem we label the sides, then add.", "6 + 2 + 6 + 2 = 16 cm.", "Frame: “The perimeter is ___ cm.”", "Write the 2 missing labels first.",
          "Writing 8. Response: “4 sides. Label and add all 4.”", tools=[RC]),
        N("In this problem we find who is right.", "Reem added 2 sides only. Eman added all 4: 20 cm.", "Frame: “Eman is right because ___.”",
          "Check off the sides Reem used. Which are missing?", "Choosing Reem. Response: “Did Reem go all the way around?”", tools=[RC]),
        N("In this problem we find the perimeter of an octagon.", "8 equal sides of 4 inches: 4, 8, 12, 16, 20, 24, 28, 32 inches.", "Frame: “8 sides of 4 is ___.”",
          "Count in 4s on fingers, one finger per side.", "Writing 12 (adding 3 sides). Response: “How many sides? Count them.”", tools=[OCT]),
        N("In this problem we find a missing side from the perimeter.", "Long sides: 6 + 6 = 12. 18 − 12 = 6 for 2 short sides. Half of 6 is 3 cm.",
          "Frame: “The missing side is ___ cm because ___.”", "Draw it on the grid. Write 6 on both long sides first.",
          "Writing 12 (18 − 6). Response: “There are 2 long sides of 6.”",
          steps="1. Label both long sides: 6, 6. 2. 6 + 6 = 12. 3. 18 − 12 = 6. 4. 2 short sides share 6: 3 each.", tools=[RC]),
    ],
    "youdo": [
        N("In this problem we find the perimeter of a rectangle.", "5 + 3 + 5 + 3 = 16 cm.", "Frame: “The perimeter is ___ cm.”", "Label the 2 missing sides first.",
          "Writing 8. Response: “Label all 4 sides.”", steps="1. Label the bottom: 5. 2. Label the left: 3. 3. Add with tick marks: 16 cm.",
          tell="“Label every side before you add.”", tools=[RC]),
        N("In this problem we add 4 sides.", "4 + 4 = 8. 9 + 9 = 18. 8 + 18 = 26.", "Frame: “I add the pairs.”", "Add the same numbers first.",
          "Writing 13. Response: “Add all 4 numbers.”", steps="1. 4 + 4 = 8. 2. 9 + 9 = 18. 3. 8 + 18 = 26.", tell="“Pairs first.”", tools=[GRID(10, 5)]),
        N("In this problem we find the perimeter of a square.", "4 equal sides of 7 m: 28 m.", "Frame: “All the sides are 7 m.”", "Write 7 on each side.",
          "Writing 7 or 14. Response: “4 sides of 7.”", steps="1. 4 equal sides. 2. 7 + 7 = 14. 3. 14 + 14 = 28. 4. Write m.", tell="“The marks mean equal sides.”", tools=[SQ]),
        N("In this problem we add every side of an L shape.", "3 + 3 + 4 + 2 + 7 + 5 = 24 cm.", "Frame: “I used every side once.”", "Check off each side in a color.",
          "Missing a side. Response: “6 sides: 6 tick marks.”", steps="1. Count the sides: 6. 2. Start at a corner. 3. Add and check. 4. 24 cm.",
          tell="“Check off every side you add.”", tools=[GRID(8, 6)]),
        N("In this problem we find the perimeter of a pentagon.", "5 equal sides of 6 cm: 30 cm.", "Frame: “5 sides of 6 is ___.”", "Count in 6s on fingers.",
          "Writing 24 (4 sides). Response: “A pentagon has 5 sides.”", steps="1. Count the sides: 5. 2. Each is 6 cm. 3. 6, 12, 18, 24, 30. 4. Write cm.",
          tell="“Count the sides first.”", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}]),
        N("In this problem we circle all the shapes with a perimeter of 16 cm.", "a) 20, b) 16, c) 16, d) 12: circle b and c.", "Read “circle all”: more than one.",
          "Sketch each shape and label the sides.", "Circling only one. Response: “Check all 4.”",
          steps="1. Find each perimeter. 2. Compare with 16. 3. Circle every 16.", tell="“There can be more than one answer.”", tools=[RC, SQ]),
        N("In this problem we find how wide a rectangle is.", "8 + 8 = 16. 24 − 16 = 8 for 2 short sides. Half of 8 is 4 cm.", "Frame: “It is ___ cm wide because ___.”",
          "Draw the rectangle on the grid. Label 8 and 8.", "Writing 16 (24 − 8). Response: “There are 2 long sides.”",
          steps="1. Draw and label 8, 8. 2. 8 + 8 = 16. 3. 24 − 16 = 8. 4. Half of 8 = 4 cm.", tell="“Draw it. 2 long sides, 2 short sides.”", tools=[RC]),
        N("In this problem we find a perimeter in mixed units.", "Convert first: 20 mm = 2 cm. 5 + 2 + 5 + 2 = 14 cm.", "Frame: “20 mm is the same as 2 cm.”",
          "Ruler: 20 mm ends at 2 cm.", "Writing 50 (5 + 20 + 5 + 20). Response: “Same unit first.”",
          steps="1. Convert: 20 mm = 2 cm. 2. Draw and label 5, 2, 5, 2. 3. Add: 14 cm.", tell="“Check the units before you add.”", tools=[CONV("cm-mm", [1, 2])]),
    ],
    "exit": [
        N("In this problem we find the perimeter of a rectangle.", "7 + 4 + 7 + 4 = 22 cm.", "Read it aloud.", "Allow labeling the sides.",
          "Writing 11. Note it; reteach all 4 sides.", reveals="Adds all 4 sides and writes the unit."),
        N("In this problem we find the perimeter of an octagon.", "8 equal sides of 5 inches: 40 inches.", "Read it aloud. Point to “8 equal sides”.",
          "Allow counting in 5s on fingers.", "Writing 5 or 13. Note it; reteach equal sides.", reveals="Uses equal sides (the CCSS assessment format)."),
    ],
})

L["student_intro"] = "In this lesson we will calculate the perimeter of a shape. We add every side once."


# ---- 27 Nov (new design): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
from defs._yb34s import S, add_support, warm_guides, BUN, SHAPE
from defs._yb34 import BAR_PW, RULER


def rect(w, h, u="cm"):
    p = 2 * (w + h)
    return S([f"Make the rectangle with straws or strips: {w}, {h}, {w}, {h} {u}.", f"Lay them in a line and measure: {p} {u}."],
             ["Label the 2 missing sides: opposite sides are equal.", f"{w} + {w} = {2 * w}, {h} + {h} = {2 * h}, {2 * w} + {2 * h} = {p}."],
             "“Opposite sides are equal. Add every side once.”", [SHAPE("rectangle"), BAR_PW("?", [w, h, w, h], u)])


def reg(n, s, name, u="cm"):
    return S([f"Make the {name} with {n} straws of the same length.", f"Count on in {s}s as you touch each side."],
             [f"Draw the {name}. Write {s} {u} on every side.", "Check off each side as you add it."],
             f"“{n} equal sides of {s} {u}.”", [SHAPE(name), {"k": "equalgroups", "groups": n, "each": s, "total": n * s, "item": u}])


def shape6(sides):
    return S(["Make the shape with 6 straws cut to the lengths.", f"Lay them in a line and measure: {sum(sides)} cm."],
             ["Put a dot at one corner. Go around and check off each side as you add it.", "Stop when you are back at the dot."],
             "“Start at a corner. Add every side once.”", [BAR_PW("?", sides, "cm"), GRID(8, 6)])


add_support(L, {
    "prereq": [
        S(["Look at 30 mm on a ruler: it ends at 3 cm."], ["Draw 3 cm on a ruler line.", "Write 10 mm under each cm."], "“10 mm is 1 cm.”", [CONV("cm-mm", [1, 2, 3])]),
        S(["Put 7 counters in each ten frame.", "Move 3 to fill a frame: 10 and 4."], ["Draw 2 rows of 7 dots.", "Count: 14."], "“Double 7 is 14.”",
          [{"k": "tenframe", "count": 7, "count2": 7, "frames": 2}]),
        S(["Cut a paper rectangle. Fold it top to bottom.", "The top and bottom match."], ["Draw a rectangle. Mark opposite sides with the same tick mark."],
          "“Opposite sides are equal.”", [SHAPE("rectangle")]),
    ],
    "ido": [rect(7, 3),
            S(["Look at 30 mm on a ruler: 3 cm.", "Make a square with 4 straws of 3 cm. Measure: 12 cm."], ["Write 3 cm on all 4 sides.", "Count on: 3, 6, 9, 12."],
              "“Convert first, then add the 4 sides.”", [CONV("cm-mm", [1, 2, 3]), SHAPE("square")]),
            shape6([2, 3, 4, 2, 6, 5])],
    "wedo": [rect(6, 2),
             S(["Make the rectangle with strips of 6, 4, 6 and 4 cm.", "Reem used only 2 strips. Lay all 4 in a line: 20 cm."], ["Label all 4 sides.", "6 + 4 + 6 + 4 = 20."],
               "“Perimeter is all 4 sides, not 2.”", [SHAPE("rectangle"), BAR_PW("?", [6, 4, 6, 4], "cm")]),
             reg(8, 4, "octagon", "in"),
             S(["Make the rectangle with 2 strips of 6 cm and string for the 2 short sides.", "The string left from 18 cm is 6 cm. Fold it in half: 3 cm."],
               ["Draw a bar of 18. Take away 6 and 6: 6 left.", "Split 6 into 2 equal sides: 3 and 3."], "“Take away the 2 long sides. Share the rest.”",
               [BAR_PW(18, [6, 6, 3, 3], "cm"), SHAPE("rectangle")])],
    "youdo": [rect(5, 3),
              S(["Lay strips of 4, 9, 4 and 9 cm end to end.", "Measure: 26 cm."], ["Pair the 4s and the 9s.", "4 + 4 = 8, 9 + 9 = 18, 8 + 18 = 26."],
                "“Add pairs first.”", [BAR_PW("?", [4, 9, 4, 9]), BUN(26)]),
              reg(4, 7, "square", "m"),
              shape6([3, 3, 4, 2, 7, 5]),
              reg(5, 6, "pentagon"),
              S(["Make each shape with strips.", "Measure each one in a line."], ["Draw each shape. Label all 4 sides.", "Add each one. Circle the ones that make 16."],
                "“Find each perimeter, then compare with 16.”", [SHAPE("rectangle"), SHAPE("square")]),
              S(["Take a 24 cm string. Lay 2 sides of 8 cm.", "16 cm is used. 8 cm is left for 2 sides: 4 cm each."],
                ["Draw a bar of 24. Take away 8 and 8.", "Split the 8 left into 2 equal parts: 4 and 4."], "“Take away the long sides. Halve the rest.”",
                [BAR_PW(24, [8, 8, 4, 4], "cm"), SHAPE("rectangle")]),
              S(["Look at 20 mm on a ruler: 2 cm.", "Make the rectangle with strips of 5, 2, 5, 2 cm. Measure: 14 cm."],
                ["Write 20 mm = 2 cm first.", "Label all 4 sides. Add: 14."], "“Same unit first, then add.”", [CONV("cm-mm", [1, 2]), SHAPE("rectangle")]),
              ],
    "exit": [rect(7, 4), reg(8, 5, "octagon", "in")],
})

warm_guides(L, [
    dict(intro="In this box we double 9.", steps=["9 + 9.", "Think 10 + 10 = 20.", "Take away 2: 18."],
         point="Double 9 is 9 + 9 = 18.", ell="Frame: “9 + 9 = 18.”", tier2="Put 9 counters in each ten frame.",
         watch="Writing 99 or 19. Response: “Show 9 and 9. Count them.”", tools=[{"k": "tenframe", "count": 9, "count2": 9, "frames": 2}],
         support=S(["Put 9 counters in each ten frame.", "1 space is empty in each. 20 take away 2 is 18."], ["Draw 2 ten frames with 9 dots each.", "Count: 10 and 8 is 18."],
                   "“9 and 9 is 18.”", [{"k": "tenframe", "count": 9, "count2": 9, "frames": 2}])),
    dict(intro="In this box we change mm to cm.", steps=["10 mm is 1 cm.", "40 mm is 4 groups of 10 mm.", "Write 4 cm."],
         point="Every 10 mm is 1 cm, so 40 mm = 4 cm.", ell="Frame: “40 mm = 4 cm.”", tier2="Count 10 small marks for each cm on a ruler.",
         watch="Writing 40 cm. Response: “mm are small. Count the cm on the ruler.”", tools=[CONV("cm-mm", [1, 2, 3, 4])],
         support=S(["Look at a ruler. Find 40 mm.", "It ends at the 4 cm mark."], ["Draw 4 cm. Write 10 mm under each cm.", "Count in 10s to 40."],
                   "“40 mm is 4 cm.”", [RULER(0, 4, 5, mm=True)])),
    dict(intro="In this box we take 30 cm from 100 cm.", steps=["100 is 10 tens.", "Take away 3 tens: 7 tens.", "Write 70 cm."],
         point="100 − 30 = 70: 10 tens take away 3 tens is 7 tens.", ell="Frame: “100 cm − 30 cm = 70 cm.”", tier2="Lay 10 rods. Take away 3.",
         watch="Writing 130 (added). Response: “Minus means take away.”", tools=[BUN(100), BAR_PW(100, [30, "?"], "cm")],
         support=S(["Lay a meter stick. Cover 30 cm.", "Read what is left: 70 cm."], ["Draw a bar of 100. Cross out 30.", "Count the rest in 10s: 70."],
                   "“10 tens take away 3 tens is 7 tens.”", [BAR_PW(100, [30, "?"], "cm")])),
    dict(intro="In this box we find half of 40.", steps=["Half means 2 equal parts.", "40 is 4 tens. Half is 2 tens.", "Write 20."],
         point="Half of 40 is 20, because 20 + 20 = 40.", ell="Frame: “Half of 40 is 20.”", tier2="Share 4 rods into 2 groups.",
         watch="Writing 80 (doubled). Response: “Half: share into 2 equal groups.”", tools=[{"k": "barmodel", "mode": "share", "total": 40, "groups": 2, "each": 20}],
         support=S(["Share 4 rods into 2 groups.", "Each group has 2 rods: 20."], ["Draw a bar of 40. Split it into 2 equal parts.", "Write 20 in each part."],
                   "“Half: 2 equal parts.”", [{"k": "barmodel", "mode": "share", "total": 40, "groups": 2, "each": 20}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Perimeter is Grade 3 (3.MD.D.8)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 9 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'tenframe', 'count': 9, 'count2': 9, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 cm (fingers or the 4 card): 4 cm', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [1, 2, 3, 4]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 cm − 30 cm with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 cm (the number cards): 70 cm', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'barmodel', 'mode': 'share', 'total': 40, 'groups': 2, 'each': 20}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 cm (fingers or the 3 card): 3 cm', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'grid', 'cols': 8, 'rows': 4}),
        dict(mode='hold_up', card='word', prompt='Show the card: equal or not equal?', choices=['equal', 'not equal'], answer='equal', correct_when='Shows equal: equal'),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 3 + 7 + 3 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20 cm (or 7 + 7 = 14, 3 + 3 = 6, 14 + 6 = 20)', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 + 3 + 3 + 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 3 cm. 12 cm.', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of the L shape with sides 2, 3, 4, 2, 6 and 5 cm with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 cm (the number cards): 2 + 3 + 4 + 2 + 6 + 5 = 22 cm', tool={'k': 'grid', 'cols': 8, 'rows': 8}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the perimeter of a 6 cm by 2 cm rectangle with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm (the number cards): 16 cm (6 + 2 + 6 + 2)', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): Eman. Reem added only 2 sides. 6 + 4 + 6 + 4 = 20 cm.', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of an octagon with 8 sides of 4 inches with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 inches (the number cards): 32 inches (4 + 4 + 4 + 4 + 4 + 4 + 4 + 4, or 8 × 4)', tool={'k': 'shapes2d', 'shape': 'octagon', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='A rectangle is 6 cm long with a perimeter of 18 cm, so show side a on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 cm after the steps: 6 + 6 = 12. 18 − 12 = 6. 6 = 3 + 3, so a = 3 cm.', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the perimeter of a 5 cm by 3 cm rectangle with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm (the number cards): 16 cm (5 + 3 + 5 + 3)', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 + 9 + 4 + 9 with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'grid', 'cols': 10, 'rows': 5}),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of a square with 7 m sides with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 m (the number cards): 28 m (7 + 7 + 7 + 7)', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of the L shape with sides 3, 3, 4, 2, 7 and 5 cm with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 cm (the number cards): 3 + 3 + 4 + 2 + 7 + 5 = 24 cm', tool={'k': 'grid', 'cols': 8, 'rows': 6}),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of a pentagon with 5 sides of 6 cm with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 cm (the number cards): 30 cm (6 + 6 + 6 + 6 + 6)', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to all the right ones.', choices=['rectangle 8 cm by 2 cm', 'square with 4 cm sides', 'rectangle 6 cm by 2 cm', 'square with 3 cm sides'], answers=['square with 4 cm sides', 'rectangle 6 cm by 2 cm'], correct_when='Points to b) and c) (a is 20 cm, d is 12 cm)', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='A rectangle has a perimeter of 24 cm and is 8 cm long, so show how wide it is on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 8 + 8 = 16. 24 − 16 = 8. Half of 8 is 4. It is 4 cm wide.', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of a 5 cm by 20 mm rectangle in cm with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 cm after the steps: 20 mm = 2 cm. 5 + 2 + 5 + 2 = 14 cm.', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [1, 2]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the perimeter of a 7 cm by 4 cm rectangle with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 cm (the number cards): 22 cm (7 + 4 + 7 + 4)'),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of an octagon with 8 sides of 5 inches with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 inches (the number cards): 40 inches (8 × 5)'),
    ],
})
