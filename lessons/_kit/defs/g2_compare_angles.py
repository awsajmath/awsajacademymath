"""G2 · Compare angles. Support block lesson (G2 W24).
Sources: WRM Y3 Summer Block 4 (Shape) Step 3 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are our own: angles from 2 lines with an orange arc (no marks that give
the answer away), clocks with the hands making an angle, a right-angle checker. Angles are compared with a right
angle, not in degrees (WRM). Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (uniq, angle, checker, clock, lettered, row, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish,
                        N, attach, finish_warm, guide, gd, nc, mc)
import svg

BIG = lambda s: uniq(W(s.replace(' data-cell="0"', "")))
AO = choices(["acute", "obtuse"])
YN = yes_no()
AN = lambda d: {"k": "angle", "deg": d, "hideDeg": True}
CL = lambda t: {"k": "clock", "time": t}


def ang(d, rot=0, L=140, arc=True):
    return angle(d, rot=rot, L=L, arc=arc, right_mark=False)


def angles(*specs, gap=30, L=105):
    return lettered([ang(d, rot=r, L=L) for d, r in specs], gap=gap)


def draw_box(w=520, h=230):
    return W(svg._svg(w, h, f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>'
                            f'<line x1="{w / 2}" y1="14" x2="{w / 2}" y2="{h - 14}" stroke="#999" stroke-width="2" stroke-dasharray="8 6"/>'
                            f'<text x="{w / 4}" y="36" font-family="Andika, sans-serif" font-size="24" font-weight="700" text-anchor="middle">acute</text>'
                            f'<text x="{3 * w / 4}" y="36" font-family="Andika, sans-serif" font-size="24" font-weight="700" text-anchor="middle">obtuse</text>'))


WARM4 = [
    calc("7 × 2 =", "14", "Multiply", "fluency"),
    Wm(f'Is this a right angle?{vis(ang(90, rot=30, L=110, arc=False))}{yes_no()}', "Yes", "Is this a right angle?", "Angles", "last week"),
    calc("45 + 45 =", "90", "Add", "last month"),
    Wm(big("Half of 12 = {B}"), "6", "Half of 12 = ___", "Fractions", "last term"),
]

L = dict(
    id="G2_Compare_angles", warm_h=30, check_h=46,
    tools=["angle", "clock", "shapes2d", "timer"],
    grade="Grade 2",
    title="Compare angles",
    ican="I can say if an angle is acute or obtuse. I compare it with a right angle.",
    ccss="2.G.A.1",
    wrm="WRM Year 3 · Summer Block 4 · Step 3",
    prereq=[
        dict(q=f'Is this a right angle?{vis(ang(90, L=110, arc=False))}{yes_no()}', a="Yes", slide="Is this a right angle?"),
        dict(q=big("8 {B} 5"), a=">", slide="Write <, > or =. 8 ___ 5"),
        dict(q=f'Circle the greater number.{choices(["34", "43"])}', a="43", slide="Circle the greater number: 34 or 43."),
    ],
    intro=dict(
        vocab=[("acute angle", "smaller than a right angle"), ("obtuse angle", "greater than a right angle, less than a half turn"),
               ("right angle", "a quarter turn: a square corner")],
        svg=lettered([ang(40, L=120), angle(90, L=120), ang(135, L=120)], letters=["acute", "right", "obtuse"], fs=24),
        rule="Hold the right-angle checker on the angle. Smaller = acute. Greater = obtuse.",
        stem="This angle is ___ than a right angle, so it is ___.",
    ),
    ido=[
        dict(prompt="Is the angle acute or obtuse? Use the checker.", svg=BIG(ang(45)), work=AO, a="acute"),
        dict(prompt="Is the angle acute or obtuse?", svg=BIG(ang(140)), work=AO, a="obtuse"),
        dict(wide=True, prompt="Which angle is greater?", svg=BIG(lettered([ang(60, L=210), ang(60, L=80)], gap=60)), work=mc(["A", "B", "They are the same"]),
             a="c) They are the same. Longer lines do not make a bigger turn."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle all the acute angles.", svg=BIG(angles((30, 0), (120, 0), (75, 20), (100, 30))), a="A and C"),
        dict(wide=True, prompt="Order the angles from smallest to greatest.", svg=BIG(angles((110, 0), (40, 10), (90, 0))), work=fr("{B} {B} {B}"),
             a="B, C, A (acute, right, obtuse)"),
        dict(prompt="Is the angle between the hands acute or obtuse?", svg=BIG(clock(2, 0)), work=AO, a="acute"),
    ],
    youdo=[
        dict(stars=1, prompt="Is the angle acute or obtuse?", svg=BIG(ang(70, rot=10)), work=AO, a="acute"),
        dict(stars=1, prompt="Is the angle acute or obtuse?", svg=BIG(ang(150, rot=5)), work=AO, a="obtuse"),
        dict(stars=1, wide=True, prompt="Circle all the obtuse angles.", svg=BIG(angles((100, 0), (20, 10), (145, 0), (60, 30))), a="A and C"),
        dict(stars=2, prompt="Write <, > or =.", svg=BIG(lettered([ang(50, L=100), ang(120, L=100)], gap=30)), work=fr("A {B} B"), a="A < B (acute is less than obtuse)"),
        dict(stars=2, prompt="Is the angle between the hands acute or obtuse?", svg=BIG(clock(4, 0)), work=AO, a="obtuse"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("An acute angle is smaller than a right angle.", "Longer lines make a greater angle.", "An obtuse angle is greater than a right angle."),
             a="True. False (the turn is the same). True."),
        dict(stars=3, wide=True, prompt="Draw an acute angle. Draw an obtuse angle.", svg=draw_box(), a="Any angle smaller than a right angle; any angle greater than a right angle and less than a half turn."),
        dict(stars=3, wide=True, prompt="Order the angles from smallest to greatest.", svg=BIG(angles((90, 0), (30, 10), (160, 0), (60, 20))), work=fr("{B} {B} {B} {B}"),
             a="B, D, A, C"),
    ],
    exit=[
        dict(wide=True, prompt="Is the angle between the hands acute or obtuse?", svg=BIG(clock(10, 0)), work=AO, a="acute"),
        dict(wide=True, prompt="Angle A is acute. Angle B is obtuse. Write <, > or =.", work=fr("A {B} B"), a="A < B"),
    ],
)
L["student_intro"] = "In this lesson we will compare angles with a right angle. We say acute or obtuse."

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 3 · Compare angles"
L["guide_url"] = "https://drive.google.com/file/d/16iseR2m0SHhIQK9hxqebT4JaO2HolqI2/view"
L["guide"] = guide(
    one="An acute angle is smaller than a right angle and an obtuse angle is greater than a right angle (but less than a half turn); we compare angles by the amount of turn, not the length of the lines.",
    dnm="Compare with the right-angle checker: inside it = acute, wider = obtuse. The length of the lines does not change the angle.",
    model="The right-angle checker held on each angle; 2 rulers joined at 1 end, opened a little (acute) and a lot (obtuse).",
    avoid="Degrees and the protractor (later). Judging by line length or by how the angle is turned.",
    strands=["multiply (fluency)", "angles (last week)", "add (last month)", "fractions (last term)"],
    checks=["A square corner is a right angle.", "8 > 5.", "43 is greater than 34."],
    gate="if finding a right angle is not secure, go back to the last step. Run the TA pre-teach: test angles with the checker and sort them.",
    vocab=[("acute angle", "smaller than a right angle"), ("obtuse angle", "greater than a right angle, less than a half turn"),
           ("right angle", "a quarter turn: a square corner")],
    words=["“Is it smaller or greater than a right angle?”", "“How do you know? Show me with the checker.”", "“Do longer lines make a bigger angle?”",
           "“Which angle is the smallest? Which is the greatest?”"],
    routine="Put the checker on the vertex, line up 1 side, look at the other side: inside = acute, outside = obtuse; say the sentence.",
    route=["Recap: right angle and the checker.", "Smaller than the checker: acute.", "Greater than the checker (less than a half turn): obtuse.",
           "Long or short lines: the same angle.", "Order angles; compare with < and >.", "Angles on a clock."],
    ido_watch=["<b>Thinks long lines make a big angle:</b> “Look at the turn, not the lines. Use 2 rulers.”", "<b>Mixes up acute and obtuse:</b> “A-cute is small and cute.”"],
    talk="Partner A opens 2 rulers to make an angle. Partner B says “This angle is smaller / greater than a right angle, so it is acute / obtuse.” Swap.",
    wedo_watch=["<b>Orders by line length:</b> “Use the checker on each one first.”", "<b>Calls the clock angle obtuse:</b> “Hold the checker on the hands.”"],
    stuck="Give 2 rulers or 2 strips joined with a pin; open them to match the angle, then check with the checker.",
    indep="Check every student's first ★ problem within 2 minutes. A checker for every student. Read each question aloud.",
    skip="Protect: acute and obtuse against a right angle. Leave ordering 4 angles and drawing until naming is secure.",
    exits=["Clock at 10 o’clock: acute. Classifies against a right angle.", "Acute < obtuse: compares angle sizes."],
    show="Show I Do 3 (long and short lines). “Which angle is greater? How do you know?” (The same: the turn is the same.)",
    stems="“This angle is smaller than a right angle, so it is acute.” “This angle is greater than a right angle, so it is obtuse.” “Angle ___ is greater than angle ___.”",
    support="Paper right-angle checkers, 2 rulers or card strips with a pin, a geared clock, the angle tool.",
)
finish_warm(L, WARM4, "Counters in groups for box 1; a checker for box 2; a number line for box 3; counters to share for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: acute angle, obtuse angle and right angle.",
                      point="We compare every angle with a right angle: a smaller turn is acute, a bigger turn (less than a half turn) is obtuse. The turn matters, not the line length.",
                      ell="Arms close together: “acute.” Arms in an L: “right angle.” Arms wide open: “obtuse.” Students copy and echo.",
                      student="“This angle is smaller than a right angle, so it is acute.” Choral, partner, alone.",
                      tier2="Hold the checker on each picture. Inside the checker: acute. Outside: obtuse.",
                      watch="Judging by the line length. Response: “Look at the turn at the corner.”")

attach(L, {
    "prereq": [
        N("In this problem we find a right angle.", "A square corner is a right angle.", ["Put the checker on.", "It fits: yes."], "Frame: “This is a right angle.”",
          "Use the checker.", "Saying no. Response: “Does it fit?”", tools=[AN(90)]),
        N("In this problem we compare 2 numbers.", "8 is greater than 5: 8 > 5.", ["Which is greater? 8.", "The open side faces 8."], "Frame: “8 is greater than 5.”",
          "Use a number line.", "Writing <. Response: “The open side faces the greater number.”", tools=[{"k": "compare"}]),
        N("In this problem we find the greater number.", "4 tens is greater than 3 tens: 43.", ["Compare the tens.", "Circle 43."], "Frame: “43 is greater than 34.”",
          "Build both with tens and ones.", "Circling 34. Response: “Look at the tens.”", stuck="Gate: if right angles are not secure, go back to the last step.",
          tools=[{"k": "hundred"}]),
    ],
    "ido": [
        N("In this problem we name an acute angle.", "The angle fits inside the checker, so it is smaller than a right angle: acute.",
          ["Put the checker's corner on the dot.", "Line up 1 side.", "The other side is inside: smaller.", "Circle acute."],
          "Frame: “This angle is smaller than a right angle, so it is acute.”", "Hold a checker on the page.", "Circling obtuse. Response: “Is it inside or outside the checker?”",
          say="“Is it smaller or greater than a right angle?”", tools=[AN(45)]),
        N("In this problem we name an obtuse angle.", "The angle opens wider than the checker: greater than a right angle, so obtuse.",
          ["Put the checker on.", "The other side is outside: greater.", "Circle obtuse."], "Frame: “This angle is greater than a right angle, so it is obtuse.”",
          "Open 2 rulers wide.", "Circling acute. Response: “Is there space outside the checker?”", tools=[AN(140)]),
        N("In this problem we compare long and short lines.", "Both angles have the same turn; longer lines do not make a bigger angle.",
          ["Put the checker on A.", "Put the checker on B.", "The same turn: the same angle."], "Frame: “The angles are the same because the turn is the same.”",
          "Lay a short ruler pair on top of a long pair.", "Choosing A. Response: “Look at the turn at the corner, not the lines.”",
          say="“Do longer lines make a bigger angle?”", tools=[AN(60)]),
    ],
    "wedo": [
        N("In this problem we circle all the acute angles.", "A and C fit inside the checker; B and D are wider.", ["Check each angle.", "Circle each one that is smaller."],
          "Frame: “A and C are acute.”", "Use the checker on each.", "Circling D. Response: “Is D inside the checker?”", tools=[AN(30), AN(100)]),
        N("In this problem we order angles.", "B is acute, C is a right angle, A is obtuse: B, C, A.", ["Name each angle.", "Acute first, then right, then obtuse.", "Write B, C, A."],
          "Frame: “The smallest is ___. The greatest is ___.”", "Use the checker on each.", "Ordering by line length. Response: “Check the turn.”", tools=[AN(40), AN(110)]),
        N("In this problem we look at clock hands.", "At 2 o’clock the hands are closer than a right angle: acute.", ["Put the checker on the hands.", "Smaller: acute."],
          "Frame: “The angle is acute.”", "Use a geared clock.", "Saying obtuse. Response: “Hold the checker on the hands.”", tools=[CL("2:00")]),
    ],
    "youdo": [
        N("In this problem we name an angle.", "★ Smaller than a right angle: acute.", ["Use the checker.", "Circle acute or obtuse."], "Frame: “This angle is acute.”",
          "Use the checker.", "Circling obtuse. Response: “Inside or outside the checker?”", tell="“Use your checker.”", tools=[AN(70)]),
        N("In this problem we name an angle.", "★ Wider than a right angle: obtuse.", ["Use the checker.", "Circle."], "Frame: “This angle is obtuse.”",
          "Use the checker.", "Circling acute. Response: “Is it wider?”", tell="“Wider than the checker is obtuse.”", tools=[AN(150)]),
        N("In this problem we circle all the obtuse angles.", "★ A and C are wider than a right angle.", ["Check each angle.", "Circle the wide ones."], "Frame: “A and C are obtuse.”",
          "Use the checker.", "Circling only C. Response: “Check A too.”", tell="“There can be more than 1 answer.”", tools=[AN(100), AN(145)]),
        N("In this problem we compare 2 angles.", "★★ A is acute, B is obtuse: A < B.", ["Name A: acute.", "Name B: obtuse.", "Acute is smaller: A < B."], "Frame: “Angle A is less than angle B.”",
          "Use the checker on both.", "Writing >. Response: “Which angle is smaller?”", tell="“The open side faces the greater angle.”", tools=[AN(50), AN(120)]),
        N("In this problem we look at clock hands.", "★★ At 4 o’clock the hands are wider than a right angle: obtuse.", ["Put the checker on the hands.", "Wider: obtuse."],
          "Frame: “The angle is obtuse.”", "Use a geared clock.", "Saying acute. Response: “Is it wider than the checker?”", tell="“Hold the checker on the hands.”", tools=[CL("4:00")]),
        N("In this problem we check 3 sentences.", "★★ Acute is smaller; line length does not change the angle; obtuse is greater.", ["Read one sentence.", "Think of the checker.", "Circle True or False."],
          "Teach True = right, False = not right.", "Show each with 2 rulers.", "Calling sentence 2 true. Response: “Same turn, longer lines: same angle?”",
          tell="“Think about the turn.”", tools=[AN(60)]),
        N("In this problem we draw 2 angles.", "★★★ Any angle smaller than a right angle; any angle wider than a right angle, less than a half turn.",
          ["Draw 2 lines that meet, close together: acute.", "Draw 2 lines that meet, wide open: obtuse.", "Check with the checker."],
          "Frame: “My acute angle is smaller than a right angle.”", "Draw along the checker first, then move 1 line.", "Drawing a straight line for obtuse. Response: “Less than a half turn.”",
          tell="“Check each angle with your checker.”", reveals="Draws angles of each type. Skip if overloaded.", tools=[AN(45), AN(130)]),
        N("In this problem we order 4 angles.", "★★★ B (smallest acute), D (acute), A (right), C (obtuse).", ["Find the acute angles: B and D.", "Which acute is smaller? B.", "Then the right angle A.", "Then obtuse C."],
          "Frame: “The smallest is ___. The greatest is ___.”", "Open 2 rulers to match each one.", "Putting D before B. Response: “Which acute angle is narrower?”",
          tell="“Find acute, right and obtuse first.”", reveals="Orders angles. Skip if overloaded.", tools=[AN(30), AN(160)]),
    ],
    "exit": [
        N("In this problem we name the clock angle.", "Acute.", ["Use the checker."], "Read the question aloud.", "Read aloud.",
          "Saying obtuse. Note it; reteach with the checker.", reveals="Classifies against a right angle."),
        N("In this problem we compare acute and obtuse.", "A < B.", ["Acute is smaller."], "Read the question aloud.", "Read aloud.",
          "Writing >. Note it for tomorrow.", reveals="Compares angle sizes."),
    ],
})
big_boxes(L)
finish(L)
