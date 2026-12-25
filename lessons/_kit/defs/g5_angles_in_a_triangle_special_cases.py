"""Grade 5 · Angles in a triangle - special cases.
Sources: WRM Y6 Summer Block 1 (Shape) Step 5 teaching slides and its Guide D teaching guide (Curriculum Hub).
The angles in a triangle sum to 180°. Isosceles triangle: 2 equal sides (dashes) and 2 equal angles (the base
angles). Equilateral triangle: 3 equal sides and 3 angles of 60° (180 ÷ 3). Apex known: (180 − apex) ÷ 2 = each base
angle. One base angle known: 180 − 2 × base = apex. Read the dash marks, do not trust the look. Model: a bar of 180
split into the angles. Test formats: 3-option multiple choice, True / False, "Explain why", a multi-step problem with
its own working grid. Pictures are our own (not to scale). Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, tri)

_tri0 = tri


def tri(A, B, **k):
    """picture fixes (G5): a bigger triangle, smaller labels, and each angle label fitted into its own corner
    (the base angle "a" no longer sits in the middle beside the top angle)."""
    k["base"] = 460
    k["fs"] = min(k.get("fs", 32), 44)
    k["afit"] = True
    return _tri0(A, B, **k)


def nts(s):
    """"Not drawn to scale" beside the top corner (the drawn angles are not the real ones)."""
    t = lambda y, w: (f'<text x="8" y="{y}" font-family="Andika, sans-serif" font-size="40" font-weight="400" fill="#444" '
                      f'text-anchor="start">{w}</text>')
    return s[:s.rindex('</svg>')] + t(46, "Not drawn") + t(96, "to scale") + s[s.rindex('</svg>'):]


ISO = {1: 1, 2: 1}            # dashes on the 2 slanted sides
EQU = {0: 1, 1: 1, 2: 1}
BAR = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": parts}
AN = lambda d, **k: {"k": "angle", "deg": d, **k}

WARM4 = [
    calc("12 × 8 =", "96", "Multiply", "fluency"),
    Wm(wq("Convert to grams.", None, "4 kg = {B} g"), "4,000", "4 kg = ___ g", "Measurement", "last week"),
    Wm(wq("Find the mean of 4, 6 and 8.", None, "{B}"), "6", "Mean of 4, 6, 8?", "Statistics", "last month"),
    calc("4,306 − 1,580 =", "2,726", "Subtract", "last term"),
]

L = dict(
    id="G5_Angles_in_a_triangle_special_cases", warm_h=30, check_h=46,
    tools=["angle", "barmodel", "shapes2d", "grid"],
    grade="Grade 5",
    title="Angles in a triangle - special cases",
    ican="I can find missing angles in isosceles and equilateral triangles.",
    ccss="4.G.A.2, 4.MD.C.7",
    wrm="WRM Year 6 · Summer Block 1 · Step 5",
    prereq=[
        dict(q=big("The angles in a triangle sum to {B}°"), a="180", slide="Angles in a triangle sum to ___°"),
        dict(q='<p class="big">180 − 40 =</p>', a="140", slide="180 − 40 = ___", calc=True),
        dict(q='<p class="big">140 ÷ 2 =</p>', a="70", slide="140 ÷ 2 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("isosceles triangle", "2 equal sides and 2 equal angles"), ("equilateral triangle", "3 equal sides and 3 angles of 60°"),
               ("base angles", "the 2 equal angles of an isosceles triangle")],
        svg=tri(70, 70, labels=("a", "a", "40°"), ticks=ISO, base=300, fs=52),
        rule="Read the dashes. Equal sides face equal angles. The angles sum to 180°. Equilateral: each angle is 180° ÷ 3 = 60°.",
        stem="The triangle is isosceles, so ___ and ___ are equal. 180 − ___ = ___, ___ ÷ 2 = ___°.",
    ),
    ido=[
        dict(prompt="The triangle is equilateral. Find angle a.", svg=tri(60, 60, labels=("a", "a", "a"), ticks=EQU, fs=52), work=fr("a = 180° ÷ 3 = {B}°"), a="60",
             notes="3 equal sides, so 3 equal angles. They share 180°: 180 ÷ 3 = 60."),
        dict(prompt="The triangle is isosceles. Find angle a.", svg=tri(70, 70, labels=("a", "", "40°"), ticks=ISO, fs=52),
             work=frs("180° − 40° = {B}°", "a = {B}° ÷ 2 = {B}°"), a="140; 140, 70",
             notes="The dashes show 2 equal sides, so the 2 base angles are equal. 180 − 40 = 140 for both. 140 ÷ 2 = 70 each."),
        dict(prompt="The triangle is isosceles. Find angle a.", svg=tri(65, 65, labels=("65°", "", "a"), ticks=ISO, fs=52),
             work=fr("a = 180° − 65° − 65° = {B}°"), a="50",
             notes="The base angles are equal: both are 65°. 65 + 65 = 130. a = 180 − 130 = 50."),
    ],
    wedo=[
        dict(prompt="The triangle is isosceles. Find angle a.", svg=tri(40, 40, labels=("a", "", "100°"), ticks=ISO, fs=52),
             work=fr("a = (180° − 100°) ÷ 2 = {B}°"), a="40"),
        dict(prompt="The triangle is isosceles. Find angle a.", svg=nts(tri(75, 75, labels=("", "75°", "a"), ticks=ISO, fs=52)),
             work=fr("a = {B}°"), a="30", notes="Both base angles are 75°. 75 + 75 = 150. 180 − 150 = 30."),
        dict(prompt="Majid says: “a = 180° − 50° = 130°.” Circle True or False.", svg=tri(50, 50, labels=("50°", "", "a"), ticks=ISO, fs=52), work=TF,
             a="False. Both base angles are 50°. a = 180 − 100 = 80°."),
        dict(prompt="The triangle is isosceles with a right angle. Find angle a.", svg=tri(45, 45, labels=("a", "", ""), ticks=ISO, right=(2,), fs=52),
             work=fr("a = (180° − 90°) ÷ 2 = {B}°"), a="45"),
    ],
    youdo=[
        dict(stars=1, prompt="The triangle is equilateral. Circle the size of angle a.", svg=tri(60, 60, labels=("a", "", ""), ticks=EQU, fs=52),
             work=mc(["45°", "60°", "90°"]), a="b) 60°"),
        dict(stars=1, prompt="The triangle is isosceles. Find angle a.", svg=nts(tri(80, 80, labels=("a", "", "20°"), ticks=ISO, fs=52)),
             work=fr("a = (180° − 20°) ÷ 2 = {B}°"), a="80"),
        dict(stars=1, prompt="The triangle is isosceles. Find angle a.", svg=tri(35, 35, labels=("35°", "", "a"), ticks=ISO, fs=52),
             work=fr("a = 180° − 35° − 35° = {B}°"), a="110"),
        dict(stars=2, prompt="The triangle is isosceles. Find angle a.", svg=tri(62, 62, labels=("", "a", "56°"), ticks=ISO, fs=52),
             work=fr("a = {B}°"), a="62"),
        dict(stars=2, prompt="The triangle is isosceles. Find angles a and b.", svg=tri(72, 72, labels=("72°", "a", "b"), ticks=ISO, fs=52),
             work=frs("a = {B}°", "b = {B}°"), a="72; 36"),
        dict(stars=2, prompt="The triangle is isosceles with a right angle. Find angle a.", svg=tri(45, 45, labels=("", "a", ""), ticks=ISO, right=(2,), fs=52),
             work=fr("a = {B}°"), a="45"),
        dict(stars=3, prompt="An isosceles triangle has one angle of 80°. Find the other 2 angles. Find 2 different answers.", work=True, multistep=True,
             a="80° is the top angle: 50° and 50°. Or 80° is a base angle: 80° and 20°."),
        dict(stars=3, prompt="Mo says: “An isosceles triangle can have angles 70°, 70° and 50°.” Explain why Mo is wrong.",
             work=frs("70 + 70 + 50 = {B}", "The angles must sum to {B}°."), a="190; 180"),
    ],
    exit=[
        dict(wide=True, prompt="The triangle is isosceles. Find angle a.", svg=tri(65, 65, labels=("a", "", "50°"), ticks=ISO, fs=52), work=fr("a = {B}°"), a="65"),
        dict(wide=True, prompt="A triangle is equilateral. Find the size of each angle.", work=fr("Each angle is {B}°."), a="60"),
    ],
)
L["student_intro"] = "In this lesson we will find missing angles in isosceles and equilateral triangles."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a conversion ladder for box 2, cubes for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 5 · Angles in a triangle – special cases"
L["guide_url"] = "https://drive.google.com/file/d/1I9HDNxx2M_w6GAZEIcIz4mI_ysQ1NLTQ/view"
L["guide"] = guide(
    one="An isosceles triangle has 2 equal (base) angles and an equilateral triangle has 3 angles of 60°, so with “the angles in a triangle sum to 180°” we find missing angles.",
    dnm="Read the dashes to find the equal angles: equal sides face equal angles. Apex known: (180 − apex) ÷ 2. Base known: 180 − base − base.",
    model="A bar of 180: take out the known angle, then halve the rest for the 2 base angles; for equilateral, 3 equal parts.",
    avoid="Trusting the look of a triangle (use the dash marks). Dividing 180 by 2 when one angle is known.",
    strands=["multiply (fluency)", "measurement (last week)", "statistics (last month)", "subtract (last term)"],
    checks=["Angles in a triangle sum to 180°.", "180 − 40 = 140.", "140 ÷ 2 = 70."],
    gate="if students do not know the angles of a triangle sum to 180°, tear the 3 corners off a paper triangle and lay them on a straight line first.",
    vocab=[("isosceles triangle", "2 equal sides and 2 equal angles"), ("equilateral triangle", "3 equal sides and 3 angles of 60°"),
           ("base angles", "the 2 equal angles of an isosceles triangle")],
    words=["“What do the dashes tell you?”", "“Which 2 angles are equal?”", "“Take away the angle you know. Then share the rest.”",
           "“Check: do all 3 angles sum to 180°?”"],
    routine="Read the dashes, name the equal angles, write 180, take away what you know, halve if 2 equal angles are missing, check the sum.",
    route=["Classify the triangle from its dashes.", "Name the equal angles.", "Write the fact: the angles sum to 180°.",
           "Apex known: 180 − apex, then ÷ 2.", "Base angle known: 180 − 2 base angles = apex.", "Equilateral: 180 ÷ 3 = 60°. Then reason with 2 possible answers."],
    ido_watch=["<b>Writes 140 as the base angle:</b> “140 is for both base angles. Share it: ÷ 2.”",
               "<b>Uses only one 65°:</b> “The other base angle is also 65°. Take both away.”"],
    talk="Partner A points to the equal sides and says “these angles are equal”; partner B says the calculation and checks the sum.",
    wedo_watch=["<b>Agrees with Majid:</b> “Is there only one 50° angle? Look at the dashes.”",
                "<b>Gives 90 for the right isosceles:</b> “90 is the right angle. Share the other 90.”"],
    stuck="Use a bar of 180: write the known angle, split the rest into equal parts. Fold a paper isosceles triangle so the base angles match.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Remind: read the dashes first.",
    skip="Protect: equilateral 60° and isosceles with the apex or a base angle known. Leave the 2-answer and explaining ★★★ problems until the steps are secure.",
    exits=["(180 − 50) ÷ 2 = 65: apex known.", "180 ÷ 3 = 60: equilateral."],
    show="“A student wrote 130 for the first exit. What did they forget?” (To share 130 between the 2 base angles.)",
    stems="“The triangle is isosceles, so ___ and ___ are equal.” “180 − ___ = ___, ___ ÷ 2 = ___°.” “Each angle is 60° because 180 ÷ 3 = 60.”",
    support="Paper triangles to fold, a bar model of 180, the angle tool, the shapes tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: isosceles triangle, equilateral triangle, base angles.",
                      point="Equal sides make equal angles, so knowing 1 angle of an isosceles triangle gives us the rest from 180°.",
                      ell="Trace the 2 dashed sides: “isosceles, 2 equal sides”. Point to the 2 bottom angles: “base angles, equal”. Students copy and say it.",
                      student="“The triangle is isosceles, so the base angles are equal.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper isosceles triangle in half: the base angles lie on top of each other, so they are equal.",
                      watch="Students who think any 2 angles are equal. Response: “Look at the dashes: the equal angles sit at the ends of the base between them.”")

attach(L, {
    "prereq": [
        N("In this problem we recall the angle sum.", "The 3 corners of a triangle make a straight line: 180°.", ["Tear off 3 corners.", "They make a straight line.", "Write 180."],
          "Frame: “The angles in a triangle sum to 180°.”", "Tear a paper triangle's corners.", "Writing 360. Response: “That is a quadrilateral.”", tools=[AN(180)]),
        N("In this problem we subtract from 180.", "18 tens − 4 tens = 14 tens = 140.", ["18 − 4 = 14.", "140."], "Frame: “180 − 40 = 140.”", "Count back in 10s.",
          "Writing 120. Response: “Count back 4 tens.”", tools=[{"k": "numberline", "from": 0, "to": 180, "step": 10}]),
        N("In this problem we halve.", "Half of 140: 70 + 70 = 140.", ["Half of 14 tens is 7 tens.", "70."], "Frame: “140 ÷ 2 = 70.”", "Halve 100 and 40: 50 + 20.",
          "Writing 60. Response: “Check: 60 + 60 = 120.”", tools=[{"k": "barmodel", "mode": "share", "total": 140, "groups": 2, "each": "?"}]),
    ],
    "ido": [
        N("In this problem the triangle is equilateral.", "3 equal sides give 3 equal angles that share 180°: 60° each.", ["3 dashes: equilateral.", "180 ÷ 3 = 60.", "Check: 60 × 3 = 180."],
          "Frame: “Each angle is 60° because 180 ÷ 3 = 60.”", "Bar of 180 in 3 equal parts.", "Writing 90. Response: “Do 3 angles of 90 make 180?”",
          say="“What do the dashes tell you?”", tools=[{"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?"}]),
        N("In this problem we know the top angle.", "Take away 40 from 180: 140 is left for the 2 equal base angles, so each is 70°.", ["180 − 40 = 140.", "2 equal angles share 140.", "140 ÷ 2 = 70."],
          "Frame: “180 − 40 = 140, 140 ÷ 2 = 70°.”", "Bar of 180: 40 and 2 equal parts.", "Writing 140. Response: “Is 140 one angle or two?”", tools=[BAR([40, "?", "?"])]),
        N("In this problem we know a base angle.", "The other base angle is also 65°; 65 + 65 = 130, so a = 50°.", ["Both base angles: 65.", "65 + 65 = 130.", "180 − 130 = 50."],
          "Frame: “The base angles are equal, so a = 180 − 130 = 50°.”", "Point to each equal side and its angle.", "Writing 115 (180 − 65). Response: “What is the other base angle?”",
          tools=[BAR([65, 65, "?"])]),
    ],
    "wedo": [
        N("In this problem we know the top angle.", "180 − 100 = 80, shared by 2 base angles: 40° each.", ["180 − 100 = 80.", "80 ÷ 2 = 40."], "Frame: “(180 − 100) ÷ 2 = 40°.”",
          "Bar of 180.", "Writing 80. Response: “Share 80 between 2 angles.”", tools=[BAR([100, "?", "?"])]),
        N("In this problem we know a base angle.", "75 + 75 = 150; 180 − 150 = 30.", ["Both base angles 75.", "75 + 75 = 150.", "180 − 150 = 30."], "Frame: “a = 180 − 150 = 30°.”",
          "Bar of 180.", "Writing 105. Response: “Use both base angles.”", tools=[BAR([75, 75, "?"])]),
        N("In this problem we check Majid.", "Majid used only 1 base angle; both are 50°: a = 180 − 100 = 80°.", ["Both base angles are 50.", "180 − 100 = 80.", "Circle False."],
          "Frame: “False. a = 180 − 50 − 50 = 80°.”", "Point to both base angles.", "Circling True. Response: “How many 50° angles are there?”", tools=[BAR([50, 50, "?"])]),
        N("In this problem there is a right angle.", "The right angle is 90°; the other 90° is shared by 2 equal angles: 45° each.", ["180 − 90 = 90.", "90 ÷ 2 = 45."],
          "Frame: “(180 − 90) ÷ 2 = 45°.”", "Fold a square on its diagonal.", "Writing 90. Response: “Which angle is the right angle?”", tools=[BAR([90, "?", "?"])]),
    ],
    "youdo": [
        N("In this problem the triangle is equilateral.", "180 ÷ 3 = 60.", ["3 equal angles.", "180 ÷ 3 = 60.", "Circle b."], "Frame: “Each angle is 60°.”", "Bar in 3 parts.",
          "Circling 90. Response: “3 × 90 = 270.”", tell="“3 dashes: 3 equal angles.”", tools=[{"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?"}]),
        N("In this problem we know the top angle.", "180 − 20 = 160; 160 ÷ 2 = 80.", ["180 − 20 = 160.", "160 ÷ 2 = 80."], "Frame: “(180 − 20) ÷ 2 = 80°.”", "Bar of 180.",
          "Writing 160. Response: “Share it.”", tell="“Take away, then share.”", tools=[BAR([20, "?", "?"])]),
        N("In this problem we know a base angle.", "35 + 35 = 70; 180 − 70 = 110.", ["35 + 35 = 70.", "180 − 70 = 110."], "Frame: “a = 110°.”", "Bar of 180.",
          "Writing 145. Response: “Use both 35° angles.”", tell="“The other base angle is also 35°.”", tools=[BAR([35, 35, "?"])]),
        N("In this problem we know the top angle.", "180 − 56 = 124; 124 ÷ 2 = 62.", ["180 − 56 = 124.", "124 ÷ 2 = 62."], "Frame: “a = 62°.”", "Bar of 180.",
          "Writing 124. Response: “Halve it.”", tell="“Halve the rest.”", tools=[BAR([56, "?", "?"])]),
        N("In this problem we find 2 angles.", "a is the other base angle: 72; b = 180 − 144 = 36.", ["a = 72 (equal).", "72 + 72 = 144.", "b = 180 − 144 = 36."], "Frame: “a = 72°, b = 36°.”",
          "Point to the equal sides.", "Writing a = 36. Response: “Which angles are equal?”", tell="“Find the equal angle first.”", tools=[BAR([72, 72, "?"])]),
        N("In this problem there is a right angle.", "(180 − 90) ÷ 2 = 45.", ["180 − 90 = 90.", "90 ÷ 2 = 45."], "Frame: “a = 45°.”", "Fold a square on its diagonal.",
          "Writing 90. Response: “a is not the right angle.”", tell="“Find the square mark.”", tools=[BAR([90, "?", "?"])]),
        N("In this problem there are 2 answers.", "If 80° is the top angle, the base angles are (180 − 80) ÷ 2 = 50° each; if 80° is a base angle, the other base is 80° and the top is 180 − 160 = 20°.",
          ["Case 1: 80 is the top: 100 ÷ 2 = 50.", "Case 2: 80 is a base angle: 80 and 80.", "180 − 160 = 20."],
          "Frame: “If 80° is the top, ___. If 80° is a base angle, ___.”", "Sketch 2 triangles, one for each case.", "Finding only 1 answer. Response: “Could 80 be a base angle?”",
          tell="“Draw 2 triangles.”", reveals="Reasons about both cases. Skip if overloaded.", tools=[BAR([80, "?", "?"])]),
        N("In this problem Mo is wrong.", "70 + 70 + 50 = 190, but the angles must sum to 180°.", ["Add: 190.", "Must be 180.", "Write 190 and 180."], "Frame: “The angles sum to 190°, not 180°.”",
          "Add on a number line.", "Writing 180 for both. Response: “Add the 3 angles first.”", tell="“Add the angles. Check the sum.”", reveals="Checks the angle sum. Skip if overloaded.",
          tools=[BAR([70, 70, 50])]),
    ],
    "exit": [
        N("In this problem we know the top angle.", "(180 − 50) ÷ 2 = 65.", ["Take away, then halve."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 130. Note it.",
          reveals="Halves the rest for the base angles."),
        N("In this problem the triangle is equilateral.", "180 ÷ 3 = 60.", ["3 equal angles."], "Read the question aloud.", "Read aloud.", "Writing 90. Note it.",
          reveals="Knows equilateral = 60°."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


_add_support(L, {
    "prereq": [
        _S(["Cut out any paper triangle.", "Tear off the 3 corners.", "Put them side by side: they make a straight line."],
           ["Draw a straight line with 3 angles on it.", "A straight line is 180°."], "“The 3 angles of a triangle make a straight line: 180°.”",
           [AN(180, split=60), {"k": "shapes2d", "shape": "triangle", "show": ["angles"]}]),
        _S(["Show 180 with 18 ten rods.", "Take away 4 rods.", "Count the rods left: 14 tens = 140."],
           ["Number line 0 to 180 in 10s.", "Jump back 40 from 180: 140."], "“18 tens take away 4 tens is 14 tens.”",
           [{"k": "bundles", "tens": 18, "ones": 0}, {"k": "numberline", "from": 100, "to": 180, "step": 10, "jumps": [[180, 140, "− 40"]]}]),
        _S(["Show 140 with 14 ten rods.", "Share them into 2 groups.", "Each group: 7 rods = 70."],
           ["Draw a bar of 140 cut into 2 equal parts.", "Each part is 70."], "“Halving shares into 2 equal groups.”",
           [{"k": "barmodel", "mode": "share", "total": 140, "groups": 2, "each": "?", "answer": 70}, {"k": "bundles", "tens": 14, "ones": 0}]),
    ],
    "ido": [
        _S(["Take 3 equal straws: make an equilateral triangle.", "Fold a paper equilateral triangle 3 ways: every angle matches.", "3 equal angles share 180°."],
           ["Draw a bar of 180 in 3 equal parts.", "Each part: 60."], "“3 equal angles share 180°: 180 ÷ 3 = 60.”",
           [{"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?", "answer": 60}, AN(60)]),
        _S(["Fold a paper isosceles triangle in half: the base angles match.", "Tear off the 3 corners: they make 180°.", "Take the 40° corner away: the 2 base corners make 140°."],
           ["Bar of 180: 40 and 2 equal parts.", "180 − 40 = 140. 140 ÷ 2 = 70."], "“Take away the top angle. Share the rest between 2 equal angles.”",
           [BAR([40, "?", "?"]), AN(70)]),
        _S(["Fold a paper isosceles triangle: both base angles are 65°.", "Put the two 65° corners together: 130°.", "The top corner fills the line to 180°: 50°."],
           ["Bar of 180: 65, 65 and ?.", "180 − 130 = 50."], "“The 2 base angles are equal. Take both away.”", [BAR([65, 65, "?"]), AN(130, split=65)]),
    ],
    "wedo": [
        _S(["Make the 100° top angle with the angle tool or 2 rulers.", "Fold the paper triangle: the 2 base angles match.", "The base angles share 80°."],
           ["Bar of 180: 100 and 2 equal parts.", "80 ÷ 2 = 40."], "“180 − 100 = 80. Two equal angles share 80.”", [BAR([100, "?", "?"]), AN(100)]),
        _S(["Fold a paper isosceles triangle: both base angles are 75°.", "Put the two 75° corners together: 150°.", "What fills the line to 180°? 30°."],
           ["Bar of 180: 75, 75 and ?.", "180 − 150 = 30."], "“Use both base angles.”", [BAR([75, 75, "?"]), AN(150, split=75)]),
        _S(["Fold the triangle: there are two 50° angles.", "Put both 50° corners together: 100°.", "The top corner: 80°, not 130°."],
           ["Bar of 180: 50, 50 and ?.", "180 − 100 = 80."], "“Majid took away only one 50°. There are two.”", [BAR([50, 50, "?"]), AN(80)]),
        _S(["Fold a paper square on its diagonal: an isosceles triangle with a right angle.", "Fold it again: the 2 small angles match.", "Each is half of 90°: 45°."],
           ["Bar of 180: 90 and 2 equal parts.", "90 ÷ 2 = 45."], "“The right angle is 90°. The other 90° is shared by 2 equal angles.”", [BAR([90, "?", "?"]), AN(90, split=45)]),
    ],
    "youdo": [
        _S(["Make a triangle with 3 equal straws.", "Fold it: every angle matches.", "Check each angle with the angle tool: 60°."],
           ["Bar of 180 in 3 equal parts: 60 each.", "45 × 3 = 135 and 90 × 3 = 270: not 180."], "“3 equal angles share 180°.”",
           [{"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?", "answer": 60}, AN(60)]),
        _S(["Make the 20° top angle with the angle tool.", "Fold the paper triangle: the base angles match.", "They share 160°."],
           ["Bar of 180: 20 and 2 equal parts.", "160 ÷ 2 = 80."], "“Take away 20. Share the rest.”", [BAR([20, "?", "?"]), AN(80)]),
        _S(["Fold the triangle: both base angles are 35°.", "Put the two 35° corners together: 70°.", "The top fills the line: 110°."],
           ["Bar of 180: 35, 35 and ?.", "180 − 70 = 110."], "“Both base angles are 35°.”", [BAR([35, 35, "?"]), AN(110)]),
        _S(["Make the 56° top angle with the angle tool.", "Fold: the base angles match.", "They share 124°."],
           ["Bar of 180: 56 and 2 equal parts.", "124 ÷ 2 = 62."], "“Take away the top angle, then halve.”", [BAR([56, "?", "?"]), AN(62)]),
        _S(["Fold the triangle: a matches the 72° angle.", "Put the two 72° corners together: 144°.", "The top corner b: 36°."],
           ["Bar of 180: 72, 72 and ?.", "180 − 144 = 36."], "“Find the equal angle first, then the last angle.”", [BAR([72, 72, "?"]), AN(36)]),
        _S(["Fold a paper square on its diagonal.", "Fold again: the 2 small angles match.", "Each is 45°."],
           ["Bar of 180: 90 and 2 equal parts of 45."], "“The 2 equal angles share the other 90°.”", [BAR([90, "?", "?"]), AN(90, split=45)]),
        _S(["Make 2 paper isosceles triangles.", "Triangle 1: 80° at the top. Triangle 2: 80° at the base.", "Find the other angles of each."],
           ["Bar 1: 80, 50, 50.", "Bar 2: 80, 80, 20."], "“The 80° can be the top angle or a base angle.”", [BAR([80, "?", "?"]), BAR([80, 80, "?"])]),
        _S(["Make angles of 70°, 70° and 50° with the angle tool.", "Put them side by side: they go past a straight line.", "190° is more than 180°."],
           ["Bar of 180 with 70, 70 and 50: it does not fit.", "70 + 70 + 50 = 190."], "“The 3 angles must make exactly 180°.”", [BAR([70, 70, 50]), AN(180)]),
    ],
    "exit": [
        _S(["Make the 50° top angle with the angle tool.", "Fold: the base angles match.", "They share 130°."],
           ["Bar of 180: 50 and 2 equal parts.", "130 ÷ 2 = 65."], "“Take away 50. Share 130 between 2 angles.”", [BAR([50, "?", "?"]), AN(65)]),
        _S(["Make a triangle with 3 equal straws.", "Fold: all 3 angles match."], ["Bar of 180 in 3 equal parts: 60."], "“180 ÷ 3 = 60.”",
           [{"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?", "answer": 60}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 12 × 8.", steps=["Break apart 12: 10 and 2.", "10 × 8 = 80 and 2 × 8 = 16.", "80 + 16 = 96."],
        point="12 groups of 8 is 10 groups of 8 and 2 more groups of 8.", ell="Frame: “12 times 8 is ___.”", tier2="Multiplication chart: column 8, down to row 12.",
        watch="Writing 86 or 98. Response: “10 eights is 80. 2 eights is 16.”", tools=[{"k": "multchart", "col": 8, "hit": [12, 8]}, {"k": "array", "rows": 12, "cols": 8}],
        support=_S(["Make 12 rows of 8 counters.", "Split off 10 rows: 80. 2 rows: 16."], ["Draw a 12 by 8 array. Split it into 10 rows and 2 rows."], "“12 × 8 is 10 × 8 and 2 × 8.”",
                   [{"k": "array", "rows": 12, "cols": 8}])),
    _gd(intro="In this box we convert kilograms to grams.", steps=["1 kg = 1,000 g.", "4 kg = 4 × 1,000 g.", "Write 4,000."],
        point="Each kilogram is 1,000 grams, so 4 kilograms is 4 groups of 1,000 grams.", ell="Frame: “4 kilograms is ___ grams.”", tier2="Conversion table: 1, 2, 3, 4 kg.",
        watch="Writing 400 or 40. Response: “1 kg is 1,000 g. How many in 4?”", tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}],
        support=_S(["Put a 1 kg bag on a scale: it reads 1,000 g.", "Add bags one at a time: 2,000, 3,000, 4,000 g."], ["Draw 4 bars of 1,000 g. Count in thousands."],
                   "“4 kilograms is 4 thousand grams.”", [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 1000, "total": "?", "answer": 4000}])),
    _gd(intro="In this box we find the mean of 4, 6 and 8.", steps=["Add: 4 + 6 + 8 = 18.", "There are 3 numbers.", "18 ÷ 3 = 6."],
        point="The mean shares the total equally: 18 shared into 3 equal groups is 6 each.", ell="Frame: “The mean is ___.”", tier2="Cube towers of 4, 6 and 8: move cubes to make them level.",
        watch="Writing 18 (only the total). Response: “Now share it into 3.”", tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 8]}],
        support=_S(["Build towers of 4, 6 and 8 cubes.", "Move 2 cubes from the 8 tower to the 4 tower.", "All towers are 6."], ["Draw 3 bars: 4, 6, 8. Level them: 6, 6, 6."],
                   "“The mean makes all the towers the same height.”", [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 8], "showValues": True}])),
    _gd(intro="In this box we subtract 1,580 from 4,306.", steps=["Ones: 6 − 0 = 6.", "Tens: 0 − 8: exchange 1 hundred. 10 − 8 = 2.", "Hundreds: 2 − 5: exchange 1 thousand. 12 − 5 = 7.", "Thousands: 3 − 1 = 2. Write 2,726."],
        point="When a place does not have enough, we exchange 1 from the next place: 1 thousand = 10 hundreds.", ell="Frame: “4,306 minus 1,580 is ___.”", tier2="Place value counters on a chart.",
        watch="Writing 3,286 (taking the small digit from the big one). Response: “0 − 8: do we have enough tens? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": "4,306", "b": "1,580"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4306}],
        support=_S(["Show 4,306 with place value counters.", "Take away 8 tens: exchange 1 hundred for 10 tens first.", "Take away 5 hundreds: exchange 1 thousand. Take away 1 thousand."],
                   ["Number line: 1,580 to 2,000 (420), to 4,000 (2,000), to 4,306 (306).", "420 + 2,000 + 306 = 2,726."], "“We exchange when a place does not have enough.”",
                   [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4306}, {"k": "numberline", "from": 1500, "to": 4400, "step": 100, "labels": [1580, 2000, 4000, 4306], "jumps": [[1580, 2000, "+ 420"], [2000, 4000, "+ 2,000"], [4000, 4306, "+ 306"]]}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Angles in isosceles and right triangles from the 180° sum are Grade 7-8 (7.G.B.5, 8.G.A.5)."
