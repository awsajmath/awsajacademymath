"""Grade 4 · Estimate angles.
Sources: WRM Y5 Summer Block 1 (Shape) Step 3 teaching slides and its Guide D teaching guide (Curriculum Hub).
Estimate an angle in degrees by comparing it with benchmarks: 45° (half a right angle), 90°, 135° (90 + 45), 180°
and 270°. Classify first (acute, obtuse, reflex): it bounds the estimate. Then say "a bit more" or "a bit less" than
the nearest benchmark: "The angle is closer to ___ than ___, so it could be about ___°." Always write the ° sign. No
protractor in this step. Test formats: 3-option multiple choice, circle all that apply, True / False, "Explain why".
Pictures are our own. Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, angle, angles_row, bench, space, row)

AN = lambda d, **k: {"k": "angle", "deg": d, "hideDeg": True, **k}
KIND = choices(["acute", "obtuse", "reflex"])
ABOUT = fr("about {B}°")

WARM4 = [
    calc("9 × 7 =", "63", "Multiply", "fluency"),
    Wm(wq("Find the missing angle. Angles around a point: 360° − 300° =", None, "{B}°"), "60", "360 − 300 = ___", "Angles", "last week"),
    Wm(wq("A rectangle is 8 cm long and 3 cm wide. Find the perimeter.", None, "{B} cm"), "22", "Perimeter of 8 cm by 3 cm?", "Perimeter", "last month"),
    calc("1,000 − 375 =", "625", "Subtraction", "last term"),
]

L = dict(
    id="G4_Estimate_angles", warm_h=30, check_h=46,
    tools=["angle", "protractor", "grid"],
    grade="Grade 4",
    title="Estimate angles",
    ican="I can estimate the size of an angle in degrees.",
    ccss="4.MD.C.6",
    wrm="WRM Year 5 · Summer Block 1 · Step 3",
    prereq=[
        dict(q=wq("Circle the type of angle.", angle(130, R=120)) + KIND, a="obtuse", slide="Acute, obtuse or reflex?"),
        dict(q='<p class="big">90 ÷ 2 =</p>', a="45", slide="90 ÷ 2 = ___", calc=True),
        dict(q='<p class="big">90 + 45 =</p>', a="135", slide="90 + 45 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("estimate", "a sensible guess, close to the real size"), ("benchmark", "an angle we know: 45°, 90°, 180°"), ("about", "close to, not exact")],
        svg=bench(R=100, fs=34),
        rule="Name the type first. Find the closest benchmark: 45°, 90°, 135° or 180°. Is it a bit more or a bit less? Write the ° sign.",
        stem="The angle is closer to ___ than ___, so it could be about ___°.",
    ),
    ido=[
        dict(prompt="Circle the best estimate.", svg=angle(70, R=170), work=mc(["20°", "70°", "110°"]), a="b) 70°",
            notes="Compare with a right angle: it is a bit smaller, so not 110°. It is much bigger than 20°. About 70°."),
        dict(prompt="The line cuts the right angle in half. Estimate angle a.", svg=angle(45, R=170, label="a"), work=ABOUT, a="45",
             notes="Half of a right angle: 90 ÷ 2 = 45. The angle is about 45°."),
        dict(prompt="Estimate the angle.", svg=angle(135, R=150), work=ABOUT, a="135 (accept 125 to 145)",
             notes="It is a right angle and half a right angle more: 90 + 45 = 135. About 135°."),
    ],
    wedo=[
        dict(prompt="Estimate the angle.", svg=angle(165, R=150), work=ABOUT, a="165 (accept 150 to 175)",
             notes="Obtuse, and very close to a straight line. Closer to 180° than 90°. A bit less than 180°."),
        dict(prompt="Circle the best estimate.", svg=angle(100, R=160), work=mc(["10°", "100°", "170°"]), a="b) 100°"),
        dict(prompt="Tiny says: “This angle is about 150°.” Circle True or False.", svg=angle(30, R=170), work=TF,
             a="False. The angle is acute: less than 90°. It is about 30°."),
        dict(prompt="Circle the best estimate.", svg=angle(260, R=110), work=mc(["100°", "190°", "260°"]), a="c) 260°",
             notes="Reflex: more than 180°. It is a bit less than 270° (a straight line and a right angle)."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the best estimate.", svg=angle(40, R=170), work=mc(["40°", "90°", "140°"]), a="a) 40°"),
        dict(stars=1, prompt="Circle the best estimate.", svg=angle(120, R=150), work=mc(["60°", "120°", "180°"]), a="b) 120°"),
        dict(stars=1, prompt="Circle the best estimate.", svg=angle(10, R=180), work=mc(["10°", "80°", "100°"]), a="a) 10°"),
        dict(stars=2, prompt="Estimate the angle.", svg=angle(80, R=170), work=ABOUT, a="80 (accept 70 to 85)"),
        dict(stars=2, prompt="Estimate the angle.", svg=angle(150, R=150), work=ABOUT, a="150 (accept 140 to 160)"),
        dict(stars=2, prompt="Circle all the angles that are about 90°.", svg=row([angle(d, R=120) for d in (85, 30, 95, 150)], gap=20, letters="ABCD", fs=44), work=choices(["A", "B", "C", "D"]),
             a="A and C"),
        dict(stars=3, prompt="Draw an angle of about 170°.", svg=space(560, 380), work="", a="An obtuse angle, a bit less than a straight line."),
        dict(stars=3, prompt="Mo says: “This angle is about 60°.” Explain why Mo is wrong.", svg=angle(120, R=130),
             work=frs("The angle is {B} than 90°.", "It is about {B}°."), a="more (bigger); 120 (accept 110 to 130)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the best estimate.", svg=angle(140, R=150), work=mc(["40°", "90°", "140°"]), a="c) 140°"),
        dict(wide=True, prompt="Estimate the angle.", svg=angle(30, R=180), work=ABOUT, a="30 (accept 20 to 40)"),
    ],
)
L["student_intro"] = "In this lesson we will estimate angles. We compare each angle with 45°, 90°, 135° and 180°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, an angle picture for box 2, grid paper for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 3 · Estimate angles"
L["guide_url"] = "https://drive.google.com/file/d/1UwCp-ZG8_WVktDaSO5CrJN82aqd_JZK0/view"
L["guide"] = guide(
    one="Estimate an angle by comparing it with a benchmark (45°, 90°, 135°, 180°, 270°), then a bit more or a bit less: “The angle is closer to ___ than ___, so it could be about ___°.”",
    dnm="Classify first: an acute angle cannot be about 150°. Always write the ° sign. Accept a sensible range, not one exact number.",
    model="A right angle (the corner of paper) as the main benchmark; halve it for 45°; add half for 135°.",
    avoid="Using a protractor (next steps). Expecting an exact answer. Estimating the other (unmarked) side of the angle.",
    strands=["multiply (fluency)", "angles (last week)", "perimeter (last month)", "subtraction (last term)"],
    checks=["Name the type: obtuse.", "90 ÷ 2 = 45.", "90 + 45 = 135."],
    gate="if students cannot name acute, obtuse and reflex against a right angle, sort angle cards with a paper corner first.",
    vocab=[("estimate", "a sensible guess, close to the real size"), ("benchmark", "an angle we know: 45°, 90°, 180°"), ("about", "close to, not exact")],
    words=["“Is it a bit more or a bit less than a right angle?”", "“What is half a right angle? So what is 90 add 45?”", "“Which benchmark is it closest to?”",
           "“Don't forget the degrees sign.”"],
    routine="Name the type, hold the paper corner on it, pick the nearest benchmark, say a bit more or a bit less, write the estimate with °.",
    route=["Name the type: acute, obtuse or reflex.", "Compare with a right angle (paper corner).", "Halve it: 45°. Add half: 135°.",
           "Find the closest benchmark.", "Say a bit more or a bit less.", "Write the estimate with the ° sign; then reflex angles."],
    ido_watch=["<b>Picks 110° for an acute angle:</b> “Is it bigger or smaller than the paper corner? Smaller means less than 90.”",
               "<b>Writes 70 with no °:</b> “70 what? Write the degrees sign.”"],
    talk="Partner A names the type and the closest benchmark; partner B says “It could be about ___°” and checks with the paper corner.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Is the angle acute or obtuse? An acute angle is less than 90°.”",
                "<b>Picks 100° for the reflex angle:</b> “Look at the arc: which side is marked?”"],
    stuck="Hold a paper corner on the angle; use the angle tool with the degrees hidden, estimate, then tap to show.",
    indep="Check every student's first ★ problem within 2 minutes. Paper corners on desks. Read each question aloud.",
    skip="Protect: best estimate (multiple choice) and estimating acute and obtuse angles. Leave drawing and explaining ★★★ until estimating is secure.",
    exits=["140°: obtuse, a bit more than 135°.", "about 30°: acute, much less than 45°."],
    show="“Two students wrote 25° and 35° for the second exit. Who is right?” (Both: an estimate can be in a range.)",
    stems="“The angle is closer to ___ than ___, so it could be about ___°.” “It is a bit less than 90°.” “Half a right angle is 45°.”",
    support="Paper corners, the angle tool with hidden degrees, a benchmark card (45°, 90°, 135°, 180°).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: estimate, benchmark, about.",
                      point="We know 4 angles well (45°, 90°, 135°, 180°); comparing a new angle with the closest one gives a sensible estimate without measuring.",
                      ell="Show the benchmark card. Point and say each benchmark. Students say “about” with a hand wobble: close, not exact.",
                      student="“It is a bit less than 90°, so it could be about 70°.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper corner in half to make 45°. Lay 2 corners side by side for 180°. Keep them on the desk.",
                      watch="Students who think an estimate must be exact. Response: “Close is good: 65° or 70° are both sensible.”")

attach(L, {
    "prereq": [
        N("In this problem we name an angle.", "It is wider than a right angle but not past straight: obtuse.", ["Hold the paper corner on it.", "It is wider.", "Circle obtuse."],
          "Frame: “It is obtuse.”", "Give a paper corner.", "Circling acute. Response: “Bigger or smaller than the corner?”", tools=[AN(130)]),
        N("In this problem we halve a right angle.", "Half of 90 is 45: 2 × 45 = 90.", ["Half of 90.", "Write 45."], "Frame: “Half of 90 is 45.”",
          "Fold a paper corner in half.", "Writing 40. Response: “Check: 40 + 40 = 80.”", tools=[AN(45)]),
        N("In this problem we add half a right angle.", "90 + 45 = 135.", ["90 + 40 = 130.", "130 + 5 = 135."], "Frame: “90 + 45 = 135.”",
          "Use a number line.", "Writing 125. Response: “Add 40, then 5.”", tools=[AN(135)]),
    ],
    "ido": [
        N("In this problem we pick the best estimate.", "The angle is a bit smaller than a right angle, so it is about 70°, not 110° (obtuse) or 20° (too small).", ["Name it: acute.", "A bit less than 90.", "Circle 70°."],
          "Frame: “It is a bit less than 90°, so it could be about 70°.”", "Paper corner on the angle.", "Circling 110°. Response: “Is 110 more or less than 90?”",
          say="“Is it a bit more or a bit less than a right angle?”", tools=[AN(70)]),
        N("In this problem we use half a right angle.", "The line cuts the corner into 2 equal parts, so each part is 90 ÷ 2 = 45°.", ["The whole corner is 90°.", "Half of it.", "Write 45."],
          "Frame: “Half a right angle is 45°.”", "Fold a paper corner in half.", "Writing 90. Response: “Is it the whole corner or half?”", tools=[AN(90, split=45)]),
        N("In this problem we build 135°.", "A right angle plus half a right angle: 90 + 45 = 135, so the angle is about 135°.", ["Find the right angle inside it.", "The extra part is about half.", "90 + 45 = 135."],
          "Frame: “It is a right angle and a half: about 135°.”", "Lay a paper corner, then a folded half corner.", "Writing 45. Response: “Is it acute or obtuse?”", tools=[AN(135, split=90)]),
    ],
    "wedo": [
        N("In this problem we estimate near 180°.", "It is nearly a straight line: a bit less than 180°.", ["Name it: obtuse.", "Closer to 180 than 90.", "A bit less: about 165."],
          "Frame: “It is closer to 180° than 90°, so about 165°.”", "Use 2 paper corners (180°).", "Writing 100. Response: “Is it closer to the corner or the straight line?”", tools=[AN(165)]),
        N("In this problem we pick the best estimate.", "Just wider than a right angle: about 100°.", ["Obtuse.", "Just more than 90.", "Circle 100°."], "Frame: “It is a bit more than 90°: about 100°.”",
          "Paper corner on the angle.", "Circling 10°. Response: “Is it acute?”", tools=[AN(100)]),
        N("In this problem we check Tiny.", "The angle is acute, so it must be less than 90°: 150° is not sensible.", ["Name it: acute.", "Less than 90.", "Circle False."],
          "Frame: “False. It is acute, so it is about 30°.”", "Paper corner on the angle.", "Circling True. Response: “Is 150 less than 90?”", tools=[AN(30)]),
        N("In this problem we estimate a reflex angle.", "More than a straight line, a bit less than 270° (3 right angles).", ["Look at the arc: reflex.", "More than 180.", "Close to 270: circle 260°."],
          "Frame: “It is a bit less than 270°.”", "Turn the angle tool past 180.", "Circling 100°. Response: “Which side has the arc?”", tools=[AN(260)]),
    ],
    "youdo": [
        N("In this problem we pick the best estimate.", "A bit less than half a right angle: about 40°.", ["Acute.", "A bit less than 45.", "Circle 40°."], "Frame: “It is a bit less than 45°.”",
          "Fold a paper corner for 45°.", "Circling 140°. Response: “Acute is less than 90.”", tell="“Name the type first.”", tools=[AN(40)]),
        N("In this problem we pick the best estimate.", "Obtuse, a bit less than 135°: about 120°.", ["Obtuse.", "Between 90 and 135.", "Circle 120°."], "Frame: “It is about 120°.”",
          "Paper corner on the angle.", "Circling 60°. Response: “Bigger than the corner?”", tell="“Compare with the paper corner.”", tools=[AN(120)]),
        N("In this problem we pick the best estimate.", "A very small turn: about 10°.", ["Tiny gap.", "Circle 10°."], "Frame: “It is a very small angle: about 10°.”",
          "Compare with 45°.", "Circling 100°. Response: “Is it bigger than a right angle?”", tell="“Look how small the gap is.”", tools=[AN(10)]),
        N("In this problem we estimate an acute angle.", "A bit less than 90°: about 80°.", ["Acute.", "Just less than 90.", "Write about 80°."], "Frame: “It is a bit less than 90°: about 80°.”",
          "Paper corner on it.", "Writing 100. Response: “Is it inside the corner?”", tell="“Write the ° sign.”", tools=[AN(80)]),
        N("In this problem we estimate an obtuse angle.", "Between 135° and 180°: about 150°.", ["Obtuse.", "More than 135, less than 180.", "Write about 150°."], "Frame: “It is between 135° and 180°.”",
          "Benchmark card.", "Writing 50. Response: “Is it acute?”", tell="“Find the closest benchmark.”", tools=[AN(150)]),
        N("In this problem we circle all angles about 90°.", "A (85°) and C (95°) are very close to a right angle.", ["Hold the corner on each.", "Nearly the same: A and C.", "Circle A and C."],
          "Frame: “A and C are about 90°.”", "Paper corner on each.", "Circling only one. Response: “Check every angle.”", tell="“Check all 4 angles.”", tools=[AN(85), AN(95)]),
        N("In this problem we draw an angle.", "170° is a bit less than a straight line: draw a line, then a second arm that nearly lies flat.", ["Draw a straight line.", "Make the second arm nearly flat.", "Mark the arc."],
          "Frame: “It is a bit less than 180°.”", "Use the angle tool first.", "Drawing an acute angle. Response: “170 is close to a straight line.”",
          tell="“170° is nearly a straight line.”", reveals="Draws an approximate angle. Skip if overloaded.", tools=[AN(170)]),
        N("In this problem Mo is wrong.", "The angle is obtuse, so it is more than 90°; 60° is acute: about 120°.", ["Name it: obtuse.", "More than 90.", "Write more and 120."],
          "Frame: “The angle is more than 90°, so it is not 60°.”", "Paper corner on the angle.", "Writing less. Response: “Is it inside the corner?”",
          tell="“Use the words more than.”", reveals="Explains with a benchmark. Skip if overloaded.", tools=[AN(120)]),
    ],
    "exit": [
        N("In this problem we pick the best estimate.", "Obtuse, a bit more than 135°: 140°.", ["Name the type."], "Read the question aloud.", "Read aloud; no prompting.", "Circling 40°. Note it.",
          reveals="Uses the type to choose."),
        N("In this problem we estimate.", "Acute, less than 45°: about 30°.", ["Compare with 45."], "Read the question aloud.", "Read aloud.", "Writing 150 or no °. Note it.",
          reveals="Gives a sensible estimate with °."),
    ],
})
