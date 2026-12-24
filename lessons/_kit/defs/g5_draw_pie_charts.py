"""Grade 5 · Draw pie charts (G5 enrichment, beyond CCSS; was G5 W37).
Sources: WRM Year 6 Spring Block 6 (Statistics) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). The whole pie chart is 360°. Simple sectors first (a half is
180°, a quarter is 90°), then a circle in 8 equal parts (1/8 is 45°), then degrees: 360 ÷ total = degrees for 1 item, × each
number = the sector angle; draw each angle with a protractor from the last line; check the angles add to 360°.
Pictures are our own: tables (number, fraction, degrees), empty circles with a start radius, a circle in 8 equal parts
and finished pie charts with angle labels. Simplified for Grade 5 (SPED / ELL).
Test formats practised: 4-option multiple choice, True / False, "Explain why", multi-step problems with their own
working grid. Year build yb70."""
from lessons import lines
from defs._yb70 import raw_row, N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc
from defs._yb24 import finish
from defs._yb70_geo import pie, ring, dcircle, tab, tabh, fixed

PRO = lambda d: {"k": "protractor", "deg": d, "protractor": True}
GRID_T = {"k": "grid", "cols": 12, "rows": 8}
TAB_T = lambda rows, data, cols: {"k": "datatable", "cols": list(cols), "rows": rows, "data": data}
FR_T = lambda den, sh: {"k": "fractionbar", "den": den, "shaded": sh}

FRUIT36 = pie([10, 5, 3, 18], ["apple", "banana", "grapes", "orange"], inner=["100°", "50°", "30°", "180°"], r=150, below=2,
              shade=["#8fd18a", "#ffd84d", "#c59be6", "#f6a04d"])
TB = lambda heads, rows: fixed(tab(heads, rows, rh=60, fs=30, bold_last=True), 95)
FR36_T = TB(["Fruit", "Children", "Degrees"], [["apple", "10", "10 × 10 = 100°"], ["banana", "5", None], ["grapes", "3", None],
                                              ["orange", "18", None], ["Total", "36", "360°"]])
T40 = TB(["Fruit", "Children", "Fraction"], [["apple", "10", None], ["banana", "5", "5/40"], ["orange", "15", None], ["pear", "10", None],
                                           ["Total", "40", "1"]])
T36 = TB(["Sport", "Children", "Degrees"], [["football", "12", "12 × 10 = 120°"], ["swimming", "9", None], ["running", "8", None],
                                          ["basketball", "7", None], ["Total", "36", "360°"]])
T24 = TB(["Color", "Children", "Degrees"], [["red", "8", None], ["blue", "10", None], ["green", "6", None], ["Total", "24", "360°"]])

WARM4 = [
    calc("9 × 40 =", "360", "Multiplication", "fluency"),
    Wm(wq("Find 3/4 of 60.", None, "{B}"), "45", "3/4 of 60 = ___", "Fractions", "last week"),
    Wm(wq("A pie chart shows 40 children. 1/4 chose red. How many chose red?", pie([1, 3], None, div=4, r=70, shade=["#ef7f6c", "white"]), "{B}"),
       "10", "1/4 of 40 = ___", "Pie charts", "last week"),
    Wm(wq("Find the mean of 4, 6 and 11.", None, "{B}"), "7", "The mean of 4, 6 and 11 = ___", "Statistics", "last term"),
]

