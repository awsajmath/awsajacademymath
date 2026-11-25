"""Grade 5 · Area of any triangle.
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 5 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Any triangle is half of a rectangle with the same base and the same
perpendicular height, so its area is base × height ÷ 2. The height is the dashed line at a right angle to the base
(it can be inside or outside the triangle); slanted sides are not used. Written as “÷ 2” (no slash fractions).
CCSS 3.MD.C.7. Test formats: 3-option multiple choice, true or false, "Explain". Pictures are our own: triangles with a
labeled base and a dashed perpendicular height with its right-angle mark. Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows, TF,
                        lines, yes_no, finish, tri, sf, grid_shape)

GR = lambda c=10, r=7: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
SQ = lambda u="cm": fr("Area = {B} square&nbsp;" + u)
CALC = big("{B} × {B} ÷ 2 = {B}")


def T(b, h, apex, bl, hl, side=None, unit=28, fill="o"):
    """a triangle with base b (bottom) and its top at x = apex, height h; dashed height from the top to the base."""
    sides = {1: side} if side else None
    return tri([(0, h), (b, h), (apex, 0)], base=bl, height=hl, foot=(apex, h), top=(apex, 0), sides=sides, unit=unit, fill=fill, fs=30)


WARM4 = [
    calc("8 × 12 =", "96", "Multiplication", "fluency"),
    Wm(big("6 × 5 ÷ 2 = {B}"), "15", "Right-angled triangle: 6 × 5 ÷ 2 = ___", "Area", "last week"),
    calc("6.2 − 2.5 =", "3.7", "Decimals", "last month"),
    Wm(big(sf(3, 4) + " of 20 = {B}"), "15", "3 quarters of 20 = ___", "Fractions", "last term"),
]

L = dict(
    id="G5_Area_of_any_triangle", warm_h=30, check_h=46,
    tools=["grid", "array", "multchart"],
    grade="Grade 5",
    title="Area of any triangle",
    ican="I can find the area of any triangle: base × height ÷ 2.",
    ccss="3.MD.C.7",
    wrm="WRM Year 6 · Spring Block 5 · Step 5",
    prereq=[
        dict(q=wq("Find the area.", tri([(0, 3), (4, 3), (0, 0)], base="4 cm", sides={2: "3 cm"}, unit=34, fs=30), "{B} square&nbsp;cm"), a="6",
             slide="Area of a right-angled triangle: base 4 cm, height 3 cm"),
        dict(q='<p class="big">9 × 4 ÷ 2 =</p>', calc=True, a="18", slide="9 × 4 ÷ 2 = ___"),
        dict(q=big("Half of 42 = {B}"), a="21", slide="Half of 42 = ___"),
    ],
    intro=dict(
        vocab=[("base", "the side the triangle sits on"), ("perpendicular height", "the straight-up distance from the base to the top, at a right angle"),
               ("formula", "a rule for working something out")],
        svg=T(8, 5, 3, "8 cm", "5 cm", unit=40),
        rule="Any triangle is half of a rectangle. Area = base × perpendicular height ÷ 2. Do not use the slanted sides.",
        stem="The base is ___ cm. The height is ___ cm. ___ × ___ ÷ 2 = ___ square cm.",
    ),
    ido=[
        dict(prompt="Find the area of the triangle.", svg=T(6, 3, 2, "6 cm", "3 cm", unit=36), work=CALC + SQ(), a="6 × 3 ÷ 2 = 9 square cm",
             notes="The dashed line is the height: it meets the base at a right angle. The rectangle around it is 6 × 3 = 18; the triangle is half: 9."),
        dict(prompt="Tiny says: “The area is 7 × 6 ÷ 2 = 21 square cm.” Is Tiny right? Explain.", svg=T(7, 4, 5, "7 cm", "4 cm", side="6 cm", unit=32),
             work=yes_no() + fr("The area is {B} square&nbsp;cm."), a="No. 6 cm is a slanted side. The height is 4 cm: 7 × 4 ÷ 2 = 14 square cm.",
             notes="Find the right-angle mark: the height is 4 cm. 6 cm is slanted, so it is not the height."),
        dict(prompt="Write the base and the height. Find the area.", svg=T(6, 4, 1, "6 cm", "4 cm", side="7 cm", unit=32, fill="g"),
             work=frs("base = {B} cm", "height = {B} cm") + SQ(), a="base 6 cm, height 4 cm, area 12 square cm",
             notes="The base and the height meet at the right-angle mark. 7 cm is not used. 6 × 4 ÷ 2 = 12."),
    ],
    wedo=[
        dict(prompt="Find the area of the triangle.", svg=T(8, 5, 5, "8 cm", "5 cm", unit=30, fill="p"), work=CALC + SQ(), a="8 × 5 ÷ 2 = 20 square cm",
             notes="Rectangle 8 × 5 = 40. Half: 20."),
        dict(prompt="Find the area of the triangle.", svg=T(10, 6, 4, "10 m", "6 m", unit=24, fill="y"), work=CALC + SQ("m"), a="10 × 6 ÷ 2 = 30 square m",
             notes="60 ÷ 2 = 30 square m."),
        dict(wide=True, prompt="A triangle has a base of 9 cm, a height of 4 cm and a slanted side of 5 cm. Which calculation finds the area? Circle one.",
             work=mc(["9 × 4 ÷ 2", "9 × 5 ÷ 2", "9 × 4"]), a="a) 9 × 4 ÷ 2 = 18 square cm", notes="Base and height, then halve. c) forgets to halve."),
        dict(wide=True, work=True, prompt="A triangle has an area of 12 square cm. The base is 8 cm. Find the height.",
             a="The rectangle is 24 square cm. 8 × ___ = 24, so the height is 3 cm.", notes="Double the area to get the rectangle: 24. 24 ÷ 8 = 3."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area of the triangle.", svg=T(6, 4, 3, "6 cm", "4 cm", unit=32), work=CALC + SQ(), a="6 × 4 ÷ 2 = 12 square cm"),
        dict(stars=1, prompt="Find the area of the triangle.", svg=T(10, 3, 7, "10 cm", "3 cm", unit=26, fill="g"), work=CALC + SQ(), a="10 × 3 ÷ 2 = 15 square cm"),
        dict(stars=1, prompt="Write the base and the height.", svg=T(8, 3, 2, "8 cm", "3 cm", side="5 cm", unit=30, fill="b"),
             work=frs("base = {B} cm", "height = {B} cm"), a="base 8 cm, height 3 cm"),
        dict(stars=2, prompt="Find the area of the triangle.", svg=T(12, 5, 4, "12 cm", "5 cm", side="7 cm", unit=22, fill="p"), work=CALC + SQ(), a="12 × 5 ÷ 2 = 30 square cm"),
        dict(stars=2, prompt="Find the area of the triangle.", svg=T(9, 8, 6, "9 m", "8 m", unit=20, fill="v"), work=CALC + SQ("m"), a="9 × 8 ÷ 2 = 36 square m"),
        dict(stars=2, wide=True, prompt="A triangle has a base of 6 cm and a height of 4 cm. Circle True or False.",
             work=tf_rows("The area is 24 square cm.", "The area is 12 square cm."), a="False · True"),
        dict(stars=3, wide=True, work=True, prompt="A triangle has an area of 24 square cm. The base is 12 cm. Find the height.",
             a="The rectangle is 48 square cm. 12 × 4 = 48, so the height is 4 cm."),
        dict(stars=3, prompt="The height can be outside the triangle. Find the area.",
             svg=tri([(0, 6), (4, 6), (7, 0)], base="4 cm", height="6 cm", foot=(7, 6), top=(7, 0), extra=[((4, 6), (7, 6))], unit=26, fill="y", fs=30),
             work=CALC + SQ(), a="4 × 6 ÷ 2 = 12 square cm"),
    ],
    exit=[
        dict(wide=True, prompt="Find the area of the triangle.", svg=T(8, 6, 3, "8 cm", "6 cm", side="7 cm", unit=22, fill="o"), work=CALC + SQ(), a="8 × 6 ÷ 2 = 24 square cm"),
        dict(wide=True, prompt="A triangle has a base of 5 cm and a height of 4 cm. Find the area.", work=SQ(), a="5 × 4 ÷ 2 = 10 square cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the area of any triangle. We multiply the base by the height and halve it."
finish_warm(L, WARM4, "Multiplication chart for box 1; squared paper for box 2; place value counters for box 3; 20 counters in 4 groups for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 5 · Area of any triangle"
L["guide_url"] = "https://drive.google.com/file/d/1PpNfdtIiCzjgz76kD9mg6wgfgxeUD8iv/view"
L["guide"] = guide(
    one="Any triangle is half of a rectangle with the same base and perpendicular height, so area = base × height ÷ 2: “The base is 8 cm. The height is 5 cm. 8 × 5 ÷ 2 = 20 square cm.”",
    dnm="the height is the dashed line at a right angle to the base, not a slanted side. Always ÷ 2.",
    model="A triangle with a dashed perpendicular height and a right-angle mark; the rectangle around it drawn lightly.",
    avoid="Using the slanted side. Parallelograms and compound shapes (later).",
    strands=["multiplication (fluency)", "area (last week)", "decimals (last month)", "fractions (last term)"],
    checks=["Right-angled triangle: 6 square cm.", "9 × 4 ÷ 2 = 18.", "Half of 42 is 21."],
    gate="if students cannot halve a rectangle to find a right-angled triangle, stop: re-teach yesterday's paper-cutting first.",
    vocab=[("base", "the side the triangle sits on"), ("perpendicular height", "the straight-up distance from the base to the top, at a right angle"), ("formula", "a rule for working something out")],
    words=["“Find the right-angle mark.”", "“Which line goes straight up from the base?”", "“Do we use the slanted side?”", "“Base times height. Now halve.”"],
    routine="Find the right-angle mark → base and height → multiply → ÷ 2 → square units.",
    route=["Draw the rectangle around a triangle: the triangle is half.", "Base 6, height 3: 9.", "Tiny uses the slanted side: wrong.",
           "Name the base and the height first.", "Work backwards: area to height.", "Height outside the triangle (★★★)."],
    ido_watch=["<b>Uses a slanted side:</b> “Is it at a right angle to the base?”", "<b>Forgets ÷ 2:</b> “Triangle or rectangle?”"],
    talk="Partner A traces the base; partner B traces the height and says the calculation. Swap.",
    wedo_watch=["<b>Chooses 9 × 5:</b> “Where is the right-angle mark?”", "<b>Halves the area to find the height:</b> “Double it: the rectangle.”"],
    stuck="Draw the rectangle around the triangle; find its area; halve it.",
    indep="Check every student's first ★ problem within 2 minutes. Squared paper and multiplication charts on desks.",
    skip="Protect: base × height ÷ 2 with the right height. Leave the missing height and outside height (★★★) until the rule is secure.",
    exits=["8 by 6 (slanted 7): 24 square cm: ignores the slanted side.", "Base 5, height 4: 10 square cm with no picture."],
    show="Show Tiny's 7 × 6 ÷ 2. “Which line is the height? How do you know?”",
    stems="“The base is ___ cm. The height is ___ cm.” “___ × ___ ÷ 2 = ___ square cm.” “I do not use the slanted side.”",
    support="Paper triangles to cut and rearrange, set square or paper right angle, multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: base, perpendicular height, formula.",
                      point="Cut a triangle on its height and the 2 pieces fill half of a rectangle with the same base and height: so any triangle is base × height ÷ 2.",
                      ell="Trace the base: “base”. Trace the dashed line: “height”. Show the square mark: “perpendicular”. Students echo.",
                      student="“The base is 8 cm. The height is 5 cm. 8 × 5 ÷ 2 = 20 square cm.” Choral, partner, alone.",
                      tier2="Cut a paper triangle on its height; fit the pieces inside a paper rectangle.",
                      watch="Students who use the slanted side. Response: “Find the right-angle mark.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a right-angled triangle.", "4 × 3 ÷ 2 = 6.", ["4 × 3 = 12.", "Half: 6."], "Frame: “4 × 3 ÷ 2 = 6.”", "Draw the rectangle.",
          "Writing 12. Response: “Halve it.”", tools=[AR(3, 4)]),
        N("In this problem we multiply and halve.", "9 × 4 = 36; half: 18.", ["9 × 4 = 36.", "36 ÷ 2 = 18."], "Frame: “36 ÷ 2 = 18.”", "Multiplication chart.",
          "Writing 36. Response: “÷ 2 too.”", tools=[AR(4, 9)]),
        N("In this problem we halve.", "Half of 42: 20 + 1 = 21.", ["Half of 40 = 20.", "Half of 2 = 1.", "21."], "Frame: “Half of 42 is 21.”", "Base 10.",
          "Writing 84. Response: “Half is smaller.”", stuck="Gate: if halving a rectangle is not secure, re-teach yesterday first.", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "total": 42}]),
    ],
    "ido": [
        N("In this problem we use the formula.", "The triangle fills half of the 6 by 3 rectangle around it, so 6 × 3 ÷ 2 = 9.",
          ["Find the right-angle mark.", "Base 6, height 3.", "6 × 3 = 18.", "18 ÷ 2 = 9."], "Point: “base”, “height”. Echo.", "Draw the rectangle around it.",
          "Writing 18. Response: “Triangle or rectangle?”", say="“Which line goes straight up from the base?”", student="“The height is 3 cm.”", tools=[GR(8, 5)]),
        N("In this problem we check Tiny.", "The height must meet the base at a right angle. 6 cm is slanted, so use 4: 7 × 4 ÷ 2 = 14.",
          ["Find the right-angle mark: 4 cm.", "6 cm is slanted.", "7 × 4 ÷ 2 = 14.", "No."], "Frame: “No, because ___.”", "A paper right angle on the dashed line.",
          "Agreeing with Tiny. Response: “Is 6 cm at a right angle to the base?”", reveals="Chooses the perpendicular height.", tools=[AR(4, 7)]),
        N("In this problem we name the base and the height.", "Base 6 and height 4 meet at the right angle; 7 is slanted. 6 × 4 ÷ 2 = 12.",
          ["Base: 6.", "Height: 4.", "12."], "Frame: “The base is 6. The height is 4.”", "Highlight the 2 lines.", "Writing 7. Response: “Is it straight up?”", tools=[AR(4, 6)]),
    ],
    "wedo": [
        N("In this problem we use the formula.", "8 × 5 ÷ 2 = 20.", ["8 × 5 = 40.", "Half: 20."], "Partner A: base and height; B: calculates.", "Rectangle around it.",
          "Writing 40. Response: “Halve it.”", tools=[AR(5, 8)]),
        N("In this problem the unit is m.", "10 × 6 ÷ 2 = 30 square m.", ["60 ÷ 2 = 30."], "Frame: “The area is 30 square m.”", "Rectangle around it.",
          "Writing square cm. Response: “Check the unit.”", tools=[AR(6, 10)]),
        N("In this problem we choose the calculation.", "Base 9 × height 4 ÷ 2; 5 cm is slanted.", ["Height: 4.", "Circle a)."], "Read the choices aloud.", "Sketch it.",
          "Choosing c). Response: “Did you halve?”", tools=[AR(4, 9)]),
        N("In this problem we work backwards.", "Double the area for the rectangle (24); 24 ÷ 8 = 3 cm.", ["12 × 2 = 24.", "8 × ___ = 24.", "3 cm."],
          "Frame: “The rectangle is 24 square cm.”", "Array of 24 in rows of 8.", "Writing 1.5 (12 ÷ 8). Response: “Double first.”", reveals="Reverses the formula.", tools=[AR(3, 8)]),
    ],
    "youdo": [
        N("In this problem we use the formula.", "6 × 4 ÷ 2 = 12.", ["6 × 4 = 24.", "Half: 12."], "Frame: “6 × 4 ÷ 2 = 12.”", "Rectangle around it.",
          "Writing 24. Response: “Halve it.”", tell="“Always ÷ 2.”", tools=[AR(4, 6)]),
        N("In this problem we use the formula.", "10 × 3 ÷ 2 = 15.", ["30 ÷ 2 = 15."], "Frame: “The area is 15 square cm.”", "Rectangle around it.",
          "Writing 30. Response: “Halve it.”", tell="“Find the dashed line.”", tools=[AR(3, 10)]),
        N("In this problem we name the base and the height.", "Base 8, height 3; 5 is slanted.", ["Base: 8.", "Height: 3."], "Frame: “The height is 3 cm.”",
          "Highlight the right-angle mark.", "Writing 5. Response: “Is it straight up?”", tell="“The height has a square mark.”", tools=[AR(3, 8)]),
        N("In this problem there is a slanted side.", "12 × 5 ÷ 2 = 30; 7 is not used.", ["12 × 5 = 60.", "Half: 30."], "Frame: “I do not use the slanted side.”",
          "Cover the 7 with a finger.", "12 × 7 ÷ 2. Response: “Which is at a right angle?”", tell="“Ignore the slanted side.”", tools=[AR(5, 12)]),
        N("In this problem the unit is m.", "9 × 8 ÷ 2 = 36.", ["72 ÷ 2 = 36."], "Frame: “The area is 36 square m.”", "Halve 72 as 70 and 2.",
          "Writing 72. Response: “Halve it.”", tell="“Check the unit.”", tools=[AR(8, 9)]),
        N("In this problem we decide true or false.", "24 is the rectangle; the triangle is 12.", ["6 × 4 = 24.", "Half: 12."], "Read each line aloud.",
          "Draw the rectangle.", "Marking 24 true. Response: “Rectangle or triangle?”", tell="“Did you halve?”", tools=[AR(4, 6)]),
        N("In this problem we work backwards.", "The rectangle is 48; 12 × 4 = 48, height 4 cm.", ["24 × 2 = 48.", "12 × ___ = 48.", "4 cm."],
          "Frame: “The rectangle is ___ square cm.”", "Array in rows of 12.", "Writing 2. Response: “Double first.”", tell="“Find the rectangle first.”",
          reveals="Reverses the formula. Skip if overloaded.", tools=[AR(4, 12)]),
        N("In this problem the height is outside.", "The height still meets the line of the base at a right angle: 4 × 6 ÷ 2 = 12.",
          ["Base: 4.", "Height: 6 (dashed, outside).", "4 × 6 ÷ 2 = 12."], "Frame: “The height is outside the triangle.”", "Extend the base with a ruler.",
          "Using 7 (4 + 3). Response: “The base is only the side of the triangle.”", tell="“The base is the side the triangle sits on.”",
          reveals="Height outside. Skip if overloaded.", tools=[GR(9, 7)]),
    ],
    "exit": [
        N("In this problem we use the formula alone.", "24 square cm.", ["8 × 6 ÷ 2."], "Read aloud.", "Read aloud; no prompting.", "Using 7. Note it.",
          reveals="Ignores the slanted side."),
        N("In this problem there is no picture.", "10 square cm.", ["5 × 4 ÷ 2."], "Read aloud.", "Read aloud.", "Writing 20. Note it for tomorrow.", reveals="Uses the formula from words."),
    ],
})
finish(L)
