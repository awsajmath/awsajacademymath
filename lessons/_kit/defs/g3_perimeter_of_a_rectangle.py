"""Grade 3 · Perimeter of a rectangle.
Sources: WRM Y4 Spring Block 2 (Length and perimeter) Step 4 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Opposite sides of a rectangle are equal, so we only need the length and the
width: add all 4 sides, or double each and add (2 × length + 2 × width), or add then double (2 × (length + width)).
Find a missing width from the perimeter. No area. Simplified for Grade 3 (SPED / ELL). Test formats practised: word
problem with its own working grid, True / False statements, "circle all that apply", "Explain why". Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, rect, square, gridshape)

G = lambda c, r: {"k": "grid", "cols": c, "rows": r}
R = {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}

WARM4 = [
    calc("6 × 7 =", "42", "Multiply", "fluency"),
    Wm(wq("Find the area. 1 square = 1 square cm.", gridshape([(0, 0), (4, 0), (4, 3), (0, 3)]), "{B} square cm"), "12 square cm",
       "Count the squares: 3 rows of 4.", "Area", "last week"),
    calc("43 × 3 =", "129", "Multiply 2-digit by 1-digit", "last month"),
    Wm(wq("Round 4,362 to the nearest 100.", None, "{B}"), "4,400", "Round 4,362 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G3_Perimeter_of_a_rectangle", warm_h=30, check_h=46,
    tools=["grid", "shapes2d", "ruler", "barmodel"],
    grade="Grade 3",
    title="Perimeter of a rectangle",
    ican="I can find the perimeter of a rectangle from its length and width.",
    ccss="3.MD.D.8",
    wrm="WRM Year 4 · Spring Block 2 · Step 4",
    prereq=[
        dict(q=wq("Find the perimeter. 1 square = 1 cm.", gridshape([(0, 0), (5, 0), (5, 3), (0, 3)])) + big("{B} cm"), a="16 cm",
             slide="Count every side: 5 + 3 + 5 + 3"),
        calc("2 × 14 =", "28", "Double", "check"),
        dict(q=wq("This side is 5 cm. Write the length of the opposite side.", rect(5, 3, labels=[5, None, "?", None])) + big("{B} cm"),
             a="5 cm", slide="Opposite sides of a rectangle are equal."),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around a shape"), ("length", "the long side of a rectangle"),
               ("width", "the short side of a rectangle")],
        svg=rect(8, 4, labels="all", ticks=True),
        rule="Opposite sides of a rectangle are equal. Perimeter = 2 × length + 2 × width.",
        stem="The length is ___ cm. The width is ___ cm. 2 × ___ + 2 × ___ = ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter. Add all 4 sides.", svg=rect(5, 4, labels="all"), work=fr("5 + 4 + 5 + 4 = {B} cm"), a="18 cm",
             notes="Go around once: 5, 4, 5, 4. The total is 18 cm."),
        dict(prompt="Find the perimeter. Double each side, then add.", svg=rect(8, 4),
             work=frs("2 × 8 = {B} cm", "2 × 4 = {B} cm", "{B} + {B} = {B} cm"), a="16 cm, 8 cm, 16 + 8 = 24 cm",
             notes="2 lengths and 2 widths: 16 + 8 = 24 cm."),
        dict(prompt="Find the perimeter. Add the length and the width, then double.", svg=rect(8, 4),
             work=frs("8 + 4 = {B} cm", "2 × 12 = {B} cm"), a="12 cm, 24 cm",
             notes="1 length + 1 width is half the way around. Double it: 24 cm, the same answer."),
    ],
    wedo=[
        dict(prompt="Find the perimeter.", svg=rect(7, 5), work=fr("2 × 7 + 2 × 5 = {B} cm"), a="24 cm"),
        dict(prompt="Find the perimeter.", svg=rect(9, 2), work=fr("2 × (9 + 2) = {B} cm"), a="22 cm"),
        dict(prompt="Amna says: “I only know 1 side. I cannot find the perimeter.” Circle True or False.", svg=square(6, "m"),
             work=TF + fr("The perimeter is {B} m."), a="False. All 4 sides of a square are 6 m: 24 m."),
        dict(prompt="Circle the calculation for the perimeter.", svg=rect(10, 3),
             work=mc(["10 + 3", "2 × 10 + 3", "2 × (10 + 3)", "10 × 3"]), a="c) 2 × (10 + 3) = 26 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter.", svg=rect(6, 2, labels="all"), work=fr("6 + 2 + 6 + 2 = {B} cm"), a="16 cm"),
        dict(stars=1, prompt="Find the perimeter.", svg=rect(9, 4), work=fr("2 × 9 + 2 × 4 = {B} cm"), a="26 cm"),
        dict(stars=1, prompt="Find the perimeter.", svg=rect(12, 3), work=fr("The perimeter is {B} cm."), a="30 cm"),
        dict(stars=2, prompt="The school garden is a rectangle. It is 15 m long. It is 6 m wide. Find the perimeter.",
             work=fr("The perimeter is {B} m."), a="42 m", multistep=True),
        dict(stars=2, prompt="A rectangle is 7 cm long and 3 cm wide. Circle True or False.",
             work=tf_rows("Perimeter = 7 + 3", "Perimeter = 2 × (7 + 3)", "Perimeter = 20 cm"), a="False, True, True"),
        dict(stars=2, prompt="Circle all the rectangles with a perimeter of 20 cm.",
             work=mc(["6 cm by 4 cm", "8 cm by 2 cm", "7 cm by 4 cm", "9 cm by 1 cm"]), a="a), b) and d)"),
        dict(stars=3, prompt="The perimeter is 26 cm. Find the width.", svg=rect(9, 4, labels=[9, None, None, "?"]),
             work=frs("2 × 9 = {B} cm", "26 − 18 = {B} cm", "{B} ÷ 2 = {B} cm"), a="18 cm, 8 cm, width = 4 cm", multistep=True),
        dict(stars=3, prompt="A is 6 cm by 4 cm. B is 8 cm by 2 cm. Jaber says: “They have the same perimeter.” Explain why Jaber is right.",
             work=frs("A: {B} cm", "B: {B} cm"), a="A: 20 cm, B: 20 cm. The perimeters are the same.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find the perimeter.", svg=rect(7, 4), work=fr("The perimeter is {B} cm."), a="22 cm"),
        dict(wide=True, prompt="The perimeter is 30 cm. Find the width.", svg=rect(11, 4, labels=[11, None, None, "?"]),
             work=fr("The width is {B} cm."), a="4 cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of a rectangle. We use the length and the width."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, counters on the grid for box 2, grid paper for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 4 · Perimeter of a rectangle"
L["guide_url"] = "https://drive.google.com/file/d/1EqI3btIh9ZeYqoEXcW_LcrWuZ85QooU5/view"
L["guide"] = guide(
    one="Opposite sides of a rectangle are equal, so we find the perimeter from 1 length and 1 width: “2 × length + 2 × width” or “2 × (length + width)”.",
    dnm="label all 4 sides before adding. Adding only the 2 labeled sides gives half the perimeter. Always write the unit.",
    model="A labeled rectangle; the 3 methods side by side (add all 4, double each then add, add then double).",
    avoid="Area (length × width); adding cm and m without converting; stopping at length + width.",
    strands=["multiply (fluency)", "area (last week)", "multiply 2-digit by 1-digit (last month)", "rounding (last term)"],
    checks=["Perimeter of a grid rectangle: 16 cm.", "Double 14 = 28.", "The opposite side of a rectangle is the same length."],
    gate="if doubling is shaky, practice doubles (double the tens, double the ones) and use the add-all-4 method first.",
    vocab=[("perimeter", "the distance all the way around a shape"), ("length", "the long side of a rectangle"),
           ("width", "the short side of a rectangle")],
    words=["“What is the length? What is the width?”", "“Opposite sides are equal. How many lengths? How many widths?”",
           "“Add the length and the width, then double. Or double each, then add.”"],
    routine="Read it, label all 4 sides, say “2 lengths and 2 widths”, add, write the unit.",
    route=["Recall: add every side of a grid rectangle.", "Show that opposite sides are equal: label the 2 missing sides.",
           "Method 1: add all 4 sides.", "Method 2: double each, then add (2 × length + 2 × width).",
           "Method 3: add, then double (2 × (length + width)).", "Then work back from a perimeter to a missing width."],
    ido_watch=["<b>Adds only the 2 labeled sides:</b> “Opposite sides are equal. Write the other 2 sides first.”",
               "<b>Stops at length + width:</b> “That is half the way around. Double it.”"],
    talk="Partner A says the length and the width; partner B says “2 × ___ + 2 × ___ = ___”. Swap for the next rectangle.",
    wedo_watch=["<b>Says Amna is right:</b> “It is a square. What do you know about its sides?”",
                "<b>Circles 10 × 3:</b> “That finds the inside (area). Perimeter goes around.”"],
    stuck="Give a 3 cm by 2 cm rectangle on grid paper and one method only (add all 4), then go back.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: one method (2 × (length + width)) on labeled rectangles. Leave the missing width and the Explain item until it is secure.",
    exits=["22 cm: 2 × 7 + 2 × 4.", "4 cm: 30 − 22 = 8, 8 ÷ 2 = 4."],
    show="Show an 8 cm by 4 cm rectangle. “Find the perimeter 2 ways. Which way do you like? Why?” (24 cm both ways.)",
    stems="“The length is ___ cm. The width is ___ cm.” “2 × ___ + 2 × ___ = ___ cm.” “Opposite sides are equal, so ___.”",
    support="Grid paper, a ruler, rectangles cut from card to trace around.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, length, width.",
                      point="Opposite sides of a rectangle are equal, so 2 numbers (length and width) tell us all 4 sides.",
                      ell="Trace around the rectangle with a finger: “perimeter”. Point to the long side: “length”, the short side: “width”. Students echo.",
                      student="“The length is 8 cm. The width is 4 cm.” Rehearse: choral, partner, on your own.",
                      tier2="Students trace a card rectangle and write the length on both long sides and the width on both short sides.",
                      watch="Students who think perimeter is the inside. Response: “Perimeter goes around the edge. Trace it.”")

attach(L, {
    "prereq": [
        N("In this problem we count around a grid rectangle.", "Each square side is 1 cm, so we count every side: 5 + 3 + 5 + 3 = 16.",
          ["Count the top: 5.", "Count each side once.", "Add: 16 cm."], "Frame: “The perimeter is 16 cm.”",
          "Mark each side with a dot as you count it.", "Counting squares inside (15). Response: “Count the edges, not the squares.”", tools=[G(5, 3)]),
        N("In this problem we double 14.", "Double means 2 groups: double 10 is 20, double 4 is 8, so 28.", ["Double the tens: 20.", "Double the ones: 8.", "Add: 28."],
          "Frame: “Double 14 is 28.”", "Use place value counters: 2 rows of 14.", "Writing 16. Response: “Double the tens too.”"),
        N("In this problem we find the opposite side.", "Opposite sides of a rectangle are equal, so the bottom is also 5 cm.",
          ["Find the side that faces it.", "It is the same length.", "Write 5 cm."], "Frame: “Opposite sides are equal.”",
          "Fold a paper rectangle: the sides match.", "Writing 3 cm. Response: “Which side faces the 5 cm side?”", tools=[R]),
    ],
    "ido": [
        N("In this problem we add all 4 sides.", "Perimeter is the distance around, so we add every side once.",
          ["Start at a corner.", "Add 5 + 4 + 5 + 4.", "Write 18 cm."], "Frame: “5 + 4 + 5 + 4 = 18 cm.”",
          "Trace each side as you add it.", "Adding 3 sides. Response: “Did you get back to the start?”",
          say="“Go around once. Add every side.”", tools=[G(5, 4)]),
        N("In this problem we double each side, then add.", "There are 2 lengths and 2 widths, so 2 × 8 and 2 × 4 make the whole way around.",
          ["2 × 8 = 16.", "2 × 4 = 8.", "16 + 8 = 24 cm."], "Frame: “2 × 8 + 2 × 4 = 24 cm.”",
          "Color the 2 lengths red and the 2 widths blue.", "Adding 8 + 4 only. Response: “How many lengths? How many widths?”", tools=[G(8, 4)]),
        N("In this problem we add, then double.", "1 length + 1 width is half the way around. Double it to go all the way.",
          ["8 + 4 = 12.", "2 × 12 = 24 cm.", "Check: same as before."], "Frame: “2 × (8 + 4) = 24 cm.”",
          "Trace half the rectangle, then the other half.", "Writing 12 cm. Response: “That is half way. Double it.”",
          student="“Both ways give 24 cm.”", tools=[G(8, 4)]),
    ],
    "wedo": [
        N("In this problem we use 2 × length + 2 × width.", "2 lengths of 7 and 2 widths of 5: 14 + 10 = 24.",
          ["2 × 7 = 14.", "2 × 5 = 10.", "14 + 10 = 24 cm."], "Frame: “2 × 7 + 2 × 5 = 24 cm.”",
          "Write 7 and 5 on all 4 sides first.", "Writing 12 cm. Response: “Double each side.”", tools=[G(7, 5)]),
        N("In this problem we add, then double.", "9 + 2 = 11 is half way around; double: 22.",
          ["9 + 2 = 11.", "2 × 11 = 22 cm."], "Frame: “2 × (9 + 2) = 22 cm.”",
          "Trace half the rectangle, then the rest.", "Writing 11 cm. Response: “Is that all the way around?”", tools=[G(9, 2)]),
        N("In this problem we check Amna's idea.", "A square has 4 equal sides, so 1 side tells us all 4: 4 × 6 = 24.",
          ["It is a square.", "All sides are 6 m.", "4 × 6 = 24 m. Circle False."], "Frame: “All sides of a square are equal.”",
          "Label all 4 sides 6 m.", "Circling True. Response: “What do you know about a square's sides?”", tools=[{"k": "shapes2d", "shape": "square", "show": ["sides"]}]),
        N("In this problem we choose the calculation.", "Perimeter needs 2 lengths and 2 widths: 2 × (10 + 3) = 26.",
          ["Read each choice.", "Which one has 2 lengths and 2 widths?", "Circle c)."], "Frame: “2 × (10 + 3) is the perimeter.”",
          "Test each choice on the picture: trace the sides it adds.", "Circling 10 × 3. Response: “That is the space inside. Perimeter goes around.”", tools=[G(10, 3)]),
    ],
    "youdo": [
        N("In this problem we add all 4 sides.", "All 4 sides are labeled; add each once: 16.", ["Add 6 + 2 + 6 + 2.", "Write 16 cm."],
          "Frame: “The perimeter is 16 cm.”", "Check off each side as you add it.", "Writing 8. Response: “Add all 4 sides.”",
          tell="“Add every side once.”", tools=[G(6, 2)]),
        N("In this problem we double and add.", "2 × 9 + 2 × 4 = 18 + 8 = 26.", ["2 × 9 = 18.", "2 × 4 = 8.", "18 + 8 = 26 cm."],
          "Frame: “2 × 9 + 2 × 4 = 26 cm.”", "Label all 4 sides first.", "Writing 13. Response: “Double it.”",
          tell="“2 lengths and 2 widths.”", tools=[G(9, 4)]),
        N("In this problem we choose a method.", "12 + 3 = 15; double: 30.", ["Add 12 + 3.", "Double: 30 cm."],
          "Frame: “The perimeter is 30 cm.”", "Give the frame 2 × (___ + ___).", "Writing 36 (12 × 3). Response: “Go around, do not multiply the sides.”",
          tell="“Write the unit: cm.”", tools=[G(12, 3)]),
        N("In this problem the rectangle is a garden.", "Draw it, label 15 m and 6 m, then 2 × (15 + 6) = 42 m.",
          ["Draw a rectangle on the grid.", "Label 15 m and 6 m.", "2 × (15 + 6) = 42 m."], "Pre-teach “garden”, “long”, “wide”. Frame: “The perimeter is ___ m.”",
          "Draw it with the student; label the sides together.", "Writing 21 m. Response: “That is half way around.”",
          tell="“Draw it first. The unit is m.”", tools=[G(15, 6)]),
        N("In this problem we check 3 statements.", "7 + 3 is only half; 2 × (7 + 3) = 20 is the perimeter.",
          ["Work out 2 × (7 + 3) = 20.", "Check each line.", "Circle True or False."], "Read each line aloud. Frame: “This is true because ___.”",
          "Draw the 7 by 3 rectangle first.", "Circling True for 7 + 3. Response: “Is that all 4 sides?”",
          tell="“Find the perimeter first. Then check.”", tools=[G(7, 3)]),
        N("In this problem we circle all that work.", "Each perimeter is 2 × (length + width): 20, 20, 22, 20.",
          ["Work out each perimeter.", "Circle each one that is 20 cm."], "Frame: “2 × (___ + ___) = 20, so I circle it.”",
          "Give a table to write each perimeter.", "Circling only one. Response: “Check all 4. More than one can be right.”",
          tell="“Circle all. There may be more than 1.”", tools=[G(6, 4), G(8, 2)]),
        N("In this problem we find a missing width.", "2 lengths are 18 cm; 26 − 18 = 8 cm is 2 widths; 1 width is 4 cm.",
          ["2 × 9 = 18.", "26 − 18 = 8.", "8 ÷ 2 = 4 cm."], "Frame: “2 widths are 8 cm, so 1 width is 4 cm.”",
          "Use a bar model: 26 split into 9, 9 and the 2 widths.", "Writing 8 cm. Response: “That is 2 widths. Find 1.”",
          tell="“Take away the 2 lengths first.”", reveals="Works back from a perimeter. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [9, 9, "?"], "unit": "cm"}]),
        N("In this problem we explain why.", "A: 2 × (6 + 4) = 20. B: 2 × (8 + 2) = 20. Different shapes can have the same perimeter.",
          ["Find A: 20 cm.", "Find B: 20 cm.", "Write: they are the same."], "Frame: “A is 20 cm and B is 20 cm, so Jaber is right.”",
          "Draw both on grid paper.", "Thinking a longer shape has a bigger perimeter. Response: “Work them out and compare.”",
          tell="“Find both perimeters. Then compare.”", reveals="Reasons about perimeter. Skip if overloaded.", tools=[G(6, 4), G(8, 2)]),
    ],
    "exit": [
        N("In this problem we find a perimeter.", "2 × (7 + 4) = 22 cm.", ["Label all 4 sides.", "Add or double."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 11 cm. Note it.", reveals="Uses an efficient method with the unit."),
        N("In this problem we find a missing width.", "30 − 22 = 8; 8 ÷ 2 = 4 cm.", ["Take away the 2 lengths.", "Halve."], "Read the question aloud.",
          "Read aloud.", "Writing 8 or 19. Note it.", reveals="Works back from the perimeter."),
    ],
})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, GRID, ARR, COL, NL, BAR, SH, PV  # noqa: E402


def per(l, w, unit="cm", extra=None):
    """support card: perimeter of an l by w rectangle."""
    p = 2 * (l + w)
    return S([f"Make the rectangle with straws or strips: 2 of {l} {unit} and 2 of {w} {unit}.", f"Lay them end to end in a line: {l} + {w} + {l} + {w}.", f"Measure the line: {p} {unit}."],
             [f"Draw the rectangle on grid paper. Write {l}, {w}, {l}, {w} on the sides.", f"Check off each side as you add. Or: {l} + {w} = {l + w}, double it: {p}."],
             "“Perimeter is all the way around. Opposite sides are equal.”", [GRID(l, w) if l <= 20 else BAR([l, w, l, w], unit=unit), BAR([l, w, l, w], unit=unit)], extra)


def width(p, l, unit="cm"):
    w = p // 2 - l
    return S([f"Take a {p} {unit} string. Make a rectangle with 2 long sides of {l} {unit}.", f"The 2 long sides use {2 * l} {unit}. {p - 2 * l} {unit} is left for the 2 short sides.", f"Each short side is {w} {unit}."],
             [f"Draw a bar of {p}: {l}, {l} and the rest.", f"{p} − {2 * l} = {p - 2 * l}. Half of {p - 2 * l} is {w}."],
             "“Take away the 2 long sides. Halve what is left.”", [BAR([l, l, "?"], whole=p, unit=unit), GRID(l, w)])


done(L, warm=[
    wmul(6, 7),
    W("In this box we count the squares in 3 rows of 4.", ["Count the rows: 3.", "Each row has 4 squares.", "3 × 4 = 12 square cm."],
      "Area: count the squares. Rows × squares in a row.", "Frame: “3 rows of 4 is ___ squares.”", "Cover a 4 by 3 rectangle with square tiles.",
      "Writing 7 (3 + 4). Response: “Count every square. 3 rows of 4.”", [ARR(3, 4, showTotal=True), GRID(4, 3)],
      S(["Make 3 rows of 4 square tiles.", "Count in 4s: 4, 8, 12."], ["Draw the grid. Number each square.", "The last number is 12."], "“3 rows of 4 squares is 12 squares.”", [GRID(4, 3)])),
    W("In this box we multiply 43 × 3.", ["Break apart 43 into 40 and 3.", "40 × 3 = 120. 3 × 3 = 9.", "120 + 9 = 129."],
      "Multiply the tens and the ones, then add.", "Frame: “43 × 3 is 3 groups of 43.”", "Build 3 groups of 43 with base 10 blocks.",
      "Writing 49 or 1,209. Response: “40 × 3 is 120. Then add 9.”", [COL("x", 43, 3)],
      S(["Build 43 three times with base 10 blocks.", "Tens: 12 tens = 120. Ones: 9. 129."], ["Draw 3 rows: 4 tens and 3 ones in each.", "120 + 9 = 129."], "“3 groups of 43. Tens, then ones.”", [COL("x", 43, 3), PV(129, ["H", "T", "O"])])),
    W("In this box we round 4,362 to the nearest 100.", ["4,362 is between 4,300 and 4,400.", "The tens digit is 6: 5 or more rounds up.", "4,400."],
      "Find the 2 hundreds on each side. Which is nearer?", "Frame: “4,362 is nearer ___.”", "Use a number line from 4,300 to 4,400.",
      "Writing 4,300 or 4,360. Response: “Nearest 100: look at the tens.”", [NL(4300, 4400, 10, labels=[4300, 4350, 4400], marks=[4362])],
      S(["Make a floor line from 4,300 to 4,400. Stand on 4,362.", "Walk to the nearer end: 4,400."], ["Draw the line. Mark the halfway 4,350.", "4,362 is past halfway: round up."], "“4,362 is nearer 4,400.”", [NL(4300, 4400, 10, labels=[4300, 4350, 4400], marks=[4350, 4362])])),
], sup={
    "prereq": [
        per(5, 3),
        S(["Make 2 towers of 14 cubes.", "Count: 10 + 10 + 4 + 4 = 28."], ["Break apart 14 into 10 and 4.", "Double each: 20 + 8 = 28."], "“Double 14 is 28.”", [COL("x", 14, 2), ARR(2, 14, showTotal=True)]),
        S(["Make the rectangle with straws. Lay the 2 long straws side by side.", "They are the same length: 5 cm."], ["Draw the rectangle. Mark the 2 long sides with a tick mark.", "Same tick mark, same length."], "“Opposite sides of a rectangle are equal.”", [SH("rectangle"), GRID(5, 3)]),
    ],
    "ido": [per(5, 4), per(8, 4, extra="Double each side: 16 and 8. Then add: 24."), per(8, 4, extra="Add the length and the width: 12. Double: 24.")],
    "wedo": [
        per(7, 5), per(9, 2),
        S(["Make a square with 4 straws of 6 m (use 6 cm straws).", "All 4 sides are the same: 6 + 6 + 6 + 6 = 24."], ["Draw the square. Write 6 on every side.", "4 × 6 = 24."], "“A square has 4 equal sides.”", [SH("square"), GRID(6, 6)]),
        per(10, 3, extra="2 × (10 + 3) = 26: add the length and the width, then double."),
    ],
    "youdo": [
        per(6, 2), per(9, 4), per(12, 3), per(15, 6, "m"),
        per(7, 3, extra="7 + 3 is only 2 sides. 2 × (7 + 3) = 20 is all 4."),
        S(["Make each rectangle with straws and measure round it.", "6 by 4: 20. 8 by 2: 20. 7 by 4: 22. 9 by 1: 20."], ["Add the length and the width for each. Double it.", "Circle the ones that make 20."],
          "“Length + width must be 10.”", [GRID(6, 4), GRID(8, 2), GRID(9, 1)]),
        width(26, 9),
        S(["Make A (6 by 4) and B (8 by 2) with straws.", "Lay each rectangle's straws end to end: both lines are 20 cm."], ["Draw both on grid paper.", "6 + 4 = 10 and 8 + 2 = 10. Double: 20 and 20."], "“Different rectangles can have the same perimeter.”", [GRID(6, 4), GRID(8, 2)]),
    ],
    "exit": [per(7, 4), width(30, 11)],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [3]}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "equalgroups", "groups": 3, "each": 43, "total": "?", "answer": 129}, {"k": "column", "op": "x", "a": 43, "b": 3, "mode": "steps"}, {"k": "areamodel", "a": 43, "b": 3, "split": "place"}],
        [{"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4362]}, {"k": "zoomline", "n": 4362, "from": 4300, "to": 4400, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4362}],
    ],
    "prereq": [
        [{"k": "perimeter", "sides": [5, 3, 5, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 3}, {"k": "barmodel", "mode": "partwhole", "parts": [5, 3, 5, 3], "whole": "?", "unit": "cm"}],
        [{"k": "equalgroups", "groups": 2, "each": 14, "total": "?", "answer": 28}, {"k": "column", "op": "x", "a": 14, "b": 2, "mode": "steps"}, {"k": "areamodel", "a": 14, "b": 2, "split": "place"}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "areatiles", "cols": 5, "rows": 3}],
    ],
    "ido": [
        [{"k": "perimeter", "sides": [5, 4, 5, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 4}, {"k": "barmodel", "mode": "partwhole", "parts": [5, 4, 5, 4], "whole": "?", "unit": "cm"}],
        [{"k": "perimeter", "sides": [8, 4, 8, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 8, "rows": 4}, {"k": "barmodel", "mode": "partwhole", "parts": [8, 4, 8, 4], "whole": "?", "unit": "cm"}],
        [{"k": "perimeter", "sides": [8, 4, 8, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 8, "rows": 4}, {"k": "barmodel", "mode": "partwhole", "parts": [8, 4, 8, 4], "whole": "?", "unit": "cm"}],
    ],
    "wedo": [
        [{"k": "perimeter", "sides": [7, 5, 7, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "parts": [7, 5, 7, 5], "whole": "?", "unit": "cm"}],
        [{"k": "perimeter", "sides": [9, 2, 9, 2], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 9, "rows": 2}, {"k": "barmodel", "mode": "partwhole", "parts": [9, 2, 9, 2], "whole": "?", "unit": "cm"}],
        [{"k": "shapes2d", "shape": "square", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "areatiles", "cols": 6, "rows": 6}],
        [{"k": "perimeter", "sides": [10, 3, 10, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 10, "rows": 3}, {"k": "barmodel", "mode": "partwhole", "parts": [10, 3, 10, 3], "whole": "?", "unit": "cm"}],
    ],
    "youdo": [
        [{"k": "perimeter", "sides": [6, 2, 6, 2], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 2}, {"k": "barmodel", "mode": "partwhole", "parts": [6, 2, 6, 2], "whole": "?", "unit": "cm"}],
        [{"k": "perimeter", "sides": [9, 4, 9, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 9, "rows": 4}, {"k": "barmodel", "mode": "partwhole", "parts": [9, 4, 9, 4], "whole": "?", "unit": "cm"}],
        [{"k": "perimeter", "sides": [12, 3, 12, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 12, "rows": 3}, {"k": "barmodel", "mode": "partwhole", "parts": [12, 3, 12, 3], "whole": "?", "unit": "cm"}],
        [{"k": "perimeter", "sides": [15, 6, 15, 6], "show": "perimeter", "units": "m"}, {"k": "grid", "cols": 15, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "parts": [15, 6, 15, 6], "whole": "?", "unit": "m"}],
        [{"k": "perimeter", "sides": [7, 3, 7, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 3}, {"k": "barmodel", "mode": "partwhole", "parts": [7, 3, 7, 3], "whole": "?", "unit": "cm"}],
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [9, 9, "?"], "unit": "cm"}, {"k": "grid", "cols": 9, "rows": 4}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}],
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
    ],
    "exit": [
        [{"k": "perimeter", "sides": [7, 4, 7, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 4}, {"k": "barmodel", "mode": "partwhole", "parts": [7, 4, 7, 4], "whole": "?", "unit": "cm"}],
        [{"k": "barmodel", "mode": "partwhole", "parts": [11, 11, "?"], "whole": 30, "unit": "cm"}, {"k": "grid", "cols": 11, "rows": 4}, {"k": "array", "rows": 4, "cols": 11, "showTotal": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "base10", "a": 129, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 3, "each": 43, "total": "?", "answer": 129}),
        ({"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4362]}, {"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4362]}),
    ],
    "prereq": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 3], [0, 3]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 5, "rows": 3}),
        ({"k": "column", "op": "x", "a": 14, "b": 2, "mode": "steps"}, {"k": "equalgroups", "groups": 2, "each": 14, "total": "?", "answer": 28}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 5, "rows": 4}),
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 8, "rows": 4}),
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 8, "rows": 4}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 5], [0, 5]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 7, "rows": 5}),
        ({"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 2], [0, 2]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 9, "rows": 2}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}),
        ({"k": "geoboard", "size": 11, "shapes": [[[0, 0], [10, 0], [10, 3], [0, 3]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 10, "rows": 3}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 2], [0, 2]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 6, "rows": 2}),
        ({"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 9, "rows": 4}),
        ({"k": "grid", "cols": 12, "rows": 3}, {"k": "grid", "cols": 12, "rows": 3}),
        ({"k": "grid", "cols": 15, "rows": 6}, {"k": "grid", "cols": 15, "rows": 6}),
        ({"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 3], [0, 3]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 7, "rows": 3}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [6, 4, 6, 4], "show": "perimeter", "units": "cm"}),
        ({"k": "perimeter", "sides": [9, 4, 9, 4], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [9, 9, "?"], "unit": "cm"}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 6, "rows": 4}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "grid", "cols": 7, "rows": 4}),
        ({"k": "perimeter", "sides": [11, 4, 11, 4], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "parts": [11, 11, "?"], "whole": 30, "unit": "cm"}),
    ],
})
