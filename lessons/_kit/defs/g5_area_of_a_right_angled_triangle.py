"""Grade 5 · Area of a right-angled triangle.
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 4 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A right-angled triangle is half of a rectangle (cut along the diagonal), so
its area is base × height ÷ 2; the base and the height are the 2 sides that meet at the right angle, and the longest
side is not used. Written as “÷ 2” (no slash fractions). CCSS 3.MD.C.7 (area of rectangles by multiplying). Test
formats: 3-option multiple choice, "circle all", true or false. Pictures are our own: right triangles on squared
paper inside their rectangle, and labeled right triangles. Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows, TF,
                        lines, yes_no, finish, grid_shape, rect, tri, sf)

GR = lambda c=8, r=6: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
SQ = lambda u="cm": fr("Area = {B} square&nbsp;" + u)
CALC = big("{B} × {B} ÷ 2 = {B}")


def rtri(b, h, bl, hl, hyp=None, unit=30, fill="o"):
    """a right triangle: base b along the bottom, height h up the left side, the right angle bottom left."""
    sides = {2: hl}
    if hyp: sides[1] = hyp
    return tri([(0, h), (b, h), (0, 0)], base=bl, sides=sides, unit=unit, fill=fill, fs=30)


def ongrid(cols, rows, x, y, b, h, fill="o", rect_too=True):
    """a right triangle on squared paper, with its rectangle drawn in white behind it."""
    t = [(x, y + h), (x + b, y + h), (x, y)]
    polys = ([([(x, y), (x + b, y), (x + b, y + h), (x, y + h)], "#ffffff")] if rect_too else []) + [(t, fill)]
    return grid_shape(cols, rows, polys, cell=36)


WARM4 = [
    calc("11 × 6 =", "66", "Multiplication", "fluency"),
    Wm(big("2 full squares and 4 half squares = {B} squares"), "4", "2 full squares and 4 half squares make ___ squares", "Area", "last week"),
    calc("4.5 + 3.8 =", "8.3", "Decimals", "last month"),
    Wm(big(sf(1, 2) + " of 18 = {B}"), "9", "1 half of 18 = ___", "Fractions", "last term"),
]

L = dict(
    id="G5_Area_of_a_right_angled_triangle", warm_h=30, check_h=46,
    tools=["grid", "array", "multchart"],
    grade="Grade 5",
    title="Area of a right-angled triangle",
    ican="I can find the area of a right-angled triangle: base × height ÷ 2.",
    ccss="3.MD.C.7",
    wrm="WRM Year 6 · Spring Block 5 · Step 4",
    prereq=[
        dict(q=wq("Find the area.", rect(6, 4, "6 cm", "4 cm", unit=26), "{B} square&nbsp;cm"), a="24", slide="Area of a 6 cm by 4 cm rectangle"),
        dict(q=big("Half of 24 = {B}"), a="12", slide="Half of 24 = ___"),
        dict(q='<p class="big">30 ÷ 2 =</p>', calc=True, a="15", slide="30 ÷ 2 = ___"),
    ],
    intro=dict(
        vocab=[("right-angled triangle", "a triangle with a square corner"), ("base", "the side at the bottom"),
               ("height", "the side that goes straight up from the base")],
        svg=ongrid(8, 5, 1, 0, 6, 4),
        rule="A right-angled triangle is half of a rectangle. Area = base × height ÷ 2.",
        stem="The rectangle is ___ square cm. The triangle is half, so it is ___ square cm.",
    ),
    ido=[
        dict(prompt="Find the area of the rectangle. Then find the area of the triangle.", svg=ongrid(8, 5, 1, 0, 6, 4),
             work=fr("Rectangle: {B} square&nbsp;cm") + fr("Triangle: {B} square&nbsp;cm"), a="24. 12.",
             notes="The diagonal cuts the rectangle into 2 equal triangles. Rectangle 6 × 4 = 24. Triangle: 24 ÷ 2 = 12."),
        dict(prompt="Find the area of the triangle.", svg=rtri(8, 6, "8 cm", "6 cm", "10 cm"), work=CALC + SQ(), a="8 × 6 ÷ 2 = 24 square cm",
             notes="Base 8 and height 6 meet at the right angle. 8 × 6 = 48 is the whole rectangle; half is 24. We do not use 10 cm."),
        dict(prompt="Huda says: “The area is 4 × 3 ÷ 2. I do not use the 5 cm side.” Is Huda right? Explain.", svg=rtri(4, 3, "4 cm", "3 cm", "5 cm", unit=44),
             work=yes_no() + fr("I know because ___."), a="Yes. 4 cm and 3 cm meet at the right angle. 5 cm is the slanted side. Area = 6 square cm.",
             notes="The base and height are the 2 sides at the square corner. The longest side is not a height."),
    ],
    wedo=[
        dict(prompt="Find the area of the triangle.", svg=ongrid(8, 5, 1, 1, 6, 3, "g"), work=fr("Rectangle: {B} square&nbsp;cm") + SQ(), a="18. 9 square cm.",
             notes="6 × 3 = 18. Half: 9."),
        dict(prompt="Find the area of the triangle.", svg=rtri(12, 5, "12 mm", "5 mm", "13 mm", unit=24, fill="g"), work=CALC + SQ("mm"), a="12 × 5 ÷ 2 = 30 square mm",
             notes="12 and 5 meet at the right angle. 60 ÷ 2 = 30. Not 13."),
        dict(wide=True, prompt="A right-angled triangle has sides of 6 cm, 8 cm and 10 cm. The right angle is between 6 cm and 8 cm. Which calculation finds the area? Circle one.",
             work=mc(["6 × 8 ÷ 2", "6 × 10 ÷ 2", "6 + 8 + 10"]), a="a) 6 × 8 ÷ 2 = 24 square cm", notes="Use the 2 sides at the right angle. c) is the perimeter."),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("10 cm by 4 cm triangle: 40 square cm.", "10 cm by 4 cm triangle: 20 square cm."),
             a="False · True", notes="40 is the rectangle. The triangle is half: 20."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area of the triangle.", svg=ongrid(6, 4, 1, 1, 4, 2, "p"), work=fr("Rectangle: {B} square&nbsp;cm") + SQ(), a="8. 4 square cm."),
        dict(stars=1, prompt="Find the area of the triangle.", svg=rtri(6, 4, "6 cm", "4 cm", unit=34, fill="y"), work=CALC + SQ(), a="6 × 4 ÷ 2 = 12 square cm"),
        dict(stars=1, prompt="The rectangle is 10 square cm. The triangle is half of it.", work=SQ(), a="5 square cm"),
        dict(stars=2, prompt="Find the area of the triangle.", svg=rtri(9, 6, "9 cm", "6 cm", unit=26, fill="b"), work=CALC + SQ(), a="9 × 6 ÷ 2 = 27 square cm"),
        dict(stars=2, prompt="Find the area of the triangle.", svg=rtri(7, 4, "7 m", "4 m", unit=30, fill="v"), work=CALC + SQ("m"), a="7 × 4 ÷ 2 = 14 square m"),
        dict(stars=2, wide=True, prompt="The 2 sides at the right angle are given. Which triangles have an area of 12 square cm? Circle all that apply.",
             work=mc(["6 cm and 4 cm", "8 cm and 3 cm", "12 cm and 2 cm", "4 cm and 3 cm"]), a="a), b) and c)"),
        dict(stars=3, wide=True, work=True, prompt="3 right-angled triangles have a height of 6 cm. Their bases are 1 cm, 2 cm and 3 cm. 1. Find each area. 2. What do you notice?",
             a="3, 6 and 9 square cm. When the base goes up by 1 cm, the area goes up by 3 square cm."),
        dict(stars=3, wide=True, work=True, prompt="A right-angled triangle has an area of 20 square cm. The base is 8 cm. Find the height.",
             a="The rectangle is 40 square cm. 8 × ___ = 40, so the height is 5 cm."),
    ],
    exit=[
        dict(wide=True, prompt="Find the area of the triangle.", svg=rtri(10, 6, "10 cm", "6 cm", unit=22, fill="o"), work=CALC + SQ(), a="10 × 6 ÷ 2 = 30 square cm"),
        dict(wide=True, prompt="A right-angled triangle has a base of 5 cm and a height of 4 cm. Find the area.", work=SQ(), a="5 × 4 ÷ 2 = 10 square cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the area of a right-angled triangle. It is half of a rectangle."
finish_warm(L, WARM4, "Multiplication chart for box 1; squared paper for box 2; place value counters for box 3; 18 counters in 2 groups for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 4 · Area of a right-angled triangle"
L["guide_url"] = "https://drive.google.com/file/d/1bAe1GVJpsYjIJmjSm64pj_xDYiRjTqXD/view"
L["guide"] = guide(
    one="A right-angled triangle is half of a rectangle, so its area is base × height ÷ 2: “The rectangle is 24 square cm. The triangle is half, so it is 12 square cm.”",
    dnm="use the 2 sides that meet at the right angle; never the slanted (longest) side. Always divide by 2.",
    model="The triangle drawn inside its rectangle on squared paper; then the labeled triangle with the right-angle mark.",
    avoid="Triangles without a right angle (next step). The slanted side as a height.",
    strands=["multiplication (fluency)", "area (last week)", "decimals (last month)", "fractions (last term)"],
    checks=["6 by 4 rectangle: 24.", "Half of 24 is 12.", "30 ÷ 2 = 15."],
    gate="if students cannot see the triangle as half, stop: cut a paper rectangle on the diagonal and lay the 2 triangles on top of each other.",
    vocab=[("right-angled triangle", "a triangle with a square corner"), ("base", "the side at the bottom"), ("height", "the side that goes straight up from the base")],
    words=["“Find the square corner.”", "“Which 2 sides meet at the right angle?”", "“What is the rectangle? Now halve it.”", "“Do we use the slanted side?”"],
    routine="Find the right angle → base × height (the rectangle) → ÷ 2 → write square units.",
    route=["The triangle is half of its rectangle (cut paper).", "On a grid: 24 → 12.", "Labeled: 8 × 6 ÷ 2 = 24; ignore 10.", "Huda: the 5 cm side is not used.",
           "Which calculation? Circle the base × height ÷ 2."],
    ido_watch=["<b>Uses the slanted side:</b> “Is it at the square corner?”", "<b>Forgets ÷ 2:</b> “Is that the triangle or the rectangle?”"],
    talk="Partner A points to the right angle and the 2 sides; partner B says the calculation. Swap.",
    wedo_watch=["<b>Multiplies all 3 sides:</b> “Only the 2 at the square corner.”", "<b>Chooses 40:</b> “That is the rectangle. Halve it.”"],
    stuck="Draw the rectangle around the triangle in color; find its area; halve it.",
    indep="Check every student's first ★ problem within 2 minutes. Squared paper and multiplication charts on desks.",
    skip="Protect: base × height ÷ 2 with the right sides. Leave the pattern and missing height problems (★★★) until the rule is secure.",
    exits=["10 by 6: 30 square cm.", "Base 5, height 4: 10 square cm with no picture."],
    show="Show the true or false pair (40 or 20). “Which is the rectangle? Which is the triangle?”",
    stems="“The rectangle is ___ square cm.” “The triangle is half, so it is ___ square cm.” “___ × ___ ÷ 2 = ___.”",
    support="Paper rectangles to cut, 1 cm squared paper, multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: right-angled triangle, base, height.",
                      point="2 copies of a right-angled triangle make a rectangle, so the triangle's area is half the rectangle: base × height ÷ 2.",
                      ell="Trace the square corner: “right angle”. Trace the bottom: “base”. Trace up: “height”. Students echo.",
                      student="“The rectangle is 24 square cm. The triangle is half, so it is 12 square cm.” Choral, partner, alone.",
                      tier2="Cut a paper rectangle on its diagonal; put the 2 triangles on top of each other.",
                      watch="Students who multiply base × height and stop. Response: “Is that the triangle or the rectangle?”")

attach(L, {
    "prereq": [
        N("In this problem we find a rectangle's area.", "6 × 4 = 24.", ["6 × 4.", "24 square cm."], "Frame: “The area is 24 square cm.”", "Draw rows.",
          "Writing 20. Response: “Inside: multiply.”", tools=[AR(4, 6)]),
        N("In this problem we halve.", "Half of 24 is 12.", ["12 + 12 = 24.", "12."], "Frame: “Half of 24 is 12.”", "24 cubes in 2 groups.",
          "Writing 48. Response: “Half means share into 2.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "total": 24}]),
        N("In this problem we divide by 2.", "÷ 2 is halving: 15.", ["Half of 30.", "15."], "Frame: “30 ÷ 2 = 15.”", "Halve 3 tens.",
          "Writing 60. Response: “÷ 2 is half.”", stuck="Gate: if half of a rectangle is not secure, cut paper rectangles first.", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "total": 30}]),
    ],
    "ido": [
        N("In this problem the triangle is inside its rectangle.", "The diagonal cuts the rectangle into 2 equal triangles, so each is half: 24 ÷ 2 = 12.",
          ["Rectangle: 6 × 4 = 24.", "2 equal triangles.", "Half: 12."], "Point: “rectangle”, “triangle”, “half”. Echo.", "Cut a paper rectangle.",
          "Writing 24 for the triangle. Response: “How many triangles fit in the rectangle?”", say="“What is the rectangle? Now halve it.”", student="“The triangle is half.”", tools=[GR(8, 5)]),
        N("In this problem we use the rule.", "Base and height meet at the right angle: 8 × 6 = 48 is the rectangle; half is 24. 10 cm is not used.",
          ["Find the square corner.", "8 × 6 = 48.", "48 ÷ 2 = 24."], "Frame: “8 × 6 ÷ 2 = 24.”", "Draw the rectangle around it.",
          "Using 10. Response: “Is 10 at the square corner?”", tools=[AR(6, 8)]),
        N("In this problem we check Huda.", "Only the 2 sides at the right angle make the rectangle; the 5 cm side is slanted. 4 × 3 ÷ 2 = 6.",
          ["Square corner: 4 and 3.", "5 is slanted.", "Yes."], "Frame: “Yes, because ___.”", "Draw the rectangle 4 by 3.",
          "Saying no. Response: “Does 5 cm go straight up?”", reveals="Chooses base and height.", tools=[AR(3, 4)]),
    ],
    "wedo": [
        N("In this problem we halve a rectangle.", "6 × 3 = 18; half: 9.", ["Rectangle: 18.", "Half: 9."], "Partner A: rectangle; B: half.", "Shade the triangle.",
          "Writing 18. Response: “Halve it.”", tools=[GR(8, 5)]),
        N("In this problem the unit is mm.", "12 × 5 = 60; half: 30 square mm.", ["Square corner: 12 and 5.", "60 ÷ 2 = 30."], "Frame: “12 × 5 ÷ 2 = 30.”",
          "Draw the rectangle.", "Using 13. Response: “Is 13 at the square corner?”", tools=[AR(5, 12)]),
        N("In this problem we choose the calculation.", "The sides at the right angle are 6 and 8: 6 × 8 ÷ 2.", ["Right angle: 6 and 8.", "Circle a)."],
          "Read the choices aloud.", "Sketch the triangle.", "Choosing c). Response: “That is around: perimeter.”", tools=[AR(6, 8)]),
        N("In this problem we decide true or false.", "40 is the rectangle; the triangle is 20.", ["10 × 4 = 40.", "Half: 20.", "False, True."],
          "Read each line aloud.", "Draw the rectangle.", "Marking 40 true. Response: “Rectangle or triangle?”", tools=[AR(4, 10)]),
    ],
    "youdo": [
        N("In this problem we halve a rectangle.", "4 × 2 = 8; half: 4.", ["Rectangle: 8.", "Half: 4."], "Frame: “The triangle is half.”", "Shade the triangle.",
          "Writing 8. Response: “Halve it.”", tell="“Find the rectangle first.”", tools=[GR(6, 4)]),
        N("In this problem we use the rule.", "6 × 4 ÷ 2 = 12.", ["6 × 4 = 24.", "24 ÷ 2 = 12."], "Frame: “6 × 4 ÷ 2 = 12.”", "Draw the rectangle.",
          "Writing 24. Response: “Divide by 2.”", tell="“Always ÷ 2.”", tools=[AR(4, 6)]),
        N("In this problem there is no picture.", "Half of 10 is 5.", ["10 ÷ 2 = 5."], "Frame: “Half of 10 is 5.”", "10 cubes in 2 groups.",
          "Writing 20. Response: “Half is smaller.”", tell="“Half of the rectangle.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "total": 10}]),
        N("In this problem we use the rule.", "9 × 6 = 54; half: 27.", ["9 × 6 = 54.", "54 ÷ 2 = 27."], "Frame: “9 × 6 ÷ 2 = 27.”", "Halve 54 as 50 and 4.",
          "Writing 54. Response: “Divide by 2.”", tell="“Halve the rectangle.”", tools=[AR(6, 9)]),
        N("In this problem the unit is m.", "7 × 4 = 28; half: 14 square m.", ["7 × 4 = 28.", "28 ÷ 2 = 14."], "Frame: “The area is 14 square m.”", "Draw the rectangle.",
          "Writing square cm. Response: “Check the unit.”", tell="“Check the unit.”", tools=[AR(4, 7)]),
        N("In this problem we circle all that fit.", "6 × 4, 8 × 3, 12 × 2 = 24; half is 12. 4 × 3 ÷ 2 = 6.", ["Multiply, then halve each.", "Circle every 12."],
          "Read: “circle ALL”.", "Multiplication chart.", "Circling d) (4 × 3 = 12 without halving). Response: “Did you halve?”", tell="“There can be more than 1 answer.”", tools=[{"k": "multchart"}]),
        N("In this problem we look for a pattern.", "The height stays 6, so each extra 1 cm of base adds 6 ÷ 2 = 3 square cm: 3, 6, 9.",
          ["1 × 6 ÷ 2 = 3.", "2 × 6 ÷ 2 = 6.", "3 × 6 ÷ 2 = 9.", "Goes up by 3."], "Frame: “The area goes up by ___.”", "Draw the 3 triangles on squared paper.",
          "Saying it doubles each time. Response: “Look at 3, 6, 9.”", tell="“Write each area, then compare.”", reveals="Area grows with the base. Skip if overloaded.", tools=[GR(8, 7)]),
        N("In this problem we work backwards.", "The triangle is half, so the rectangle is 40; 8 × 5 = 40, height 5 cm.", ["Rectangle: 20 × 2 = 40.", "8 × ___ = 40.", "5 cm."],
          "Frame: “The rectangle is ___ square cm.”", "Array of 40 in rows of 8.", "Writing 2.5 (20 ÷ 8). Response: “Double it first.”", tell="“Find the rectangle first.”",
          reveals="Reverses the rule. Skip if overloaded.", tools=[AR(5, 8)]),
    ],
    "exit": [
        N("In this problem we use the rule alone.", "30 square cm.", ["10 × 6 ÷ 2."], "Read aloud.", "Read aloud; no prompting.", "Writing 60. Note it.", reveals="Halves the rectangle."),
        N("In this problem there is no picture.", "10 square cm.", ["5 × 4 ÷ 2."], "Read aloud.", "Read aloud.", "Writing 20. Note it for tomorrow.", reveals="Uses the rule from words."),
    ],
})
finish(L)
