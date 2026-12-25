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
from defs._yb60 import _wh
import svg as _S, re as _re


def STACK(a, b, gap=24):
    """2 pictures, one above the other, centred."""
    (wa, ha), (wb, hb) = _wh(a), _wh(b)
    Wd = max(wa, wb)
    strip = lambda p: _re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
    return _S._svg(round(Wd), round(ha + gap + hb), f'<g transform="translate({(Wd - wa) / 2:.1f},0)">{strip(a)}</g>'
                   f'<g transform="translate({(Wd - wb) / 2:.1f},{ha + gap:.1f})">{strip(b)}</g>')


# a right angle with a line cutting it in half; angle a is the lower half
HALF = _S._svg(360, 300, '<line x1="40" y1="270" x2="340" y2="270" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
               '<line x1="40" y1="270" x2="40" y2="20" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
               '<line x1="40" y1="270" x2="245" y2="65" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
               '<path d="M40,240 L70,240 L70,270" fill="none" stroke="#2f6fd6" stroke-width="3"/>'
               '<path d="M130,270 A90,90 0 0 0 103.6,206.4" fill="none" stroke="#2f6fd6" stroke-width="3.5"/>'
               '<text x="150" y="235" font-size="40" font-style="italic" font-weight="700" fill="#2f6fd6" font-family="sans-serif">a</text>')

