"""Grade 5 · Area and perimeter.
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 2 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Area is the space inside (length × width, square units); perimeter is the
distance around (add every side, units). Rectangles, then rectilinear shapes (split into rectangles for area, find
missing sides for perimeter), missing lengths from the area or perimeter, same area with different perimeters.
CCSS 3.MD.D.8 / 4.MD.A.3. Test types practised: area AND perimeter of one rectangle (G4 MD Q4), area word problem
with no picture (G3 MD Q8). Test formats: 3-4 option multiple choice, "circle all", true or false. Pictures are our
own: labeled rectangles and rectilinear shapes. Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows, TF,
                        lines, yes_no, finish, rect, shape, sf)

GR = lambda c=10, r=8: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
AP = lambda u="cm": fr("Area = {B} square&nbsp;" + u) + fr("Perimeter = {B} " + u)

LA = shape([(0, 0), (7, 0), (7, 3), (3, 3), (3, 6), (0, 6)], {0: "7 cm", 1: "3 cm", 2: "4 cm", 3: "3 cm", 4: "3 cm", 5: "6 cm"}, unit=48, corners=True, fs=30, write=True, along={2: 0.3, 3: 0.72})
LB = shape([(0, 0), (4, 0), (4, 3), (8, 3), (8, 6), (0, 6)], {0: "4 cm", 1: "3 cm", 2: "4 cm", 3: "3 cm", 4: "8 cm", 5: "6 cm"}, unit=48, fill="g", corners=True, fs=30, write=True, along={1: 0.28, 2: 0.7})
LC = shape([(0, 0), (9, 0), (9, 3), (5, 3), (5, 6), (0, 6)], {0: "9 m", 1: "3 m", 2: "4 m", 3: "3 m", 4: "5 m", 5: "6 m"}, unit=48, fill="o", corners=True, fs=40, along={2: 0.3, 3: 0.72})
LD = shape([(0, 0), (5, 0), (5, 3), (8, 3), (8, 6), (0, 6)], {0: "5 cm", 1: "3 cm", 2: "3 cm", 3: "3 cm", 4: "8 cm", 5: "6 cm"}, unit=48, fill="y", corners=True, fs=30, write=True, along={1: 0.28, 2: 0.7})

WARM4 = [
    calc("12 × 7 =", "84", "Multiplication", "fluency"),
    Wm(big("3 feet = {B} inches"), "36", "3 feet = ___ inches", "Measurement", "last week"),
    Wm(f'Write as a decimal.{big(sf(1, 4) + " = {B}")}', "0.25", "1 quarter as a decimal", "Fractions", "last month"),
    calc("345 × 6 =", "2,070", "Multiplication", "last term"),
]

L = dict(
    id="G5_Area_and_perimeter", warm_h=30, check_h=46,
    tools=["grid", "array", "multchart"],
    grade="Grade 5",
    title="Area and perimeter",
    ican="I can find the area and the perimeter of rectangles and rectilinear shapes.",
    ccss="3.MD.D.8, 4.MD.A.3",
    wrm="WRM Year 6 · Spring Block 5 · Step 2",
    prereq=[
        dict(q=wq("Find the area.", rect(5, 4, "5 cm", "4 cm", unit=28), "{B} square&nbsp;cm"), a="20", slide="Area of a 5 cm by 4 cm rectangle"),
        dict(q=wq("Find the perimeter.", rect(5, 4, "5 cm", "4 cm", unit=28), "{B} cm"), a="18", slide="Perimeter of a 5 cm by 4 cm rectangle"),
        dict(q=f'The distance around a shape is the …{choices(["area", "perimeter"])}', a="perimeter", slide="Is the distance around a shape the area or the perimeter?"),
    ],
    intro=dict(
        vocab=[("area", "the space inside a shape, in square units"), ("perimeter", "the distance around a shape"),
               ("rectilinear", "a shape with only right angles and straight sides")],
        svg=rect(6, 4, "6 cm", "4 cm", unit=40, both=True),
        rule="Area is inside: length × width, in square cm. Perimeter is around: add every side, in cm.",
        stem="The area is ___ square cm because ___ × ___ = ___. The perimeter is ___ cm.",
    ),
    ido=[
        dict(wide=True, prompt="Find the area and the perimeter.", svg=rect(6, 4, "6 cm", "4 cm", unit=36), work=AP(),
             a="Area: 6 × 4 = 24 square cm. Perimeter: 6 + 4 + 6 + 4 = 20 cm.",
             notes="Inside: 4 rows of 6 squares, 6 × 4 = 24 square cm. Around: 4 sides, 20 cm. Different units."),
        dict(wide=True, prompt="Find the area and the perimeter of the rectilinear shape.", svg=LA, work=AP(),
             a="Area: 7 × 3 = 21 and 3 × 3 = 9, so 30 square cm. Perimeter: 7 + 3 + 4 + 3 + 3 + 6 = 26 cm.",
             notes="Area: split into 2 rectangles, 7 by 3 and 3 by 3. Add the areas. Perimeter: add all 6 sides, check off each one."),
        dict(wide=True, work=True, prompt="A rectangle has an area of 32 square cm. It is 8 cm long. 1. Find the width. 2. Find the perimeter.",
             svg=rect(8, 4, "8 cm", "?", unit=46, fs=28, letter="32 square cm"),  # picture fixes (G5): the rectangle the words describe
             a="8 × ___ = 32, so the width is 4 cm. Perimeter: 8 + 4 + 8 + 4 = 24 cm.", notes="Work back from the area: 32 ÷ 8 = 4. Then add the 4 sides."),
    ],
    wedo=[
        dict(wide=True, prompt="Find the area and the perimeter.", svg=rect(7, 5, "7 cm", "5 cm", unit=30), work=AP(),
             a="Area: 35 square cm. Perimeter: 24 cm.", notes="7 × 5 = 35. 7 + 5 + 7 + 5 = 24."),
        dict(wide=True, prompt="Find the area and the perimeter of the rectilinear shape.", svg=LB, work=AP(),
             a="Area: 4 × 6 = 24 and 4 × 3 = 12, so 36 square cm. Perimeter: 4 + 3 + 4 + 3 + 8 + 6 = 28 cm.",
             notes="Split with a line: a 4 by 6 rectangle and a 4 by 3 rectangle. 24 + 12 = 36. Check all 6 sides: 28."),
        dict(prompt="Rectangle A is 6 cm by 2 cm. Rectangle B is 4 cm by 3 cm. Which has the longer perimeter? Circle one.",
             work=mc(["A", "B", "They are the same."]), a="a) A: 16 cm. B: 14 cm. Both have an area of 12 square cm.",
             notes="Same area (12), different perimeters: A 6 + 2 + 6 + 2 = 16, B 4 + 3 + 4 + 3 = 14."),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("Same area means same perimeter.", "A 5 cm square: area 25 square cm."),
             a="False (see A and B); True", notes="Area and perimeter measure different things."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Find the area and the perimeter.", svg=rect(8, 3, "8 cm", "3 cm", unit=30), work=AP(), a="Area: 24 square cm. Perimeter: 22 cm."),
        dict(stars=1, prompt="A square has sides of 5 m. Find the area and the perimeter.", svg=rect(4, 4, "5 m", None, unit=30), work=AP("m"),
             a="Area: 25 square m. Perimeter: 20 m."),
        dict(stars=1, prompt="A fence goes around a garden. Do you need the area or the perimeter? Circle one.", work=choices(["area", "perimeter"]), a="perimeter"),
        dict(stars=2, wide=True, prompt="Find the area and the perimeter of the rectilinear shape.", svg=LC, work=AP("m"),
             a="Area: 9 × 3 = 27 and 5 × 3 = 15, so 42 square m. Perimeter: 9 + 3 + 4 + 3 + 5 + 6 = 30 m."),
        dict(stars=2, wide=True, work=True, prompt="A rectangle has an area of 36 square cm. It is 9 cm long. 1. Find the width. 2. Find the perimeter.",
             svg=rect(9, 4, "9 cm", "?", unit=44, fs=28, letter="36 square cm"),
             a="36 ÷ 9 = 4 cm. 9 + 4 + 9 + 4 = 26 cm."),
        dict(stars=2, wide=True, prompt="Which rectangles have an area of 24 square cm AND a perimeter of 20 cm? Circle all that apply.",
             work=mc(["6 cm by 4 cm", "8 cm by 3 cm", "12 cm by 2 cm", "4 cm by 6 cm"]), a="a) and d)"),
        dict(stars=3, wide=True, work=True, prompt="A farmer has 20 m of fence. The farmer makes a rectangle. The sides are whole meters. 1. Find 2 ways. 2. Which way has the greatest area?",
             a="Length + width = 10: e.g. 9 by 1 (9), 7 by 3 (21), 5 by 5 (25 square m, the greatest)."),
        dict(stars=3, wide=True, work=True, prompt="A classroom is 9 feet long and 8 feet wide. 1. Find the area. 2. Find the perimeter.",
             svg=rect(9, 8, "9 feet", "8 feet", unit=30, fs=28),
             a="Area: 9 × 8 = 72 square feet. Perimeter: 9 + 8 + 9 + 8 = 34 feet."),
    ],
    exit=[
        dict(wide=True, prompt="Find the area and the perimeter.", svg=rect(7, 4, "7 cm", "4 cm", unit=26), work=AP(), a="Area: 28 square cm. Perimeter: 22 cm."),
        dict(wide=True, prompt="Find the area and the perimeter of the rectilinear shape.", svg=LD, work=AP(),
             a="Area: 5 × 6 = 30 and 3 × 3 = 9, so 39 square cm. Perimeter: 5 + 3 + 3 + 3 + 8 + 6 = 28 cm."),
    ],
)
L["student_intro"] = "In this lesson we will find the area and the perimeter of rectangles and rectilinear shapes."
finish_warm(L, WARM4, "Multiplication chart for box 1; a foot ruler for box 2; a fraction strip for box 3; the column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 2 · Area and perimeter"
L["guide_url"] = "https://drive.google.com/file/d/1ZL80SXtw6uSLuDbAJoPHrudsT1hebYEM/view"
L["guide"] = guide(
    one="Area is the space inside (multiply, square units) and perimeter is the distance around (add every side, units): “The area is 24 square cm because 6 × 4 = 24. The perimeter is 20 cm.”",
    dnm="area and perimeter are different measures with different units; shapes with the same area can have different perimeters. Check off every side when adding.",
    model="A rectilinear shape split by a line into 2 rectangles for area; every side checked for perimeter.",
    avoid="Area of triangles (next steps). Formulas without the picture of rows of squares.",
    strands=["multiplication (fluency)", "measurement (last week)", "fractions as decimals (last month)", "multiplication (last term)"],
    checks=["Area of 5 by 4: 20 square cm.", "Perimeter of 5 by 4: 18 cm.", "Around is perimeter."],
    gate="if students mix up area and perimeter, stop: shade the inside and trace the outside of one rectangle with 2 colors.",
    vocab=[("area", "the space inside a shape, in square units"), ("perimeter", "the distance around a shape"), ("rectilinear", "a shape with only right angles and straight sides")],
    words=["“Inside or around?”", "“Split it into rectangles.”", "“Did you check off every side?”", "“Which unit: cm or square cm?”"],
    routine="Area: split → multiply each rectangle → add. Perimeter: find missing sides → check and add every side. Write both units.",
    route=["Rectangle: area 24 square cm, perimeter 20 cm.", "Rectilinear shape: split for area, check off 6 sides for perimeter.",
           "Missing width from the area, then the perimeter.", "Same area, different perimeters."],
    ido_watch=["<b>Multiplies 2 outer sides of an L shape:</b> “Is it a whole rectangle? Split it.”", "<b>Misses a side:</b> “Check off each side as you add.”"],
    talk="Partner A shades the area; partner B traces the perimeter. Each says the stem for their measure.",
    wedo_watch=["<b>Thinks same area means same perimeter:</b> “Work out both. Compare.”", "<b>Wrong units:</b> “Area is squares: square cm.”"],
    stuck="Draw the split line for them; give the rectangle sizes; check off the first 2 sides together.",
    indep="Check every student's first ★ problem within 2 minutes. ★★ and ★★★ problems with grid paper: write each step.",
    skip="Protect: area and perimeter of a rectangle and one rectilinear shape. Leave the fence and same-area problems (★★★) until both measures are secure.",
    exits=["7 by 4: 28 square cm and 22 cm.", "Rectilinear: 39 square cm and 28 cm: splits and tick marks."],
    show="Show A (6 by 2) and B (4 by 3). “Same area. Same perimeter?”",
    stems="“The area is ___ square cm because ___ × ___ = ___.” “The perimeter is ___ cm.” “I split the shape into ___ and ___.”",
    support="1 cm squared paper, square tiles, string, multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: area, perimeter, rectilinear.",
                      point="Area counts squares inside, so we multiply rows by squares in a row; perimeter is a length around, so we add the sides. That is why the units differ.",
                      ell="Shade inside: “area”. Trace around: “perimeter”. Point to each right angle: “rectilinear”. Students echo.",
                      student="“The area is 24 square cm. The perimeter is 20 cm.” Choral, partner, alone.",
                      tier2="Build the shape with square tiles; count tiles for area and tile edges for perimeter.",
                      watch="Students who give one number for both. Response: “Inside or around? Which unit?”")

attach(L, {
    "prereq": [
        N("In this problem we find an area.", "4 rows of 5: 5 × 4 = 20 square cm.", ["5 × 4.", "20 square cm."], "Frame: “The area is 20 square cm.”", "Draw the rows.",
          "Writing 18. Response: “Inside: multiply.”", tools=[AR(4, 5)]),
        N("In this problem we find a perimeter.", "Around: 5 + 4 + 5 + 4 = 18 cm.", ["Add 4 sides.", "18 cm."], "Frame: “The perimeter is 18 cm.”", "Check off each side.",
          "Writing 20. Response: “Around: add.”", tools=[GR(7, 6)]),
        N("In this problem we choose the word.", "Around is perimeter.", ["Trace around.", "Circle perimeter."], "Gesture around with a finger.", "Trace a book.",
          "Circling area. Response: “Area is inside.”", stuck="Gate: if area and perimeter are mixed, shade and trace with 2 colors first.", tools=[GR(6, 4)]),
    ],
    "ido": [
        N("In this problem we find both measures.", "Inside: rows of squares, 6 × 4 = 24 square cm. Around: 4 sides, 20 cm.",
          ["Area: 6 × 4 = 24.", "Perimeter: 6 + 4 + 6 + 4 = 20.", "Write both units."], "Shade, then trace. Echo: “area”, “perimeter”.", "Square tiles.",
          "Writing 24 cm for both. Response: “Inside or around?”", say="“Inside or around?”", student="“The area is 24 square cm.”", tools=[AR(4, 6)]),
        N("In this problem we use a rectilinear shape.", "It is not 1 rectangle, so we split it into 2 and add their areas. For perimeter every side counts once.",
          ["Draw a split line.", "7 × 3 = 21; 3 × 3 = 9.", "Area: 30.", "Check off 6 sides: 26."], "Frame: “I split the shape into ___ and ___.”", "Cut a paper L shape in 2.",
          "7 × 6 = 42. Response: “Is it a whole rectangle?”", tools=[GR(8, 7)]),
        N("In this problem we work back from the area.", "8 × ? = 32, so the width is 4; then add 4 sides: 24 cm.", ["32 ÷ 8 = 4.", "8 + 4 + 8 + 4 = 24."],
          "Frame: “8 times ___ is 32.”", "32 tiles in rows of 8.", "Writing 24 for the width (32 − 8). Response: “8 times what?”", tools=[AR(4, 8)]),
    ],
    "wedo": [
        N("In this problem we find both measures.", "35 square cm and 24 cm.", ["7 × 5.", "7 + 5 + 7 + 5."], "Partner A: area; B: perimeter.", "Tiles.",
          "Mixing them. Response: “Inside or around?”", tools=[AR(5, 7)]),
        N("In this problem we split a shape.", "4 by 6 and 4 by 3: 24 + 12 = 36 square cm. 6 sides: 28 cm.", ["Split.", "24 + 12 = 36.", "Check off 6 sides: 28."],
          "Frame: “I split the shape into ___ and ___.”", "Draw the split line for them.", "Missing a side. Response: “Check off each side.”", tools=[GR(9, 7)]),
        N("In this problem we compare perimeters.", "Both have area 12, but A is 16 cm around and B is 14 cm.", ["A: 6 + 2 + 6 + 2 = 16.", "B: 4 + 3 + 4 + 3 = 14.", "A."],
          "Read the choices aloud.", "Build both with 12 tiles.", "Choosing c). Response: “Work out both.”", reveals="Area and perimeter are independent.", tools=[GR(8, 5)]),
        N("In this problem we decide true or false.", "Same area can have different perimeters (A and B). 5 × 5 = 25.", ["False.", "True."],
          "Read each line aloud.", "Refer back to A and B.", "Marking the first true. Response: “Look at A and B.”", tools=[GR(6, 6)]),
    ],
    "youdo": [
        N("In this problem we find both measures.", "24 square cm and 22 cm.", ["8 × 3 = 24.", "8 + 3 + 8 + 3 = 22."], "Frame: “The area is ___. The perimeter is ___.”",
          "Shade, then trace.", "Writing 11. Response: “Add all 4 sides.”", tell="“Write both units.”", tools=[AR(3, 8)]),
        N("In this problem we use a square.", "5 × 5 = 25 square m; 4 × 5 = 20 m.", ["Area: 5 × 5.", "Perimeter: 4 × 5."], "Frame: “4 sides of 5 m.”", "Tiles.",
          "Writing 10 for perimeter. Response: “4 sides.”", tell="“A square has 4 equal sides.”", tools=[AR(5, 5)]),
        N("In this problem we choose the measure.", "A fence goes around: perimeter.", ["Around?", "Perimeter."], "Gesture around.", "Picture a fence.",
          "Circling area. Response: “Does a fence cover the grass or go around?”", tell="“Around or inside?”", tools=[GR(6, 4)]),
        N("In this problem we split a shape.", "9 by 3 and 5 by 3: 27 + 15 = 42 square m. 6 sides: 30 m.", ["Split.", "27 + 15 = 42.", "Check off 6 sides: 30."],
          "Frame: “I split the shape into ___ and ___.”", "Draw the split line.", "9 × 6 = 54. Response: “Is it a whole rectangle?”", tell="“Split it into rectangles.”", tools=[GR(9, 7)]),
        N("In this problem we work back from the area.", "36 ÷ 9 = 4 cm; 9 + 4 + 9 + 4 = 26 cm.", ["Width: 36 ÷ 9.", "Perimeter: add 4 sides."], "Frame: “9 times ___ is 36.”",
          "Tiles in rows of 9.", "Writing 27 (36 − 9). Response: “9 times what?”", tell="“Write each step on the grid.”", tools=[AR(4, 9)]),
        N("In this problem we circle all that fit.", "Area 24 AND perimeter 20: only 6 by 4 (and 4 by 6).", ["Check area.", "Check perimeter.", "Circle a) and d)."],
          "Read: “AND” means both.", "Check one at a time.", "Circling b) (area 24 only). Response: “Is its perimeter 20?”", tell="“Both must be true.”", tools=[AR(4, 6), AR(3, 8)]),
        N("In this problem we design a fence.", "Half of 20 is 10, so length + width = 10. The nearer to a square, the greater the area: 5 by 5 = 25.",
          ["Length + width = 10.", "Try 9 by 1, 7 by 3, 5 by 5.", "Find each area.", "Greatest: 25."], "Frame: “___ + ___ = 10.”", "20 cm string bent into rectangles.",
          "Making length + width = 20. Response: “Check: add 4 sides.”", tell="“Make a table.”", reveals="Same perimeter, different areas. Skip if overloaded.", tools=[GR(10, 10)]),
        N("In this problem there is no picture (assessment question).", "Area 9 × 8 = 72 square feet; perimeter 34 feet.", ["Sketch and label.", "9 × 8 = 72.", "9 + 8 + 9 + 8 = 34."],
          "Pre-teach “feet”.", "Sketch first.", "Giving one answer. Response: “2 questions: area and perimeter.”", tell="“Sketch it first.”", reveals="Area and perimeter from words. Skip if overloaded.", tools=[AR(8, 9)]),
    ],
    "exit": [
        N("In this problem we find both alone.", "28 square cm, 22 cm.", ["7 × 4; add 4 sides."], "Read aloud.", "Read aloud; no prompting.", "Mixing units. Note it.",
          reveals="Tells area from perimeter."),
        N("In this problem we split alone.", "39 square cm, 28 cm.", ["Split; add.", "Check off 6 sides."], "Read aloud.", "Read aloud.", "8 × 6 = 48. Note it for tomorrow.",
          reveals="Splits rectilinear shapes."),
    ],
})
finish(L)


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _RECT(l, w, u="cm"):
    return _S([f"Lay square tiles in {w} rows of {l}.", f"Count the tiles: {l} × {w} = {l * w}. That is the area.", f"Lay string around the edge. Count the sides: {l} + {w} + {l} + {w} = {2 * (l + w)}."],
              [f"Draw a {l} by {w} rectangle on squared paper.", "Shade inside for area.", "Trace around in a new color for perimeter."],
              f"“Inside: {l * w} square {u}. Around: {2 * (l + w)} {u}.”", [AR(w, l), GR(l + 2, w + 2)])
def _RL(a, b, c, d, area, per, u="cm"):
    return _S([f"Build the shape with square tiles.", f"Split it into 2 rectangles: {a} and {b}.", f"Add the tiles: {area}.", f"Lay string around every side and add: {per} {u}."],
              ["Draw a split line on the shape.", f"Write each area: {c}.", f"Check off each side as you add: {d}."],
              "“Split for area. Check off every side for perimeter.”", [GR(10, 8)])
_SUP = {
    "prereq": [
        _S(["Lay square tiles in 4 rows of 5.", "Count the tiles: 20."], ["Draw 4 rows of 5 squares.", "4 × 5 = 20."], "“Area counts the squares inside.”", [AR(4, 5)]),
        _S(["Lay string around a 5 by 4 tile shape.", "Count along each side: 5, 4, 5, 4."], ["Trace around the rectangle.", "Write each side and add: 18."],
           "“Perimeter is the distance around.”", [GR(7, 6)]),
        _S(["Run a finger around the edge of a book.", "Say “perimeter”. Then rub the cover: “area”."], ["Draw a rectangle.", "Trace around it in red: perimeter."],
           "“Around is perimeter. Inside is area.”", [GR(6, 4)]),
    ],
    "ido": [
        _RECT(6, 4),
        _RL("7 by 3", "3 by 3", "21 + 9 = 30", "7 + 3 + 4 + 3 + 3 + 6 = 26", 30, 26),
        _S(["Take 32 tiles.", "Make rows of 8. Count the rows: 4.", "Lay string around: 8 + 4 + 8 + 4 = 24."],
           ["Draw a rectangle. Write 8 cm on the length.", "Write 32 inside. 8 × ? = 32: 4.", "Add the 4 sides."], "“The area tells us how many rows of 8.”", [AR(4, 8)]),
    ],
    "wedo": [
        _RECT(7, 5),
        _RL("4 by 6", "4 by 3", "24 + 12 = 36", "4 + 3 + 4 + 3 + 8 + 6 = 28", 36, 28),
        _S(["Make A (6 by 2) and B (4 by 3) with 12 tiles each.", "Lay string around each. Measure the string: A is longer."],
           ["Draw A and B on squared paper.", "Count around each: 16 and 14."], "“Same tiles inside, different distance around.”", [AR(2, 6), AR(3, 4)]),
        _S(["Use the A and B tiles again: same area, different perimeters.", "Make a 5 by 5 square: 25 tiles."],
           ["Draw a 5 by 5 square. 5 × 5 = 25."], "“Test each sentence with a shape.”", [AR(5, 5)]),
    ],
    "youdo": [
        _RECT(8, 3),
        _RECT(5, 5, "m"),
        _S(["Walk around the edge of a table or rug.", "Say: “A fence goes around, like this.”"], ["Draw a garden. Trace the fence around it."], "“A fence goes around: perimeter.”", [GR(6, 4)]),
        _RL("9 by 3", "5 by 3", "27 + 15 = 42", "9 + 3 + 4 + 3 + 5 + 6 = 30", 42, 30, "m"),
        _S(["Take 36 tiles.", "Make rows of 9. Count the rows: 4.", "Lay string around: 9 + 4 + 9 + 4 = 26."],
           ["Draw a rectangle. Write 9 cm and 36 inside.", "9 × ? = 36: 4.", "Add the 4 sides: 26."], "“How many rows of 9 make 36?”", [AR(4, 9)]),
        _S(["Make each rectangle with 24 tiles.", "Lay a 20 cm string around each one."], ["Sketch each rectangle.", "Write the area and the perimeter."],
           "“Both must be true: 24 inside and 20 around.”", [AR(4, 6), AR(3, 8), AR(2, 12)]),
        _S(["Take a 20 cm string. Make rectangles with it.", "Count the tiles inside each one."], ["Sketch 9 by 1, 7 by 3, 5 by 5.", "Write each area: 9, 21, 25."],
           "“Same fence, different space inside.”", [GR(10, 10)]),
        _RECT(9, 8, "feet"),
    ],
    "exit": [
        _RECT(7, 4),
        _RL("5 by 6", "3 by 3", "30 + 9 = 39", "5 + 3 + 3 + 3 + 8 + 6 = 28", 39, 28),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 12 by 7.", steps=["Split 12 into 10 and 2.", "10 × 7 = 70, 2 × 7 = 14.", "70 + 14 = 84."],
          point="12 sevens is 10 sevens and 2 sevens.", ell="Frame: “12 times 7 is ___.”", tier2="Multiplication chart, row 12.",
          watch="Writing 74. Response: “What is 2 × 7?”", tools=[{"k": "array", "rows": 7, "cols": 12, "split": 10}, {"k": "multchart", "col": 7}],
          support=_S(["Make 7 rows of 12 counters.", "Split each row after 10.", "70 and 14: 84."], ["Draw a 7 by 12 array split at 10."],
                     "“10 sevens and 2 sevens.”", [{"k": "array", "rows": 7, "cols": 12, "split": 10}])),
    _gd26(intro="In this box we change 3 feet to inches.", steps=["1 foot = 12 inches.", "3 feet = 3 × 12.", "36 inches."],
          point="Each foot is 12 inches, so 3 feet is 3 groups of 12.", ell="Frame: “3 feet is ___ inches.”", tier2="A foot ruler, laid 3 times.",
          watch="Writing 30 or 15. Response: “How many inches in 1 foot?”", tools=[{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}],
          support=_S(["Lay a 12-inch ruler 3 times end to end.", "Count on in 12s: 12, 24, 36."], ["Draw 3 bars of 12.", "12 + 12 + 12 = 36."],
                     "“3 feet is 3 twelves.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": 36, "unit": "inches"}])),
    _gd26(intro="In this box we write 1 quarter as a decimal.", steps=["1 quarter = 25 hundredths.", "25 hundredths = 0.25."],
          point="A whole is 100 hundredths; a quarter of 100 is 25, so 1 quarter is 0.25.", ell="Frame: “1 quarter is ___.”",
          tier2="Hundred grid: shade a quarter.", watch="Writing 0.4 or 1.4. Response: “How many hundredths is a quarter?”", tools=[{"k": "decimalgrid", "shaded": 25}],
          support=_S(["Fold a hundred grid into 4 equal parts.", "Count the squares in 1 part: 25."], ["Shade 25 of 100 squares.", "Write 0.25."],
                     "“A quarter of 100 hundredths is 25 hundredths.”", [{"k": "decimalgrid", "shaded": 25}, {"k": "fractionbar", "den": 4, "shaded": 1}])),
    _gd26(intro="In this box we multiply 345 by 6.", steps=["5 × 6 = 30: write 0, exchange 3 tens.", "4 tens × 6 = 24 tens, + 3 = 27 tens: write 7, exchange 2.", "3 hundreds × 6 = 18, + 2 = 20: 2,070."],
          point="We multiply each place by 6 and exchange 10 of a place for 1 of the next.", ell="Frame: “345 times 6 is ___.”", tier2="Place value counters: 6 rows of 345.",
          watch="Forgetting the exchanged tens (2,040). Response: “Add the exchanged 3.”", tools=[{"k": "column", "op": "x", "a": 345, "b": 6}],
          support=_S(["Make 345 with place value counters 6 times.", "Put the ones together: 30. Exchange for 3 tens.", "Do the tens, then the hundreds: 2,070."],
                     ["Area model: 300, 40, 5 across, 6 down.", "1,800 + 240 + 30 = 2,070."], "“Multiply each place, then add.”",
                     [{"k": "pvchart", "digits": 345, "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "x", "a": 345, "b": 6}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# perimeter array grid areatiles (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 12, "split": 10}, {"k": "multchart", "col": 7}, {"k": "areamodel", "a": 12, "b": 7, "split": "place"}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": 36, "unit": "inches"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 36, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24], [3, 36]]}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "pvchart", "digits": "0.25", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "x", "a": 345, "b": 6}, {"k": "pvchart", "digits": 345, "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 345, "op": "show"}],
    ],
    "prereq": [
        [{"k": "perimeter", "sides": [5, 4, 5, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "areatiles", "cols": 5, "rows": 4}],
        [{"k": "perimeter", "sides": [7, 6, 7, 6], "show": "both", "units": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "grid", "cols": 7, "rows": 6}],
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}],
    ],
    "ido": [
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 6}],
        [{"k": "perimeter", "sides": [8, 7, 8, 7], "show": "both", "units": True}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 7}],
        [{"k": "perimeter", "sides": [8, 4, 8, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 4}],
    ],
    "wedo": [
        [{"k": "perimeter", "sides": [7, 5, 7, 5], "show": "both", "units": True}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 7}],
        [{"k": "perimeter", "sides": [9, 7, 9, 7], "show": "both", "units": True}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 7}],
        [{"k": "perimeter", "sides": [8, 5, 8, 5], "show": "both", "units": True}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 5}],
        [{"k": "perimeter", "sides": [6, 6, 6, 6], "show": "both", "units": True}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 6}],
    ],
    "youdo": [
        [{"k": "perimeter", "sides": [8, 3, 8, 3], "show": "both", "units": True}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 10, "rows": 5}],
        [{"k": "perimeter", "sides": [5, 5, 5, 5], "show": "both", "units": True}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "grid", "cols": 7, "rows": 7}],
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}],
        [{"k": "perimeter", "sides": [9, 7, 9, 7], "show": "both", "units": True}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 7}],
        [{"k": "perimeter", "sides": [9, 4, 9, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "areatiles", "cols": 9, "rows": 4}],
        [{"k": "perimeter", "sides": [6, 4, 6, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 4}],
        [{"k": "perimeter", "sides": [10, 10, 10, 10], "show": "both", "units": True}, {"k": "array", "rows": 10, "cols": 10, "showTotal": True}, {"k": "grid", "cols": 10, "rows": 10}],
        [{"k": "perimeter", "sides": [9, 8, 9, 8], "show": "both", "units": True}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "grid", "cols": 11, "rows": 10}],
    ],
    "exit": [
        [{"k": "perimeter", "sides": [7, 4, 7, 4], "show": "both", "units": True}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 6}],
        [{"k": "perimeter", "sides": [10, 8, 10, 8], "show": "both", "units": True}, {"k": "array", "rows": 8, "cols": 10, "showTotal": True}, {"k": "grid", "cols": 10, "rows": 8}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 84, "rows": 12}, {"k": "array", "rows": 7, "cols": 12, "split": 10}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": 36, "unit": "inches"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "decimalgrid", "shaded": 25}),
        ({"k": "pvchart", "digits": 345, "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 345, "b": 6, "split": "place"}),
    ],
    "prereq": [
        ({"k": "areatiles", "cols": 5, "rows": 4}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "areatiles", "cols": 7, "rows": 6}, {"k": "grid", "cols": 7, "rows": 6}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 10, "rows": 8}, {"k": "grid", "cols": 10, "rows": 8}),
        ({"k": "areatiles", "cols": 8, "rows": 4}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "areatiles", "cols": 10, "rows": 8}, {"k": "grid", "cols": 10, "rows": 8}),
        ({"k": "areatiles", "cols": 6, "rows": 2}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 5, "rows": 5}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 8, "rows": 3}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}),
        ({"k": "areatiles", "cols": 5, "rows": 5}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "areatiles", "cols": 10, "rows": 8}, {"k": "grid", "cols": 10, "rows": 8}),
        ({"k": "areatiles", "cols": 9, "rows": 4}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 10, "rows": 10}, {"k": "grid", "cols": 10, "rows": 10}),
        ({"k": "areatiles", "cols": 9, "rows": 8}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 7, "rows": 4}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}),
        ({"k": "areatiles", "cols": 10, "rows": 8}, {"k": "grid", "cols": 10, "rows": 8}),
    ],
})
