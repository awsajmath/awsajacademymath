"""G2 · Calculate perimeter (WRM Y3 Spring Block 2 Step 12; site block 5 step 12).
Sources: the step's teaching slides (flashback: 30 mm = 3 cm, two ways to add 9 + 3 + 9 + 3, the difference between 9
and 5; a 5 cm by 4 cm rectangle on squared paper; a 7 cm by 30 mm rectangle (convert first); a turned rectangle where
Tiny adds only 2 sides; three ways to add the sides of a rectangle; which shapes have a perimeter of 12 cm; an L-shape on
squared paper; a missing side from the perimeter), the worksheet (rectangles in cm, mm and m; Rosie and Eva; tick the
shapes with a perimeter of 16 cm; rectilinear shapes; order shapes by perimeter; side a of a rectangle with perimeter
18 cm) and its Guide D. Simplified for SPED/ELL: label every side first (opposite sides of a rectangle are equal), add
each side once, write the unit. Shapes are our own drawings (_b019.shape), drawn to scale."""
import svg
from lessons import BOX, choices, coins_svg
from defs._cc_b5 import guide, finish5, warm_note
from defs._wk14g3 import Q, frame, learn_note2
from defs._b019 import shape, rect, turned, kite, AT, ATC, SH, RUL, BMP

big = lambda t: f'<p class="big">{t}</p>'
CV = lambda v, ans: {"k": "convert", "from": "mm", "to": "cm", "value": v, "answer": ans}
LSH = [(0, 0), (2, 0), (2, 3), (5, 3), (5, 5), (0, 5)]
LSH2 = [(0, 0), (3, 0), (3, 3), (6, 3), (6, 5), (0, 5)]
L_CELLS = [[x, y] for x in range(5) for y in range(5) if not (x >= 2 and y < 3)]
L2_CELLS = [[x, y] for x in range(6) for y in range(5) if not (x >= 3 and y < 3)]

