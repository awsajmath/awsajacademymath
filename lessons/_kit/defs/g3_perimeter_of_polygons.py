"""Grade 3 · Perimeter of polygons (3.MD.D.8).
Sources: WRM Year 4 Spring Block 2 (Length and perimeter) Step 9 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). The perimeter of any polygon is the distance all the way
around: start at a dot, add every side once, write the unit. Regular means all sides AND all angles are equal (a
rhombus has equal sides but is not regular). A known perimeter gives a missing side: perimeter take away the known
sides. No formula. Pictures redrawn to scale: a trapezoid, pentagons, a triangle, a regular hexagon and pentagon, a
rhombus, an arrow shape with equal-side marks, an L-shaped hexagon, rectangles.
CCSS test formats practised (3.MD.D.8, unknown side length): column addition, 4-option multiple choice, circle the
irregular polygon, true or false with "Explain why", multi-step word problems with their own grid. Year build yb50."""
import math
from lessons import lines
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc,  # noqa: F401
                        poly, rect, regpoly, angles_row, svgw, _wh, _lab, FILL, BLUE_L)
from defs._yb40 import place
from defs._yb19 import col_sum


def lrow(pics, gap=40, fs=34, per=2):
    """pictures in rows of `per`, a big letter A, B, C under each (to circle). Each row is centered."""
    sizes = [_wh(p) for p in pics]
    rows = [list(range(i, min(i + per, len(pics)))) for i in range(0, len(pics), per)]
    Wt = max(sum(sizes[i][0] for i in r) + gap * (len(r) - 1) for r in rows)
    y, b = 0, ""
    for r in rows:
        H = max(sizes[i][1] for i in r)
        x = (Wt - sum(sizes[i][0] for i in r) - gap * (len(r) - 1)) / 2
        for i in r:
            w_, h_ = sizes[i]
            inner, _ = place(pics[i], x, y + H - h_)
            b += inner + _lab(x + w_ / 2, y + H + fs * 0.9, "ABCD"[i], fs)
            x += w_ + gap
        y += H + fs * 1.8
    return svgw(Wt, y, b)


H5 = math.sqrt(20)            # roof height of the 6-6-4-8-4 pentagon (each roof side 6 units)


def trap(fs=30):
    """isosceles trapezoid: top 3, bottom 6, legs 10 (to scale: height √(100 − 2.25))."""
    h = math.sqrt(100 - 1.5 ** 2)
    return poly([(1.5, 0), (4.5, 0), (6, h), (0, h)], [3, 10, 6, 10], scale=22, fs=fs)


def tri(base, leg, scale=26, labels=None, fs=30):
    """isosceles triangle, base at the bottom."""
    h = math.sqrt(leg ** 2 - (base / 2) ** 2)
    return poly([(base / 2, 0), (base, h), (0, h)], labels or [leg, base, leg], scale=scale, fs=fs)


def house(fs=30):
    """pentagon 6, 6, 4, 8, 4 (a house shape, to scale)."""
    return poly([(0, H5), (4, 0), (8, H5), (8, H5 + 4), (0, H5 + 4)], [6, 6, 4, 8, 4], scale=28, fs=fs)


def arrow5(fs=30):
    """1 line of symmetry: top 12, point sides 4 and 4 (marked equal), bottom 12, left 7. Labels: 12, 4, 7."""
    dx = math.sqrt(16 - 3.5 ** 2)
    return poly([(0, 0), (12, 0), (12 + dx, 3.5), (12, 7), (0, 7)], [12, 4, None, None, 7], scale=24, fs=fs,
                ticks=[0, 1, 1, 0, 0])


def lhex(hide_right=True, fs=30, scale=26):
    """L-shaped hexagon: top 9, right 4, inner 5, inner 6, bottom 4, left 10 (perimeter 38)."""
    labs = [9, "? cm" if hide_right else 4, 5, 6, 4, 10]
    return poly([(0, 0), (9, 0), (9, 4), (4, 4), (4, 10), (0, 10)], labs, scale=scale, fs=fs, right=True)


def rhombus(side=None, s=4.6, fs=30):
    dx, dy = s * 0.5, s * math.sqrt(3) / 2
    return poly([(0, 0), (s, 0), (s + dx, dy), (dx, dy)], [side] + [None] * 3 if side else None, scale=34, fs=fs,
                ticks=[1, 1, 1, 1])


