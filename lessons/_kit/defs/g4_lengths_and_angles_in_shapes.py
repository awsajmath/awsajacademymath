"""Grade 4 · Lengths and angles in shapes.
Sources: WRM Y5 Summer Block 1 (Shape) Step 8 teaching slides and its Guide D teaching guide (Curriculum Hub).
Find unknown lengths and angles in shapes by reasoning from facts we know, not by measuring: a right angle is 90°,
angles on a straight line sum to 180°, a square has 4 equal sides, opposite sides of a rectangle are equal, every
angle of an equilateral triangle is 60°. Mark what you know on the shape first: "I know ___, so the missing ___ is
___." Test formats: True / False, "Explain why", 3-option multiple choice, 2-step problems with their own working
grid. Pictures are our own (not to scale). Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, fig)

S = 3 ** 0.5 / 2
# a square with a diagonal: angle a at the bottom left corner
SQ_DIAG = fig([(0, 0), (240, 0), (240, 240), (0, 240)], right=[0, 2], ticks={0: 1, 1: 1, 2: 1, 3: 1}, lines=[((0, 240), (240, 0))],
              marks=[((0, 240), (240, 240), (240, 0), "a")], fs=36)


def rect_diag(known, lab="a", fs=36):
    """a rectangle with a diagonal from the bottom left; the bottom part of that corner is `known`, the top part `lab`."""
    return fig([(0, 0), (340, 0), (340, 200), (0, 200)], right=[0, 1, 2], lines=[((0, 200), (340, 0))],
               marks=[((0, 200), (340, 200), (340, 0), known), ((0, 200), (340, 0), (0, 0), lab)], fs=fs, ar=50)


def lshape(top, rv, step, low, bottom, left, fs=44):
    """an L shape (y down): top width, the right side of the top part, the step, the lower right side, bottom, left."""
    u = 30
    return fig([(0, 0), (5 * u, 0), (5 * u, 4 * u), (10 * u, 4 * u), (10 * u, 8 * u), (0, 8 * u)],
               sides={0: top, 1: rv, 2: step, 3: low, 4: bottom, 5: left}, right=[0, 1, 3, 4, 5], fs=fs)


def rhombus2(lab="a", fs=36):
    s = 200
    h = s * S
    return fig([(0, h), (s, h), (1.5 * s, 0), (0.5 * s, 0)], lines=[((0.5 * s, 0), (s, h))], angs={0: "60°", 1: lab},
               ticks={0: 1, 1: 1, 2: 1, 3: 1}, fs=fs, ar=40)


def trap3(lab="a", fs=36):
    s = 150
    h = s * S
    return fig([(0, h), (2 * s, h), (1.5 * s, 0), (0.5 * s, 0)], lines=[((0.5 * s, 0), (s, h)), ((s, h), (1.5 * s, 0))],
               angs={3: lab}, marks=[((0, h), (2 * s, h), (0.5 * s, 0), "60°")], fs=fs, ar=40)


def house(fs=34):
    s = 200
    return fig([(0, 208 + s), (s, 208 + s), (s, 208), (s / 2, 208 - s * S), (0, 208)], dashed=[((0, 208), (s, 208))],
               sides={0: "6 cm"}, ticks={0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, right=[0, 1], fs=fs)


def rect(top, right, bottom, left, w=340, h=170, fs=44, mid=False):
    return fig([(0, 0), (w, 0), (w, h), (0, h)], sides={0: top, 1: right, 2: bottom, 3: left}, right=[0, 1, 2, 3], fs=fs,
               lines=[((w / 2, 0), (w / 2, h))] if mid else ())


WARM4 = [
    calc("7 × 6 =", "42", "Multiply", "fluency"),
    calc("180 − 125 =", "55", "Angles", "last week"),
    Wm(wq("Find the perimeter. The square has sides of 9 cm.", None, "{B} cm"), "36", "Perimeter of a 9 cm square?", "Perimeter", "last month"),
    Wm(wq("Round 4,682 to the nearest 100.", None, "{B}"), "4,700", "4,682 to the nearest 100?", "Place value", "last term"),
]

L = dict(
    id="G4_Lengths_and_angles_in_shapes", warm_h=30, check_h=46,
    tools=["angle", "shapes2d", "ruler", "grid"],
    grade="Grade 4",
    title="Lengths and angles in shapes",
    ican="I can find missing lengths and angles in shapes. I use facts I know.",
    ccss="4.G.A.2, 4.MD.C.7",
    wrm="WRM Year 5 · Summer Block 1 · Step 8",
    prereq=[
        dict(q=big("1 right angle = {B}°"), a="90", slide="A right angle is ___°"),
        dict(q=big("1 straight line = {B}°"), a="180", slide="A straight line is ___°"),
        dict(q='<p class="big">90 − 35 =</p>', a="55", slide="90 − 35 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("diagonal", "a line from one corner to the opposite corner"), ("interior angle", "an angle inside the shape at a corner"),
               ("opposite sides", "sides facing each other")],
        svg=rect_diag("35°"),
        rule="Mark what you know first: right angles are 90°, a straight line is 180°, opposite sides of a rectangle are equal. Then work out the missing value.",
        stem="I know ___, so the missing ___ is ___.",
    ),
    ido=[
        dict(prompt="The diagonal cuts the square's corner in half. Find angle a.", svg=SQ_DIAG, work=fr("a = 90° ÷ 2 = {B}°"), a="45",
             notes="The corner of a square is 90°. The diagonal makes 2 equal parts: 90 ÷ 2 = 45."),
        dict(prompt="Find angle a.", svg=rect_diag("35°"), work=fr("a = 90° − 35° = {B}°"), a="55",
             notes="The rectangle's corner is a right angle: 90°. The diagonal splits it into 35° and a. 90 − 35 = 55."),
        dict(prompt="Find the missing lengths a and b.", svg=lshape("5 cm", "4 cm", "a", "b", "10 cm", "8 cm"),
             work=frs("a = 10 − 5 = {B} cm", "b = 8 − 4 = {B} cm"), a="5; 4",
             notes="The bottom is 10 cm. The top is 5 cm, so the step a is 10 − 5 = 5 cm. The left is 8 cm. The upper right is 4 cm, so b = 8 − 4 = 4 cm."),
    ],
    wedo=[
        dict(prompt="The perimeter of the square is 36 cm. Find the length of 1 side.",
             svg=fig([(0, 0), (200, 0), (200, 200), (0, 200)], right=[0, 1, 2, 3], ticks={0: 1, 1: 1, 2: 1, 3: 1}, sides={2: "?"}, fs=36),
             work=fr("36 ÷ 4 = {B} cm"), a="9"),
        dict(prompt="The shape is made of 2 equilateral triangles. Find angle a.", svg=rhombus2(), work=fr("a = 60° + 60° = {B}°"), a="120",
             notes="Every angle in an equilateral triangle is 60°. Angle a is made of 2 of those angles: 60 + 60 = 120."),
        dict(prompt="Find the missing lengths a and b.", svg=rect("9 cm", "4 cm", "a", "b"), work=frs("a = {B} cm", "b = {B} cm"), a="9; 4",
             notes="Opposite sides of a rectangle are equal: a is the same as the top, b the same as the right side."),
        dict(prompt="Tiny says: “Angle a is 40°.” Circle True or False.", svg=SQ_DIAG, work=TF, a="False. The diagonal cuts 90° in half: a = 45°."),
    ],
    youdo=[
        dict(stars=1, prompt="Find angle a.", svg=rect_diag("60°"), work=fr("a = 90° − 60° = {B}°"), a="30"),
        dict(stars=1, prompt="Find the missing lengths a and b.", svg=rect("12 cm", "5 cm", "a", "b"), work=frs("a = {B} cm", "b = {B} cm"), a="12; 5"),
        dict(stars=1, prompt="Circle the size of angle a.", svg=SQ_DIAG, work=mc(["45°", "90°", "180°"]), a="a) 45°"),
        dict(stars=2, prompt="Find the missing lengths a and b.", svg=lshape("6 cm", "3 cm", "a", "b", "10 cm", "7 cm"),
             work=frs("a = {B} cm", "b = {B} cm"), a="4; 4"),
        dict(stars=2, prompt="The shape is made of 3 equilateral triangles. Find angle a.", svg=trap3(), work=fr("a = {B}°"), a="120"),
        dict(stars=2, prompt="2 squares make a rectangle. Each square has sides of 5 cm. Find the perimeter of the rectangle.",
             svg=rect("", "5 cm", "", "", w=340, h=170, mid=True), work=True, multistep=True, a="10 + 5 + 10 + 5 = 30 cm"),
        dict(stars=3, prompt="A square and an equilateral triangle make this shape. All the sides are 6 cm. Find the perimeter.", svg=house(),
             work=True, multistep=True, a="5 sides of 6 cm: 5 × 6 = 30 cm"),
        dict(stars=3, prompt="Mo says: “Angle a is 50°. It looks like 50°.” Explain why Mo is wrong.", svg=SQ_DIAG,
             work=frs("The corner is {B}°.", "The diagonal cuts it in half, so a = {B}°."), a="90; 45"),
    ],
    exit=[
        dict(wide=True, prompt="Find angle a.", svg=rect_diag("28°"), work=fr("a = {B}°"), a="62"),
        dict(wide=True, prompt="Find the missing lengths a and b.", svg=lshape("4 cm", "2 cm", "a", "b", "9 cm", "6 cm"),
             work=frs("a = {B} cm", "b = {B} cm"), a="5; 4"),
    ],
)
L["student_intro"] = "In this lesson we will find missing lengths and angles in shapes. We use facts we already know."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line to 180 for box 2, a square drawn on grid paper for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 8 · Lengths and angles in shapes"
L["guide_url"] = "https://drive.google.com/file/d/1gh2doqluCEUe3CCRCaAYk4dj43lfQ0YG/view"
L["guide"] = guide(
    one="Find unknown lengths and angles in shapes by reasoning from facts we know (right angle 90°, straight line 180°, equal and opposite sides): “I know ___, so the missing ___ is ___.”",
    dnm="Mark every known fact on the shape before calculating. Do not measure: the pictures are not to scale.",
    model="An annotated shape: write 90°, side lengths and equal-side marks on it first, then calculate.",
    avoid="Reaching for a protractor or ruler. Trusting what the picture looks like. Forgetting a square corner is 90°.",
    strands=["multiply (fluency)", "angles (last week)", "perimeter (last month)", "rounding (last term)"],
    checks=["Right angle = 90°.", "Straight line = 180°.", "90 − 35 = 55."],
    gate="if “right angle = 90°” and “straight line = 180°” are not secure, stay with those facts first: they are the engine of every problem.",
    vocab=[("diagonal", "a line from one corner to the opposite corner"), ("interior angle", "an angle inside the shape at a corner"),
           ("opposite sides", "sides facing each other")],
    words=["“What do you already know? Mark it on the shape.”", "“A right angle is 90°. What is left over?”", "“Which side is opposite this side?”",
           "“Don't measure: reason.”"],
    routine="Read the shape, mark what you know, choose the fact that helps, say the sentence, then write the calculation.",
    route=["Label what you know: 90° corners, side lengths, equal marks.", "Ask: which fact unlocks the missing value?", "Halve a right angle: 45°.",
           "A diagonal splits 90° into 2 parts: 90 − known.", "Missing lengths: use opposite sides (whole − part).", "Composed shapes: add equal angles (60 + 60); add the sides for the perimeter."],
    ido_watch=["<b>Measures with a protractor:</b> “The picture is not to scale. Use what you know.”",
               "<b>a = 5 for both lengths in the L shape:</b> “Which whole side does a belong to? The bottom, 10.”"],
    talk="Partner A points to a known fact and says “I know ___.” Partner B finishes: “so the missing ___ is ___.”",
    wedo_watch=["<b>Divides the perimeter by 2:</b> “How many equal sides does a square have?”",
                "<b>Gives 60 for the rhombus angle:</b> “How many triangle corners meet at a?”"],
    stuck="Give a printed shape and colored pens: mark each fact on it. Use the shapes tool to show the equal sides.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Remind: mark what you know first.",
    skip="Protect: the diagonal angles and opposite-side lengths. Leave the house perimeter and the explaining ★★★ problems until the facts are secure.",
    exits=["90 − 28 = 62: uses the right angle.", "a = 9 − 4 = 5, b = 6 − 2 = 4: uses opposite sides."],
    show="“A student wrote a = 4 and b = 2 for the L shape. What did they do?” (Copied the nearby sides instead of whole − part.)",
    stems="“I know ___, so the missing ___ is ___.” “The corner is 90°, so a = 90 − ___.” “Opposite sides are equal.”",
    support="Printed shapes to mark, colored pens, the angle tool, the shapes tool, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: diagonal, interior angle, opposite sides.",
                      point="Shapes hide facts we already know (90° corners, equal sides); writing them on the shape shows the missing value without measuring.",
                      ell="Trace a diagonal corner to corner and say “diagonal”. Point inside a corner: “interior angle”. Point to 2 facing sides: “opposite”. Students copy and say it.",
                      student="“I know the corner is 90°, so the missing angle is 90 − 35 = 55°.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper square on its diagonal: the 2 parts of the corner match, so each is 45°.",
                      watch="Students who measure the picture. Response: “The picture is not to scale. Use the facts.”")

SQT = [{"k": "angle", "deg": 90, "split": 45}]
attach(L, {
    "prereq": [
        N("In this problem we recall a right angle.", "A right angle is a quarter turn: 90°.", ["Square corner.", "Write 90."], "Frame: “A right angle is 90°.”",
          "Show the corner of paper.", "Writing 100. Response: “A quarter turn is 90.”", tools=[{"k": "angle", "deg": 90}]),
        N("In this problem we recall a straight line.", "2 right angles make a straight line: 180°.", ["90 + 90.", "Write 180."], "Frame: “A straight line is 180°.”",
          "2 paper corners side by side.", "Writing 360. Response: “That is a full turn.”", tools=[{"k": "angle", "deg": 180}]),
        N("In this problem we subtract from 90.", "90 − 35: count on 35 to 40 (5), 40 to 90 (50): 55.", ["35 + 5 = 40.", "40 + 50 = 90.", "5 + 50 = 55."],
          "Frame: “90 − 35 = 55.”", "Number line from 35 to 90.", "Writing 65. Response: “Count on to 40 first.”", tools=[{"k": "numberline", "from": 30, "to": 90, "step": 5}]),
    ],
    "ido": [
        N("In this problem the diagonal halves a corner.", "The square's corner is 90° and the diagonal makes 2 equal parts, so each part is 45°.", ["Corner = 90°.", "2 equal parts.", "90 ÷ 2 = 45."],
          "Frame: “I know the corner is 90°, so a = 45°.”", "Fold a paper square on its diagonal.", "Writing 90. Response: “Is a the whole corner or half?”",
          say="“What do you already know? Mark it on the shape.”", tools=SQT),
        N("In this problem the diagonal splits a corner.", "The rectangle's corner is 90°; 35° is one part, so a = 90 − 35 = 55°.", ["Mark 90° on the corner.", "One part is 35°.", "90 − 35 = 55."],
          "Frame: “I know the corner is 90°, so a = 90 − 35 = 55°.”", "Angle tool: 90° split into 35° and ?.", "Writing 145 (180 − 35). Response: “Is it a corner or a straight line?”",
          tools=[{"k": "angle", "deg": 90, "split": 35}]),
        N("In this problem we find lengths in an L shape.", "The bottom (10) is the top (5) plus the step a; the left (8) is the upper right (4) plus b.", ["Bottom = top + a.", "10 − 5 = 5.", "Left = 4 + b: 8 − 4 = 4."],
          "Frame: “I know the bottom is 10 cm, so a = 10 − 5 = 5 cm.”", "Color the matching parts the same color.", "Writing a = 4. Response: “Which whole side is a part of?”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [5, "?"]}]),
    ],
    "wedo": [
        N("In this problem we use the perimeter of a square.", "A square has 4 equal sides, so 1 side is 36 ÷ 4 = 9 cm.", ["4 equal sides.", "36 ÷ 4 = 9."], "Frame: “4 equal sides: 36 ÷ 4 = 9 cm.”",
          "Bar of 36 in 4 equal parts.", "Writing 18 (÷ 2). Response: “How many sides?”", tools=[{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?"}]),
        N("In this problem 2 triangles meet.", "Angle a is made of 2 triangle corners, each 60°: 60 + 60 = 120°.", ["Each corner is 60°.", "2 corners meet at a.", "60 + 60 = 120."],
          "Frame: “I know each angle is 60°, so a = 60 + 60 = 120°.”", "Pattern blocks: 2 triangles make a rhombus.", "Writing 60. Response: “How many corners meet at a?”",
          tools=[{"k": "patternblocks", "set": "blocks"}]),
        N("In this problem we use opposite sides.", "Opposite sides of a rectangle are equal: a = 9 cm, b = 4 cm.", ["a faces the 9 cm side.", "b faces the 4 cm side."], "Frame: “Opposite sides are equal, so a = 9 cm.”",
          "Trace the opposite sides with 2 fingers.", "Writing a = 4. Response: “Which side is opposite a?”", tools=[{"k": "shapes2d", "shapes": ["rectangle"]}]),
        N("In this problem we check Tiny.", "The diagonal cuts the 90° corner into 2 equal parts: 45°, not 40°.", ["Corner = 90.", "Half = 45.", "Circle False."],
          "Frame: “False. a = 90 ÷ 2 = 45°.”", "Fold a paper square.", "Circling True. Response: “Is 40 half of 90?”", tools=SQT),
    ],
    "youdo": [
        N("In this problem we split a corner.", "90 − 60 = 30.", ["Corner = 90.", "90 − 60 = 30."], "Frame: “I know the corner is 90°, so a = 30°.”", "Angle tool split.",
          "Writing 120. Response: “Use 90, not 180.”", tell="“The corner of a rectangle is 90°.”", tools=[{"k": "angle", "deg": 90, "split": 60}]),
        N("In this problem we use opposite sides.", "a = 12 cm, b = 5 cm.", ["a faces 12 cm.", "b faces 5 cm."], "Frame: “Opposite sides are equal.”", "Trace the opposite sides.",
          "Swapping a and b. Response: “Which side faces a?”", tell="“Look across the shape.”", tools=[{"k": "shapes2d", "shapes": ["rectangle"]}]),
        N("In this problem we choose the angle.", "Half of a 90° corner: 45°.", ["Corner = 90.", "Half = 45.", "Circle a."], "Frame: “a is half of 90°: 45°.”", "Fold paper.",
          "Circling 90. Response: “Is a the whole corner?”", tell="“The diagonal cuts the corner in half.”", tools=SQT),
        N("In this problem we find lengths in an L shape.", "a = 10 − 6 = 4; b = 7 − 3 = 4.", ["Bottom − top = a.", "Left − upper right = b."], "Frame: “a = 10 − 6 = 4 cm.”",
          "Color matching parts.", "Writing a = 6. Response: “a is the step, not the top.”", tell="“Find the whole side first.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, "?"]}]),
        N("In this problem 2 triangle corners meet.", "Angle a is made of 2 corners of 60°: 120°.", ["Count corners at a: 2.", "60 + 60 = 120."], "Frame: “a = 60 + 60 = 120°.”",
          "Pattern blocks: 3 triangles make a trapezoid.", "Writing 180. Response: “Count the corners at a.”", tell="“Each angle in an equilateral triangle is 60°.”", tools=[{"k": "patternblocks", "set": "blocks"}]),
        N("In this problem we find a perimeter.", "The rectangle is 5 + 5 = 10 cm long and 5 cm wide: 10 + 5 + 10 + 5 = 30 cm.", ["Length: 5 + 5 = 10.", "Width: 5.", "10 + 5 + 10 + 5 = 30."],
          "Frame: “The length is 10 cm. The perimeter is 30 cm.”", "Trace the outside with a finger.", "Writing 40 (counting the middle line). Response: “The middle line is inside.”",
          tell="“Perimeter is only the outside.”", tools=[{"k": "grid", "cols": 10, "rows": 5}]),
        N("In this problem we find a perimeter.", "The dashed line is inside; the outside has 5 sides of 6 cm: 5 × 6 = 30 cm.", ["Trace the outside.", "Count sides: 5.", "5 × 6 = 30."],
          "Frame: “5 sides of 6 cm: 30 cm.”", "Trace the outside with a finger.", "Writing 42 (7 sides). Response: “Is the dashed line outside?”",
          tell="“Do not count the dashed line.”", reveals="Reasons with equal sides. Skip if overloaded.", tools=[{"k": "grid", "cols": 10, "rows": 5}]),
        N("In this problem Mo is wrong.", "The corner is 90° and the diagonal halves it, so a = 45°: looks can trick us.", ["Corner = 90.", "Half = 45.", "Write 90 and 45."],
          "Frame: “The corner is 90°. Half is 45°.”", "Fold a paper square.", "Writing 50. Response: “Is 50 half of 90?”",
          tell="“Use facts, not looks.”", reveals="Explains with a fact. Skip if overloaded.", tools=SQT),
    ],
    "exit": [
        N("In this problem we split a corner.", "90 − 28 = 62.", ["90 − known."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 152. Note it.",
          reveals="Uses the right angle."),
        N("In this problem we find lengths.", "a = 9 − 4 = 5; b = 6 − 2 = 4.", ["Whole − part."], "Read the question aloud.", "Read aloud.", "Writing a = 4. Note it.",
          reveals="Uses opposite sides."),
    ],
})