L = dict(
    id="G2_Calculate_perimeter", warm_h=30, check_h=46,
    tools=["areatiles", "ruler", "shapes2d", "convert", "barmodel"],
    grade="Grade 2",
    title="Calculate perimeter",
    ican="I can find the perimeter. I add every side once.",
    ccss="2.MD.B.5, 3.MD.D.8",
    wrm="WRM Year 3 · Spring Block 2 · Step 12",
    student_intro="In this lesson we will find the perimeter of shapes. We will add every side once.",
    warm4=[
        dict(q='<p class="big">8 + 7 =</p>', a="15", slide="8 + 7 = ___", strand="Add", when="fluency", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1], grade="Grade 2")}</div>' + frame(f'{BOX} dirhams'), a="26 dirhams",
             slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
        dict(q=f'Write the number.<div class="vis">{svg.base10_hto(2, 4, 3, s=9)}</div>' + frame(f'{BOX}'), a="243",
             slide="2 hundreds, 4 tens, 3 ones. Write the number.", strand="Place value", when="last term", calc=False),
        dict(q=f'Complete.<div class="vis">{svg.dot_array(4, 3)}</div>' + frame(f'4 × 3 = {BOX}'), a="12",
             slide="4 rows of 3. 4 × 3 = ___", strand="Multiply", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Complete.' + frame(f'30 mm = {BOX} cm'), a="3", slide="30 mm = ___ cm"),
        dict(q=f'Add.' + frame(f'9 + 3 + 9 + 3 = {BOX}'), a="24", slide="9 + 3 + 9 + 3 = ___"),
        dict(q=f'Count the 1 cm sides all the way around.<div class="vis">{rect(3, 2, None, None, ppu=56, grid=True)}</div>' + frame(f'{BOX} cm'),
             a="10 cm", slide="Count the 1 cm sides all the way around the rectangle. ___ cm"),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around a shape"), ("side", "a straight edge of a shape"),
               ("opposite sides", "sides across from each other; in a rectangle they are equal")],
        svg=svg.stack(rect(5, 2, "5 cm", "2 cm", ppu=46, all4=True), f'<svg width="420" height="50" viewBox="0 0 420 50"><text x="210" y="38" font-family="Andika, sans-serif" font-size="32" font-weight="700" text-anchor="middle">5 + 2 + 5 + 2 = 14 cm</text></svg>'),
        rule="Label every side. Opposite sides of a rectangle are equal. Add each side once. Write the unit.",
        stem="The perimeter is ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter of the rectangle.", svg=rect(5, 4, "5 cm", "4 cm", ppu=56, all4=True, grid=True),
             work=frame(f'{BOX} cm'), a="18 cm (5 + 4 + 5 + 4)"),
        dict(prompt="Find the perimeter. Label every side first.", svg=rect(7, 3, "7 cm", "3 cm", ppu=58),
             work=frame(f'{BOX} cm'),
             a="20 cm all 3 ways: 7 + 3 + 7 + 3 = 20; 7 × 2 = 14 and 3 × 2 = 6, 14 + 6 = 20; 7 + 3 = 10, 10 + 10 = 20"),
        dict(prompt="Find the perimeter of the shape.", svg=shape(LSH, ["2 cm", "3 cm", "3 cm", "2 cm", "5 cm", "5 cm"], ppu=50, grid=True),
             work=frame(f'2 + 3 + 3 + 2 + 5 + 5 = {BOX} cm'), a="20 cm (6 sides)"),
    ],
    wedo=[
        dict(prompt="1. Write 30 mm in cm. 2. Find the perimeter.", svg=rect(7, 3, "7 cm", "30 mm", ppu=52, fill="green"),
             work=frame(f'30 mm = {BOX} cm') + frame(f'{BOX} cm'), a="30 mm = 3 cm. 7 + 3 + 7 + 3 = 20 cm"),
        dict(prompt="Tiny says, “The perimeter is 8 cm.” Is Tiny correct?", svg=turned(2, 6, 35, ["2 cm", None, None, "6 cm"], ppu=34, fill="yellow"),
             work=choices(["Yes", "No"]) + frame(f'{BOX} cm'), a="No. Tiny added only 2 sides. 2 + 6 + 2 + 6 = 16 cm"),
        dict(prompt="Circle the shapes with a perimeter of 12 cm.",
             svg=svg.stack(svg.side_by_side(rect(5, 1, "5 cm", "1 cm", ppu=40, name="A", fs=30), rect(3, 3, "3 cm", None, ppu=40, ticks=(0, 1, 2, 3), name="B", fill="pink", fs=30), gap=16),
                           rect(4, 3, "4 cm", "3 cm", ppu=40, name="C", fill="green", fs=30), gap=6),
             work=choices(["A", "B", "C"]), a="A (5 + 1 + 5 + 1 = 12) and B (3 + 3 + 3 + 3 = 12). C is 14 cm."),
        dict(prompt="The perimeter is 12 cm. Find the missing side.", svg=rect(4, 2, "4 cm", "?", ppu=60, fill="purple"),
             work=frame(f'12 − 8 = {BOX}') + frame(f'{BOX} cm'), a="8, 4, so the missing side is 2 cm (2 + 2 = 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter.", svg=rect(5, 3, "5 cm", "3 cm", ppu=56, all4=True, fill="green"),
             work=frame(f'{BOX} cm'), a="16 cm (5 + 3 + 5 + 3)"),
        dict(stars=1, prompt="Find the perimeter.", svg=rect(4, 2, "40 mm", "20 mm", ppu=60, fill="purple"),
             work=frame(f'{BOX} mm'), a="120 mm (40 + 20 + 40 + 20)"),
        dict(stars=1, prompt="Find the perimeter of the square.", svg=rect(3, 3, "5 m", None, ppu=60, ticks=(0, 1, 2, 3), fill="pink"),
             work=frame(f'{BOX} m'), a="20 m (5 + 5 + 5 + 5)"),
        dict(stars=2, prompt="Rosie says 10 cm. Eva says 20 cm. Who is correct?", svg=rect(6, 4, "6 cm", "4 cm", ppu=48),
             work=choices(["Rosie", "Eva"]) + frame(f'{BOX} cm'), a="Eva. 6 + 4 + 6 + 4 = 20 cm. Rosie added only 2 sides."),
        dict(stars=2, wide=True, prompt="Circle the shapes with a perimeter of 16 cm.",
             svg=svg.side_by_side(rect(6, 2, "6 cm", "2 cm", ppu=32, name="A", fs=26), rect(4, 4, "40 mm", None, ppu=32, ticks=(0, 1, 2, 3), name="B", fill="pink", fs=26),
                                  rect(5, 2, "5 cm", "2 cm", ppu=32, name="C", fill="green", fs=26), gap=20),
             work=choices(["A", "B", "C"]), a="A (6 + 2 + 6 + 2 = 16) and B (40 mm = 4 cm, 4 × 4 = 16). C is 14 cm."),
        dict(stars=2, prompt="Find the perimeter of the shape.", svg=shape(LSH2, ["3 cm", "3 cm", "3 cm", "2 cm", "6 cm", "5 cm"], ppu=50, fill="orange"),
             work=frame(f'{BOX} cm'), a="22 cm (3 + 3 + 3 + 2 + 6 + 5)"),
        dict(stars=3, prompt="The perimeter is 18 cm. Find side a.", svg=rect(6, 3, "6 cm", "a", ppu=54, fill="green"),
             work=frame(f'a = {BOX} cm'), a="a = 3 cm (6 + 6 = 12, 18 − 12 = 6, 3 + 3 = 6)"),
        dict(stars=3, wide=True, prompt="Order the shapes by perimeter. Start with the greatest.",
             svg=svg.side_by_side(rect(4, 3, "4 cm", "3 cm", ppu=32, name="A", fs=26), kite(2, 6, ppu=30, name="B", fill="yellow", fs=26),
                                  rect(2, 2, "2 cm", None, ppu=32, ticks=(0, 1, 2, 3), name="C", fill="pink", fs=26), gap=26),
             work=frame(f'{BOX}&nbsp;&nbsp;{BOX}&nbsp;&nbsp;{BOX}'), a="B (16 cm), A (14 cm), C (8 cm)"),
    ],
    exit=[
        dict(wide=True, prompt="A rectangle is 7 cm by 4 cm. Find the perimeter.", work=frame(f'{BOX} cm'), a="22 cm"),
        dict(wide=True, prompt="A square has a perimeter of 20 cm. Find one side.", work=frame(f'{BOX} cm'), a="5 cm (5 + 5 + 5 + 5 = 20)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 12 · Calculate perimeter"
L["guide_url"] = "https://drive.google.com/file/d/1SSmKeR17yc4dRzVpuQeuwJkrwc9iCpm3/view"
STRANDS = ["add facts", "money", "place value", "multiply"]
L["guide"] = guide(
    one="The perimeter is the distance all the way around a shape: label every side, then add each side once: “The perimeter is ___ cm.”",
    dnm="label the sides with no number first (“opposite sides of a rectangle are equal”), cross each side off as you add it, and write the unit. Same unit first: 30 mm = 3 cm.",
    model="A labelled shape drawn to scale (on squared paper first); tick each side as you add it.",
    avoid="Teaching “2 × (length + width)” as a rule; mixing cm and mm; confusing perimeter with area (squares inside).",
    strands=STRANDS,
    checks=["30 mm = 3 cm.", "9 + 3 + 9 + 3 = 24.", "Count the 1 cm sides around a 3 by 2 rectangle: 10 cm."],
    gate="if students cannot trace and count around a shape on squared paper, go back to “What is perimeter?”: finger-trace a book, count the 1 cm sides.",
    vocab=[("perimeter", "the distance all the way around a shape"), ("side", "a straight edge of a shape"),
           ("opposite sides", "sides across from each other; in a rectangle they are equal")],
    words=["“Are all the sides in the same unit?”", "“Which sides have no number? Opposite sides are equal.”",
           "“Add each side once. Cross it off.”", "“What other way can you add them? Same answer?”"],
    routine="Read it, label every side, add each side once, say the perimeter with the unit.",
    route=["5 cm by 4 cm on squared paper: 18 cm.", "7 cm by 3 cm, 3 ways: 20 cm.", "L-shape, 6 sides: 20 cm."],
    ido_watch=["<b>Adds only 2 sides (7 + 3 = 10):</b> “A rectangle has 4 sides. Point to each one.”",
               "<b>Misses a side on the L-shape:</b> “Count the sides first: 6. Cross each one off.”"],
    talk="Partner A points to each side and says its length; partner B writes it in the number sentence. Swap for the next shape.",
    wedo_watch=["<b>7 + 30 + 7 + 30 = 74:</b> “Same unit first. 30 mm is 3 cm.”",
                "<b>Missing side 8 cm (12 − 4):</b> “There are two 4 cm sides. 4 + 4 = 8 first.”"],
    stuck="Give a shape with all 4 sides labelled and a ruler to check; then cover one label.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and squared paper on the tables.",
    skip="Protect: label every side, add each once, write the unit (squares and rectangles). Leave the missing side and the order problem until adding all sides is secure.",
    exits=["22 cm. Shows: adds all 4 sides and writes the unit.", "5 cm. Shows: works back from the perimeter of a square."],
    show="True or false: “There is more than one way to find the perimeter of a rectangle.” (True: 4 + 5 + 4 + 5 = 18 and 9 + 9 = 18.)",
    stems="“Opposite sides are equal, so this side is ___ cm.” “The perimeter is ___ cm.” “The missing side is ___ cm because ___.”",
    support="Rulers, squared paper and shapes with labelled sides; a tick for each side added.",
)
L["warm_guide"] = warm_note(STRANDS, "Give counters for box 1, play dirham coins for box 2, base 10 blocks for box 3 and a multiplication chart for box 4.")
L["learn_guide"] = learn_note2(
    ["perimeter", "side", "opposite sides"], "Perimeter = the distance all the way around. Label every side, then add each side once.",
    "“Trace all the way around. That is the perimeter.”", "“The perimeter is ___ cm.”",
    "Trace the edge of a real book with a finger. Lay a ruler along each side.",
    "Counting the squares inside. Response: “Perimeter is the path around. Trace the edge.”",
    ["perimeter", "side", "rectangle", "length"])

finish5(L, {
    "prereq": [
        Q("In this problem we write 30 mm in cm.", "10 mm = 1 cm.", ["10 mm is 1 cm.", "Count in 10s: 10, 20, 30.", "30 mm = 3 cm."],
          "“How many 10s in 30?”", "“30 mm = ___ cm.”", "Show 1 cm on a ruler: 10 small marks.", "Count the mm marks on a ruler in 10s.",
          "Writing 300. Response: “10 mm make 1 cm. Count in 10s.”", [CV(30, 3), RUL(3)], words=["centimeter", "length"],
          stuck="Gate: if units are mixed, convert first (Guide D)."),
        Q("In this problem we add 9 + 3 + 9 + 3.", "Add in any order: 9 + 3 = 12, 12 + 12 = 24.", ["Add 9 + 3 = 12.", "Add 9 + 3 = 12 again.", "12 + 12 = 24."],
          "“Find 2 ways to add.”", "“9 + 3 is ___. Double it.”", "Point to each number as you add.", "Use a number line in 1s.",
          "Missing a number (21). Response: “Cross off each number as you add it.”", [BMP(24, [9, 3, 9, 3], "?"), {"k": "numberline", "from": 0, "to": 24, "jumps": [[0, 9, "+9"], [9, 12, "+3"], [12, 21, "+9"], [21, 24, "+3"]]}],
          words=["add", "total"]),
        Q("In this problem we count the 1 cm sides around a rectangle.", "Perimeter: count the sides of the squares on the edge.",
          ["Start at a corner.", "Count each 1 cm side around the edge.", "Stop back at the corner: 10 cm."],
          "“Trace with your finger. Count each 1 cm.”", "“The perimeter is ___ cm.”", "Trace the edge in the air.", "Put a counter on each 1 cm side.",
          "Counting the squares inside (6). Response: “Count around the edge, not inside.”", [AT(3, 2)], words=["perimeter"]),
    ],
    "ido": [
        Q("In this problem we find the perimeter of a 5 cm by 4 cm rectangle.", "Add all 4 sides once.",
          ["Point to each side and read it.", "Write 5 + 4 + 5 + 4.", "Add: 9 + 9 = 18.", "Write 18 cm."],
          "“Have I used every side once?”", "“The perimeter is ___ cm.”", "Trace each side as you say its length.", "Tick each side on the picture.",
          "Adding 5 + 4 only. Response: “A rectangle has 4 sides. Point to each one.”", [AT(5, 4), RUL(5)], words=["perimeter", "rectangle"]),
        Q("In this problem we find the perimeter 3 ways.", "Opposite sides are equal; 3 ways, same answer.",
          ["Label the 2 sides with no number.", "Add all 4: 7 + 3 + 7 + 3 = 20.", "Double each: 14 + 6 = 20.", "Add 7 + 3, then double: 20."],
          "“Opposite sides are equal. So this side is also 7 cm.”", "“Opposite sides are equal, so this side is ___ cm.”",
          "Gesture across: this side and this side.", "Write 7 and 3 on the empty sides first.",
          "Leaving 2 sides out (10 cm). Response: “Label every side first.”", [AT(7, 3), SH("rectangle")], words=["rectangle", "side", "equal"]),
        Q("In this problem we find the perimeter of an L-shape.", "Add all 6 sides once.",
          ["Count the sides: 6.", "Start at the top. Go around.", "Add: 2 + 3 + 3 + 2 + 5 + 5.", "Write 20 cm."],
          "“Cross each side off as you add it.”", "“The shape has ___ sides. The perimeter is ___ cm.”", "Point and count the sides first.",
          "Number the sides 1 to 6 before adding.", "Missing a side (15 cm). Response: “Count the sides: 6. Did you add 6 numbers?”",
          [ATC(L_CELLS)], words=["perimeter", "side"]),
    ],
    "wedo": [
        Q("In this problem we change 30 mm to cm. Then we find the perimeter.", "Same unit first.",
          ["30 mm = 3 cm.", "Label all 4 sides: 7, 3, 7, 3.", "Add: 20 cm."],
          "“Are all the sides in the same unit?”", "“I changed 30 mm to ___ cm first.”", "Circle the two units: cm and mm.", "Use a ruler to show 30 mm = 3 cm.",
          "Adding 7 + 30 + 7 + 30. Response: “Same unit first. 30 mm is 3 cm.”", [CV(30, 3), AT(7, 3)], words=["centimeter", "convert"]),
        Q("In this problem we check Tiny. Tiny says the perimeter is 8 cm.", "Tiny added only 2 sides.",
          ["Label the other 2 sides: 2 cm and 6 cm.", "Add: 2 + 6 + 2 + 6 = 16.", "Circle No."],
          "“A turned rectangle still has 4 sides.”", "“Tiny is not correct. The perimeter is ___ cm.”", "Turn a paper rectangle in your hands.",
          "Give a paper rectangle to turn and trace.", "Agreeing with 8 cm. Response: “Count the sides: 4. Did Tiny add 4?”",
          [AT(2, 6), {"k": "shapes2d", "shapes": [{"name": "rectangle", "rotate": 35}], "show": ["sides"]}], words=["rectangle", "side"]),
        Q("In this problem we find the shapes with a perimeter of 12 cm.", "Find each perimeter, then compare with 12.",
          ["A: 5 + 1 + 5 + 1 = 12.", "B: 3 + 3 + 3 + 3 = 12.", "C: 4 + 3 + 4 + 3 = 14.", "Circle A and B."],
          "“Find each perimeter. Is it 12 cm?”", "“Shape ___ has a perimeter of ___ cm.”", "Partners take one shape each.", "Do A first. Then B.",
          "Circling only A. Response: “A square has 4 equal sides: 3 + 3 + 3 + 3.”", [AT(5, 1), AT(3, 3), AT(4, 3)], words=["square", "rectangle"]),
        Q("In this problem we find a missing side. The perimeter is 12 cm.", "Take away the known sides, then share the rest in 2.",
          ["Two sides are 4 cm: 4 + 4 = 8.", "12 − 8 = 4 left.", "4 is 2 + 2.", "The missing side is 2 cm."],
          "“How can you find the side with no number?”", "“The missing side is ___ cm because ___.”", "Act it out with 12 cubes in a ring.",
          "Use a 12 cm string to make the rectangle.", "Writing 8 cm (12 − 4). Response: “There are two 4 cm sides. Take both away.”",
          [BMP(12, [4, 4, "?", "?"], 2), AT(4, 2)], words=["perimeter", "subtract"]),
    ],
    "youdo": [
        Q("In this problem we find the perimeter of a 5 cm by 3 cm rectangle.", "★ Add all 4 sides.", ["Read the 4 sides.", "Add: 5 + 3 + 5 + 3.", "Write 16 cm."],
          "“Add each side once.”", "“The perimeter is ___ cm.”", "Point to each side.", "Tick each side as you add it.",
          "Writing 8. Response: “Did you add all 4 sides?”", [AT(5, 3)], words=["perimeter"], tell="“Tick each side as you add it.”"),
        Q("In this problem we find the perimeter in mm.", "★ Same method in mm.", ["Label the 2 empty sides: 40 mm and 20 mm.", "Add: 40 + 20 + 40 + 20.", "Write 120 mm."],
          "“The unit is mm. Write mm.”", "“The perimeter is ___ mm.”", "Point to “mm” on each side.", "Add the tens: 4 + 2 + 4 + 2 = 12 tens.",
          "Writing 60 mm (2 sides). Response: “Label the other 2 sides first.”", [AT(4, 2), CV(120, 12)], words=["perimeter", "length"],
          tell="“Label the 2 sides with no number first.”"),
        Q("In this problem we find the perimeter of a square.", "★ A square has 4 equal sides.", ["Each side is 5 m.", "Add: 5 + 5 + 5 + 5.", "Write 20 m."],
          "“The marks show equal sides.”", "“A square has 4 equal sides. The perimeter is ___ m.”", "Trace the 4 equal sides.", "Count in 5s: 5, 10, 15, 20.",
          "Writing 5 m. Response: “That is one side. Add all 4.”", [AT(5, 5), SH("square")], words=["square", "meter"], tell="“All 4 sides are 5 m.”"),
        Q("In this problem we check Rosie and Eva.", "★★ Rosie added only 2 sides.", ["Label all 4 sides.", "Add: 6 + 4 + 6 + 4 = 20.", "Circle Eva."],
          "“Who added all 4 sides?”", "“___ is correct because ___.”", "Act out: point to 2 sides, then 4 sides.", "Give a paper rectangle to trace.",
          "Circling Rosie. Response: “6 + 4 is only 2 sides. Where are the other 2?”", [AT(6, 4)], words=["perimeter", "side"],
          tell="“Count the sides Rosie added.”"),
        Q("In this problem we find the shapes with a perimeter of 16 cm.", "★★ B has mm: change to cm first.",
          ["A: 6 + 2 + 6 + 2 = 16.", "B: 40 mm = 4 cm. 4 × 4 = 16.", "C: 5 + 2 + 5 + 2 = 14.", "Circle A and B."],
          "“Is every shape in cm?”", "“Shape ___ has a perimeter of 16 cm.”", "Circle the unit on each shape.", "Do A, then C, then B.",
          "Not circling B (adds 40s). Response: “Same unit first. 40 mm is 4 cm.”", [AT(6, 2), AT(4, 4), CV(40, 4)], words=["perimeter", "convert"],
          tell="“Check the units. Change mm to cm.”"),
        Q("In this problem we find the perimeter of an L-shape.", "★★ Add all 6 sides once.", ["Count the sides: 6.", "Add: 3 + 3 + 3 + 2 + 6 + 5.", "Write 22 cm."],
          "“Start at one corner. Go all the way around.”", "“The shape has 6 sides. The perimeter is ___ cm.”", "Number the sides 1 to 6.",
          "Number the sides, then add 2 at a time.", "Missing a side. Response: “Did you add 6 numbers?”", [ATC(L2_CELLS)], words=["perimeter", "side"],
          tell="“Count the sides first. Cross each one off.”"),
        Q("In this problem we find side a. The perimeter is 18 cm.", "★★★ Work back from the perimeter.",
          ["Two sides are 6 cm: 6 + 6 = 12.", "18 − 12 = 6 left.", "6 is 3 + 3.", "a = 3 cm."],
          "“How much of the 18 cm do the 6 cm sides use?”", "“Side a is ___ cm because ___.”", "Point: “a” is a side with no number.",
          "Use 18 cubes in a rectangle ring.", "Writing 12 (18 − 6). Response: “There are two 6 cm sides.”", [BMP(18, [6, 6, "?", "?"], 3), AT(6, 3)],
          words=["perimeter", "subtract"], tell="“Take away both 6 cm sides first.”"),
        Q("In this problem we order 3 shapes by perimeter.", "★★★ Find each perimeter, then order.",
          ["A: 4 + 3 + 4 + 3 = 14.", "B: 2 + 2 + 6 + 6 = 16.", "C: 2 + 2 + 2 + 2 = 8.", "Order: B, A, C."],
          "“Find each perimeter first. Then order.”", "“The greatest perimeter is shape ___.”", "Write each perimeter under its shape.",
          "Do one shape at a time.", "Ordering by how big the shape looks. Response: “Find each perimeter. Compare the numbers.”",
          [AT(4, 3), SH("kite"), AT(2, 2)], words=["perimeter", "compare"], tell="“Write each perimeter under its shape first.”"),
    ],
    "exit": [
        Q("In this problem we find the perimeter of a 7 cm by 4 cm rectangle.", "Add all 4 sides and write the unit.",
          ["Label all 4 sides.", "Add: 7 + 4 + 7 + 4 = 22.", "Write 22 cm."],
          "“Add each side once.”", "“The perimeter is ___ cm.”", "Read the problem aloud once.", "Allow ticking the sides.",
          "Writing 11. Response: “That is 2 sides. Add all 4.”", [AT(7, 4)], words=["perimeter"], reveals="Adds all four sides and writes the unit."),
        Q("In this problem we find one side of a square. The perimeter is 20 cm.", "4 equal sides make 20.",
          ["A square has 4 equal sides.", "Find the number: 4 of it make 20.", "5 + 5 + 5 + 5 = 20. Write 5 cm."],
          "“4 equal sides make 20 cm.”", "“One side is ___ cm.”", "Read the problem aloud once.", "Allow counting in 5s.",
          "Writing 20 or 16. Response: “4 equal sides. What number 4 times makes 20?”", [BMP(20, ["?", "?", "?", "?"], 5)], words=["square", "side"],
          reveals="Works back from the perimeter."),
    ],
})
