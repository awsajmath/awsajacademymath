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
from defs._yb54 import angle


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
                ticks=[2, 1, 1, 2, 0])


def lhex(hide_right=True, fs=30, scale=26):
    """L-shaped hexagon: top 9, right 4, inner 5, inner 6, bottom 4, left 10 (perimeter 38)."""
    labs = [9, "? cm" if hide_right else 4, 5, 6, 4, 10]
    return poly([(0, 0), (9, 0), (9, 4), (4, 4), (4, 10), (0, 10)], labs, scale=scale, fs=fs, right=True)


def lhex2(fs=30, scale=26):
    """L-shaped hexagon: top 8, right ? (3), inner 5, inner 6, bottom 3, left 9 (perimeter 34)."""
    return poly([(0, 0), (8, 0), (8, 3), (3, 3), (3, 9), (0, 9)], [8, "? cm", 5, 6, 3, 9], scale=scale, fs=fs, right=True)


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
    Wm(big("1 m = {B} cm"), "100", "1 m = ___ cm", "Length", "last week"),
    Wm(wq("Is this a right angle?", angle(90, rot=20, L=120, arc=False, right_mark=False)) + choices(["Yes", "No"]), "Yes",
       "Is this a right angle? Check with a right angle checker.", "Angles", "last month"),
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
        dict(q="Circle what perimeter means." + choices(["the distance around", "the space inside"]),
             a="the distance around", slide="Perimeter is: the distance around, or the space inside?"),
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
        dict(stars=2, prompt="Laith says: “This shape is regular. All its sides are equal.” True or false? Explain why.", svg=rhombus(side=5),
             work=TF + fr("because") + lines(1), a="False. The sides are equal, but the angles are not equal."),
        dict(stars=3, prompt="The perimeter is 34 cm. Find the missing side.", svg=lhex2(), work=fr("Missing side = {B} cm"),
             a="34 − (8 + 5 + 6 + 3 + 9) = 34 − 31 = 3 cm", **MS),
        dict(stars=3, prompt="A garden is a regular pentagon. Each side is 6 m. Amir has 40 m of fence. How much fence is left?",
             work=fr("Perimeter = {B} m") + fr("Left = {B} m"), a="6 × 5 = 30 m; 40 − 30 = 10 m", **MS),
    ],
    exit=[
        dict(prompt="Find the perimeter of the triangle.", svg=tri(6, 8, scale=22), work=P(), a="6 + 8 + 8 = 22 cm"),
        dict(prompt="A rectangle has a perimeter of 26 cm. The length is 8 cm. Find the width.", work=fr("Width = {B} cm"),
             a="8 + 8 = 16; 26 − 16 = 10; 10 ÷ 2 = 5 cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of polygons. We add every side once. We find a missing side."
finish_warm(L, WARM4, "Use arrays for 6 × 8; a meter stick for 1 m = 100 cm; a square corner of paper to test the angle; base 10 blocks for 356 + 248.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 9 · Perimeter of polygons"
L["guide_url"] = "https://drive.google.com/file/d/1SdWAySCqdzGjrBJ9uYtPj2h_NI55k-ul/view"
L["guide"] = guide(
    one="The perimeter of any polygon is the distance all the way around: “I add every side once.” Regular means all sides AND all angles are equal. A known perimeter gives a missing side.",
    dnm="add every side once, from a start dot, going around. Regular needs equal sides AND equal angles (a rhombus is not regular).",
    model="A labeled-side diagram: dot a start, check off each side as you add it; equal-side marks pair equal sides; perimeter take away the known sides for a missing side.",
    avoid="A length × width formula; counting squares inside (that is area); thinking unlabeled sides are equal when the shape is not regular.",
    strands=["multiplication (fluency)", "length (last week)", "angles (last month)", "addition (last term)"],
    checks=["6 + 7 + 4 = 17.", "40 − 37 = 3.", "Perimeter is the distance all the way around."],
    gate="if students cannot add a string of 3 or 4 lengths, stop and practice adding in pairs first (instructional assistant pre-teach). Every perimeter here is an addition.",
    vocab=[("perimeter", "the distance all the way around a shape"), ("regular polygon", "all sides equal and all angles equal"),
           ("irregular polygon", "not all sides or not all angles are equal")],
    words=["“Show me the perimeter: trace all the way around.”", "“Is it regular? Are the sides AND the angles equal?”",
           "“Which sides are equal? How do the marks help?”", "“The perimeter is known. What is left when we take away the sides we know?”"],
    routine="Read it, dot a start, check off each side as you add it, say the total with the unit, check you went all the way around.",
    route=["Regular or irregular: sides AND angles must be equal (rhombus is not regular).", "Trapezoid: dot a start, add each side once: 29 cm.",
           "Equal marks or a regular shape: count the equal sides (6 sides of 5 cm).", "Missing side: perimeter take away the known sides.",
           "Rectangle: 2 lengths, take away, halve for the width."],
    ido_watch=["<b>Misses or double counts a side:</b> “Dot a start. Check off each side as you add it.”",
               "<b>“Equal sides means regular”:</b> “Are the angles equal too? A rhombus is not regular.”"],
    talk="Partner A reads each side aloud, partner B checks it and keeps the total. Swap for the next shape.",
    wedo_watch=["<b>Adds only the labeled sides:</b> “How many sides does the shape have? Count them.”",
                "<b>Adds the known sides to the perimeter:</b> “The perimeter is the whole. Take away the parts you know.”"],
    stuck="Give a shape with whole-number sides to trace with a finger; say each side; keep a running total on show.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Rulers and shape cards on the tables.",
    skip="Protect: add all the sides of regular and irregular shapes. Leave the ★★★ missing-side and fence problems until adding is secure.",
    exits=["22 cm: adds all 3 sides of a triangle.", "5 cm: uses a known perimeter to find a missing side (26 − 16 = 10, 10 ÷ 2)."],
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

_NOTES = {
    "prereq": [
        N("In this problem we add 3 numbers.", "Add in an easy order: 6 + 4 = 10, 10 + 7 = 17.", ["Find 2 that make a ten.", "6 + 4 = 10.", "10 + 7 = 17."],
          "Frame: “___ + ___ = ___.”", "Use base 10 rods.", "Writing 13 (adds only 2). Response: “3 numbers: add all 3.”",
          tools=[NL(0, 20, [[0, 6, "+6"], [6, 10, "+4"], [10, 17, "+7"]])]),
        N("In this problem we find a difference.", "40 and 37 are close: count on from 37 to 40.", ["Start at 37.", "Count on: 38, 39, 40.", "3."],
          "Frame: “The difference is ___.”", "Use a number line from 35 to 40.", "Writing 77 (adds). Response: “Difference: how far apart?”",
          tools=[NL(35, 40, [[37, 40, "+3"]])]),
        N("In this problem we say what perimeter means.", "Perimeter is the edge, all the way around, not the space inside.", ["Trace the edge of a book.", "Say “around”.", "Circle."],
          "Point to the edge and say “perimeter”.", "Trace a book's edge with a finger.", "Circling “space inside” (area). Response: “Perimeter is the edge.”",
          stuck="Gate: if adding 3 numbers is not secure, run the instructional assistant pre-teach first.", tools=[RU]),
    ],
    "ido": [
        N("In this problem we find the regular polygon.", "Regular needs equal sides AND equal angles. The rhombus has equal sides, but 2 thin and 2 wide angles.",
          ["Look at the side marks.", "Look at the angles.", "Both equal? Regular.", "Circle B."],
          "Frame: “It is regular because the sides and the angles are equal.”", "Hold a square and a rhombus card; put the corners on top of each other.",
          "Circling A (equal sides only). Response: “Are the angles equal too?”", say="“Sides equal? Angles equal? Both: regular.”",
          student="“B is regular. A is not: the angles are not equal.”", tools=[S2("rhombus", "square", "kite", show=["sides", "angles"])]),
        N("In this problem we add all the sides.", "Perimeter is the distance around, so every side is added once.",
          ["Dot a start at the top.", "Go around: 3, 10, 6, 10.", "Check off each side.", "10 + 10 = 20. 20 + 3 + 6 = 29 cm."],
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
          "Frame: “It has ___ sides. The perimeter is ___ cm.”", "Check off each side on the picture as you add it.",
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
          "Frame: “The perimeter is ___ cm.”", "Check off each side.", "Writing 12 (5 + 7). Response: “3 sides, 3 numbers.”",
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
          ["Ones: 7 + 8 = 15. Write 5, exchange 10 ones for 1 ten.", "Tens: 4 + 2 + 1 = 7. 75.", "75 + 75 = 150 cm."],
          "Frame: “Half way around is ___. All the way is ___.”", "Use base 10 blocks for 47 + 28.", "Writing 615 (no carry). Response: “15 ones: 1 ten and 5 ones.”",
          tell="“Line up tens and ones. Then double.”", tools=[COL(47, 28), COL(75, 75)]),
        N("In this problem we check what Laith says.", "Regular needs equal sides AND equal angles. The rhombus angles are not equal.",
          ["Check the sides: equal.", "Check the angles: 2 thin, 2 wide.", "False.", "Write why."],
          "Frame: “It is false because the angles are not equal.”", "Compare the rhombus with a square card.", "Circling True. Response: “Look at the corners.”",
          tell="“Check sides AND angles. Then write why.”", tools=[S2("rhombus", "square", show=["angles"])]),
        N("In this problem we find a missing side.", "Perimeter take away the sides we know gives the missing side.",
          ["Add the known sides: 8 + 5 + 6 + 3 + 9 = 31.", "34 − 31 = 3 cm.", "Check: 3 + 6 = 9 (the left side)."],
          "Frame: “The missing side is ___ cm.”", "Part-whole bar: 34, then 31 and ?.", "Writing 65 (34 + 31). Response: “Whole take away part.”",
          tell="“Add what you know. Take it away from the perimeter.”", reveals="Reverses perimeter. Skip if overloaded.", tools=[PW(34, [31, "?"])]),
        N("In this problem we find fence that is left.", "2 steps: perimeter of the garden, then 40 take away the perimeter.",
          ["Perimeter: 6 × 5 = 30 m.", "Left: 40 − 30 = 10 m.", "Use the grid."],
          "Pre-teach “fence” (goes around a garden). Frame: “Step 1 ___. Step 2 ___.”", "Draw a pentagon on the grid; label each side 6 m.",
          "Writing 30 m (stops after step 1). Response: “How much is left?”", tell="“Step 1: perimeter. Step 2: take away.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[PW(40, [30, "?"])]),
    ],
    "exit": [
        N("In this problem we find the perimeter of a triangle.", "22 cm.", ["Add all 3 sides."], "Read the question aloud.", "Read aloud.",
          "Writing 14 (6 + 8). Note it; do not correct now.", reveals="Adds every side once.", tools=[S2("isosceles triangle")]),
        N("In this problem we find the width.", "5 cm.", ["8 + 8 = 16.", "26 − 16 = 10.", "10 ÷ 2 = 5."], "Read the question aloud.", "Read aloud.",
          "Writing 18 (26 − 8). Note it for tomorrow.", reveals="Uses a known perimeter to find a missing side.", tools=[PW(26, [8, 8, "?", "?"])]),
    ],
}

# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
EX = "Exit ticket: support only after the student tries alone."
STRAW = "Make the shape with straws cut to length; lay them end to end in a line and measure the line."
TICK = ["Put a dot at a start corner.", "Tick each side as you add it.", "Stop when you are back at the dot."]
_SUP = {
    "prereq": [
        S(["Make 6, 7 and 4 with cubes.", "Put 6 and 4 together: 10.", "Add 7: 17."], ["Draw a number line.", "Jump 6, then 4, then 7."], "“Find a pair that makes 10 first.”", "Use a ten frame for 6 + 4.",
          [NL(0, 20, [[0, 6, "+6"], [6, 10, "+4"], [10, 17, "+7"]])]),
        S(["Make 37 with cubes.", "Add cubes until you have 40: 3."], ["Draw a number line from 35 to 40.", "Jump from 37 to 40."], "“Count on from 37 to 40.”", "Count on with fingers.", [NL(35, 40, [[37, 40, "+3"]])]),
        S(["Run a finger all the way around a book's edge.", "Put a string around the edge. That is the perimeter."], ["Draw a shape.", "Trace its edge in red."], "“Perimeter is the edge, all the way around.”",
          "Walk around the edge of a rug.", [RU]),
    ],
    "ido": [
        S(["Hold a square card on a rhombus card.", "Sides match, corners do not."], ["Mark equal sides with tick marks.", "Draw a square corner in each angle that fits."], "“Regular: equal sides AND equal angles.”",
          "Use a paper square corner to test each angle.", [S2("rhombus", "square", "kite", show=["sides", "angles"])]),
        S([STRAW, "Count: 3 + 10 + 6 + 10 = 29 cm."], TICK, "“Add every side once: 29 cm.”", "Add the 3 and the 6 first: 3 + 6 = 9.", [S2("trapezoid"), NL(0, 30, [[0, 20, "+20"], [20, 23, "+3"], [23, 29, "+6"]])]),
        S(["Take a 38 cm string.", "Lay the 5 known sides along it: 34 cm.", "The rest is 4 cm."], ["Draw a bar of 38.", "Write 34 and ? under it."], "“The perimeter is the whole. Take away the parts you know.”",
          "Add the known sides in pairs first.", [PW(38, [34, "?"])]),
    ],
    "wedo": [
        S([STRAW, "Count: 6 + 6 + 4 + 8 + 4 = 28 cm."], TICK, "“5 sides: add 5 numbers.”", "Pair the equal sides: 6 + 6, 4 + 4.", [S2("pentagon")]),
        S(["Make the hexagon with 6 straws of 5 cm.", "Lay them in a line: 30 cm."], ["Write 5 on every side.", "Count in 5s 6 times."], "“Regular: all 6 sides are 5 cm. 6 × 5 = 30.”", "Count in 5s on fingers.",
          [S2("hexagon"), {"k": "barmodel", "mode": "equal", "groups": 6, "each": 5, "total": "?", "answer": 30, "unit": "cm"}]),
        S(["Take a 30 cm string.", "Mark 9 cm twice: 18 cm.", "Fold the rest (12 cm) in half: 6 cm."], ["Draw the rectangle.", "Write 9 on both long sides.", "Share what is left between the 2 short sides."],
          "“2 lengths and 2 widths make the perimeter.”", "Check: 9 + 6 + 9 + 6 = 30.", [PW(30, [9, 9, "?", "?"])]),
    ],
    "youdo": [
        S([STRAW, "Count: 7 + 7 + 5 = 19 cm."], TICK, "“3 sides: add 3 numbers.”", "Add 7 + 7 first.", [S2("isosceles triangle")]),
        S(["Make the pentagon with 5 straws of 9 cm.", "Count in 9s: 45."], ["Write 9 on every side.", "Add 9 five times."], "“Regular: 5 sides of 9 cm.”", "Do 5 × 10 = 50, then take 5.",
          [S2("pentagon"), {"k": "multchart", "col": 9, "hit": [5, 9]}]),
        S(["Put a paper square corner on each angle.", "The rhombus angles do not fit: irregular."], ["Draw a square corner in each angle that fits."], "“Irregular: not all sides or not all angles are equal.”",
          "Check the angles one shape at a time.", [S2("equilateral triangle", "rhombus", "square", show=["sides", "angles"])]),
        S(["Color equal sides the same color.", "Write 12 on the bottom and 4 on the other point side.", "Add all 5 sides: 39 cm."], TICK, "“Same mark, same length.”", "Add 12 + 12 first.", [RU]),
        S(["Make 47 and 28 with base 10 blocks.", "Put them together: 75.", "Do it twice: 150."], ["Draw the rectangle.", "Write 47, 28, 47, 28 on the sides."], "“Length + width is half way around. Double it.”",
          "Add 47 + 28 with a number line first.", [COL(47, 28), COL(75, 75)]),
        S(["Lay a square card on the rhombus card.", "The sides match. The corners do not."], ["Draw both shapes.", "Mark the angles: square corners only on the square."], "“Equal sides is not enough. Check the angles.”",
          "Compare 1 corner at a time.", [S2("rhombus", "square", show=["angles"])]),
        S(["Take a 34 cm string.", "Lay the 5 known sides along it: 31 cm.", "The rest is 3 cm."], ["Draw a bar of 34.", "Write 31 and ? under it."], "“Perimeter take away the sides you know.”",
          "Add the known sides in pairs first.", [PW(34, [31, "?"])]),
        S(["Make a pentagon with 5 straws of 6 cm (1 cm for 1 m).", "Lay them in a line: 30.", "40 − 30 = 10."], ["Draw a bar of 40.", "Write 30 and ? under it."], "“Step 1: the perimeter. Step 2: what is left.”",
          "Count in 6s 5 times.", [PW(40, [30, "?"])]),
    ],
    "exit": [
        S([STRAW, "Count: 8 + 8 + 6 = 22 cm."], TICK, "“Add every side once.”", EX, [S2("isosceles triangle")]),
        S(["Take a 26 cm string.", "Mark 8 cm twice: 16 cm.", "Fold the rest (10 cm) in half: 5 cm."], ["Draw the rectangle.", "Write 8 on both long sides."], "“2 lengths, 2 widths.”", EX, [PW(26, [8, 8, "?", "?"])]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 6 × 8.", "Think 5 × 8 = 40.", "Add 1 more 8: 48."], point="6 × 8 is 6 groups of 8: 5 eights and 1 more eight.",
       ell="Frame: “6 × 8 = ___.”", tier2="Give a multiplication chart.", watch="Writing 14 (6 + 8). Response: “6 groups of 8.”",
       tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
       support=S(["Make 6 rows of 8 counters.", "Count 5 rows: 40. Add 1 row: 48."], ["Draw 6 rows of 8 dots.", "Ring 5 rows, then 1 row."], "“5 × 8 = 40. 1 more 8 is 48.”", "Count in 8s on the chart.",
                 [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}])),
    gd(intro="In this box we change meters to centimeters.", steps=["Look at a meter stick.", "Count the centimeters: 100.", "Write 100."], point="1 meter is 100 centimeters.",
       ell="Frame: “1 m = 100 cm.”", tier2="Give a meter stick.", watch="Writing 10 or 1,000. Response: “Count in 10s along the meter stick.”",
       tools=[{"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
       support=S(["Lay 10 rulers of 10 cm end to end.", "They make 1 meter: 100 cm."], ["Draw a long bar for 1 m.", "Mark 10 parts of 10 cm."], "“1 m = 100 cm.”", "Walk 1 meter with a meter stick.",
                 [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}])),
    gd(intro="In this box we check a right angle.", steps=["Fold a paper corner: a right angle checker.", "Put it on the angle.", "It fits: Yes."],
       point="A right angle is a quarter turn. Turned, it is still a right angle.", ell="Frame: “It is a right angle.”", tier2="Give a paper right angle checker.",
       watch="Saying No because it is turned. Response: “Turn the checker. Does it fit?”", tools=[{"k": "angle", "deg": 90, "hideDeg": True}],
       support=S(["Fold a paper corner.", "Turn it to fit the angle."], ["Draw the small square in the corner."], "“A turned right angle is still a right angle.”", "Turn the paper so one line is flat.",
                 [{"k": "angle", "deg": 90, "hideDeg": True}])),
    gd(intro="In this box we add.", steps=["Write 356 + 248 in columns.", "Ones: 6 + 8 = 14. Write 4, exchange 1 ten.", "Tens: 5 + 4 + 1 = 10. Write 0, exchange 1 hundred.", "Hundreds: 3 + 2 + 1 = 6: 604."],
       point="We exchange 10 ones for 1 ten and 10 tens for 1 hundred.", ell="Frame: “356 + 248 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 5,914 (no exchange). Response: “14 ones is 1 ten and 4 ones.”", tools=[COL(356, 248)],
       support=S(["Make 356 and 248 with base 10 blocks.", "Exchange 10 ones for 1 ten, 10 tens for 1 hundred.", "Count: 604."], ["Draw a number line.", "Jump 200, 40, then 8 from 356."],
                 "“10 of a place make 1 of the next place.”", "Try 356 + 200 first.", [COL(356, 248)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [6]}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}],
        [{"k": "angle", "deg": 90, "hideDeg": True}, {"k": "geoboard", "size": 6}],
        [{"k": "base10", "a": 356, "b": 248, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 356, "b": 248}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 356}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 6, "+6"], [6, 10, "+4"], [10, 17, "+7"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 4, 7], "answer": 17}],
        [{"k": "numberline", "from": 35, "to": 40, "step": 1, "labels": "ends", "jumps": [[37, 40, "+3"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [37, "?"], "answer": 3}, {"k": "column", "op": "-", "a": 40, "b": 37, "mode": "steps"}],
        [{"k": "perimeter", "sides": [5, 3, 5, 3], "show": "both", "units": "cm"}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, {"k": "ruler", "length": 15, "unit": "cm"}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["rhombus", "square", "kite"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 9, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["trapezoid"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}, {"k": "ruler", "unit": "cm", "length": 15}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 38, "parts": [34, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "ends", "jumps": [[0, 34, "+34"], [34, 38, "+4"]], "label": "cm"}, {"k": "column", "op": "-", "a": 38, "b": 34, "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 8, 8], "answer": 28}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 5, "total": "?", "answer": 30, "unit": "cm"}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "angles"]}],
        [{"k": "perimeter", "sides": [9, 9, 6, 6], "show": "perimeter", "unknown": 2}, {"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [9, 9, "?", "?"], "unit": "cm"}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "array", "rows": 5, "cols": 9, "showTotal": True}],
        [{"k": "shapes2d", "shapes": ["equilateral triangle", "rhombus", "square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [4, 0], [2, 3]], [[7, 0], [9, 2], [7, 4], [5, 2]]], "show": ["sides", "angles"]}],
        [{"k": "perimeter", "sides": [12, 4, 4, 12, 7], "show": "perimeter", "units": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 4, 4, 12, 7], "unit": "cm", "answer": 39}, {"k": "numberline", "from": 0, "to": 40, "step": 1, "labels": "ends", "jumps": [[0, 12, "+12"], [12, 16, "+4"], [16, 20, "+4"], [20, 32, "+12"], [32, 39, "+7"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [47, 28], "answer": 75}, {"k": "column", "op": "+", "a": 47, "b": 28}, {"k": "base10", "a": 47, "b": 28, "op": "+", "cols": ["T", "O"]}],
        [{"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["angles"]}, {"k": "geoboard", "size": 9, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 34, "parts": [31, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "ends", "jumps": [[0, 31, "+31"], [31, 34, "+3"]], "label": "cm"}, {"k": "column", "op": "-", "a": 34, "b": 31, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [30, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "ends", "jumps": [[0, 30, "+30"], [30, 40, "+10"]], "label": "cm"}, {"k": "column", "op": "-", "a": 40, "b": 30, "mode": "steps"}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}],
        [{"k": "perimeter", "sides": [8, 8, 5, 5], "show": "perimeter", "unknown": 2}, {"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [8, 8, "?", "?"], "unit": "cm"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}),
        ({"k": "angle", "deg": 90, "hideDeg": True}, {"k": "geoboard", "size": 6}),
        ({"k": "base10", "a": 356, "b": 248, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 356, "b": 248}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 6, "+6"], [6, 10, "+4"], [10, 17, "+7"]]}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 6, "+6"], [6, 10, "+4"], [10, 17, "+7"]]}),
        ({"k": "numberline", "from": 35, "to": 40, "step": 1, "labels": "ends", "jumps": [[37, 40, "+3"]]}, {"k": "numberline", "from": 35, "to": 40, "step": 1, "labels": "ends", "jumps": [[37, 40, "+3"]]}),
        ({"k": "ruler", "unit": "cm", "length": 15}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "shapes2d", "shapes": ["rhombus", "square", "kite"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rhombus", "square", "kite"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["trapezoid"], "show": ["sides"]}),
        ({"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "ends", "jumps": [[0, 34, "+34"], [34, 38, "+4"]], "label": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 38, "parts": [34, "?"], "unit": "cm"}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [9, 9, "?", "?"], "unit": "cm"}, {"k": "perimeter", "sides": [9, 9, 6, 6], "show": "perimeter", "unknown": 2}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["equilateral triangle", "rhombus", "square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [4, 0], [2, 3]], [[7, 0], [9, 2], [7, 4], [5, 2]]], "show": ["sides", "angles"]}),
        ({"k": "ruler", "unit": "cm", "length": 15}, {"k": "perimeter", "sides": [12, 4, 4, 12, 7], "show": "perimeter", "units": "cm"}),
        ({"k": "base10", "a": 47, "b": 28, "op": "+", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [47, 28], "answer": 75}),
        ({"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["angles"]}, {"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["angles"]}),
        ({"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "ends", "jumps": [[0, 31, "+31"], [31, 34, "+3"]], "label": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 34, "parts": [31, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [30, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [30, "?"], "unit": "cm"}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 4]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [8, 8, "?", "?"], "unit": "cm"}, {"k": "perimeter", "sides": [8, 8, 5, 5], "show": "perimeter", "unknown": 2}),
    ],
})
