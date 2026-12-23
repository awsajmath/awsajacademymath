"""Grade 4 · Classify angles (site title "Classify angles").
Sources: WRM Y5 Summer Block 1 (Shape) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn to the true size: each angle has 2 rays and a red mark
(an arc, or a small square for a right angle; a reflex angle's arc goes the long way around); plain shapes with letters
at the corners; squared paper to draw on. No protractor measuring in this step: we classify by comparing with a right
angle (90°) and a straight line (180°); the protractor tool only shows the size.
CCSS test formats added (G4 Geometry test, 4.G.A.1 / 4.G.A.2): draw an acute, a right and an obtuse angle; draw a
shape with 2 acute angles and a shape with at least 2 obtuse angles (You Do); circle all the shapes with an obtuse
angle from 8 shapes (Exit); plus circle all that apply, 4-option multiple choice and true or false with "Explain why".
Year build yb50 (24 Nov)."""
from lessons import lines as wlines
from defs._yb19 import gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices
from defs._yb50_geo import angle, lettered, sqpaper, shape, shapes_lettered, SHAPES, W

KINDS = pick("acute", "right", "obtuse", "reflex")
TRAP = [(0, 0), (110, 0), (170, 100), (0, 100)]          # interior angles 90°, 121°, 59°, 90°

WARM4 = [
    calc("4 × 25 =", "100", "Multiplication", "fluency"),
    Wm(wq("Round to the nearest hundred.", None, "682 → {B}"), "700", "Round 682 to the nearest hundred.", "Rounding", "last term"),
    Wm(wq("Write as a decimal.", None, "3/10 = {B}"), "0.3", "Write 3 tenths as a decimal.", "Decimals", "last month"),
    calc("756 − 389 =", "367", "Subtraction", "earlier grade"),
]

