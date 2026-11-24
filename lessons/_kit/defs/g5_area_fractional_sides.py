"""G5 · Find the area of a rectangle with fractional side lengths. Custom CCSS lesson (5.NF.B.4.B), batch 5.
No White Rose step. Sources: the CCSS standard (find the area of a rectangle with fractional side lengths by tiling it
with unit squares of the right unit fraction side lengths, and show that the area is the same as multiplying the side
lengths). The site data lists no EE for 5.NF.B.4.B; Tier 2 notes use the tiled unit square and counting.
Pictures: a unit square cut into columns and rows with the rectangle shaded, and plain rectangles with side lengths, our own."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import (area_rect, rect_sides, hstack, frame, vis, finish, warm_guide, N, guide, learn_guide)

AR = lambda c, r, sh: {"k": "array", "rows": r, "cols": c, "label": f"{sh} of {r*c} parts shaded"}
GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}
FB = lambda den, sh: {"k": "fractionbar", "den": den, "shaded": sh}
SQ = "square units"

L = dict(
    id="G5_Area_rectangle_fractional_sides", warm_h=30, check_h=46,
    tools=["grid", "fractionbar", "array", "multchart"],
    grade="Grade 5",
    title="Find the area of a rectangle with fractional side lengths",
    ican="I can find the area of a rectangle with fraction side lengths.",
    ccss="5.NF.B.4.B",
    wrm="Custom CCSS lesson · #59",
    student_intro="In this lesson we will find the area of rectangles with fraction side lengths.",
    warm4=[
        dict(q='<p class="big">8 × 6 =</p>', a="48", slide="8 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'<p class="big">5/6 − 2/6 = {BOX}</p>', a="3/6", slide="5/6 − 2/6 = ___", strand="Fractions", when="last month", calc=False),
        dict(q='<p class="big">0.6 × 4 =</p>', a="2.4", slide="0.6 × 4 = ___", strand="Decimals", when="last term", calc=True),
        dict(q='<p class="big">(5 + 3) × 2 =</p>', a="16", slide="(5 + 3) × 2 = ___", strand="Expressions", when="last month", calc=True),
    ],
    prereq=[
        dict(q=f'Find the area.<div class="vis">{rect_sides("4 cm", "3 cm", W=180, H=120)}</div>{frame(f"{BOX} cm²")}', a="12 cm²",
             slide="Find the area of a rectangle 4 cm by 3 cm."),
        dict(q='<p class="big">1/2 × 1/3 =</p>', a="1/6", slide="1/2 × 1/3 = ___", calc=True),
        dict(q='<p class="big">3/4 × 2/5 =</p>', a="6/20", slide="3/4 × 2/5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("area", "the space inside, in square units"), ("unit square", "a square with sides of 1 unit"), ("side length", "how long one side is")],
        svg=area_rect("3/4", "2/3"),
        rule="Area = length × width. The sides cut 1 unit square into equal parts. Count the shaded parts out of the parts in 1 unit square.",
        stem="The area is ___ × ___ = ___ square units.",
    ),
    ido=[
        dict(prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("1/2", "1/3"),
             work=frame(f'1/2 × 1/3 = {BOX} {SQ}'), a="1/6 square units"),
        dict(prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("3/4", "2/3"),
             work=frame(f'3/4 × 2/3 = {BOX} {SQ}'), a="6/12 square units (= 1/2)"),
        dict(prompt="Each square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("3/2", "2/3", units=2), multistep=False,
             work=frame(f'1 1/2 × 2/3 = {BOX} {SQ}'), a="6/6 = 1 square unit"),
    ],
    wedo=[
        dict(prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("2/3", "1/2"),
             work=frame(f'2/3 × 1/2 = {BOX} {SQ}'), a="2/6 square units"),
        dict(prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("3/5", "1/2"),
             work=frame(f'3/5 × 1/2 = {BOX} {SQ}'), a="3/10 square units"),
        dict(prompt="A tile is 3/4 m long and 1/2 m wide. Find its area.", svg=rect_sides("3/4 m", "1/2 m", W=255, H=170),
             work=frame(f'{BOX} m²'), a="3/8 m²"),
        dict(prompt="Each square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("5/4", "1/2", units=2), multistep=False,
             work=frame(f'1 1/4 × 1/2 = {BOX} {SQ}'), a="5/8 square units"),
    ],
    youdo=[
        dict(stars=1, prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("1/2", "1/4"),
             work=frame(f'1/2 × 1/4 = {BOX} {SQ}'), a="1/8 square units"),
        dict(stars=1, prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("2/3", "1/3"),
             work=frame(f'2/3 × 1/3 = {BOX} {SQ}'), a="2/9 square units"),
        dict(stars=1, prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("3/4", "1/2"),
             work=frame(f'3/4 × 1/2 = {BOX} {SQ}'), a="3/8 square units"),
        dict(stars=2, prompt="Find the area of the rectangle.", svg=rect_sides("2/5 m", "1/2 m", W=160, H=200), work=frame(f'{BOX} m²'), a="2/10 m² (= 1/5 m²)"),
        dict(stars=2, prompt="Find the area of the square.", svg=rect_sides("3/4 ft", "3/4 ft", W=190, H=190), work=frame(f'{BOX} ft²'), a="9/16 ft²"),
        dict(stars=2, prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("4/5", "2/3"),
             work=frame(f'4/5 × 2/3 = {BOX} {SQ}'), a="8/15 square units"),
        dict(stars=3, prompt="A mat is 1 1/2 m long and 1/2 m wide. Find its area.", svg=rect_sides("1 1/2 m", "1/2 m", W=330, H=120),
             work=frame(f'{BOX} m²'), a="3/4 m² (3/2 × 1/2 = 3/4)"),
        dict(stars=3, prompt="Rectangle A is 1/2 m by 1/2 m. Rectangle B is 1/4 m by 1 m. Compare the areas. Circle.",
             svg=hstack(rect_sides("1/2 m", "1/2 m", W=130, H=130, name="A"), rect_sides("1 m", "1/4 m", W=260, H=65, name="B", fill="#cfe3f7"), gap=30),
             work=choices(["A", "B", "the same"]), a="the same (both are 1/4 m²)"),
    ],
    exit=[
        dict(wide=True, prompt="Square: 1 unit by 1 unit. Find the shaded area.", svg=area_rect("2/3", "3/4"),
             work=frame(f'2/3 × 3/4 = {BOX} {SQ}'), a="6/12 square units (= 1/2)"),
        dict(wide=True, prompt="A card is 3/5 m long and 1/2 m wide. Find its area.", svg=rect_sides("3/5 m", "1/2 m", W=240, H=200),
             work=frame(f'{BOX} m²'), a="3/10 m²"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NF.B.4.B"
L["guide_url"] = ""
L["guide"] = guide(
    one="The area of a rectangle with fraction sides is length × width: multiply the numerators and the denominators, and check by counting parts of a unit square.",
    dnm="the denominator of the area is the number of small parts in 1 unit square; the numerator is the number of shaded parts.",
    model="One unit square cut into columns (the length's denominator) and rows (the width's denominator), the rectangle shaded from the bottom left.",
    avoid="Adding the sides (that is part of the perimeter). Say: “Area: multiply.”",
    strands=["multiply facts", "subtract fractions", "decimals", "expressions"],
    checks=["Area of a 4 cm by 3 cm rectangle: 12 cm².", "1/2 × 1/3 = 1/6.", "3/4 × 2/5 = 6/20."],
    gate="if students add the sides for area, practice whole number areas on grid paper first.",
    vocab=[("area", "the space inside, in square units"), ("unit square", "a square with sides of 1 unit"), ("side length", "how long one side is")],
    words=["“How many parts in the unit square?”", "“How many parts are shaded?”", "“Multiply the side lengths. Do you get the same?”"],
    routine="Count the columns and rows in the unit square. Count the shaded parts. Multiply the sides. Check both match.",
    route=["1/2 × 1/3: 1 shaded of 6 parts.", "3/4 × 2/3: 6 shaded of 12 parts.", "1 1/2 × 2/3 on 2 unit squares: 6 parts of 6 = 1."],
    ido_watch=["<b>Counting all the parts in the picture as the denominator (2 unit squares):</b> “Count the parts in ONE unit square.”"],
    talk="A counts the parts in the unit square, B counts the shaded parts. Both say: “The area is ___ × ___ = ___ square units.”",
    wedo_watch=["<b>Adding numerators and denominators:</b> “Area: multiply.”"],
    stuck="Give the tiled unit square and let students color the rectangle part by part.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and fraction bars on the tables.",
    skip="Protect: count parts of 1 unit square, then multiply. Leave the ★★★ mat and compare problems for later.",
    exits=["2/3 × 3/4 = 6/12. Shows: area from the tiled picture.", "3/5 × 1/2 = 3/10 m². Shows: area without a picture."],
    show="“A rectangle is 2/5 m by 2/3 m. Find its area.” (4/15 m².)",
    stems="“The area is ___ × ___ = ___ square units.” “There are ___ parts in 1 unit square. ___ are shaded.”",
    support="Unit squares cut into columns and rows, grid paper, and colored pencils.",
)
L["warm_guide"] = warm_guide(["multiply facts", "subtract fractions", "decimals", "expressions"], "Give a multiplication chart for box 1 and fraction bars for box 2.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find the area of a rectangle with fraction sides.",
    point="Area = length × width, also for fractions. Check by counting the parts of 1 unit square.",
    ell="Pre-teach area, unit square, side length. Trace the sides with a finger. Frame: “The area is ___ × ___ = ___.”",
    student="“Area is length times width.” Choral, partner, alone.",
    tier2="No EE is listed for 5.NF.B.4.B. Use a paper unit square: fold it into columns and rows and color the rectangle.",
    watch="Adding the sides. Response: “Area is the space inside. Multiply.”")

finish(L, {
    "prereq": [
        N("We find the area of a 4 cm by 3 cm rectangle.", "Area counts unit squares: 4 rows of 3 squares.", ["Read the sides: 4 cm and 3 cm.", "4 × 3 = 12.", "Write 12 cm²."],
          "Frame: “The area is 4 × 3 = ___ cm².”", "Draw it on grid paper and count the squares.", "Adding: 7 or 14. Response: “Area is inside. Multiply.”",
          tools=[GR(4, 3)], stuck="Gate: count the squares on grid paper first."),
        N("We multiply 1/2 by 1/3.", "Halves and thirds split the square into 2 × 3 = 6 equal parts; 1 × 1 part is shaded.", ["1 × 1 = 1.", "2 × 3 = 6.", "Write 1/6."],
          "Frame: “1 times 1 is 1. 2 times 3 is 6.”", "Fold a paper square in half, then in thirds.", "Writing 2/5 (adding). Response: “Multiply, do not add.”",
          tools=[AR(2, 3, 1)]),
        N("We multiply 3/4 by 2/5.", "The sides cut the unit square into 4 × 5 = 20 parts; 3 × 2 = 6 are shaded.", ["3 × 2 = 6.", "4 × 5 = 20.", "Write 6/20."],
          "Frame: “3 times 2 is ___. 4 times 5 is ___.”", "Multiplication chart for 4 × 5.", "Writing 5/9. Response: “Multiply, do not add.”",
          tools=[AR(4, 5, 6), {"k": "multchart", "col": 4}]),
    ],
    "ido": [
        N("We find the shaded area: 1/2 by 1/3.", "The unit square is cut into 6 equal parts and 1 is shaded, so the area is 1/6.", ["Count the parts in the unit square: 6.", "Count the shaded parts: 1.", "1/2 × 1/3 = 1/6."],
          "Point to columns, then rows. Frame: “There are 6 parts. 1 is shaded.”", "Color the shaded part on a paper square.",
          "Writing 1/5. Response: “Count every part in the square.”", tools=[AR(2, 3, 1)], say="“How many parts in 1 unit square?”", student="“The area is 1/2 × 1/3 = 1/6 square units.”"),
        N("We find the shaded area: 3/4 by 2/3.", "4 columns × 3 rows = 12 equal parts; 3 × 2 = 6 are shaded.", ["Count the parts: 4 × 3 = 12.", "Count the shaded parts: 3 × 2 = 6.", "3/4 × 2/3 = 6/12."],
          "Frame: “There are 12 parts. 6 are shaded.”", "Cover the unshaded parts with paper.", "Counting only one row. Response: “Count all the shaded parts.”",
          tools=[AR(4, 3, 6)]),
        N("We find the shaded area: 1 1/2 by 2/3.", "The parts are sixths of ONE unit square; 6 sixths are shaded, so the area is 1.", ["1 unit square has 2 × 3 = 6 parts.", "Count the shaded parts: 6.", "Area = 6/6 = 1 square unit."],
          "Frame: “1 unit square has ___ parts.”", "Outline 1 unit square in color.", "Writing 6/24 (all 4 squares). Response: “The denominator is the parts in ONE unit square.”",
          tools=[AR(3, 2, 6)]),
    ],
    "wedo": [
        N("We find the shaded area: 2/3 by 1/2.", "3 columns × 2 rows = 6 parts in the square; 2 are shaded.", ["Parts in the unit square: 3 × 2 = 6.", "Shaded: 2.", "Write 2/6."],
          "Partners say: “There are 6 parts. 2 are shaded.”", "Color the parts.", "Writing 2/5. Response: “Count all 6 parts.”", tools=[AR(3, 2, 2)]),
        N("We find the shaded area: 3/5 by 1/2.", "5 columns × 2 rows = 10 parts; 3 are shaded.", ["Parts: 5 × 2 = 10.", "Shaded: 3.", "Write 3/10."],
          "Frame: “The area is ___ square units.”", "Count the columns with a finger: 5.", "Writing 3/7 (adding). Response: “Multiply the denominators.”", tools=[AR(5, 2, 3)]),
        N("We find the area of a tile 3/4 m by 1/2 m.", "Picture it in a 1 m square: 4 × 2 = 8 parts, 3 × 1 = 3 shaded.", ["Write 3/4 × 1/2.", "3 × 1 = 3, 4 × 2 = 8.", "Write 3/8 m²."],
          "Pre-teach “tile” and “m²” (square meters).", "Draw a unit square: 4 columns, 2 rows, shade 3.", "Writing 5/4 (adding the sides). Response: “Area: multiply.”",
          tools=[AR(4, 2, 3)]),
        N("We find the shaded area: 1 1/4 by 1/2.", "Name the parts by ONE unit square (8 parts), not the whole picture; 5 are shaded.", ["1 unit square: 4 × 2 = 8 parts.", "Shaded: 5.", "Write 5/8."],
          "Frame: “1 unit square has ___ parts.”", "Outline 1 unit square in color.", "Writing 5/16. Response: “Count the parts in ONE unit square.”", tools=[AR(5, 1, 5)]),
    ],
    "youdo": [
        N("We find the shaded area: 1/2 by 1/4.", "★ 2 × 4 = 8 equal parts; 1 is shaded.", ["Parts: 2 × 4 = 8.", "Shaded: 1.", "Write 1/8."],
          "Frame: “There are ___ parts. ___ is shaded.”", "Color the part.", "Writing 1/6 (adding 2 + 4). Response: “Count the parts: 2 columns, 4 rows. 2 × 4 = 8.”", tell="“Count all the parts in the big square first.”", tools=[AR(2, 4, 1)]),
        N("We find the shaded area: 2/3 by 1/3.", "★ 3 × 3 = 9 equal parts; 2 × 1 = 2 are shaded.", ["Parts: 3 × 3 = 9.", "Shaded: 2.", "Write 2/9."],
          "Frame: “The area is ___ square units.”", "Count the rows with a finger.", "Writing 2/6 (adding 3 + 3). Response: “3 columns and 3 rows: 3 × 3 = 9 parts.”", tell="“Count the columns and the rows.”", tools=[AR(3, 3, 2)]),
        N("We find the shaded area: 3/4 by 1/2.", "★ 4 × 2 = 8 equal parts; 3 × 1 = 3 are shaded.", ["Parts: 4 × 2 = 8.", "Shaded: 3.", "Write 3/8."],
          "Frame: “3/4 × 1/2 = ___.”", "Color the shaded parts.", "Writing 3/6 (adding 4 + 2). Response: “Multiply the denominators: 4 × 2 = 8 parts.”", tell="“Check: multiply the sides. Do you get the same?”", tools=[AR(4, 2, 3)]),
        N("We find the area: 2/5 m by 1/2 m.", "★★ Picture it in a 1 m square: 5 × 2 = 10 parts, 2 × 1 = 2 shaded.", ["2 × 1 = 2.", "5 × 2 = 10.", "Write 2/10 m²."],
          "Frame: “The area is ___ m².”", "Draw a unit square: 5 columns, 2 rows.", "Writing 3/7. Response: “Multiply, do not add.”",
          tell="“No picture: multiply the numerators and the denominators.”", tools=[AR(5, 2, 2)]),
        N("We find the area of a square: 3/4 ft by 3/4 ft.", "★★ In a 1 ft square: 4 × 4 = 16 parts, 3 × 3 = 9 shaded.", ["3 × 3 = 9.", "4 × 4 = 16.", "Write 9/16 ft²."],
          "Pre-teach “ft” = feet. Frame: “The area is ___ ft².”", "Draw 4 by 4 parts, shade 3 by 3.", "Writing 6/8 (adding). Response: “Multiply.”",
          tell="“A square has two equal sides.”", tools=[AR(4, 4, 9)]),
        N("We find the shaded area: 4/5 by 2/3.", "★★ 5 × 3 = 15 equal parts; 4 × 2 = 8 are shaded.", ["Parts: 5 × 3 = 15.", "Shaded: 4 × 2 = 8.", "Write 8/15."],
          "Frame: “There are 15 parts. ___ are shaded.”", "Count in rows: 4, 8.", "Writing 6/8 (adding). Response: “Area: multiply. 4 × 2 shaded, 5 × 3 parts.”", tell="“Count the shaded parts row by row.”", tools=[AR(5, 3, 8)]),
        N("We find the area of a mat: 1 1/2 m by 1/2 m.", "★★★ 1 1/2 is 3 halves, so the mat is 3 halves by 1 half: 3/4.", ["1 1/2 = 3/2.", "3/2 × 1/2 = 3/4.", "Write 3/4 m²."],
          "Frame: “1 1/2 is ___ halves.”", "Draw 2 unit squares side by side.", "Writing 1 1/4 (keeps the 1 and multiplies only 1/2 × 1/2). Response: “The whole 1 is also multiplied by 1/2. Change 1 1/2 to 3/2 first.”",
          tell="“Look out for the mixed number. Change it to halves.”", tools=[{"k": "mixedfrac", "whole": 1, "num": 1, "den": 2}]),
        N("We compare the areas of A and B.", "★★★ Find each area: 1/2 × 1/2 = 1/4 and 1/4 × 1 = 1/4. Same area, different shape.", ["A: 1/2 × 1/2 = 1/4.", "B: 1/4 × 1 = 1/4.", "Circle the same."],
          "Frame: “A is ___ m². B is ___ m².”", "Draw both in a unit square.", "Choosing B because it is longer. Response: “Find each area first.”",
          tell="“Find both areas. Then compare.”", tools=[AR(2, 2, 1), AR(4, 1, 1)]),
    ],
    "exit": [
        N("We find the shaded area: 2/3 by 3/4.", "4 × 3 = 12 equal parts; 3 × 2 = 6 are shaded.", ["Parts: 3 × 4 = 12.", "Shaded: 6.", "Write 6/12."],
          "Remind once: count the parts in the unit square.", "Allow color pencils.", "Writing 6/7. Response: “Count all the parts in the unit square: 3 × 4.” Note who adds.", reveals="Links the tiled picture to multiplying."),
        N("We find the area of a card: 3/5 m by 1/2 m.", "Picture it in a 1 m square: 5 × 2 = 10 parts, 3 × 1 = 3 shaded.", ["3 × 1 = 3.", "5 × 2 = 10.", "Write 3/10 m²."],
          "Read the problem aloud once.", "Allow a blank unit square to draw.", "Writing 4/7. Response: “Area: multiply the numerators and the denominators.” Note who adds the sides.", reveals="Finds the area without a picture."),
    ],
})