WARM4 = [
    calc("9 × 7 =", "63", "Multiply", "fluency"),
    Wm(wq("Circle the fraction equal to 1/2.", None, "") + choices(["2/6", "3/6", "4/6"]), "3/6", "Which fraction is equal to 1/2: 2/6, 3/6 or 4/6?", "Fractions", "last month"),
    Wm(wq("Round 682 to the nearest 100.", None, "{B}"), "700", "Round 682 to the nearest 100.", "Rounding", "last term"),
    calc("800 − 375 =", "425", "Subtraction", "last term"),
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
        dict(prompt="The line cuts the right angle in half. Estimate angle a.", svg=HALF, work=ABOUT, a="45",
             notes="Half of a right angle: 90 ÷ 2 = 45. The angle is about 45°."),
        dict(prompt="Estimate the angle.", svg=angle(135, R=150), work=ABOUT, a="135 (accept 125 to 145)",
             notes="It is a right angle and half a right angle more: 90 + 45 = 135. About 135°."),
    ],
    wedo=[
        dict(prompt="Estimate the angle.", svg=angle(165, R=150), work=ABOUT, a="165 (accept 150 to 175)",
             notes="Obtuse, and very close to a straight line. Closer to 180° than 90°. A bit less than 180°."),
        dict(prompt="Circle the best estimate.", svg=angle(100, R=160), work=mc(["10°", "100°", "170°"]), a="b) 100°"),
        dict(prompt="Majid says: “This angle is about 150°.” Circle True or False.", svg=angle(30, R=170), work=TF,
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
        dict(stars=2, prompt="Circle all the angles that are about 90°.", svg=STACK(row([angle(d, R=120) for d in (85, 30)], gap=40, letters="AB", fs=44), row([angle(d, R=120) for d in (95, 150)], gap=40, letters="CD", fs=44)), work=choices(["A", "B", "C", "D"]),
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
finish_warm(L, WARM4, "Give a multiplication chart for box 1, fraction strips for box 2 and a number line for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 3 · Estimate angles"
L["guide_url"] = "https://drive.google.com/file/d/1UwCp-ZG8_WVktDaSO5CrJN82aqd_JZK0/view"
L["guide"] = guide(
    one="Estimate an angle by comparing it with a benchmark (45°, 90°, 135°, 180°, 270°), then a bit more or a bit less: “The angle is closer to ___ than ___, so it could be about ___°.”",
    dnm="Classify first: an acute angle cannot be about 150°. Always write the ° sign. Accept a sensible range, not one exact number.",
    model="A right angle (the corner of paper) as the main benchmark; halve it for 45°; add half for 135°.",
    avoid="Using a protractor (next steps). Expecting an exact answer. Estimating the other (unmarked) side of the angle.",
    strands=["multiply (fluency)", "fractions (last month)", "rounding (last term)", "subtraction (last term)"],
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
    wedo_watch=["<b>Agrees with Majid:</b> “Is the angle acute or obtuse? An acute angle is less than 90°.”",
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
        N("In this problem we check Majid.", "The angle is acute, so it must be less than 90°: 150° is not sensible.", ["Name it: acute.", "Less than 90.", "Circle False."],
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


# ---------- QA qw5 b03 (27 Nov): Visual / concrete support card on every problem, warm-up notes + tools (Tim, 25 Nov 1-3)
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


PC = "Hold a paper corner (a right angle) on the angle."
SUP = {
    "prereq": [SP([PC, "It sticks out past the corner, but is not a straight line: obtuse."], ["Draw the right angle inside it in pencil.", "The extra part shows it is more than 90°."], "“Wider than the corner, less than straight: obtuse.”", [AN(130), AN(90)]),
               SP(["Fold a paper corner in half.", "Each half is 45°."], ["Draw a 90° angle and a line through the middle.", "Write 45° in each half."], "“2 halves make 90, so 1 half is 45.”", [AN(90, split=45)]),
               SP(["Lay a paper corner, then a folded half corner next to it.", "90 and 45 together."], ["Number line: jump 90, then 45 more.", "Land on 135."], "“A right angle and a half: 135.”", [AN(135, split=90), {"k": "numberline", "from": 0, "to": 180, "step": 45, "jumps": [[0, 90, "+90"], [90, 135, "+45"]]}])],
    "ido": [SP([PC, "The angle fits inside the corner with a gap: a bit less than 90°."], ["Draw the 90° line in pencil.", "The gap is small: about 70°."], "“A bit less than 90, so about 70.”", [AN(70), AN(90)]),
            SP(["Fold a paper corner in half.", "Lay the half on angle a: it fits."], ["Shade angle a. It is 1 of 2 equal parts of 90°."], "“Half of 90 is 45.”", [AN(90, split=45)]),
            SP(["Lay a paper corner, then a folded half corner, along the angle.", "Together they fill it."], ["Draw the right angle inside it.", "Label 90 and 45: 135."], "“90 and 45 more is 135.”", [AN(135, split=90)])],
    "wedo": [SP(["Lay 2 paper corners side by side: a straight line, 180°.", "The angle is a bit less."], ["Draw the straight line on the angle.", "The gap is small: about 165°."], "“Nearly straight, so a bit less than 180.”", [AN(165), AN(180)]),
             SP([PC, "The angle is just a bit wider."], ["Draw the 90° line. The extra part is thin."], "“Just more than 90: about 100.”", [AN(100), AN(90)]),
             SP([PC, "The angle fits inside: acute."], ["Draw the 90° line. The angle is much smaller."], "“Acute is less than 90, so 150 is not right.”", [AN(30), AN(150)]),
             SP(["Lay 3 paper corners around the point: 270°.", "The angle is a bit less."], ["Shade the side with the arc.", "Count right angles: almost 3."], "“Nearly 3 right angles: about 260.”", [AN(260), AN(270)])],
    "youdo": [SP(["Fold a paper corner in half (45°).", "The angle is a bit smaller."], ["Draw a 45° line. The angle is just inside it."], "“A bit less than 45: about 40.”", [AN(40), AN(45)]),
              SP([PC, "The angle is wider, but not half a corner wider."], ["Draw 90° and 135° lines. It is between them."], "“Between 90 and 135: about 120.”", [AN(120), AN(135, split=90)]),
              SP(["Hold the paper corner: the angle is a tiny gap."], ["Compare with a 45° drawing: much smaller."], "“A tiny turn: about 10.”", [AN(10), AN(45)]),
              SP([PC, "The angle fits inside with a small gap."], ["Draw the 90° line. The gap is small."], "“Just less than 90: about 80.”", [AN(80), AN(90)]),
              SP(["Lay a paper corner and a half corner (135°).", "The angle is a bit wider."], ["Draw 135° and 180° lines. It is between."], "“Between 135 and 180: about 150.”", [AN(150), AN(135, split=90)]),
              SP(["Hold the paper corner on A, B, C and D.", "A and C nearly match the corner."], ["Draw a 90° line on each angle.", "Check the ones that nearly match."], "“About 90 means nearly the same as the corner.”", [AN(85), AN(95), AN(30), AN(150)]),
              SP(["Lay 2 paper corners for a straight line.", "Lift one arm a little: about 170°."], ["Draw a straight line, then a second arm just above it.", "Mark the arc."], "“170 is a bit less than a straight line.”", [AN(170), AN(180)]),
              SP([PC, "The angle is wider than the corner: more than 90."], ["Draw the 90° line inside it.", "60° would fit inside the corner."], "“It is obtuse, so it cannot be 60.”", [AN(120), AN(60)])],
    "exit": [SP(["Lay a paper corner and a half corner (135°).", "The angle is just a bit wider."], ["Draw the 135° line. It is very close."], "“A bit more than 135: about 140.”", [AN(140), AN(135, split=90)]),
             SP(["Fold a paper corner in half (45°).", "The angle is smaller."], ["Draw a 45° line. The angle is inside it."], "“Less than 45: about 30.”", [AN(30), AN(45)])],
}
ET = [[AN(140)], [AN(30)]]
for sec, cards in SUP.items():
    for i, (p, c) in enumerate(zip(L[sec], cards)):
        kw = dict(p["guide"].kw)
        kw["support"] = c
        if sec == "exit" and not kw.get("tools"): kw["tools"] = ET[i]
        p["guide"] = gd(**kw)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 by 7.", steps=["Think 10 × 7 = 70.", "Take away 1 seven: 70 − 7 = 63."], point="9 × 7 is 9 groups of 7: 1 group less than 10 groups.",
       ell="Frame: “9 groups of 7 is ___.”", tier2="Multiplication chart, column 7.", watch="Writing 56 or 72. Response: “10 sevens is 70. Take 1 seven away.”",
       tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}],
       support=SP(["Make 9 rows of 7 counters.", "Add 1 more row: 70. Take it away: 63."], ["Draw a 10 by 7 array. Cross out 1 row."], "“9 sevens is 10 sevens take away 7.”", [{"k": "array", "rows": 9, "cols": 7}])),
    gd(intro="In this box we find a fraction equal to 1/2.", steps=["6 sixths make 1 whole.", "Half of 6 is 3.", "Circle 3/6."], point="Half of 6 equal parts is 3 parts, so 3/6 = 1/2.",
       ell="Frame: “3 out of 6 is ___.”", tier2="Fraction strips: halves and sixths.", watch="Circling 2/6 or 4/6. Response: “Is it half of 6?”",
       tools=[{"k": "fractionlines", "dens": [2, 6], "marks": ["1/2", "3/6"]}],
       support=SP(["Lay a half strip on sixth strips.", "It covers 3 sixths."], ["Draw a bar in 6. Shade 3. Draw the half line."], "“3 of 6 equal parts is half.”", [{"k": "fractionbar", "den": 6, "shaded": 3}, {"k": "fractionbar", "den": 2, "shaded": 1}])),
    gd(intro="In this box we round 682 to the nearest 100.", steps=["682 is between 600 and 700.", "The halfway number is 650.", "682 is past 650: 700."], point="Round to the hundred that is closer on the number line.",
       ell="Frame: “682 is closer to ___.”", tier2="Number line 600 to 700.", watch="Writing 600 or 680. Response: “Which hundred is closer?”",
       tools=[{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}],
       support=SP(["Build 682 with base 10: 6 hundreds, 8 tens, 2 ones.", "8 tens is more than half of a hundred."], ["Draw a line from 600 to 700. Mark 650 and 682.", "682 is closer to 700."], "“Past halfway, so it rounds up to 700.”", [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}, {"k": "pvchart", "digits": 682}])),
    gd(intro="In this box we subtract 375 from 800.", steps=["Count up: 375 + 25 = 400.", "400 + 400 = 800.", "25 + 400 = 425."], point="Subtraction is the difference: count up from 375 to 800.",
       ell="Frame: “From 375 to 800 is ___.”", tier2="Number line.", watch="Writing 535 (0 − 5 = 5). Response: “Count up from 375 to check.”",
       tools=[{"k": "column", "op": "-", "a": 800, "b": 375}, {"k": "numberline", "from": 375, "to": 800, "open": True, "jumps": [[375, 400, "+25"], [400, 800, "+400"]]}],
       support=SP(["Build 800 with 8 hundred flats.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 375."], ["Open number line: 375 to 400 to 800.", "25 + 400 = 425."], "“The difference is how far from 375 to 800.”", [{"k": "pvchart", "digits": 800}, {"k": "numberline", "from": 375, "to": 800, "open": True, "jumps": [[375, 400, "+25"], [400, 800, "+400"]]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "fractionlines", "dens": [2, 6], "marks": ["1/2", "3/6"]}, {"k": "fractionstrips", "dens": [1, 2, 6], "line": "1/2"}, {"k": "fractionbar", "den": 6, "shaded": 3}],
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}, {"k": "pvchart", "digits": 682}],
        [{"k": "column", "op": "-", "a": 800, "b": 375}, {"k": "base10", "a": 800, "b": 375, "op": "-"}, {"k": "pvchart", "digits": 800}],
    ],
    "prereq": [
        [{"k": "angle", "deg": 130, "hideDeg": True}, {"k": "protractor", "deg": 130}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 45, "hideDeg": True}, {"k": "protractor", "deg": 45}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 135, "hideDeg": True}, {"k": "protractor", "deg": 135}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [90, 45], "answer": 135}],
    ],
    "ido": [
        [{"k": "angle", "deg": 70, "hideDeg": True}, {"k": "protractor", "deg": 70}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 90, "hideDeg": True, "split": 45}, {"k": "protractor", "deg": 90}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 135, "hideDeg": True, "split": 90}, {"k": "protractor", "deg": 135}],
    ],
    "wedo": [
        [{"k": "angle", "deg": 165, "hideDeg": True}, {"k": "protractor", "deg": 165}, {"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}],
        [{"k": "angle", "deg": 100, "hideDeg": True}, {"k": "protractor", "deg": 100}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 30, "hideDeg": True}, {"k": "protractor", "deg": 30}],
        [{"k": "angle", "deg": 260, "hideDeg": True}, {"k": "protractor", "deg": 260}, {"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise"}],
    ],
    "youdo": [
        [{"k": "angle", "deg": 40, "hideDeg": True}, {"k": "protractor", "deg": 40}],
        [{"k": "angle", "deg": 120, "hideDeg": True}, {"k": "protractor", "deg": 120}],
        [{"k": "angle", "deg": 10, "hideDeg": True}, {"k": "protractor", "deg": 10}],
        [{"k": "angle", "deg": 80, "hideDeg": True}, {"k": "protractor", "deg": 80}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 150, "hideDeg": True}, {"k": "protractor", "deg": 150}],
        [{"k": "angle", "deg": 85, "hideDeg": True}, {"k": "protractor", "deg": 85}],
        [{"k": "angle", "deg": 170, "hideDeg": True}, {"k": "protractor", "deg": 170}, {"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}],
        [{"k": "angle", "deg": 120, "hideDeg": True}, {"k": "protractor", "deg": 120}],
    ],
    "exit": [
        [{"k": "angle", "deg": 140, "hideDeg": True}, {"k": "protractor", "deg": 140}],
        [{"k": "angle", "deg": 30, "hideDeg": True}, {"k": "protractor", "deg": 30}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7}, {"k": "array", "rows": 9, "cols": 7}),
        ([{"k": "fractionstrips", "dens": [1, 2, 6], "line": "1/2"}, {"k": "fractionbar", "den": 6, "shaded": 3}], {"k": "fractionbar", "den": 6, "shaded": 3}),
        ({"k": "pvchart", "digits": 682}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [682]}),
        ([{"k": "base10", "a": 800, "b": 375, "op": "-"}, {"k": "pvchart", "digits": 800}], {"k": "numberline", "from": 375, "to": 800, "open": True, "jumps": [[375, 400, "+25"], [400, 800, "+400"]]}),
    ],
    "prereq": [
        ({"k": "angle", "deg": 130, "hideDeg": True}, {"k": "angle", "deg": 130, "hideDeg": True}),
        ({"k": "angle", "deg": 90, "hideDeg": True, "split": 45}, {"k": "angle", "deg": 90, "hideDeg": True, "split": 45}),
        ({"k": "angle", "deg": 135, "hideDeg": True, "split": 90}, {"k": "numberline", "from": 0, "to": 180, "step": 45, "jumps": [[0, 90, "+90"], [90, 135, "+45"]]}),
    ],
    "ido": [
        ({"k": "angle", "deg": 70, "hideDeg": True}, {"k": "angle", "deg": 90, "hideDeg": True}),
        ({"k": "angle", "deg": 90, "hideDeg": True, "split": 45}, {"k": "angle", "deg": 90, "hideDeg": True, "split": 45}),
        ({"k": "angle", "deg": 135, "hideDeg": True, "split": 90}, {"k": "angle", "deg": 135, "hideDeg": True, "split": 90}),
    ],
    "wedo": [
        ({"k": "angle", "deg": 165, "hideDeg": True}, {"k": "angle", "deg": 165, "hideDeg": True}),
        ({"k": "angle", "deg": 100, "hideDeg": True}, {"k": "angle", "deg": 90, "hideDeg": True}),
        ({"k": "angle", "deg": 30, "hideDeg": True}, {"k": "angle", "deg": 30, "hideDeg": True}),
        ({"k": "angle", "deg": 260, "hideDeg": True}, {"k": "angle", "deg": 260, "hideDeg": True}),
    ],
    "youdo": [
        ({"k": "angle", "deg": 40, "hideDeg": True}, {"k": "angle", "deg": 40, "hideDeg": True}),
        ({"k": "angle", "deg": 120, "hideDeg": True}, {"k": "angle", "deg": 135, "hideDeg": True, "split": 90}),
        ({"k": "angle", "deg": 10, "hideDeg": True}, {"k": "angle", "deg": 45, "hideDeg": True}),
        ({"k": "angle", "deg": 80, "hideDeg": True}, {"k": "angle", "deg": 90, "hideDeg": True}),
        ({"k": "angle", "deg": 150, "hideDeg": True}, {"k": "angle", "deg": 135, "hideDeg": True, "split": 90}),
        ({"k": "angle", "deg": 85, "hideDeg": True}, {"k": "angle", "deg": 85, "hideDeg": True}),
        ({"k": "angle", "deg": 170, "hideDeg": True}, {"k": "angle", "deg": 170, "hideDeg": True}),
        ({"k": "angle", "deg": 120, "hideDeg": True}, {"k": "angle", "deg": 60, "hideDeg": True}),
    ],
    "exit": [
        ({"k": "angle", "deg": 140, "hideDeg": True}, {"k": "angle", "deg": 135, "hideDeg": True, "split": 90}),
        ({"k": "angle", "deg": 30, "hideDeg": True}, {"k": "angle", "deg": 30, "hideDeg": True}),
    ],
})
# ---- end best tools ----