L = dict(
    id="G4_Classify_angles", warm_h=30, check_h=46,
    tools=["angle", "protractor", "shapes2d", "grid"],
    grade="Grade 4",
    title="Classify angles",
    ican="I can name angles as acute, right, obtuse or reflex.",
    ccss="4.G.A.1",
    wrm="WRM Year 5 · Summer Block 1 · Step 2",
    prereq=[
        dict(q=big("A right angle = {B}°"), a="90°", slide="A right angle = ___ degrees"),
        dict(q=big("A straight line = {B}°"), a="180°", slide="A straight line = ___ degrees"),
        dict(q=wq("Compare with a right angle.", angle(50, 10, r1=110)) + fr(pick("less than", "greater than")), a="less than",
             slide="Is the angle less than or greater than a right angle?"),
    ],
    intro=dict(
        vocab=[("acute angle", "less than 90°"), ("obtuse angle", "greater than 90° and less than 180°"), ("reflex angle", "greater than 180°")],
        svg=lettered([angle(50, 0), angle(90, 0), angle(130, 0), angle(240, 0, r1=90)], ["acute", "right", "obtuse", "reflex"], fs=26, cell=200),
        rule="Compare the angle with a right angle (90°) and a straight line (180°). Less than 90° is acute. 90° is a right angle. Between 90° and 180° is obtuse. Greater than 180° is reflex.",
        stem="It is ___ than a right angle, so it is ___.",
    ),
    ido=[
        dict(prompt="Name the angle.", svg=angle(40, 15, r1=130), work=fr(KINDS), a="acute",
             notes="Hold a right angle on it. The angle is smaller than the right angle: less than 90°. Acute."),
        dict(prompt="Name the angle.", svg=angle(130, 20, r1=130), work=fr(KINDS), a="obtuse",
             notes="Bigger than the right angle, but not a straight line yet: between 90° and 180°. Obtuse."),
        dict(prompt="Name the marked angle.", svg=angle(250, 40, r1=120), work=fr(KINDS), a="reflex",
             notes="The mark goes the long way around, past a straight line: greater than 180°. Reflex."),
    ],
    wedo=[
        dict(prompt="Bilal says angle x is acute and angle y is obtuse. True or false? Explain why.",
             svg=lettered([angle(130, 0, r1=70), angle(130, 30, r1=150)], ["x", "y"], cell=240),
             work=TF + fr("because") + wlines(1), a="False. Both angles are 130°, so both are obtuse. The length of the lines does not change the angle.",
             notes="Put x on top of y: the openings match. Both are greater than 90° and less than 180°: both obtuse."),
        dict(prompt="Label each angle: acute, right, obtuse or reflex.",
             svg=W(lettered([angle(160, 10), angle(90, 30), angle(30, 60), angle(300, 200, r1=100)], per_row=2, cell=230)),
             work=fr("A {B} B {B}") + fr("C {B} D {B}"), a="A obtuse, B right, C acute, D reflex",
             notes="Compare each with a right angle, then a straight line. A obtuse, B right, C acute, D reflex."),
        dict(prompt="Sort the angles: 12°, 91°, 199°, 89°.", work=fr("acute: {B} and {B}") + fr("obtuse: {B}") + fr("reflex: {B}"),
             a="acute: 12° and 89°. obtuse: 91°. reflex: 199°.",
             notes="Compare each number with 90 and 180. 89 is less than 90: acute. 91 is greater than 90: obtuse."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle all the acute angles.", svg=W(lettered([angle(70, 20), angle(100, 10), angle(20, 30), angle(200, 0, r1=100)], per_row=2, cell=220)),
             a="A and C"),
        dict(stars=1, prompt="Circle the obtuse angle.", svg=W(lettered([angle(80, 15), angle(145, 10), angle(260, 30, r1=100)], per_row=2, cell=230)), a="B"),
        dict(stars=1, prompt="Circle the name of each angle.", work=fr("45°: " + pick("acute", "obtuse", "reflex")) + fr("120°: " + pick("acute", "obtuse", "reflex"))
             + fr("300°: " + pick("acute", "obtuse", "reflex")), a="45° acute, 120° obtuse, 300° reflex"),
        dict(stars=2, prompt="Draw an acute angle, a right angle and an obtuse angle. Label them.", svg=sqpaper(12, 5, 36),
             a="3 angles, for example 45° (acute), 90° (right) and 135° (obtuse), each labeled."),
        dict(stars=2, prompt="Name each angle in the shape.", svg=shape(TRAP, s=1.5, marks=(0, 1, 2, 3), letters="ABCD", mr=24),
             work=fr("A {B}") + fr("B {B}") + fr("C {B}") + fr("D {B}"), a="A right, B obtuse, C acute, D right"),
        dict(stars=2, prompt="Which angle is obtuse? Circle the answer.", work=choices(["85°", "90°", "105°", "190°"]), a="105°"),
        dict(stars=3, prompt="1. Draw a shape with 2 acute angles. 2. Draw a shape with at least 2 obtuse angles.", svg=sqpaper(12, 5, 36),
             a="1. For example a triangle with angles 45°, 45° and 90°. 2. For example a hexagon (all its angles are obtuse) or a parallelogram."),
        dict(stars=3, prompt="Reem says: “If my angle was 3° smaller, it would be a right angle.” Is her angle acute or obtuse? Explain why.",
             work=fr(pick("acute", "obtuse")) + fr("because") + wlines(1), a="Obtuse. 90° + 3° = 93°, which is greater than 90°."),
    ],
    exit=[
        dict(wide=True, prompt="Circle all the shapes with an obtuse angle.",
             svg=W(shapes_lettered(["square", "hexagon", "right triangle", "parallelogram", "equilateral triangle", "obtuse triangle", "rectangle", "pentagon"],
                                 per_row=4, cell=210, s=1.15)), a="B, D, F and H (hexagon, parallelogram, obtuse triangle, pentagon)"),
    ],
)
L["student_intro"] = "In this lesson we will name angles as acute, right, obtuse or reflex."
finish_warm(L, WARM4, "Use 4 groups of 25 counters; place 682 on a number line from 600 to 700; shade 3 of 10 strips; use column subtraction with exchanges.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 2 · Classify angles"
L["guide_url"] = "https://drive.google.com/file/d/1GFMeY8sgqwRZk8WowRRU_t5H1PFYDkWn/view"
L["guide"] = guide(
    one="We name an angle by comparing it with a right angle (90°) and a straight line (180°): “It is ___ than a right angle, so it is ___.”",
    dnm="compare, do not guess: hold a right angle (paper corner) against the angle first, then think of a straight line. The length of the lines never changes the angle.",
    model="A paper corner (right angle) and a straight edge (180°) held against each angle; the angle maker tool shows the turn.",
    avoid="Measuring with a protractor (next steps). Judging by the length of the lines (Bilal). Calling 180° obtuse. Reading a reflex angle as acute.",
    strands=["multiplication (fluency)", "rounding (last term)", "decimals (last month)", "subtraction (earlier grade)"],
    checks=["A right angle = 90°.", "A straight line = 180°.", "The angle is less than a right angle."],
    gate="if “right angle = 90°, straight line = 180°” is not secure, stop and run the instructional assistant pre-teach: fold paper corners, put 2 together to make a straight line.",
    vocab=[("acute angle", "less than 90°"), ("obtuse angle", "greater than 90° and less than 180°"), ("reflex angle", "greater than 180°")],
    words=["“Is this angle bigger or smaller than a right angle?”", "“Is it greater than a straight line? Then it is reflex.”",
           "“Compare it with the corner. Do not look at the line length.”", "“What fact helps you decide?”"],
    routine="Look at the mark, compare with a right angle, compare with a straight line, name it, say why.",
    route=["Fix the 2 benchmarks: a right angle is 90°, a straight line is 180°.", "Compare: smaller than a right angle is acute.",
           "Between a right angle and a straight line is obtuse.", "Past a straight line is reflex: the mark goes the long way around.",
           "Bilal: same opening, different line lengths: same angle."],
    ido_watch=["<b>Says the longer lines make a bigger angle:</b> “The angle is the turn, not the lines.”",
               "<b>Reads the reflex angle as acute:</b> “Which way does the mark go? Past a straight line?”"],
    talk="Partner A holds the paper corner on the angle. Partner B names it with the stem. Swap.",
    wedo_watch=["<b>Calls 91° acute:</b> “Is 91 greater or less than 90?”", "<b>Labels B as acute because it is tilted:</b> “Turn the paper. Does the corner fit?”"],
    stuck="Sort into 2 piles first: smaller than a right angle, bigger than a right angle. Then split the bigger pile.",
    indep="Check every student's first ★ problem within 2 minutes. Keep paper corners and straight edges on the tables. Read each question aloud.",
    skip="Protect: naming acute, right, obtuse and reflex by comparing. Leave the ★★★ problems until naming is secure.",
    exits=["B, D, F and H: finds obtuse angles inside shapes (hexagon, parallelogram, obtuse triangle, pentagon)."],
    show="Show 4 angles, one of each kind. “Name each. How did you decide?” Insist on the comparison, not a guess.",
    stems="“It is less than 90°, so it is acute.” “It is greater than 90° but less than 180°, so it is obtuse.” “It is greater than 180°, so it is reflex.”",
    support="Paper corners (right-angle checkers), straight edges, the angle maker tool and squared paper on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: acute angle, obtuse angle, reflex angle.",
                      point="We name an angle by comparing it: less than a right angle is acute, between a right angle and a straight line is obtuse, past a straight line is reflex.",
                      ell="Show each with 2 arms: a small turn “acute”, a wide turn “obtuse”, past a straight line “reflex”. Students copy and echo.",
                      student="“It is less than 90°, so it is acute.” Choral, partner, alone.",
                      tier2="Give a paper corner. Sort angle cards into 2 piles (smaller or bigger than the corner) before naming.")

PR = lambda d: {"k": "protractor", "deg": d}
AN = lambda d: {"k": "angle", "deg": d}
SH = lambda *n: {"k": "shapes2d", "shapes": list(n), "show": ["angles"]}
GR = lambda c=12, r=5: {"k": "grid", "cols": c, "rows": r}
attach(L, {
    "prereq": [
        N("In this problem we remember a right angle.", "A right angle is a quarter turn. 4 right angles make a full turn of 360°, so 1 is 90°.",
          ["Show a quarter turn.", "360 ÷ 4 = 90.", "Write 90."], "Frame: “A right angle is 90°.”", "Fold a paper corner.",
          "Writing 100. Response: “4 right angles make 360°. 360 ÷ 4?”", tools=[AN(90)]),
        N("In this problem we remember a straight line.", "2 right angles side by side make a straight line: 90 + 90 = 180.",
          ["Put 2 paper corners together.", "90 + 90 = 180.", "Write 180."], "Frame: “A straight line is 180°.”", "Put 2 folded corners side by side.",
          "Writing 360. Response: “That is a full turn. How many right angles in a straight line?”", tools=[AN(180)]),
        N("In this problem we compare with a right angle.", "The angle fits inside the paper corner, so it is less than a right angle.",
          ["Put the paper corner on the angle.", "Does the angle fit inside?", "Circle less than."], "Frame: “It is less than a right angle.”",
          "Use a paper corner.", "Circling greater than (long lines). Response: “Look at the opening, not the lines.”",
          stuck="Gate: if 90° and 180° are not secure, run the instructional assistant pre-teach first.", tools=[PR(50)]),
    ],
    "ido": [
        N("In this problem we name an acute angle.", "It is smaller than a right angle, so it is less than 90°: acute.",
          ["Put a paper corner on it.", "Smaller than the corner.", "Less than 90°: acute."], "Frame: “It is less than 90°, so it is acute.”",
          "Use a paper corner.", "Saying obtuse because the lines are long. Response: “Look at the opening.”",
          say="“Is it bigger or smaller than a right angle?”", student="“It is acute.”", tools=[PR(40)]),
        N("In this problem we name an obtuse angle.", "It is bigger than a right angle but smaller than a straight line: obtuse.",
          ["Compare with the corner: bigger.", "Compare with a straight line: smaller.", "Between 90° and 180°: obtuse."],
          "Frame: “It is greater than 90° but less than 180°, so it is obtuse.”", "Use a paper corner and a ruler as a straight line.",
          "Saying reflex. Response: “Is it past a straight line?”", tools=[PR(130)]),
        N("In this problem we name a reflex angle.", "The mark goes the long way around, past a straight line, so it is greater than 180°: reflex.",
          ["Follow the red mark with a finger.", "Does it go past a straight line?", "Yes: greater than 180°. Reflex."],
          "Frame: “It is greater than 180°, so it is reflex.”", "Turn a ruler around the long way to show the turn.",
          "Saying acute (looks at the small gap). Response: “Which side has the mark?”", tools=[AN(250)]),
    ],
    "wedo": [
        N("In this problem we check what Bilal says.", "Both angles are the same turn (130°). Line length does not change the size of an angle.",
          ["Look at the openings, not the lines.", "Compare each with a right angle: both bigger.", "Both are obtuse.", "Bilal is wrong: false."],
          "Frame: “False, because both angles are the same size.”", "Trace x on tracing paper and put it on y.",
          "Agreeing with Bilal. Response: “The angle is the turn, not the lines.”", tools=[PR(130)]),
        N("In this problem we label 4 angles.", "Compare each angle with a right angle, then a straight line. Turning the paper does not change the angle.",
          ["A: bigger than 90°, less than 180°: obtuse.", "B: the square mark: right.", "C: smaller than 90°: acute.", "D: past a straight line: reflex."],
          "Frame: “A is ___ because ___.”", "Use a paper corner on each.", "Calling B acute because it is tilted. Response: “Turn the paper. Does the corner fit?”",
          tools=[AN(160), AN(300)]),
        N("In this problem we sort angle sizes.", "Compare each number with 90 and 180: under 90 acute, 90 to 180 obtuse, over 180 reflex.",
          ["12 and 89: less than 90: acute.", "91: between 90 and 180: obtuse.", "199: greater than 180: reflex."],
          "Frame: “___ is less than 90, so it is acute.”", "Write 90 and 180 on a number line; place each number.",
          "Putting 89 or 91 in the wrong place. Response: “Is it greater or less than 90?”",
          tools=[{"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [12, 89, 91, 199]}]),
    ],
    "youdo": [
        N("In this problem we find all the acute angles.", "Acute angles are smaller than a right angle: A and C.",
          ["Put a paper corner on each angle.", "Smaller than the corner: acute.", "Circle A and C."], "Frame: “A is acute because ___.”",
          "Use a paper corner.", "Circling only C. Response: “Check every angle. There may be more than 1.”", tell="“Circle all of them. There may be more than 1.”",
          tools=[PR(70), PR(20)]),
        N("In this problem we find the obtuse angle.", "Obtuse is between a right angle and a straight line: B (145°).",
          ["Compare each with a right angle.", "Then with a straight line.", "Circle B."], "Frame: “B is obtuse because ___.”", "Use a paper corner and a ruler.",
          "Circling C (reflex). Response: “Is it past a straight line?”", tell="“Obtuse is bigger than a right angle, smaller than a straight line.”", tools=[PR(145)]),
        N("In this problem we name angle sizes.", "Compare each size with 90 and 180.",
          ["45 is less than 90: acute.", "120 is between 90 and 180: obtuse.", "300 is greater than 180: reflex."], "Frame: “___° is ___ because ___.”",
          "Use a number line with 90 and 180 marked.", "Calling 120° reflex. Response: “Is 120 greater than 180?”", tell="“Compare with 90 first. Then with 180.”",
          tools=[PR(120)]),
        N("In this problem we draw 3 kinds of angle.", "A right angle follows 2 grid lines; acute is smaller, obtuse is bigger, so the right angle helps draw the others.",
          ["Draw a right angle on the grid lines.", "Draw an acute angle: smaller than the right angle.", "Draw an obtuse angle: bigger.", "Label each one."],
          "Frame: “This is my ___ angle.”", "Use a paper corner to check each angle.", "Drawing 2 acute angles. Response: “Is it bigger than the corner?”",
          tell="“Use a ruler. Start with the right angle.”", tools=[GR(), AN(90)]),
        N("In this problem we name the angles in a shape.", "Each corner of the shape is an angle. Compare each with a right angle.",
          ["A and D have square marks: right.", "B is bigger than 90°: obtuse.", "C is smaller than 90°: acute."], "Frame: “Angle ___ is ___.”",
          "Put a paper corner in each corner of the shape.", "Calling B acute (the short side). Response: “Look at the opening inside the shape.”",
          tell="“Look inside the shape at each corner.”", tools=[PR(121), PR(59)]),
        N("In this problem we choose the obtuse angle.", "Obtuse is greater than 90° and less than 180°: only 105°.",
          ["85: less than 90.", "90: right angle.", "105: between 90 and 180.", "190: greater than 180.", "Circle 105°."],
          "Read each size aloud.", "Use a number line with 90 and 180.", "Circling 190°. Response: “Is 190 less than 180?”",
          tell="“Check each size against 90 and 180.”", tools=[PR(105)]),
        N("In this problem we draw shapes with given angles.", "Every triangle has at least 2 acute angles; a hexagon's corners are all obtuse.",
          ["Draw a triangle: check 2 corners are smaller than a right angle.", "Draw a shape with wide corners, like a hexagon.", "Check 2 corners are obtuse."],
          "Frame: “My shape has ___ acute angles.”", "Give shape cards (triangle, hexagon) to trace.", "Drawing a rectangle for obtuse. Response: “Are its corners bigger than a right angle?”",
          tell="“Draw first. Then check each corner.”", reveals="Uses angle names inside shapes. Skip if overloaded.", tools=[GR(), SH("hexagon", "right triangle")]),
        N("In this problem we reason about Reem's angle.", "3° smaller makes a right angle, so her angle is 3° bigger than a right angle: 93°, obtuse.",
          ["A right angle is 90°.", "Her angle is 3° more: 90 + 3 = 93.", "93 is greater than 90 and less than 180.", "Obtuse."],
          "Frame: “It is obtuse because 93° is greater than 90°.”", "Show 90° with the angle maker, then open it 3° more.",
          "Answering acute (90 − 3 = 87). Response: “Smaller makes it 90. So is it bigger or smaller than 90 now?”",
          tell="“Start at 90°. Think: bigger or smaller?”", reveals="Reasons at the 90° boundary. Skip if overloaded.", tools=[PR(93)]),
    ],
    "exit": [
        N("In this problem we find obtuse angles in shapes.", "A shape has an obtuse angle when one corner is wider than a right angle but not a straight line: the hexagon, parallelogram, obtuse triangle and pentagon (B, D, F, H).", ["Put a paper corner in each corner of a shape.", "Wider than the paper corner: obtuse.", "Circle shapes with an obtuse corner."],
          "Read the question aloud.", "Read aloud.", "Circling the rectangle. Note it; do not correct now.", reveals="Finds obtuse angles inside shapes."),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards + warm-up guides (QA qw5)
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd0(support=s)


def _warm_guides(L, G):
    L["warm4_guides"] = G
    for w, g in zip(L["warm4"], G): w["guide"] = g


CORNER = "Make a paper corner: fold a sheet of paper twice. It is a right angle (90°)."
_add_support(L, {
    "prereq": [
        _S(["Stand up. Face the board.", "Make a quarter turn. That is 1 right angle.", "Make 4 quarter turns: a full turn, 360°."],
           ["Draw a circle cut into 4 equal parts.", "1 part is a quarter turn: 360 ÷ 4 = 90."], "“4 right angles make a full turn. So 1 right angle is 90°.”", [AN(90)]),
        _S([CORNER, "Put 2 paper corners side by side.", "Their edges make a straight line: 90 + 90 = 180."],
           ["Draw a straight line. Mark the middle.", "Draw 2 right angle squares on it."], "“2 right angles make a straight line: 180°.”", [AN(180)]),
        _S([CORNER, "Put its corner on the vertex. One edge on one line.", "The other line is inside the corner: less than 90°."],
           ["Trace the angle.", "Draw a right angle on top in another color.", "The angle is inside it."], "“It fits inside the right angle, so it is less than 90°.”", [PR(50)]),
    ],
    "ido": [
        _S([CORNER, "Put it on the angle.", "The angle fits inside: acute."], ["Draw a right angle on top of the angle.", "The angle is smaller: acute."],
           "“Smaller than a right angle is acute.”", [PR(40)]),
        _S([CORNER, "The angle is wider than the corner.", "Lay a ruler: it is not a straight line yet. Obtuse."],
           ["Draw a right angle and a straight line on the angle.", "It sits between them: obtuse."], "“Bigger than 90°, less than 180°: obtuse.”", [PR(130)]),
        _S(["Hold 2 rulers as the 2 lines.", "Turn one ruler the long way around, past a straight line.", "That big turn is reflex."],
           ["Trace the red mark with a finger.", "Shade the inside of the mark: more than half a circle."], "“The mark goes past a straight line, so it is greater than 180°.”", [AN(250)]),
    ],
    "wedo": [
        _S(["Trace angle x on tracing paper.", "Put it on angle y. The openings match.", "Long or short lines, the turn is the same."],
           ["Draw both angles with the same opening.", "Make the lines longer on one. The arc is the same."], "“The angle is the turn, not the length of the lines.”", [PR(130)]),
        _S([CORNER, "Hold it on A, B, C and D in turn.", "Sort: inside the corner, the same, wider, past a straight line."],
           ["Draw a table: acute, right, obtuse, reflex.", "Write each letter in its column."], "“Compare with 90°, then with 180°.”", [AN(160), AN(90), AN(300)]),
        _S(["Make 4 cards: 12°, 91°, 199°, 89°.", "Put them on a floor line with 0, 90, 180 and 360 marked.", "Read which part each card is in."],
           ["Draw a number line 0 to 360.", "Mark 90 and 180 in red.", "Place each number."], "“Less than 90 is acute. 90 to 180 is obtuse. More than 180 is reflex.”",
           [{"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [12, 89, 91, 199]}]),
    ],
    "youdo": [
        _S([CORNER, "Hold it on each angle.", "Circle every angle that fits inside."], ["Draw a small square (right angle) next to each angle.", "Smaller than the square: acute."],
           "“Check every angle. There can be more than 1.”", [PR(70), PR(20)]),
        _S([CORNER, "Find the angle wider than the corner.", "Check it is less than a straight line with a ruler."], ["Shade the opening of each angle.", "Which one is between a right angle and a straight line?"],
           "“Obtuse is between a right angle and a straight line.”", [PR(145)]),
        _S(["Make a 0 to 360 floor line with 90 and 180 marked.", "Stand on 45, 120, 300.", "Say the part you stand in."], ["Draw a number line 0 to 360.", "Mark 90 and 180.", "Mark 45, 120, 300."],
           "“Compare with 90, then with 180.”", [{"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [45, 120, 300]}]),
        _S(["Use 2 straws as the lines.", "Make a right angle with a paper corner.", "Close the straws: acute. Open them: obtuse."],
           ["Draw the right angle on grid lines first.", "Draw the acute angle inside it, the obtuse one outside it."], "“Start with the right angle. Smaller is acute, bigger is obtuse.”", [AN(45), AN(90), AN(135)]),
        _S([CORNER, "Put it in each corner of the shape, inside.", "Say: the same, smaller or bigger."], ["Mark each corner: square for right, small arc for acute, big arc for obtuse."],
           "“Each corner is an angle. Compare it with a right angle.”", [SH("trapezoid"), PR(121), PR(59)]),
        _S(["Make 4 cards: 85°, 90°, 105°, 190°.", "Place them on a 0 to 360 floor line.", "Pick the card between 90 and 180."], ["Draw 0 to 360 with 90 and 180 marked.", "Mark the 4 numbers."],
           "“Obtuse is greater than 90 and less than 180.”", [{"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [85, 90, 105, 190]}]),
        _S(["Make a triangle with 3 straws.", "Check 2 corners with a paper corner: smaller, acute.", "Make a hexagon with pattern blocks: the corners are wider."],
           ["Draw the triangle on the grid.", "Mark the 2 acute corners.", "Draw a hexagon and mark 2 obtuse corners."], "“Draw first, then check each corner.”", [GR(), SH("hexagon", "right triangle")]),
        _S(["Show 90° with the angle maker or 2 straws.", "Open it 3° more.", "It is now wider than a right angle."], ["Draw a number line 80 to 100.", "Jump 3 from 90 to 93."],
           "“Smaller makes 90, so her angle is bigger than 90: obtuse.”", [PR(93), {"k": "numberline", "from": 80, "to": 100, "step": 1, "labels": [80, 90, 100], "jumps": [[90, 93, "+3"]]}]),
    ],
    "exit": [
        _S(["Give the 8 shapes as cut-outs.", "Put a paper corner in each corner.", "Sort: has a wider corner, or not."], ["Mark the wider corners with a big arc.", "Circle the shapes with an arc."],
           "“An obtuse angle is wider than a right angle.”", [SH("square", "hexagon", "right triangle", "parallelogram", "equilateral triangle", "pentagon")]),
    ],
})

_warm_guides(L, [
    _gd0(intro="We work out 4 groups of 25.", steps=["Count in 25s: 25, 50, 75, 100.", "Write 100."], point="4 × 25 is 4 equal groups of 25; 4 quarters of 100 make 100.",
         ell="Frame: “4 groups of 25 is ___.”", tier2="Use 4 bars of 25.", watch="Writing 80 (4 × 20). Response: “Count in 25s.”",
         tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}],
         support=_S(["Put 25 counters in each of 4 cups.", "Count in 25s."], ["Draw 4 equal bars, write 25 in each.", "Add: 50, 75, 100."], "“4 groups of 25 make 100.”",
                    [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}])),
    _gd0(intro="We round 682 to the nearest hundred.", steps=["682 is between 600 and 700.", "The halfway number is 650.", "682 is past 650: 700."],
         point="We round to the closer hundred: 682 is nearer 700 than 600.", ell="Frame: “682 is closer to ___.”", tier2="Use a number line 600 to 700.",
         watch="Writing 600. Response: “Which hundred is closer?”", tools=[{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}],
         support=_S(["Make a floor line 600 to 700.", "Stand on 682.", "Walk to the closer hundred."], ["Draw 600 to 700, mark 650.", "Mark 682. Which end is closer?"],
                    "“682 is past halfway, so it rounds up to 700.”", [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}])),
    _gd0(intro="We write 3 tenths as a decimal.", steps=["The ones are 0.", "3 goes in the tenths place.", "Write 0.3."],
         point="3 tenths is 3 of 10 equal parts of 1 whole, so it is less than 1: 0.3.", ell="Frame: “3 tenths is 0.___.”", tier2="Shade 3 of 10 strips.",
         watch="Writing 3.10. Response: “How many ones? How many tenths?”", tools=[{"k": "decimalgrid", "grid": 10, "shaded": 3}],
         support=_S(["Take 10 strips for 1 whole.", "Take 3: 3 tenths."], ["Draw a bar cut into 10 parts.", "Shade 3. Write 0.3."], "“3 tenths: 0 ones and 3 tenths.”",
                    [{"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}])),
    _gd0(intro="We subtract 389 from 756.", steps=["Ones: 6 − 9, exchange 1 ten: 16 − 9 = 7.", "Tens: 4 − 8, exchange 1 hundred: 14 − 8 = 6.", "Hundreds: 6 − 3 = 3."],
         point="When a digit is too small, exchange 1 from the next place; the number keeps its value.", ell="Frame: “I exchange 1 ___ for 10 ___.”", tier2="Use base-10 blocks.",
         watch="Taking 6 from 9. Response: “Top minus bottom. Exchange first.”", tools=[{"k": "column", "op": "-", "a": 756, "b": 389}],
         support=_S(["Build 756 with base-10 blocks.", "Exchange 1 ten for 10 ones, take 9 ones.", "Exchange 1 hundred for 10 tens, take 8 tens, then 3 hundreds."],
                    ["Draw 756 as hundreds, tens and ones.", "Cross out 389, exchanging as you go.", "Count what is left: 367."], "“We exchange, then take away. 756 − 389 = 367.”",
                    [{"k": "column", "op": "-", "a": 756, "b": 389}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 756}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}, {"k": "barbuilder", "story": "4 × 25 =", "target": {"mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}}, {"k": "column", "op": "x", "a": "4", "b": "25"}],
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}, {"k": "pvchart", "digits": 682}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}, {"k": "fractionbar", "den": 10, "shaded": 3}],
        [{"k": "column", "op": "-", "a": 756, "b": 389}, {"k": "base10", "a": 756, "b": 389, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 756}],
    ],
    "prereq": [
        [{"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 180}, {"k": "protractor", "deg": 180}, {"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}],
        [{"k": "protractor", "deg": 50}, {"k": "angle", "deg": 50}],
    ],
    "ido": [
        [{"k": "protractor", "deg": 40}, {"k": "angle", "deg": 40}],
        [{"k": "protractor", "deg": 130}, {"k": "angle", "deg": 130}],
        [{"k": "angle", "deg": 250}, {"k": "protractor", "deg": 250}],
    ],
    "wedo": [
        [{"k": "protractor", "deg": 130}, {"k": "angle", "deg": 130}],
        [{"k": "angle", "deg": 160}, {"k": "protractor", "deg": 160}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [12, 89, 91, 199]}, {"k": "sorter", "items": ["12°", "91°", "199°", "89°"], "groups": ["acute", "obtuse", "reflex"]}, {"k": "angle", "deg": 89}],
    ],
    "youdo": [
        [{"k": "protractor", "deg": 70}, {"k": "angle", "deg": 70}],
        [{"k": "protractor", "deg": 145}, {"k": "angle", "deg": 145}],
        [{"k": "protractor", "deg": 120}, {"k": "angle", "deg": 120}, {"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [45, 120, 300]}],
        [{"k": "grid", "cols": 12, "rows": 5}, {"k": "protractor", "deg": 90}, {"k": "angle", "deg": 90}],
        [{"k": "protractor", "deg": 121}, {"k": "angle", "deg": 121}, {"k": "shapes2d", "shapes": ["trapezoid"], "show": ["angles"]}],
        [{"k": "protractor", "deg": 105}, {"k": "angle", "deg": 105}, {"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [85, 90, 105, 190]}],
        [{"k": "grid", "cols": 12, "rows": 5}, {"k": "array", "rows": 5, "cols": 12, "showTotal": True}, {"k": "areatiles", "cols": 12, "rows": 5}],
        [{"k": "protractor", "deg": 93}, {"k": "angle", "deg": 93}, {"k": "numberline", "from": 80, "to": 100, "step": 1, "labels": [80, 90, 100], "jumps": [[90, 93, "+3"]]}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["square", "hexagon", "right triangle", "parallelogram", "equilateral triangle", "pentagon"], "show": ["angles"]}, {"k": "geoboard", "size": 5}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 25, "cols": 4, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}),
        ({"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}, {"k": "pvchart", "digits": 682}),
        ({"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ([{"k": "base10", "a": 756, "b": 389, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 756}], {"k": "column", "op": "-", "a": 756, "b": 389}),
    ],
    "prereq": [
        ({"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90}),
        ({"k": "angle", "deg": 180}, {"k": "angle", "deg": 180}),
        ({"k": "protractor", "deg": 50}, {"k": "angle", "deg": 50}),
    ],
    "ido": [
        ({"k": "protractor", "deg": 40}, {"k": "angle", "deg": 40}),
        ({"k": "protractor", "deg": 130}, {"k": "angle", "deg": 130}),
        ({"k": "angle", "deg": 250}, {"k": "protractor", "deg": 250}),
    ],
    "wedo": [
        ({"k": "angle", "deg": 130}, {"k": "angle", "deg": 130}),
        ({"k": "angle", "deg": 160}, {"k": "angle", "deg": 90}),
        ({"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [12, 89, 91, 199]}, {"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [12, 89, 91, 199]}),
    ],
    "youdo": [
        ({"k": "protractor", "deg": 70}, {"k": "angle", "deg": 70}),
        ({"k": "protractor", "deg": 145}, {"k": "angle", "deg": 145}),
        ({"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [45, 120, 300]}, {"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [45, 120, 300]}),
        ({"k": "angle", "deg": 45}, {"k": "grid", "cols": 12, "rows": 5}),
        ([{"k": "symmetry", "shape": "trapezoid", "line": "vertical"}, {"k": "shapes2d", "shapes": ["trapezoid"], "show": ["angles"]}], {"k": "angle", "deg": 121}),
        ({"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": [0, 90, 180, 360], "marks": [85, 90, 105, 190]}, {"k": "protractor", "deg": 105}),
        ({"k": "shapes2d", "shapes": ["hexagon", "right triangle"], "show": ["angles"]}, {"k": "grid", "cols": 12, "rows": 5}),
        ({"k": "angle", "deg": 93}, {"k": "numberline", "from": 80, "to": 100, "step": 1, "labels": [80, 90, 100], "jumps": [[90, 93, "+3"]]}),
    ],
    "exit": [
        ({"k": "shapes2d", "shapes": ["square", "hexagon", "right triangle", "parallelogram", "equilateral triangle", "pentagon"], "show": ["angles"]}, {"k": "shapes2d", "shapes": ["square", "hexagon", "right triangle", "parallelogram", "equilateral triangle", "pentagon"], "show": ["angles"]}),
    ],
})
# ---- end best tools ----
