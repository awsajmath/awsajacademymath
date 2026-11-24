"""Grade 4 · Classify angles (site title "Classify angles").
Sources: WRM Y5 Summer Block 1 (Shape) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn to the true size: each angle has 2 rays and a red mark
(an arc, or a small square for a right angle; a reflex angle's arc goes the long way round); plain shapes with letters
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
    Wm(big("A full turn = {B}°"), "360°", "A full turn = ___ degrees", "Angles", "last week"),
    Wm(wq("Write as a decimal.", None, "3/10 = {B}"), "0.3", "Write 3 tenths as a decimal.", "Decimals", "last month"),
    calc("1,456 − 389 =", "1,067", "Subtraction", "last term"),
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
             notes="The mark goes the long way round, past a straight line: greater than 180°. Reflex."),
    ],
    wedo=[
        dict(prompt="Tiny says angle x is acute and angle y is obtuse. True or false? Explain why.",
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
        dict(stars=3, prompt="Rosie says: “If my angle was 3° smaller, it would be a right angle.” Is her angle acute or obtuse? Explain why.",
             work=fr(pick("acute", "obtuse")) + fr("because") + wlines(1), a="Obtuse. 90° + 3° = 93°, which is greater than 90°."),
    ],
    exit=[
        dict(wide=True, prompt="Circle all the shapes with an obtuse angle.",
             svg=W(shapes_lettered(["square", "hexagon", "right triangle", "parallelogram", "equilateral triangle", "obtuse triangle", "rectangle", "pentagon"],
                                 per_row=4, cell=210, s=1.15)), a="B, D, F and H (hexagon, parallelogram, obtuse triangle, pentagon)"),
    ],
)
L["student_intro"] = "In this lesson we will name angles as acute, right, obtuse or reflex."
finish_warm(L, WARM4, "Use 4 groups of 25 dh coins; turn your body all the way round; shade 3 of 10 strips; use column subtraction with exchanges.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 2 · Classify angles"
L["guide_url"] = "https://drive.google.com/file/d/1GFMeY8sgqwRZk8WowRRU_t5H1PFYDkWn/view"
L["guide"] = guide(
    one="We name an angle by comparing it with a right angle (90°) and a straight line (180°): “It is ___ than a right angle, so it is ___.”",
    dnm="compare, do not guess: hold a right angle (paper corner) against the angle first, then think of a straight line. The length of the lines never changes the angle.",
    model="A paper corner (right angle) and a straight edge (180°) held against each angle; the angle maker tool shows the turn.",
    avoid="Measuring with a protractor (next steps). Judging by the length of the lines (Tiny). Calling 180° obtuse. Reading a reflex angle as acute.",
    strands=["multiplication (fluency)", "angles (last week)", "decimals (last month)", "subtraction (last term)"],
    checks=["A right angle = 90°.", "A straight line = 180°.", "The angle is less than a right angle."],
    gate="if “right angle = 90°, straight line = 180°” is not secure, stop and run the TA pre-teach: fold paper corners, put 2 together to make a straight line.",
    vocab=[("acute angle", "less than 90°"), ("obtuse angle", "greater than 90° and less than 180°"), ("reflex angle", "greater than 180°")],
    words=["“Is this angle bigger or smaller than a right angle?”", "“Is it greater than a straight line? Then it is reflex.”",
           "“Compare it with the corner. Do not look at the line length.”", "“What fact helps you decide?”"],
    routine="Look at the mark, compare with a right angle, compare with a straight line, name it, say why.",
    route=["Fix the 2 benchmarks: a right angle is 90°, a straight line is 180°.", "Compare: smaller than a right angle is acute.",
           "Between a right angle and a straight line is obtuse.", "Past a straight line is reflex: the mark goes the long way round.",
           "Tiny: same opening, different line lengths: same angle."],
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
          stuck="Gate: if 90° and 180° are not secure, run the TA pre-teach first.", tools=[PR(50)]),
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
        N("In this problem we name a reflex angle.", "The mark goes the long way round, past a straight line, so it is greater than 180°: reflex.",
          ["Follow the red mark with a finger.", "Does it go past a straight line?", "Yes: greater than 180°. Reflex."],
          "Frame: “It is greater than 180°, so it is reflex.”", "Turn a ruler round the long way to show the turn.",
          "Saying acute (looks at the small gap). Response: “Which side has the mark?”", tools=[AN(250)]),
    ],
    "wedo": [
        N("In this problem we check what Tiny says.", "Both angles are the same turn (130°). Line length does not change the size of an angle.",
          ["Look at the openings, not the lines.", "Compare each with a right angle: both bigger.", "Both are obtuse.", "Tiny is wrong: false."],
          "Frame: “False, because both angles are the same size.”", "Trace x on tracing paper and put it on y.",
          "Agreeing with Tiny. Response: “The angle is the turn, not the lines.”", tools=[PR(130)]),
        N("In this problem we label 4 angles.", "Compare each angle with a right angle, then a straight line. Turning the paper does not change the angle.",
          ["A: bigger than 90°, less than 180°: obtuse.", "B: the square mark: right.", "C: smaller than 90°: acute.", "D: past a straight line: reflex."],
          "Frame: “A is ___ because ___.”", "Use a paper corner on each.", "Calling B acute because it is tilted. Response: “Turn the paper. Does the corner fit?”",
          tools=[AN(160), AN(300)]),
        N("In this problem we sort angle sizes.", "Compare each number with 90 and 180: under 90 acute, 90 to 180 obtuse, over 180 reflex.",
          ["12 and 89: less than 90: acute.", "91: between 90 and 180: obtuse.", "199: greater than 180: reflex."],
          "Frame: “___ is less than 90, so it is acute.”", "Write 90 and 180 on a number line; place each number.",
          "Putting 89 or 91 in the wrong place. Response: “Is it greater or less than 90?”",
          tools=[{"k": "numberline", "from": 0, "to": 360, "step": 30, "labels": "all"}]),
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
        N("In this problem we reason about Rosie's angle.", "3° smaller makes a right angle, so her angle is 3° bigger than a right angle: 93°, obtuse.",
          ["A right angle is 90°.", "Her angle is 3° more: 90 + 3 = 93.", "93 is greater than 90 and less than 180.", "Obtuse."],
          "Frame: “It is obtuse because 93° is greater than 90°.”", "Show 90° with the angle maker, then open it 3° more.",
          "Answering acute (90 − 3 = 87). Response: “Smaller makes it 90. So is it bigger or smaller than 90 now?”",
          tell="“Start at 90°. Think: bigger or smaller?”", reveals="Reasons at the 90° boundary. Skip if overloaded.", tools=[PR(93)]),
    ],
    "exit": [
        N("In this problem we find obtuse angles in shapes.", "B, D, F, H.", ["Check each corner.", "Circle shapes with an obtuse corner."],
          "Read the question aloud.", "Read aloud.", "Circling the rectangle. Note it; do not correct now.", reveals="Finds obtuse angles inside shapes."),
    ],
})