L = dict(
    id="G5_Draw_pie_charts", warm_h=30, check_h=46,
    tools=["protractor", "datatable", "fractionbar", "multchart", "grid"],
    grade="Grade 5",
    title="Draw pie charts",
    ican="I can draw a pie chart: I find each angle and draw it with a protractor.",
    ccss="4.MD.C.6, 5.NF.B.4",
    wrm="WRM Year 6 · Spring Block 6 · Step 5",
    prereq=[
        dict(q=wq("How many degrees are in a full turn?", None, "{B}°"), a="360", slide="How many degrees are in a full turn?"),
        calc("360 ÷ 36 =", "10", "Divide", "check"),
        dict(q=wq("What fraction of 20 is 5?", None, "{B}"), a="1/4", slide="5 out of 20 = ___"),
    ],
    intro=dict(
        vocab=[("degrees (°)", "how we measure an angle: a full turn is 360°"), ("sector", "one part (slice) of a pie chart"),
               ("protractor", "a tool to measure and draw angles")],
        svg=FRUIT36,
        rule="The whole pie chart is 360°. Find 360 ÷ the total: the degrees for 1. Multiply by each number. Draw each angle with a protractor.",
        stem="Each child is 360 ÷ ___ = ___°. This sector is ___ × ___° = ___°.",
    ),
    ido=[
        dict(prompt="36 children chose a fruit. Find the degrees for each fruit.", work=fr("360° ÷ 36 = {B}°") + FR36_T,
             a="10° for 1 child. banana 50°, grapes 30°, orange 180°.",
             notes="360 ÷ 36 = 10, so 1 child is 10°. Banana 5 × 10 = 50°, grapes 30°, orange 180°. Check: 100 + 50 + 30 + 180 = 360."),
        dict(prompt="Draw the pie chart: apple 100°, banana 50°, grapes 30°, orange 180°.", work=fixed(dcircle(170), 55),
             a="The pie chart in the Learn box.",
             notes="Center on the dot, 0 on the radius. Mark 100°, join to the dot. The new line is 0 for banana: mark 50°. Then 30°. Orange is left: 180°."),
    ],
    wedo=[
        dict(wide=True, prompt="40 children chose a sport: running 1/2, swimming 1/8, cycling 1/4, rowing 1/8. Draw the pie chart on the circle in 8 parts. Write each angle.",
             work=fixed(dcircle(170, guides=8), 90),
             a="running 4 parts = 180° (20 children), swimming 1 part = 45° (5 children), cycling 2 parts = 90° (10 children), rowing 1 part = 45° (5 children).",
             notes="1 part of 8 is 360° ÷ 8 = 45°. Running 1/2 is 4 parts: 180°. Swimming starts where running ends. Check: 180 + 45 + 90 + 45 = 360."),
        dict(prompt="17 out of 30 children chose football. Bilal says: “The football sector is 170°.” Circle True or False.",
             work=TF + fr("360 ÷ 30 = {B}°&nbsp;&nbsp; 17 × {B}° = {B}°"), a="False. 360 ÷ 30 = 12°. 17 × 12° = 204°.",
             notes="Bilal used 10° for each child. The total is 30, not 36: 360 ÷ 30 = 12°. 17 × 12 = 204°."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="40 children chose a fruit. Complete the table.", work=T40, a="apple 10/40 = 1/4, orange 15/40 = 3/8, pear 10/40 = 1/4"),
        dict(stars=1, prompt="Complete each sentence.", work=frs("A full turn is {B}°.", "Half a pie chart is {B}°.", "A quarter of a pie chart is {B}°."),
             a="360; 180; 90"),
        dict(stars=1, wide=True, prompt="40 children chose a fruit: apple 1/4, banana 1/8, orange 3/8, pear 1/4. Color the pie chart. Write the key.",
             work=fixed(dcircle(160, guides=8, start_line=False), 70), a="apple 2 parts, banana 1 part, orange 3 parts, pear 2 parts"),
        dict(stars=2, wide=True, prompt="36 children chose a sport. Complete the table.", work=T36,
             a="swimming 90°, running 80°, basketball 70°"),
        dict(stars=2, prompt="60 people chose a lunch. 15 chose fish. What is the angle of the fish sector? Circle.", work=mc(["15°", "60°", "90°", "150°"]),
             a="c) 90° (360 ÷ 60 = 6°, 15 × 6 = 90°)"),
        dict(stars=2, wide=True, prompt="Draw the pie chart: football 120°, swimming 90°, running 80°, basketball 70°.", svg=dcircle(170),
             work="", a="4 sectors: 120°, 90°, 80°, 70° (they add to 360°)."),
        dict(stars=3, prompt="60 people chose a lunch. 20 chose chicken. The fish sector is 96°. 1. Find the chicken angle. 2. How many chose fish?",
             work=frs("Chicken: {B}°", "Fish: {B} people"), a="360 ÷ 60 = 6° each. Chicken 20 × 6 = 120°. Fish 96 ÷ 6 = 16 people.", multistep=True),
        dict(stars=3, prompt="Omar draws a pie chart. His angles are 100°, 50°, 30° and 170°. Explain why his pie chart is wrong.",
             work=fr("100 + 50 + 30 + 170 = {B}°") + fr("It is wrong because") + lines(1), a="350°. The angles must add to 360°.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="24 children chose a color. Complete the table.", work=fr("360° ÷ 24 = {B}°") + T24, a="15°. red 120°, blue 150°, green 90°."),
    ],
)
L["student_intro"] = "In this lesson we will draw pie charts. The whole pie chart is 360°. We find each angle and draw it with a protractor."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a bar of 4 parts for box 2, a paper circle in quarters for box 3 and counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 6 · Step 5 · Draw pie charts"
L["guide_url"] = "https://drive.google.com/file/d/1FLSVKhff7FOGEjTX6yjv7iOXNdnelfDX/view"
L["guide"] = guide(
    one="To draw a pie chart, the whole is 360°: “Each item is 360 ÷ ___ = ___°. This sector is ___ × ___° = ___°.” Then draw each angle with a protractor.",
    dnm="the number is not the angle: 12 children is NOT 12°. Find the degrees for 1 first (360 ÷ total), then multiply. Check the angles add to 360°.",
    model="A table with 3 columns in order: number, then degrees (360 ÷ total × number); then an empty circle with a start radius and a protractor.",
    avoid="Drawing the number as the angle; mixing up the number, the fraction and the angle; starting the protractor off 0.",
    strands=["multiplication (fluency)", "fractions of amounts (last week)", "read pie charts (last week)", "mean (last term)"],
    checks=["A full turn is 360°.", "360 ÷ 36 = 10.", "5 out of 20 = 1/4."],
    gate="if students cannot line up a protractor on 0 or find 360 ÷ total, model both before any drawing.",
    vocab=[("degrees (°)", "how we measure an angle; a full turn is 360°"), ("sector", "one part of a pie chart"), ("protractor", "a tool to measure and draw angles")],
    words=["“How many degrees in a full turn?”", "“How many in total? So 1 is 360 ÷ ___ = ___°.”", "“What angle is this sector? Multiply by its number.”",
           "“Center on the dot. 0 on the line. Count from 0.”"],
    routine="Read the table, find 360 ÷ total, multiply each number, draw each angle from the last line, check the total is 360°.",
    route=["Simple sectors: 1/2 = 180°, 1/4 = 90° (Learn box, check C).", "Degrees for 1: 360 ÷ 36 = 10°. Multiply each number.",
           "Draw with a protractor: center on the dot, 0 on the radius, mark, join; the new line is the next 0.", "A circle in 8 parts: 1/8 = 45°.",
           "17 out of 30 is not 170°."],
    ido_watch=["<b>Draws 12° for 12 children:</b> “12 is the number, not the angle. 12 × 10° = 120°.”", "<b>Reads the wrong scale:</b> “Start at 0 on the line. Count up from 0.”"],
    talk="Partner A finds the degrees for 1. Partner B multiplies for each row. Both check the total is 360°.",
    wedo_watch=["<b>Says True to 170°:</b> “What is the total? 360 ÷ 30 = ?”", "<b>Starts swimming at the top:</b> “Swimming starts where running ends: after 4 parts.”"],
    stuck="Give the degrees column filled in first, or the circle in 8 parts instead of the blank circle.",
    indep="Check every student's first ★ problem within 2 minutes. Protractors, rulers and multiplication charts on the tables.",
    skip="Protect: find 360 ÷ total and each angle (★, ★★ tables). Leave the lunch table and Omar (★★★) until the angles are secure.",
    exits=["15°: 120°, 150°, 90°. Shows: degrees for 1, then × each number."],
    show="Show “12 children, total 36. Is the sector 12°?” (No: 360 ÷ 36 = 10°, 12 × 10° = 120°.)",
    stems="“The whole pie chart is 360°.” “Each item is 360 ÷ ___ = ___°.” “This sector is ___ × ___° = ___°.” “My angles add to 360°.”",
    support="Protractors (and the Protractor tool), rulers, paper circles folded in halves and quarters, a circle in 8 equal parts, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: degrees, sector, protractor.",
                      point="A full turn is 360°, so the whole circle is all 36 children. 360 ÷ 36 = 10°, so each child gets 10°: apple 10 children is 100°.",
                      ell="Turn your arm in a full circle: “360°”. Point to one slice: “sector”. Hold up a protractor: “protractor”. Students echo.",
                      student="“The whole pie chart is 360°. Each child is 360 ÷ 36 = 10°. Apple is 10 × 10° = 100°.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper circle in half (180°) and in quarters (90°). Compare: apple 100° is a bit more than a quarter.",
                      watch="Students who think 10 children make 10°. Response: “10 is the number. Each child is 10°, so 10 × 10° = 100°.”")

attach(L, {
    "prereq": [
        N("In this problem we remember a full turn.", "A full turn is 4 right angles: 4 × 90° = 360°.", ["1 right angle = 90°.", "4 right angles = 360°."],
          "Turn your arm all the way around. Frame: “A full turn is 360°.”", "Show 4 right-angle corners around a point.", "Writing 180°. Response: “That is a half turn.”",
          tools=[PRO(90)]),
        N("In this problem we divide 360.", "36 × 10 = 360, so 360 ÷ 36 = 10.", ["Think: 36 × ? = 360.", "36 × 10 = 360."],
          "Frame: “360 ÷ 36 = ___.”", "Multiplication chart.", "Writing 100. Response: “36 × 100 is 3,600.”",
          stuck="Gate: if 360 ÷ total is not secure, model it before drawing.", tools=[{"k": "column", "op": "÷", "a": 360, "b": 36}]),
        N("In this problem we write a fraction.", "5 out of 20 = 5/20 = 1/4.", ["5/20.", "20 ÷ 5 = 4, so 5/20 = 1/4."], "Frame: “5 out of 20 is ___.”",
          "A bar of 20 in 4 equal parts.", "Writing 1/5. Response: “5 is the part. 20 is the whole.”", tools=[FR_T(4, 1)]),
    ],
    "ido": [
        N("In this problem we find the degrees for 1 child.", "36 children share 360°, so 1 child is 360 ÷ 36 = 10°. Banana 5 × 10° = 50°.",
          ["360 ÷ 36 = 10°.", "Banana: 5 × 10 = 50°.", "Grapes: 3 × 10 = 30°.", "Orange: 18 × 10 = 180°.", "Check: total 360°."],
          "Frame: “Each child is 10°. ___ × 10° = ___°.”", "Multiplication chart.", "Writing 5° for banana. Response: “5 children. Each is 10°.”",
          say="“How many degrees for 1 child?”", tools=[TAB_T(["apple", "banana", "grapes", "orange"], [["10", "100°"], ["5", "50°"], ["3", "30°"], ["18", "180°"]], ["Children", "Degrees"])]),
        N("In this problem we draw with a protractor.", "Each sector starts where the last one ends, so the 4 angles fill the 360° circle.",
          ["Center on the dot. 0 on the radius.", "Mark 100°. Draw to the dot.", "Turn the protractor: 0 on the new line.", "Mark 50°, then 30°. Orange is left (180°)."],
          "Say each step aloud as you do it. Students echo “center, 0, mark, join.”", "Give a circle with the first line drawn.",
          "Reading the inner scale from the wrong side. Response: “Count up from 0.”", tools=[PRO(100)]),
    ],
    "wedo": [
        N("In this problem we use a circle in 8 parts.", "360° ÷ 8 = 45°, so 1 part is 45°. Running 1/2 is 4 parts (180°), cycling 1/4 is 2 parts (90°).",
          ["Running 1/2: 4 parts, 180°.", "Swimming 1/8: 1 part, 45°.", "Cycling 1/4: 2 parts, 90°.", "Rowing 1/8: 1 part, 45°."], "Frame: “___ is ___ parts: ___°.”",
          "Fold a paper circle in 8.", "Starting swimming at the top. Response: “It starts where running ends.”", tools=[FR_T(8, 4)]),
        N("In this problem we check Bilal.", "Bilal used 10° for each child, but the total is 30: 360 ÷ 30 = 12°, so 17 × 12° = 204°.",
          ["360 ÷ 30 = 12°.", "17 × 12 = 204°.", "Circle False."], "Frame: “It is false because each child is ___°.”", "Multiplication chart.",
          "Circling True. Response: “What is the total? Is it 36?”", tools=[PRO(204), GRID_T]),
    ],
    "youdo": [
        N("In this problem we write fractions of the total.", "The total is 40, so each fraction is the number out of 40: 10/40 = 1/4.",
          ["Write number over 40.", "Simplify: 10/40 = 1/4.", "15/40 = 3/8."], "Frame: “___ out of 40 = ___.”", "Fraction bar with 8 parts (5 children each).",
          "Writing 10/36. Response: “The total is 40.”", tell="“The bottom number is the total.”", tools=[FR_T(8, 2)]),
        N("In this problem we remember the key angles.", "A full turn is 360°; half of 360 is 180; a quarter is 90.", ["360.", "360 ÷ 2 = 180.", "360 ÷ 4 = 90."],
          "Frame: “Half is ___°.”", "Fold a paper circle.", "Writing 100° for a quarter. Response: “360 ÷ 4.”", tell="“Half: divide by 2. Quarter: divide by 4.”",
          tools=[PRO(90)]),
        N("In this problem we color equal parts.", "The circle has 8 equal parts, so 1/8 is 1 part, 1/4 is 2 parts, 3/8 is 3 parts.",
          ["Apple 1/4: 2 parts.", "Banana 1/8: 1 part.", "Orange 3/8: 3 parts.", "Pear 1/4: 2 parts.", "Write the key."],
          "Frame: “1/4 is ___ parts of 8.”", "Fraction bar in eighths.", "Coloring 4 parts for 1/4. Response: “1/4 of 8 parts is 2.”",
          tell="“Count the parts before you color.”", tools=[FR_T(8, 2)]),
        N("In this problem we find each angle.", "36 children, so 1 child is 10°. Swimming 9 × 10° = 90°.", ["1 child = 10°.", "Multiply each number by 10.", "Check: 360°."],
          "Frame: “___ × 10° = ___°.”", "Multiplication chart.", "Writing 9° for swimming. Response: “9 children, 10° each.”",
          tell="“Check: the angles add to 360°.”", tools=[TAB_T(["football", "swimming", "running", "basketball"], [["12", "120°"], ["9", "90°"], ["8", "80°"], ["7", "70°"]], ["Children", "Degrees"])]),
        N("In this problem we choose the angle.", "60 people share 360°: 1 person is 6°. 15 × 6° = 90°.", ["360 ÷ 60 = 6°.", "15 × 6 = 90°.", "Circle c)."],
          "Frame: “Each person is ___°.”", "Multiplication chart.", "Circling 15°. Response: “15 people, not 15°.”", tell="“Find the degrees for 1 first.”",
          tools=[PRO(90)]),
        N("In this problem we draw a pie chart.", "Each sector starts at the last line; 120 + 90 + 80 + 70 = 360, so the circle is full.",
          ["Center on the dot, 0 on the radius.", "Draw 120°.", "0 on the new line. Draw 90°.", "Then 80°.", "70° is left. Label each sector."],
          "Frame: “I start at 0 on the line.”", "Give a protractor with 0 marked in red.", "Measuring every angle from the first line. Response: “Start from the LAST line.”",
          tell="“Start each angle from the last line you drew.”", tools=[PRO(120)]),
        N("In this problem we work with the table.", "360 ÷ 60 = 6°, so fish 96° is 96 ÷ 6 = 16 people; chicken 20 × 6° = 120°.",
          ["1 person: 360 ÷ 60 = 6°.", "Fish: 96 ÷ 6 = 16.", "Chicken: 20 × 6 = 120°."], "Pre-teach “each person”. Frame: “Each person is ___°.”",
          "Multiplication chart for 6s.", "Writing 96 people. Response: “96 is the angle. Divide by 6.”", tell="“Angle ÷ 6 = people. People × 6 = angle.”",
          reveals="Works forward and back between number and angle. Skip if overloaded.", tools=[{"k": "multchart", "col": 6}, PRO(120), PRO(96)]),
        N("In this problem we explain the mistake.", "The whole pie chart is 360°, and 100 + 50 + 30 + 170 = 350°, so 10° is missing.",
          ["Add the angles: 350°.", "A full pie chart is 360°.", "Explain."], "Frame: “It is wrong because the angles add to ___, not 360°.”",
          "A full paper circle with the 4 sectors cut out.", "Saying it is right. Response: “What must the angles add to?”", tell="“Add all the angles. Is it 360°?”",
          reveals="Knows the angles add to 360°. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [100, 50, 30, 170, "?"], "answer": 10}]),
    ],
    "exit": [
        N("In this problem we find each angle.", "360 ÷ 24 = 15°. red 120°, blue 150°, green 90°.", ["360 ÷ 24 = 15.", "× each number."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 8°. Note it.", reveals="Degrees for 1, then × each number.",
          tools=[TAB_T(["red", "blue", "green"], [["8", "?"], ["10", "?"], ["6", "?"]], ["Children", "Degrees"]) | {"answers": ["120°", "150°", "90°"]}, {"k": "column", "op": "÷", "a": 360, "b": 24}]),
    ],
})
finish(L)


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def PIE(total, rows, unit="children"):
    """support: find each sector angle. rows = [(name, n)]"""
    one = 360 // total
    return _sup([f"Take {total} cubes, one for each of the {total} {unit}. Make a ring of them around a paper circle.",
                 f"The full turn is 360°, so each cube gets 360 ÷ {total} = {one}°.",
                 "Group the cubes by color: " + ", ".join(f"{n} × {one} = {n * one}°" for _, n in rows) + "."],
                [f"Table: add a column “× {one}”.", "Check: the angles add to 360°."],
                f"“Every {unit[:-1] if unit.endswith('s') else unit} gets the same slice: {one}°. More {unit}, bigger sector.”",
                [TAB_T([r for r, _ in rows], [[str(n), "?"] for _, n in rows], ["Children", "Degrees"]) | {"answers": [f"{n * one}°" for _, n in rows]},
                 {"k": "column", "op": "÷", "a": 360, "b": total}])


def DRAW(angles):
    """support: draw sectors with a protractor."""
    run, marks = 0, []
    for a in angles:
        run += a; marks.append(run)
    return _sup(["Cut a paper circle. Fold it in half and in quarters: 180° and 90° lines.",
                 "Put the protractor center on the center dot, 0 on the first line.", "Mark each angle from the last line: " + ", ".join(f"{a}°" for a in angles) + "."],
                ["Running totals around the circle: " + ", ".join(f"{m}°" for m in marks) + ".", "The last line comes back to 0 (360°)."],
                "“Each new sector starts where the last one ended.”", [PRO(a) for a in angles])


_cards("prereq", [
    _sup(["Stand up. Turn all the way around: 1 full turn.", "Do 4 quarter turns: 90° each.", "4 × 90° = 360°."], ["Circle with 4 right angles marked."],
         "“A quarter turn is 90°. 4 quarter turns make 360°.”", [{"k": "turns", "turn": "full", "end": True}, PRO(90)]),
    _sup(["Make 360 with place value counters: 3 hundreds, 6 tens.", "Share them into 36 groups: think 36 × 10 = 360.", "10 in each."],
         ["Bar of 360 in 36 equal parts of 10."], "“How many 36s make 360? 36 × 10 = 360.”", [{"k": "column", "op": "÷", "a": 360, "b": 36}]),
    _sup(["Take 20 counters. Put 5 to the side.", "5 is 1 of 4 equal groups of 5: 1 quarter."],
         ["Bar of 20 in 4 parts of 5. One part = 1/4."], "“5 out of 20 is 5/20 = 1/4.”", [FR_T(4, 1), {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}]),
])
_cards("ido", [PIE(36, [("apple", 10), ("banana", 5), ("grapes", 3), ("orange", 18)]), DRAW([100, 50, 30, 180])])
_cards("wedo", [
    _sup(["Fold a paper circle into 8 equal parts: each part is 45°.", "Color 4 parts for running, then 1 for swimming, 2 for cycling, 1 for rowing.", "Each sport starts where the last one ended."],
         ["Circle in 8 parts: running 4 parts (180°), swimming 1 (45°), cycling 2 (90°), rowing 1 (45°)."], "“1 part is 360 ÷ 8 = 45°. All the parts make 360°.”",
         [FR_T(8, 4), {"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [20, 5, 10, 5]}, PRO(180)]),
    _sup(["Take 30 cubes in a ring around a circle: 360 ÷ 30 = 12° each.", "17 cubes for football: 17 × 12.", "10 × 12 = 120 and 7 × 12 = 84: 204°."],
         ["Bar of 360 in 30 parts of 12. Shade 17 parts."], "“Each child is 12°, not 10°. The total is 30, not 36.”", [PRO(204), {"k": "column", "op": "x", "a": 17, "b": 12}]),
])
_cards("youdo", [
    _sup(["Take 40 cubes: 10 apple, 5 banana, 15 orange, 10 pear.", "Each group out of 40: 10/40, 5/40, 15/40, 10/40.", "10/40 is 1 quarter of 40."],
         ["Bar of 40 split into 10, 5, 15 and 10."], "“The total is the denominator.”", [FR_T(40, 10), FR_T(8, 3)]),
    _sup(["Fold a paper circle in half, then in quarters.", "Full turn 360°. Half 180°. Quarter 90°."], ["Circle with the half line and quarter lines."],
         "“Half of 360 is 180. Half of 180 is 90.”", [PRO(180), PRO(90)]),
    _sup(["Fold a paper circle into 8 equal parts.", "apple 1/4 = 2 parts, banana 1 part, orange 3 parts, pear 2 parts.", "Color the parts. 2 + 1 + 3 + 2 = 8."],
         ["Fraction bar of 8 colored the same way."], "“The pie chart has 8 equal parts. 1/4 is 2 of them.”", [FR_T(8, 2), FR_T(8, 3)]),
    PIE(36, [("football", 12), ("swimming", 9), ("running", 8), ("basketball", 7)]),
    _sup(["60 people around the circle: 360 ÷ 60 = 6° each.", "15 people: 15 × 6 = 90°.", "90° is a quarter turn: 15 is a quarter of 60."],
         ["Bar of 60 in 4 parts of 15."], "“15 out of 60 is a quarter. A quarter of 360° is 90°.”", [PRO(90), {"k": "multchart", "col": 6}]),
    DRAW([120, 90, 80, 70]),
    _sup(["60 people: each is 360 ÷ 60 = 6°.", "Chicken: 20 groups of 6° = 120°.", "Fish: how many 6s in 96? 16 people."],
         ["Double number line: people 0, 1, 16, 20, 60; degrees 0, 6, 96, 120, 360."], "“People × 6 = angle. Angle ÷ 6 = people.”",
         [{"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 360, "step": 6, "labels": [0, 96, 120, 360], "marks": [96, 120]}]),
    _sup(["Cut 4 paper sectors: 100°, 50°, 30°, 170°.", "Put them round a circle.", "A gap of 10° is left: 350°, not 360°."],
         ["Bar of 360: 100, 50, 30, 170 and a gap."], "“The whole pie chart is 360°. Omar's angles do not fill it.”",
         [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [100, 50, 30, 170, "?"], "answer": 10}]),
])
_cards("exit", [PIE(24, [("red", 8), ("blue", 10), ("green", 6)])])

L["warm4_guides"] = [
    _gd(intro="In this box we multiply by a multiple of 10.", steps=["9 × 4 = 36.", "9 × 40 is 10 times as much: 360."], point="40 is 4 tens, so 9 × 40 is 36 tens = 360.",
        ell="Frame: “9 times 4 tens is ___ tens.”", tier2="Place value counters: 9 groups of 4 tens.", watch="Writing 36.",
        tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 360}],
        support=dict(concrete=["Make 9 groups of 4 ten counters.", "Count the tens: 36 tens.", "Exchange 30 tens for 3 hundreds: 360."], visual=["Array 9 by 4, each square is a ten."],
                     say="“36 tens is 360.”", tools=[{"k": "equalgroups", "groups": 9, "each": 40, "total": 360}])),
    _gd(intro="In this box we find 3/4 of an amount.", steps=["1/4 of 60: 60 ÷ 4 = 15.", "3/4 is 3 of those parts: 3 × 15 = 45."], point="Divide by the denominator, then multiply by the numerator.",
        ell="Frame: “3/4 of 60 is ___.”", tier2="Bar of 60 in 4 parts.", watch="Writing 15 (only 1/4). Response: “How many quarters do we need?”",
        tools=[{"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?", "answer": 15}],
        support=dict(concrete=["Take 60 counters.", "Share into 4 equal groups: 15 each.", "Take 3 groups: 45."], visual=["Bar of 60 in 4 equal parts; shade 3 parts = 45."],
                     say="“1 quarter is 15. 3 quarters is 45.”", tools=[{"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?", "answer": 15}, {"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we read a pie chart.", steps=["The red sector is 1 quarter of the circle.", "1 quarter of 40 = 10."], point="The whole pie chart is all 40 children, so a quarter of it is a quarter of 40.",
        ell="Frame: “1 quarter of 40 is ___.”", tier2="Fold a paper circle in 4.", watch="Writing 4 or 25.",
        tools=[FR_T(4, 1), {"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": "?", "answer": 10}],
        support=dict(concrete=["Put 40 counters on a paper circle folded in 4.", "Share them: 10 in each quarter."], visual=["Bar of 40 in 4 parts of 10."],
                     say="“The whole circle is 40 children.”", tools=[{"k": "equalgroups", "groups": 4, "each": 10, "total": 40}])),
    _gd(intro="In this box we find the mean.", steps=["Add: 4 + 6 + 11 = 21.", "Share by 3 numbers: 21 ÷ 3 = 7."], point="The mean levels the towers so they are all the same height.",
        ell="Frame: “The mean is ___.”", tier2="Cube towers of 4, 6 and 11.", watch="Writing 21 (only adding).",
        tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 11], "step": 1}],
        support=dict(concrete=["Build towers of 4, 6 and 11 cubes.", "Move cubes from the tall tower to the short ones.", "All 3 towers are 7."],
                     visual=["Bar graph of 4, 6, 11 with a line at 7."], say="“Make them fair: all the same height.”",
                     tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 11], "step": 1}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Enrichment (Tim, 27 Nov 2026): pie charts are not in the K-5 CCSS (White Rose Year 6; 6.RP.A.3 / 6.SP). The lesson
# stays published, but it is off the G5 calendar, Units tab and unit tests; the site lists it under
# "Enrichment (beyond CCSS)" and the slides show an ENRICHMENT badge (patch_site_enrich.py, render_html.py).
L["enrichment"] = "Beyond CCSS: pie charts are White Rose Year 6 (Grade 6 statistics), not in the K-5 Common Core."