def sq(s=3.6):
    return poly([(0, 0), (s, 0), (s, s), (0, s)], None, scale=34, ticks=[1, 1, 1, 1], right=True)


def eqtri(s=4.6):
    return poly([(s / 2, 0), (s, s * math.sqrt(3) / 2), (0, s * math.sqrt(3) / 2)], None, scale=34, ticks=[1, 1, 1])


def kite():
    return poly([(2, 0), (4, 1.6), (2, 5.2), (0, 1.6)], None, scale=34, ticks=[1, 2, 2, 1])


ADD3 = lambda u="cm": fr("{S} + {S} + {S}") + fr("= {B} " + u)
ADD4 = lambda u="cm": fr("{S} + {S} + {S} + {S}") + fr("= {B} " + u)
P = lambda u="cm": fr("Perimeter = {B} " + u)
MS = dict(multistep=True)

COL = lambda a, b: {"k": "column", "op": "+", "a": a, "b": b}
RU = {"k": "ruler", "unit": "cm", "length": 15}
S2 = lambda *names, **k: {"k": "shapes2d", "shapes": list(names), "show": ["sides"], **k}
PW = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "cm"}
NL = lambda a, b, jumps: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "ends", "jumps": jumps}

WARM4 = [
    calc("6 × 8 =", "48", "Multiplication", "fluency"),
    Wm(wq("Find the perimeter.", rect(7, 3), "{B} cm"), "20 cm", "A rectangle is 7 cm by 3 cm. Find the perimeter.", "Perimeter", "last week"),
    Wm(wq("Circle the right angle.", angles_row([50, 90, 130], R=80)), "B", "Which angle is a right angle: A, B or C?", "Angles", "last month"),
    calc("356 + 248 =", "604", "Addition", "last term"),
]

