"""Grade 4 · Measure angles up to 180°.
Sources: WRM Y5 Summer Block 1 (Shape) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Measure an angle with a protractor: the center on the vertex, the 0 line along one arm, count up
from the 0 that sits on that arm; decide acute or obtuse first so the reading makes sense (30° or 150°?).
CCSS test type added (gaps_by_lesson.md, 4.MD.C.6 MD Q8): "Measure the angle to the nearest 5°" on a protractor
picture (135°). Test formats: 3-option multiple choice, "circle all", "Explain". Pictures are our own: a protractor
with an inner and an outer scale, plain angles. Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows,
                        lines, yes_no, finish, protractor, angle, angle_set)

PR = lambda d=60: {"k": "protractor", "deg": d, "protractor": True}
AN = lambda d=60: {"k": "angle", "deg": d}
P = lambda d, base="right": protractor(d, base=base, R=200)
DEG = big("{B}°")

WARM4 = [
    calc("9 × 6 =", "54", "Multiplication", "fluency"),
    Wm(wq("What time is 30 minutes after 4:45?", None, "{B}"), "5:15", "What time is 30 minutes after 4:45?", "Time", "last week"),
    Wm(f'Circle the greater number.{choices(["0.45", "0.5"])}', "0.5", "Which is greater: 0.45 or 0.5?", "Decimals", "last month"),
    calc("400 − 125 =", "275", "Subtraction", "last term"),
]

L = dict(
    id="G4_Measure_angles_up_to_180", warm_h=30, check_h=46,
    tools=["protractor", "angle", "numberline"],
    grade="Grade 4",
    title="Measure angles up to 180°",
    ican="I can measure angles up to 180° with a protractor.",
    ccss="4.MD.C.6",
    wrm="WRM Year 5 · Summer Block 1 · Step 4",
    prereq=[
        dict(q=wq("Circle the acute angle.", angle_set([130, 40, 90], L=100)), a="B", slide="Which angle is acute (smaller than a right angle)?"),
        dict(q=big("A right angle is {B}°."), a="90", slide="A right angle is ___ degrees."),
        dict(q=big("110, 120, 130, {B}"), a="140", slide="Count on in 10s: 110, 120, 130, ___"),
    ],
    intro=dict(
        vocab=[("degree", "the unit for angles (°)"), ("acute", "smaller than 90°"), ("obtuse", "bigger than 90° and smaller than 180°")],
        svg=P(70),
        rule="Center on the vertex. 0 along one arm. Count up from that 0. Check: acute or obtuse?",
        stem="The angle is acute / obtuse, so it is ___°.",
    ),
    ido=[
        dict(wide=True, prompt="Measure the angle.", svg=P(70), work=fr("The angle is {B}°."), a="70°",
             notes="One arm sits on the 0 on the right. Count up that scale: 10, 20 ... 70. Acute, so 70 (not 110)."),
        dict(wide=True, prompt="Measure the angle. Which 0 is on the arm?", svg=P(125, "left"), work=fr("The angle is {B}°."), a="The 0 on the left is on the arm. The angle is 125°.",
             notes="Now the arm sits on the 0 on the left. Count up from that 0: 120, then 5 small marks. Obtuse, so 125."),
        dict(wide=True, prompt="Amna says: “The angle is 30°.” Is Amna right? Explain.", svg=P(150),
             work=yes_no() + fr("The angle is {B}°.") + fr("I know because ___."), a="No. It is obtuse (wide), so it is 150°. Amna read the other scale.",
             notes="Look first: wide, so more than 90°. 30 is the other scale. Count from the 0 on the arm: 150°."),
    ],
    wedo=[
        dict(wide=True, prompt="Measure the angle.", svg=P(45), work=fr("The angle is {B}°."), a="45°",
             notes="0 on the right arm. 40, then 5 small marks: 45. Acute: yes."),
        dict(wide=True, prompt="Measure the angle.", svg=P(110, "left"), work=fr("The angle is {B}°."), a="110°",
             notes="0 on the left arm. Count up: 100, 110. Obtuse: yes."),
        dict(prompt="Estimate. Circle the best estimate.", svg=angle(140, L=150), work=mc(["40°", "90°", "140°"]), a="c) 140°",
             notes="Compare with a right angle: wider, so more than 90°. Only 140° fits."),
        dict(wide=True, prompt="Measure the angle to the nearest 5°.", svg=P(135), work=fr("The angle is {B}°."), a="135°",
             notes="Count from the 0 on the arm: 130, then 5 small marks: 135. Obtuse."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Measure the angle.", svg=P(60), work=fr("The angle is {B}°."), a="60°"),
        dict(stars=1, wide=True, prompt="Measure the angle.", svg=P(30, "left"), work=fr("The angle is {B}°."), a="30°"),
        dict(stars=1, prompt="Is the angle acute or obtuse? Circle one.", svg=angle(100, L=150, rot=10), work=choices(["acute", "obtuse"]), a="obtuse"),
        dict(stars=2, wide=True, prompt="Measure the angle to the nearest 5°.", svg=P(135, "left"), work=fr("The angle is {B}°."), a="135°"),
        dict(stars=2, wide=True, prompt="Measure the angle.", svg=P(85), work=fr("The angle is {B}°."), a="85°"),
        dict(stars=2, wide=True, prompt="Majid says: “The angle is 145°.” What mistake did Majid make? Circle one.", svg=P(35, "left"),
             work=mc(["Majid read the wrong scale.", "Majid counted in 5s.", "Majid measured the wrong arm."]), a="a) The angle is 35° (acute). Majid read the other scale."),
        dict(stars=3, prompt="1. Estimate the angle. 2. Use a protractor. Measure it.", svg=angle(75, L=170, rot=15),
             work=fr("Estimate: {B}°") + fr("Measure: {B}°"), a="Estimate about 70° to 80°. Measure: 75°."),
        dict(stars=3, wide=True, prompt="Circle all the angles bigger than 90°.", svg=angle_set([110, 45, 160, 90], L=110),
             a="A (110°) and C (160°)"),
    ],
    exit=[
        dict(wide=True, prompt="Measure the angle.", svg=P(55, "left"), work=fr("The angle is {B}°."), a="55°"),
        dict(wide=True, prompt="Use a protractor. Measure the angle.", svg=angle(120, L=170), work=fr("The angle is {B}°."), a="120°"),
    ],
)
L["student_intro"] = "In this lesson we will measure angles with a protractor. We read the scale that starts at 0 on one arm."
finish_warm(L, WARM4, "Multiplication chart for box 1; a clock for box 2; a hundredths grid for box 3; base 10 or the column method for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 4 · Measure angles up to 180°"
L["guide_url"] = "https://drive.google.com/file/d/1baPwAamcUeacsaVuiSAkhvHoVz0tK2ga/view"
L["guide"] = guide(
    one="Measure an angle with a protractor: center on the vertex, 0 along one arm, count up from that 0, and check acute or obtuse first: “The angle is acute, so it is 70°, not 110°.”",
    dnm="decide acute or obtuse BEFORE reading, so 30° and 150° are never mixed up. Count from the 0 that sits on the arm.",
    model="A protractor on an angle: the center on the vertex, one arm on 0, the other arm crossing the scale.",
    avoid="Reflex angles (later). Drawing angles (next step).",
    strands=["multiplication (fluency)", "time (last week)", "decimals (last month)", "subtraction (last term)"],
    checks=["Picks the acute angle.", "A right angle is 90°.", "Counts on in 10s past 100."],
    gate="if acute and obtuse are not secure, stop: sort angles against a paper right angle first.",
    vocab=[("degree", "the unit for angles (°)"), ("acute", "smaller than 90°"), ("obtuse", "bigger than 90° and smaller than 180°")],
    words=["“Is it acute or obtuse?”", "“Where is the vertex? Put the center there.”", "“Which 0 is on the arm? Count up from that 0.”",
           "“Does your answer match acute or obtuse?”"],
    routine="Acute or obtuse? → center on vertex → 0 on an arm → count up from that 0 → check.",
    route=["Look first: acute or obtuse.", "Read 70°: arm on the right 0, count the inner scale.", "Read 125°: arm on the left 0, count the outer scale.",
           "Amna's 30°: wrong scale, it is 150°.", "Nearest 5°: count 10s, then the small marks."],
    ido_watch=["<b>Reads the wrong scale:</b> “Acute or obtuse? Which number fits?”", "<b>Counts from 180 or 10:</b> “Find the 0 on the arm.”"],
    talk="Partner A says “acute” or “obtuse”; partner B reads the protractor. Both check the answer fits.",
    wedo_watch=["<b>Reads 135 as 130:</b> “Count the small marks after 130.”", "<b>Estimates without a right angle:</b> “Hold the paper corner on it.”"],
    stuck="Color the arm's 0 and its scale; give acute angles only first.",
    indep="Check every student's first ★ reading within 2 minutes. Real protractors on every desk for the ★★★ problems.",
    skip="Protect: read a protractor picture and check acute or obtuse. Leave measuring printed angles (★★★) until reading is secure.",
    exits=["55° with the arm on the left 0: reads the outer scale.", "120° measured with a real protractor: places the protractor."],
    show="Show Majid's 145°. “What did Majid do? How do you know before you measure?”",
    stems="“The angle is acute / obtuse, so it is ___°.” “I count from the 0 on the arm.” “The center is on the vertex.”",
    support="Protractors (arm's scale colored), a paper right angle, the angle tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: degree, acute, obtuse.",
                      point="Angles are measured in degrees. A right angle is 90°, so acute angles read less than 90 and obtuse angles more than 90: that tells us which scale fits.",
                      ell="Show a right angle with arms: “90°.” Close the arms: “acute.” Open them: “obtuse.” Students copy and echo.",
                      student="“The angle is acute, so it is 70°.” Rehearse: choral, partner, on your own.",
                      tier2="A paper right angle to hold against each angle before reading.",
                      watch="Students who read the first number they see. Response: “Acute or obtuse? Which number fits?”")

attach(L, {
    "prereq": [
        N("In this problem we find the acute angle.", "Acute is smaller than a right angle.", ["Hold a right angle on each.", "Find the smaller one: B.", "Circle B."],
          "Frame: “B is acute.”", "Paper right angle.", "Circling C (the right angle). Response: “Is it smaller than 90°?”", tools=[AN(40)]),
        N("In this problem we say how big a right angle is.", "A right angle is 90°: a square corner.", ["Say: square corner.", "Write 90."],
          "Frame: “A right angle is 90°.”", "Point to a book corner.", "Writing 100. Response: “A square corner is 90°.”", tools=[AN(90)]),
        N("In this problem we count in 10s past 100.", "Protractor scales go up in 10s to 180.", ["Say 110, 120, 130.", "Next: 140."],
          "Count aloud together.", "Number line in 10s.", "Writing 104. Response: “Add 10 each time.”",
          stuck="Gate: if 10s past 100 are not secure, count the protractor numbers together.", tools=[{"k": "numberline", "from": 100, "to": 150, "step": 10, "labels": "all", "marks": [110, 120, 130]}]),
    ],
    "ido": [
        N("In this problem we read 70°.", "The arm sits on the right 0, so we count that scale. Acute means less than 90, so 70 fits, not 110.",
          ["Acute or obtuse? Acute.", "Find the 0 on the arm.", "Count up: 10, 20 ... 70.", "Check: 70 is acute."],
          "Point: center, arm, 0. Students echo.", "Trace the scale with a finger from 0.", "Reading 110. Response: “Is 110 acute?”",
          say="“Which 0 is on the arm?”", student="“The angle is acute, so it is 70°.”", tools=[PR(70)]),
        N("In this problem the arm is on the left 0.", "Now we count the other scale, from the left 0. Obtuse, so more than 90: 125.",
          ["Obtuse.", "Find the 0 on the left arm.", "Count: 120, then 5 small marks.", "125°."], "Frame: “I count from the 0 on the arm.”",
          "Color the left 0.", "Reading 55. Response: “Is it obtuse?”", tools=[PR(125)]),
        N("In this problem we check Amna.", "A wide angle cannot be 30°. Amna read the scale that does not start on the arm: 150°.",
          ["Look: wide, obtuse.", "30 is acute: no.", "Count from the 0 on the arm: 150."], "Frame: “No, because it is obtuse.”", "Right angle check.",
          "Agreeing with Amna. Response: “Is the angle sharp?”", reveals="Uses acute or obtuse to check.", tools=[PR(150)]),
    ],
    "wedo": [
        N("In this problem we read 45°.", "40, then 5 small marks: 45. Acute fits.", ["Acute.", "0 on the right arm.", "40, then 5 marks.", "45°."],
          "Partner A: acute or obtuse? B: reads.", "Count the small marks aloud.", "Reading 135. Response: “Acute or obtuse?”", tools=[PR(45)]),
        N("In this problem we read 110°.", "The arm is on the left 0. 100, 110. Obtuse fits.", ["Obtuse.", "0 on the left arm.", "Count up: 110."],
          "Frame: “It is obtuse, so 110°.”", "Color the left 0.", "Reading 70. Response: “Which 0 is on the arm?”", tools=[PR(110)]),
        N("In this problem we estimate.", "Wider than a right angle, so more than 90°. Only 140° is more than 90.", ["Hold the right angle.", "Wider: more than 90.", "Circle 140°."],
          "Read the 3 choices aloud.", "Paper right angle.", "Circling 40°. Response: “Is it wider than the corner?”", tools=[AN(140)]),
        N("In this problem we measure to the nearest 5°.", "Small marks are 1°. 130, then 5 marks: 135.", ["Obtuse.", "Count from 0 on the arm.", "130, then 5 marks.", "135°."],
          "Frame: “The angle is 135°.”", "Point to the long mark at 5.", "Writing 130. Response: “Count the small marks.”", tools=[PR(135)]),
    ],
    "youdo": [
        N("In this problem we read 60°.", "Acute; count from the right 0.", ["Acute.", "0 on the arm.", "Count to 60."], "Frame: “It is acute, so 60°.”",
          "Trace the scale from 0.", "Reading 120. Response: “Acute or obtuse?”", tell="“Look first: acute or obtuse?”", tools=[PR(60)]),
        N("In this problem the arm is on the left 0.", "Acute; count from the left 0: 30.", ["Acute.", "0 on the left arm.", "Count to 30."], "Frame: “It is acute, so 30°.”",
          "Color the left 0.", "Reading 150. Response: “Which 0 is on the arm?”", tell="“Find the 0 on the arm.”", tools=[PR(30)]),
        N("In this problem we decide acute or obtuse.", "Wider than a right angle: obtuse.", ["Hold a right angle on it.", "Wider: obtuse."], "Frame: “It is obtuse.”",
          "Paper right angle.", "Circling acute. Response: “Is it wider than the corner?”", tell="“Use a square corner to check.”", tools=[AN(100)]),
        N("In this problem we measure to the nearest 5°.", "Arm on the left 0; 130 then 5: 135. Obtuse.", ["Obtuse.", "0 on the left arm.", "130, then 5 marks."],
          "Frame: “The angle is 135°.”", "Count the small marks aloud.", "Writing 45. Response: “Is it obtuse?”", tell="“After the 10s, count the small marks.”", tools=[PR(135)]),
        N("In this problem we read 85°.", "Just less than a right angle: 80, then 5: 85.", ["Acute (just).", "0 on the arm.", "80, then 5 marks."],
          "Frame: “It is acute, so 85°.”", "Paper right angle.", "Reading 95. Response: “Smaller or bigger than 90?”", tell="“Close to 90: check carefully.”", tools=[PR(85)]),
        N("In this problem we find Majid's mistake.", "The angle is sharp, so 35°. 145 is on the other scale.", ["Look: acute.", "145 is obtuse: wrong.", "Circle a)."],
          "Read the choices aloud.", "Paper right angle.", "Choosing c). Response: “Which scale did Majid count?”", tell="“Acute angles are less than 90.”", reveals="Checks a reading.", tools=[PR(35)]),
        N("In this problem we estimate and then measure.", "A real protractor measures any size picture: the angle does not change with size.",
          ["Estimate with a right angle: less than 90.", "Center on the vertex.", "0 on one arm.", "Read: 75°."], "Frame: “I estimate ___°. I measure ___°.”",
          "Extend the arms with a ruler if short.", "Protractor not on the vertex. Response: “Put the center on the vertex.”", tell="“Estimate first, then measure.”",
          reveals="Uses a real protractor. Skip if overloaded.", tools=[PR(75)]),
        N("In this problem we circle all that fit.", "Bigger than 90° means obtuse: A and C. D is exactly 90°.", ["Check each with a right angle.", "A: wider. B: no. C: wider. D: equal.", "Circle A and C."],
          "Read: “circle ALL”.", "Paper right angle.", "Circling D. Response: “Is 90 bigger than 90?”", tell="“There can be more than 1 answer.”", reveals="Classifies angles. Skip if overloaded.", tools=[AN(110)]),
    ],
    "exit": [
        N("In this problem we read 55° alone.", "55°.", ["Acute.", "0 on the left arm.", "55."], "Read aloud.", "Read aloud; no prompting.",
          "Writing 125. Note it.", reveals="Counts from the 0 on the arm."),
        N("In this problem we measure with a real protractor.", "120°.", ["Center on vertex.", "Read."], "Read aloud.", "Read aloud.",
          "Writing 60. Note it for tomorrow.", reveals="Places a protractor correctly."),
    ],
})
finish(L)


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


def _meas(d, side="right"):
    """support card: read a d° angle with a protractor; the arm sits on the 0 on that side."""
    kind = "acute" if d < 90 else ("obtuse" if d > 90 else "right")
    tens, ones = d // 10 * 10, d % 10
    cnt = f"Count from that 0 in 10s to {tens}" + (f", then {ones} small marks: {d}." if ones else f": {d}.")
    return _sup([f"Make the angle with 2 geostrips (or 2 pencils). Hold a paper right angle in it: {kind}.",
                 f"Put a real protractor on it: the center on the vertex, the 0 on the {side} along one arm.", cnt],
                [f"Sketch the angle and a right angle corner beside it: it is {kind}, so the reading must be {'less' if d < 90 else 'more'} than 90.",
                 f"Color the {side} 0 and its scale. Read where the other arm crosses: {d}°."],
                f"“It is {kind}, so it is {d}°, not {180 - d}°. We count from the 0 on the arm.”", [PR(d), AN(d)])


_add_support(L, {
    "prereq": [
        _sup(["Make a paper right angle (fold a paper twice).", "Hold it in each angle. B is smaller: acute."], ["Draw a square corner on each angle. Which one is inside the corner? B."],
             "“Acute is smaller than a right angle.”", [AN(40), AN(130)]),
        _sup(["Fold a paper twice: a square corner.", "Fit it on a protractor: it reaches 90."], ["Draw a square corner with its small square mark: 90°."],
             "“A square corner is a right angle: 90°.”", [AN(90), PR(90)]),
        _sup(["Point to the numbers on a real protractor: 110, 120, 130.", "The next big number is 140."], ["Number line 100 to 150 in 10s. Jump 10 from 130: 140."],
             "“Add 10 each time.”", [{"k": "numberline", "from": 100, "to": 150, "step": 10, "labels": "all", "marks": [110, 120, 130], "jumps": [[130, 140, "+10"]]}]),
    ],
    "ido": [_meas(70), _meas(125, "left"), _meas(150)],
    "wedo": [_meas(45), _meas(110, "left"),
             _sup(["Make the angle with 2 geostrips.", "Hold a paper right angle in it: the angle is wider.", "So more than 90: only 140° fits."],
                  ["Sketch a right angle on the angle. Shade the extra part past 90."], "“Compare with a right angle first.”", [AN(140), PR(140)]),
             _meas(135)],
    "youdo": [_meas(60), _meas(30, "left"),
              _sup(["Make the angle with 2 geostrips.", "Hold a paper right angle in it: the angle is wider: obtuse."], ["Draw a square corner on the angle. The arm goes past it."],
                   "“Wider than a square corner is obtuse.”", [AN(100)]),
              _meas(135, "left"), _meas(85), _meas(35, "left"),
              _sup(["Estimate: hold a paper right angle in it. A bit smaller: about 70° to 80°.", "Measure with a real protractor: center on the vertex, 0 on one arm: 75°."],
                   ["Sketch half a right angle (45°) and a right angle (90°). The angle is between, near 90: about 75°."], "“Estimate first, then measure.”", [PR(75), AN(75)]),
              _sup(["Hold a paper right angle in each angle.", "A and C are wider: more than 90°.", "D fits the corner exactly: 90°, not bigger."],
                   ["Draw a square corner on each. Check the ones wider than the corner."], "“Bigger than 90° means wider than a square corner.”", [AN(110), AN(160), AN(90)])],
    "exit": [_meas(55, "left"), _meas(120)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 6.", steps=["Think 10 × 6 = 60.", "Take away 1 six: 54.", "Write 54."],
       point="9 sixes is 1 six less than 10 sixes: 60 − 6 = 54.", ell="Frame: “9 × 6 = 54.”", tier2="Count in 6s on a multiplication chart.",
       watch="Writing 56 or 45. Response: “Count 9 groups of 6.”", tools=[{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
       support=_sup(["Make 9 rows of 6 counters.", "5 rows: 30. 4 rows: 24. 30 + 24 = 54."], ["Draw a 9 by 6 array split after 5 rows."],
                    "“5 sixes and 4 sixes make 9 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the time 30 minutes after 4:45.", steps=["4:45 + 15 minutes = 5:00.", "15 more minutes: 5:15.", "Write 5:15."],
       point="Count on to the next hour first: 15 minutes to 5:00, then 15 more.", ell="Frame: “30 minutes after 4:45 is 5:15.”",
       tier2="Move the minute hand on a clock in 5s: 6 jumps.", watch="Writing 4:75. Response: “60 minutes make 1 hour.”",
       tools=[{"k": "clock", "time": "4:45", "to": "5:15"}],
       support=_sup(["Set a clock to 4:45.", "Move the minute hand 30 minutes: half way around.", "Read 5:15."], ["Time line: 4:45 to 5:00 is 15 minutes, 5:00 to 5:15 is 15 minutes."],
                    "“Go to the next hour first.”", [{"k": "clock", "time": "4:45", "to": "5:15"}])),
    gd(intro="In this box we compare 0.45 and 0.5.", steps=["0.5 is 5 tenths: 50 hundredths.", "0.45 is 45 hundredths.", "50 is more: circle 0.5."],
       point="Compare the tenths first: 5 tenths is more than 4 tenths.", ell="Frame: “0.5 is greater than 0.45.”", tier2="Shade both on hundredths grids.",
       watch="Circling 0.45 (more digits). Response: “Compare the tenths.”", tools=[{"k": "decimalgrid", "grid": 100, "shaded": 45, "shaded2": 5}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
       support=_sup(["Shade 45 squares on one hundred grid and 50 squares on another.", "50 squares cover more: 0.5 is greater."], ["Number line 0.4 to 0.6 in hundredths: mark 0.45 and 0.5."],
                    "“5 tenths is more than 4 tenths.”", [{"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "numberline", "from": 0.4, "to": 0.6, "step": 0.05, "decimals": 2, "marks": [0.45, 0.5]}])),
    gd(intro="In this box we subtract 400 − 125.", steps=["No ones and no tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "10 − 5 = 5. Tens: 9 − 2 = 7.", "Hundreds: 3 − 1 = 2. Write 275."],
       point="When places have 0, we exchange from the hundreds first.", ell="Frame: “400 − 125 = 275.”", tier2="Base 10 on a place value chart.",
       watch="Writing 325. Response: “Exchange first.”", tools=[{"k": "column", "op": "-", "a": 400, "b": 125}],
       support=_sup(["Build 400 with 4 hundred flats.", "Swap 1 flat for 10 tens, then 1 ten for 10 ones.", "Take 125 away. Read 275."],
                    ["Number line: from 125 jump 75 to 200, then 200 to 400. 75 + 200 = 275."], "“We exchange when there are not enough.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "400"}, {"k": "numberline", "from": 120, "to": 410, "step": 10, "labels": "ends", "open": True, "jumps": [[125, 200, "75"], [200, 400, "200"]]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "6"}],
        [{"k": "clock", "time": "4:45", "to": "5:15"}, {"k": "timeline", "start": "4:45", "end": "5:15", "ticks": 5}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 45, "shaded2": 5}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "numberline", "from": 0.4, "to": 0.6, "step": 0.05, "decimals": 2, "marks": [0.45, 0.5]}],
        [{"k": "column", "op": "-", "a": 400, "b": 125}, {"k": "base10", "a": 400, "b": 125, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "400"}],
    ],
    "prereq": [
        [{"k": "angle", "deg": 40}, {"k": "protractor", "deg": 40}],
        [{"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90, "protractor": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "numberline", "from": 100, "to": 150, "step": 10, "labels": "all", "marks": [110, 120, 130]}, {"k": "ruletable", "rule": "+ 10", "inputs": [110, 120, 130], "outputs": [120, 130, "?"]}, {"k": "countingstick", "step": 10, "from": 100}],
    ],
    "ido": [
        [{"k": "protractor", "deg": 70, "protractor": True}, {"k": "angle", "deg": 70}],
        [{"k": "protractor", "deg": 125, "protractor": True}, {"k": "angle", "deg": 125}],
        [{"k": "protractor", "deg": 150, "protractor": True}, {"k": "angle", "deg": 150}],
    ],
    "wedo": [
        [{"k": "protractor", "deg": 45, "protractor": True}, {"k": "angle", "deg": 45}],
        [{"k": "protractor", "deg": 110, "protractor": True}, {"k": "angle", "deg": 110}],
        [{"k": "angle", "deg": 140}, {"k": "protractor", "deg": 140, "protractor": True}],
        [{"k": "protractor", "deg": 135, "protractor": True}, {"k": "angle", "deg": 135}],
    ],
    "youdo": [
        [{"k": "protractor", "deg": 60, "protractor": True}, {"k": "angle", "deg": 60}],
        [{"k": "protractor", "deg": 30, "protractor": True}, {"k": "angle", "deg": 30}],
        [{"k": "angle", "deg": 100}, {"k": "protractor", "deg": 100}],
        [{"k": "protractor", "deg": 135, "protractor": True}, {"k": "angle", "deg": 135}],
        [{"k": "protractor", "deg": 85, "protractor": True}, {"k": "angle", "deg": 85}],
        [{"k": "protractor", "deg": 35, "protractor": True}, {"k": "angle", "deg": 35}],
        [{"k": "protractor", "deg": 75, "protractor": True}, {"k": "angle", "deg": 75}],
        [{"k": "angle", "deg": 110}, {"k": "protractor", "deg": 110}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
    ],
    "exit": [
        [{"k": "protractor", "deg": 55, "protractor": True}, {"k": "angle", "deg": 55}],
        [{"k": "protractor", "deg": 120, "protractor": True}, {"k": "angle", "deg": 120}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "clock", "time": "4:45", "to": "5:15"}, [{"k": "timeline", "start": "4:45", "end": "5:15", "ticks": 5}, {"k": "clock", "time": "4:45", "to": "5:15"}]),
        ({"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "numberline", "from": 0.4, "to": 0.6, "step": 0.05, "decimals": 2, "marks": [0.45, 0.5]}),
        ([{"k": "base10", "a": 400, "b": 125, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "400"}], {"k": "numberline", "from": 120, "to": 410, "step": 10, "labels": "ends", "open": True, "jumps": [[125, 200, "75"], [200, 400, "200"]]}),
    ],
    "prereq": [
        ({"k": "angle", "deg": 40}, {"k": "angle", "deg": 40}),
        ({"k": "protractor", "deg": 90, "protractor": True}, {"k": "angle", "deg": 90}),
        ({"k": "numberline", "from": 100, "to": 150, "step": 10, "labels": "all", "marks": [110, 120, 130], "jumps": [[130, 140, "+10"]]}, {"k": "numberline", "from": 100, "to": 150, "step": 10, "labels": "all", "marks": [110, 120, 130], "jumps": [[130, 140, "+10"]]}),
    ],
    "ido": [
        ({"k": "protractor", "deg": 70, "protractor": True}, {"k": "angle", "deg": 70}),
        ({"k": "protractor", "deg": 125, "protractor": True}, {"k": "angle", "deg": 125}),
        ({"k": "protractor", "deg": 150, "protractor": True}, {"k": "angle", "deg": 150}),
    ],
    "wedo": [
        ({"k": "protractor", "deg": 45, "protractor": True}, {"k": "angle", "deg": 45}),
        ({"k": "protractor", "deg": 110, "protractor": True}, {"k": "angle", "deg": 110}),
        ({"k": "angle", "deg": 140}, {"k": "angle", "deg": 140}),
        ({"k": "protractor", "deg": 135, "protractor": True}, {"k": "angle", "deg": 135}),
    ],
    "youdo": [
        ({"k": "protractor", "deg": 60, "protractor": True}, {"k": "angle", "deg": 60}),
        ({"k": "protractor", "deg": 30, "protractor": True}, {"k": "angle", "deg": 30}),
        ({"k": "angle", "deg": 100}, {"k": "angle", "deg": 100}),
        ({"k": "protractor", "deg": 135, "protractor": True}, {"k": "angle", "deg": 135}),
        ({"k": "protractor", "deg": 85, "protractor": True}, {"k": "angle", "deg": 85}),
        ({"k": "protractor", "deg": 35, "protractor": True}, {"k": "angle", "deg": 35}),
        ({"k": "protractor", "deg": 75, "protractor": True}, {"k": "angle", "deg": 75}),
        ({"k": "angle", "deg": 110}, {"k": "angle", "deg": 160}),
    ],
    "exit": [
        ({"k": "protractor", "deg": 55, "protractor": True}, {"k": "angle", "deg": 55}),
        ({"k": "protractor", "deg": 120, "protractor": True}, {"k": "angle", "deg": 120}),
    ],
})
# ---- end best tools ----