L = dict(
    id="G3_Perimeter_of_polygons", warm_h=30, check_h=46,
    tools=["ruler", "shapes2d", "column", "barmodel", "numberline"],
    grade="Grade 3",
    title="Perimeter of polygons",
    ican="I can find the perimeter of a polygon, and find a missing side.",
    ccss="3.MD.D.8",
    wrm="WRM Year 4 · Spring Block 2 · Step 9",
    prereq=[
        calc("6 + 7 + 4 =", "17", "Add", "check"),
        calc("40 − 37 =", "3", "Subtract", "check"),
        dict(q="Circle what perimeter means." + choices(["the distance all the way around", "the space inside"]),
             a="the distance all the way around", slide="Perimeter is: the distance all the way around, or the space inside?"),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around a shape"), ("regular polygon", "all sides equal and all angles equal"),
               ("irregular polygon", "not all sides or not all angles are equal")],
        svg=trap(),
        rule="Start at the top. Go around once. Add every side once. 3 + 10 + 6 + 10 = 29 cm.",
        stem="Perimeter is the distance around. I add every side once: ___ + ___ + ___ ... = ___ cm.",
    ),
    ido=[
        dict(prompt="Circle the regular polygon.", svg=lrow([rhombus(), sq(), kite()]), a="B (the square)",
             notes="A has 4 equal sides, but the angles are not equal. B has equal sides AND equal angles: regular. C has 2 pairs of equal sides."),
        dict(prompt="Find the perimeter.", svg=trap(), work=P(), a="3 + 10 + 6 + 10 = 29 cm",
             notes="Put a dot at the top. Add each side once going around: 3 + 10 + 6 + 10. 10 + 10 = 20, 20 + 3 + 6 = 29 cm."),
        dict(prompt="The perimeter is 38 cm. Find the missing side.", svg=lhex(), work=fr("Missing side = {B} cm"),
             a="9 + 5 + 6 + 4 + 10 = 34; 38 − 34 = 4 cm", **MS,
             notes="Add the 5 sides we know: 9 + 5 + 6 + 4 + 10 = 34 cm. The perimeter is 38 cm. 38 − 34 = 4 cm. Check: 4 + 6 = 10, the left side."),
    ],
    wedo=[
        dict(prompt="Find the perimeter of the pentagon.", svg=house(), work=P(),
             a="6 + 6 + 4 + 8 + 4 = 28 cm", notes="5 sides. Dot a start. 6 + 6 = 12, 4 + 4 = 8, 12 + 8 + 8 = 28 cm."),
        dict(prompt="This is a regular hexagon. Each side is 5 cm. Find the perimeter.", svg=regpoly(6, side=5, R=100), work=P(),
             a="5 + 5 + 5 + 5 + 5 + 5 = 30 cm (6 × 5)", notes="Regular: all 6 sides are 5 cm. Count in 5s six times: 30 cm."),
        dict(prompt="A rectangle has a perimeter of 30 cm. The length is 9 cm. Find the width.", svg=rect(9, 6, labels=[9, None, None, "? cm"]),
             work=fr("Width = {B} cm"), a="18; 12; width 6 cm", **MS,
             notes="2 lengths: 9 + 9 = 18 cm. 30 − 18 = 12 cm is left for the 2 widths. 12 ÷ 2 = 6 cm. Check: 9 + 6 + 9 + 6 = 30."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter of the triangle.", svg=tri(5, 7), work=P(), a="5 + 7 + 7 = 19 cm"),
        dict(stars=1, prompt="This is a regular pentagon. Each side is 9 cm. Circle the perimeter.", svg=regpoly(5, side=9, R=96),
             work=mc(["9 cm", "36 cm", "45 cm", "54 cm"]), a="c) 45 cm"),
        dict(stars=1, prompt="Circle the irregular polygon.", svg=lrow([eqtri(), rhombus(), sq()]),
             a="B (the angles are not equal)"),
        dict(stars=2, prompt="Sides with the same mark are equal. Find the perimeter.", svg=arrow5(), work=P(), a="12 + 4 + 4 + 12 + 7 = 39 cm"),
        dict(stars=2, prompt="A rectangle is 47 cm long and 28 cm wide. 1. Add in columns. 2. Double it.", svg=rect(47, 28, scale=6.4),
             work=col_sum(47, 28) + fr("{S} + {S} = {B} cm"), a="47 + 28 = 75; 75 + 75 = 150 cm"),
        dict(stars=2, prompt="Tiny says: “This shape is regular. All its sides are equal.” True or false? Explain why.", svg=rhombus(side=5),
             work=TF + fr("because") + lines(1), a="False. The sides are equal, but the angles are not equal."),
        dict(stars=3, prompt="The perimeter is 38 cm. Find the missing side.", svg=lhex(), work=fr("Missing side = {B} cm"),
             a="38 − (9 + 5 + 6 + 4 + 10) = 38 − 34 = 4 cm", **MS),
        dict(stars=3, prompt="A garden is a regular pentagon. Each side is 6 m. Amir has 40 m of fence. How much fence is left?",
             work=fr("Perimeter = {B} m") + fr("Left = {B} m"), a="6 × 5 = 30 m; 40 − 30 = 10 m", **MS),
    ],
    exit=[
        dict(wide=True, prompt="Find the perimeter of the triangle.", svg=tri(6, 8, scale=22), work=P(), a="6 + 8 + 8 = 22 cm"),
        dict(wide=True, prompt="A rectangle has a perimeter of 28 cm. The length is 9 cm. Find the width.", work=fr("Width = {B} cm"),
             a="9 + 9 = 18; 28 − 18 = 10; 10 ÷ 2 = 5 cm", **MS),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of polygons. We add every side once. We find a missing side."
finish_warm(L, WARM4, "Use arrays for 6 × 8; trace the rectangle and say each side; use a square corner of paper to test the angles; use base 10 blocks for 356 + 248.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 9 · Perimeter of polygons"
L["guide_url"] = "https://drive.google.com/file/d/1SdWAySCqdzGjrBJ9uYtPj2h_NI55k-ul/view"
L["guide"] = guide(
    one="The perimeter of any polygon is the distance all the way around: “I add every side once.” Regular means all sides AND all angles are equal. A known perimeter gives a missing side.",
    dnm="add every side once, from a start dot, going around. Regular needs equal sides AND equal angles (a rhombus is not regular).",
    model="A labeled-side diagram: dot a start, tick each side as you add it; equal-side marks pair equal sides; perimeter take away the known sides for a missing side.",
    avoid="A length × width formula; counting squares inside (that is area); thinking unlabeled sides are equal when the shape is not regular.",
    strands=["multiplication (fluency)", "perimeter (last week)", "angles (last month)", "addition (last term)"],
    checks=["6 + 7 + 4 = 17.", "40 − 37 = 3.", "Perimeter is the distance all the way around."],
    gate="if students cannot add a string of 3 or 4 lengths, stop and practice adding in pairs first (TA pre-teach). Every perimeter here is an addition.",
    vocab=[("perimeter", "the distance all the way around a shape"), ("regular polygon", "all sides equal and all angles equal"),
           ("irregular polygon", "not all sides or not all angles are equal")],
    words=["“Show me the perimeter: trace all the way around.”", "“Is it regular? Are the sides AND the angles equal?”",
           "“Which sides are equal? How do the marks help?”", "“The perimeter is known. What is left when we take away the sides we know?”"],
    routine="Read it, dot a start, tick each side as you add it, say the total with the unit, check you went all the way around.",
    route=["Regular or irregular: sides AND angles must be equal (rhombus is not regular).", "Trapezoid: dot a start, add each side once: 29 cm.",
           "Equal marks or a regular shape: count the equal sides (6 sides of 5 cm).", "Missing side: perimeter take away the known sides.",
           "Rectangle: 2 lengths, take away, halve for the width."],
    ido_watch=["<b>Misses or double counts a side:</b> “Dot a start. Tick each side as you add it.”",
               "<b>“Equal sides means regular”:</b> “Are the angles equal too? A rhombus is not regular.”"],
    talk="Partner A reads each side aloud, partner B ticks it and keeps the total. Swap for the next shape.",
    wedo_watch=["<b>Adds only the labeled sides:</b> “How many sides does the shape have? Count them.”",
                "<b>Adds the known sides to the perimeter:</b> “The perimeter is the whole. Take away the parts you know.”"],
    stuck="Give a shape with whole-number sides to trace with a finger; say each side; keep a running total on show.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Rulers and shape cards on the tables.",
    skip="Protect: add all the sides of regular and irregular shapes. Leave the ★★★ missing-side and fence problems until adding is secure.",
    exits=["22 cm: adds all 3 sides of a triangle.", "5 cm: uses a known perimeter to find a missing side (28 − 18 = 10, 10 ÷ 2)."],
    show="Show: “10 + 2 + 6 + 6 + 10 + 2 + 6 = 42 m. True?” Ask “Which sides are equal? Did we add every side once?”",
    stems="“Perimeter is the distance around.” “I add every side once.” “It is not regular because the angles are not equal.” “The missing side is the perimeter minus the sides I know.”",
    support="Rulers, shape cards with labeled sides, a 0 to 50 number line and part-whole mats on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, regular polygon, irregular polygon.",
                      point="Perimeter is a length: the distance around the edge, so we add the side lengths. Regular needs 2 things equal: the sides AND the angles.",
                      ell="Trace the edge: “perimeter”. Show a square: “regular”. Show a rhombus: “irregular: the angles are not equal”. Students echo.",
                      student="“Perimeter is the distance around. I add every side once.” Choral, partner, alone.",
                      tier2="Give the trapezoid on card. Student dots a start, traces each side with a finger, and says the length.",
                      watch="Calling every 4-sided shape with equal sides regular. Response: “Check the corners too.”")

attach(L, {
    "prereq": [
        N("In this problem we add 3 numbers.", "Add in an easy order: 6 + 4 = 10, 10 + 7 = 17.", ["Find 2 that make a ten.", "6 + 4 = 10.", "10 + 7 = 17."],
          "Frame: “___ + ___ = ___.”", "Use base 10 rods.", "Writing 13 (adds only 2). Response: “3 numbers: add all 3.”",
          tools=[NL(0, 20, [[0, 6, "+6"], [6, 10, "+4"], [10, 17, "+7"]])]),
        N("In this problem we find a difference.", "40 and 37 are close: count on from 37 to 40.", ["Start at 37.", "Count on: 38, 39, 40.", "3."],
          "Frame: “The difference is ___.”", "Use a number line from 35 to 40.", "Writing 77 (adds). Response: “Difference: how far apart?”",
          tools=[NL(35, 40, [[37, 40, "+3"]])]),
        N("In this problem we say what perimeter means.", "Perimeter is the edge, all the way around, not the space inside.", ["Trace the edge of a book.", "Say “around”.", "Circle."],
          "Point to the edge and say “perimeter”.", "Trace a book's edge with a finger.", "Circling “space inside” (area). Response: “Perimeter is the edge.”",
          stuck="Gate: if adding 3 numbers is not secure, run the TA pre-teach first.", tools=[RU]),
    ],
    "ido": [
        N("In this problem we find the regular polygon.", "Regular needs equal sides AND equal angles. The rhombus has equal sides, but 2 thin and 2 wide angles.",
          ["Look at the side marks.", "Look at the angles.", "Both equal? Regular.", "Circle B."],
          "Frame: “It is regular because the sides and the angles are equal.”", "Hold a square and a rhombus card; put the corners on top of each other.",
          "Circling A (equal sides only). Response: “Are the angles equal too?”", say="“Sides equal? Angles equal? Both: regular.”",
          student="“B is regular. A is not: the angles are not equal.”", tools=[S2("rhombus", "square", "kite", show=["sides", "angles"])]),
        N("In this problem we add all the sides.", "Perimeter is the distance around, so every side is added once.",
          ["Dot a start at the top.", "Go around: 3, 10, 6, 10.", "Tick each side.", "10 + 10 = 20. 20 + 3 + 6 = 29 cm."],
          "Point to each side and say its length.", "Trace with a finger; keep a running total on the board.",
          "Adding 3 + 10 + 6 = 19 (misses a side). Response: “Count the sides: 4. Count the numbers: 4?”",
          say="“Start at the dot. Add every side once.”", student="“The perimeter is 29 cm.”", tools=[S2("trapezoid"), RU]),
        N("In this problem we find a missing side.", "The perimeter is the whole; the sides are the parts. Whole take away the known parts gives the missing part.",
          ["Add the 5 known sides: 34 cm.", "38 − 34 = 4 cm.", "Check: 4 + 6 = 10 (the left side)."],
          "Frame: “The missing side is the perimeter minus the sides I know.”", "Use a part-whole bar: 38 at the top, 34 and ? below.",
          "Adding 38 to the sides. Response: “38 is all the way around. Take away what you know.”", tools=[PW(38, [34, "?"])]),
    ],
    "wedo": [
        N("In this problem we find the perimeter of a pentagon.", "A pentagon has 5 sides, so we add 5 lengths.",
          ["Dot a start.", "6 + 6 = 12.", "4 + 4 = 8.", "12 + 8 + 8 = 28 cm."],
          "Frame: “It has ___ sides. The perimeter is ___ cm.”", "Tick each side on the picture as you add it.",
          "Adding 4 sides (misses one 4 cm). Response: “How many sides? How many numbers?”", tools=[S2("pentagon"), NL(0, 30, [[0, 12, "+12"], [12, 20, "+8"], [20, 28, "+8"]])]),
        N("In this problem we use a regular hexagon.", "Regular: every side is 5 cm, so 6 sides of 5 cm.",
          ["Count the sides: 6.", "Count in 5s: 5, 10, 15, 20, 25, 30.", "30 cm."],
          "Frame: “6 sides of 5 cm is ___ cm.”", "Count in 5s on fingers, one finger per side.", "Writing 5 cm (one side). Response: “Perimeter is all the way around.”",
          tools=[S2("hexagon")]),
        N("In this problem we find the width.", "The perimeter is 2 lengths and 2 widths. Take away the 2 lengths; half of what is left is 1 width.",
          ["9 + 9 = 18.", "30 − 18 = 12.", "12 ÷ 2 = 6 cm.", "Check: 9 + 6 + 9 + 6 = 30."],
          "Frame: “The 2 widths are ___. 1 width is ___.”", "Draw the rectangle; label 9 on both long sides.",
          "Writing 21 (30 − 9). Response: “There are 2 lengths.”", tools=[PW(30, [9, 9, "?", "?"])]),
    ],
    "youdo": [
        N("In this problem we find the perimeter of a triangle.", "A triangle has 3 sides: add all 3.", ["Dot a start.", "7 + 7 = 14.", "14 + 5 = 19 cm."],
          "Frame: “The perimeter is ___ cm.”", "Tick each side.", "Writing 12 (5 + 7). Response: “3 sides, 3 numbers.”",
          tell="“Count the sides first. Add every side once.”", tools=[S2("isosceles triangle")]),
        N("In this problem we choose the perimeter.", "Regular: 5 sides of 9 cm. 9 × 5 = 45.", ["Count the sides: 5.", "Count in 9s or add: 45 cm.", "Circle c."],
          "Read each choice aloud.", "Count in 9s with fingers.", "Circling 36 cm (4 sides). Response: “Count the sides: 5.”",
          tell="“Work it out first. Then circle.”", tools=[S2("pentagon")]),
        N("In this problem we find the irregular polygon.", "Irregular: not all sides or not all angles are equal. The rhombus angles are not equal.",
          ["Check the side marks.", "Check the angles.", "Not all equal? Irregular.", "Circle B."],
          "Frame: “B is irregular because ___.”", "Put a square corner on each angle.", "Circling A or C. Response: “Are the sides AND angles all equal?”",
          tell="“Check the sides. Then check the angles.”", tools=[S2("equilateral triangle", "rhombus", "square", show=["sides", "angles"])]),
        N("In this problem we use equal-side marks.", "The marks show equal sides: both point sides are 4 cm, top and bottom are 12 cm.",
          ["Find the marked sides: 4 and 4.", "Bottom = top = 12.", "12 + 4 + 4 + 12 + 7.", "39 cm."],
          "Frame: “This side is ___ because it matches ___.”", "Color equal sides the same color.", "Adding only 12 + 4 + 7 = 23. Response: “Count the sides: 5.”",
          tell="“Same mark, same length. Add all 5 sides.”", tools=[RU]),
        N("In this problem we add in columns.", "A rectangle has 2 lengths and 2 widths: length + width is half the perimeter, so double it.",
          ["Ones: 7 + 8 = 15. Write 5, carry 1.", "Tens: 4 + 2 + 1 = 7. 75.", "75 + 75 = 150 cm."],
          "Frame: “Half way around is ___. All the way is ___.”", "Use base 10 blocks for 47 + 28.", "Writing 615 (no carry). Response: “15 ones: 1 ten and 5 ones.”",
          tell="“Line up tens and ones. Then double.”", tools=[COL(47, 28), COL(75, 75)]),
        N("In this problem we check what Tiny says.", "Regular needs equal sides AND equal angles. The rhombus angles are not equal.",
          ["Check the sides: equal.", "Check the angles: 2 thin, 2 wide.", "False.", "Write why."],
          "Frame: “It is false because the angles are not equal.”", "Compare the rhombus with a square card.", "Circling True. Response: “Look at the corners.”",
          tell="“Check sides AND angles. Then write why.”", tools=[S2("rhombus", "square", show=["angles"])]),
        N("In this problem we find a missing side.", "Perimeter take away the sides we know gives the missing side.",
          ["Add the known sides: 9 + 5 + 6 + 4 + 10 = 34.", "38 − 34 = 4 cm.", "Check: 4 + 6 = 10."],
          "Frame: “The missing side is ___ cm.”", "Part-whole bar: 38, then 34 and ?.", "Writing 72 (38 + 34). Response: “Whole take away part.”",
          tell="“Add what you know. Take it away from the perimeter.”", reveals="Reverses perimeter. Skip if overloaded.", tools=[PW(38, [34, "?"])]),
        N("In this problem we find fence that is left.", "2 steps: perimeter of the garden, then 40 take away the perimeter.",
          ["Perimeter: 6 × 5 = 30 m.", "Left: 40 − 30 = 10 m.", "Use the grid."],
          "Pre-teach “fence” (goes around a garden). Frame: “Step 1 ___. Step 2 ___.”", "Draw a pentagon on the grid; label each side 6 m.",
          "Writing 30 m (stops after step 1). Response: “How much is left?”", tell="“Step 1: perimeter. Step 2: take away.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[PW(40, [30, "?"])]),
    ],
    "exit": [
        N("In this problem we find the perimeter of a triangle.", "22 cm.", ["Add all 3 sides."], "Read the question aloud.", "Read aloud.",
          "Writing 14 (6 + 8). Note it; do not correct now.", reveals="Adds every side once."),
        N("In this problem we find the width.", "5 cm.", ["9 + 9 = 18.", "28 − 18 = 10.", "10 ÷ 2 = 5."], "Read the question aloud.", "Read aloud.",
          "Writing 19 (28 − 9). Note it for tomorrow.", reveals="Uses a known perimeter to find a missing side."),
    ],
})
