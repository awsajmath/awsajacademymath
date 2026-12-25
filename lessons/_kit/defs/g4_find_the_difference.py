"""Grade 4 · Find the difference (negative numbers).
Sources: WRM Y5 Summer Block 4 (Negative numbers) Step 5 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). The difference is how far apart 2 numbers are: count the
JUMPS (not the numbers) on a number line through zero. Faster: jump to 0, then jump from 0, and add the 2 jumps
(3 and −2: 3 + 2 = 5). Contexts: temperatures and floors below ground. Pictures are our own: number lines through zero
with labeled jumps, thermometers. Test formats practised: multiple choice, True / False with "Explain", multi-step
problems with their own working grid. Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, nline, aline

M = "−"
NL = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b}, **k)
L55 = lambda **k: aline(-5, 5, 1, **k)


def J(a, b, **k):
    """number line tool with the 2 jumps through zero."""
    return NL(min(a, b) - 1, max(a, b) + 1, jumps=[[a, 0, str(abs(a))], [0, b, str(abs(b))]], **k)


WARM4 = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    Wm(wq("Write the bigger fraction: 3/8 or 5/8.") + fr("{B}"), "5/8", "Which is bigger: 3/8 or 5/8?", "Fractions", "last month"),
    Wm(wq("Round 486 to the nearest 10.") + fr("{B}"), "490", "Round 486 to the nearest 10.", "Rounding", "last term"),
    Wm(wq("A square has sides of 7 cm. Find the perimeter.") + fr("Perimeter = {B} cm"), "28 cm", "A square has sides of 7 cm. Find the perimeter.",
       "Perimeter", "last term"),
]

L = dict(
    id="G4_Find_the_difference", warm_h=30, check_h=46,
    tools=["numberline", "grid", "column", "multchart"],
    grade="Grade 4",
    title="Find the difference",
    ican="I can find the difference between a positive and a negative number.",
    ccss="6.NS.C.7",
    wrm="WRM Year 5 · Summer Block 4 · Step 5",
    prereq=[
        dict(q=wq("Write the missing number.", nline(-5, 0, 1, boxes=(-3,), fs=34, w=420)), a="−3", slide="−5, −4, ___, −2, −1, 0"),
        dict(q=wq("Count the jumps from 2 to 6.", nline(0, 8, 1, jumps=(2, 1, 4), fs=34, w=420)) + fr("{B} jumps"), a="4", slide="How many jumps from 2 to 6?"),
        calc("3 + 4 =", "7", "Add", "check"),
    ],
    intro=dict(
        vocab=[("difference", "how far apart 2 numbers are"), ("negative number", "a number less than 0, like −2"), ("jump", "a step along the number line")],
        svg=L55(arcs=[(-2, 0, "2"), (0, 3, "3")]),
        rule="Jump to 0. Then jump from 0 to the other number. Add the 2 jumps.",
        stem="From ___ to 0 is ___. From 0 to ___ is ___. The difference is ___.",
    ),
    ido=[
        dict(wide=True, prompt=f"Find the difference between 3 and {M}2. Count the jumps.", svg=L55(jumps=(-2, 1, 5)), work=fr("{B} jumps"), a="5",
             notes="Count the jumps, not the numbers: 5 jumps from −2 to 3. The difference is 5."),
        dict(wide=True, prompt=f"Find the difference between 9 and {M}8. Jump to 0.", svg=aline(-10, 10, 1, label_every=2, arcs=[(-8, 0, "8"), (0, 9, "9")]),
             work=fr("8 + 9 = {B}"), a="17", notes="From −8 to 0 is 8. From 0 to 9 is 9. 8 + 9 = 17."),
        dict(wide=True, prompt=f"London is 8 °C. Moscow is {M}7 °C. How much warmer is London?",
             svg=aline(-10, 10, 1, label_every=2, letters=[(-7, "Moscow"), (8, "London")]),
             work=fr("{B} °C warmer"), a="15 °C (7 to 0, then 8 more: 7 + 8 = 15)",
             notes="Moscow to 0 is 7 degrees. 0 to London is 8 degrees. 7 + 8 = 15."),
    ],
    wedo=[
        dict(wide=True, prompt=f"Find the difference between {M}1 and 2.", svg=L55(), work=fr("The difference is {B}."), a="3"),
        dict(wide=True, prompt=f"Find the difference between {M}5 and 7. Jump to 0.", svg=aline(-8, 8, 1, label_every=2, arcs=[(-5, 0, None), (0, 7, None)]),
             work=fr("5 + 7 = {B}"), a="12"),
        dict(wide=True, prompt=f"Khadija says: “The difference between {M}3 and 1 is 5.” Circle True or False. Explain.", svg=L55(), work=TF,
             a="False. Khadija counted the numbers, not the jumps. There are 4 jumps, so the difference is 4."),
        dict(prompt=f"What is the difference between {M}11 and {M}7? Circle.", work=mc(["4", "18", f"{M}4", "7"]), a="a) 4"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt=f"Find the difference between 2 and {M}3.", svg=L55(), work=fr("The difference is {B}."), a="5"),
        dict(stars=1, wide=True, prompt=f"Find the difference between {M}2 and 5.", svg=aline(-6, 6, 1), work=fr("The difference is {B}."), a="7"),
        dict(stars=1, wide=True, prompt=f"Find the difference between 3 and {M}3.", svg=L55(), work=fr("The difference is {B}."), a="6"),
        dict(stars=2, wide=True, prompt=f"Find the difference between 8 and {M}4. Jump to 0.", svg=aline(-10, 10, 1, label_every=2, arcs=[(-4, 0, None), (0, 8, None)]),
             work=fr("4 + 8 = {B}"), a="12"),
        dict(stars=2, prompt=f"The parking lot is on floor {M}3. The flat is on floor 18. How many floors up is it?", work=fr("{B} floors up"),
             a="21 floors (3 up to floor 0, then 18 more)", multistep=True),
        dict(stars=2, prompt="Which pair has a difference of 10? Circle.", work=mc([f"{M}4 and 6", f"{M}4 and 10", "4 and 6", f"{M}5 and 4"]), a=f"a) {M}4 and 6"),
        dict(stars=3, prompt=f"Find the difference between {M}32 and 65.", work=fr("32 + 65 = {B}"), a="97", multistep=True),
        dict(stars=3, prompt=f"Jassim counts back from 54 to {M}47 in 1s. Explain a faster way. Find the difference.", work=fr("54 + 47 = {B}"),
             a="Jump to 0 and from 0: 54 + 47 = 101", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt=f"Find the difference between 5 and {M}4. Jump to 0.", svg=L55(arcs=[(-4, 0, ""), (0, 5, "")]), work=fr("{B} + {B} = {B}"),
             a="4 + 5 = 9"),
        dict(wide=True, prompt=f"Find the difference between {M}11 and {M}7.", svg=aline(-12, -6, 1), work=fr("The difference is {B}."), a="4"),
    ],
)
L["student_intro"] = "In this lesson we will find the difference between 2 numbers. One number can be less than 0."

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 4 · Step 5 · Find the difference"
L["guide_url"] = "https://drive.google.com/file/d/1YfQd0AOvhJhz9AoDx4gLx1D2mtZ-78o4/view"
L["guide"] = guide(
    one="The difference is how far apart 2 numbers are; through zero we jump to 0 and from 0, then add: “From −2 to 0 is 2. From 0 to 3 is 3. The difference is 5.”",
    dnm="Count the jumps, not the numbers (counting the numbers gives 1 too many). The difference is always positive.",
    model="A number line through zero with 2 colored jumps: one to 0, one from 0. Thermometers for temperature.",
    avoid="Counting every 1 for big numbers (−47 and 54). Writing a negative difference.",
    strands=["multiplication facts (fluency)", "fractions (last month)", "rounding (last term)", "perimeter (last term)"],
    checks=["−3 on a number line.", "4 jumps from 2 to 6.", "3 + 4 = 7."],
    gate="if students count the numbers instead of the jumps (5 for 2 to 6), stop: jump a finger and count each jump, starting at 0 jumps.",
    vocab=[("difference", "how far apart 2 numbers are"), ("negative number", "a number less than 0, like −2"), ("jump", "a step along the number line")],
    words=["“How many jumps from ___ to ___?”", "“How far is ___ from 0?”", "“Does it matter if we count forward or backward?”",
           "“Jump to 0, then from 0. Add the jumps.”"],
    routine="Find both numbers on the line. Jump to 0 and write the size. Jump from 0 and write the size. Add. Say the stem.",
    route=["Count 1s jumps through 0: 3 and −2.", "Count jumps, not numbers.", "Jump to 0 and from 0: 2 + 3.", "Larger numbers: 9 and −8 = 8 + 9.",
           "Contexts: temperature, floors.", "Both negative: −11 and −7, count the jumps (4)."],
    ido_watch=["<b>Says 6 for 3 and −2:</b> “Count the jumps, not the numbers.”", "<b>Subtracts 9 − 8 = 1:</b> “Is −8 on the same side of 0? Jump to 0 first.”"],
    talk="Partner A jumps to 0 and says the size. Partner B jumps from 0 and says the size. Together: add and say the stem.",
    wedo_watch=["<b>Agrees with Khadija:</b> “Count the jumps with your finger.”", "<b>Picks 18 for −11 and −7:</b> “Both are below 0. Do we cross 0?”"],
    stuck="Use a number line strip from −10 to 10. Put a counter on each number and jump between them, counting jumps.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Number lines from −10 to 10 on the tables.",
    skip="Protect: count jumps through 0, then jump to 0 and add. Leave −32 and 65 (★★★ 7) and Jassim's way (★★★ 8) until 1-digit numbers are secure.",
    exits=["5 and −4: 4 + 5 = 9.", "−11 and −7: 4."],
    show="Show 8 and −5 on a line. “How far to 0? How far from 0? What is the difference?” 8 + 5 = 13.",
    stems="“From ___ to 0 is ___.” “From 0 to ___ is ___.” “The difference is ___.”",
    support="Number lines from −10 to 10 and −20 to 20, a thermometer, counters.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, fraction strips for box 2, a number line for box 3 and squared paper for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: difference, negative number and jump.",
                      point="The difference is the distance between 2 numbers. −2 is 2 jumps from 0, and 3 is 3 jumps from 0, so they are 2 + 3 = 5 apart.",
                      ell="Act it out: 0 is a line on the floor. Step back 2, then forward 3. Echo: “The difference is 5.”",
                      student="“From −2 to 0 is 2. From 0 to 3 is 3. The difference is 5.” Choral, partner, alone.",
                      tier2="Number line strip and a counter. Jump and count each jump.",
                      watch="Students who count the numbers (6). Response: “Count the jumps between them.”")

attach(L, {
    "prereq": [
        N("In this problem we find a missing number.", "Left of 0 the numbers get smaller: −1, −2, −3.", ["Start at 0.", "Count back: −1, −2, −3.", "Write −3."],
          "Frame: “The missing number is −3.”", "Count back from 0 with a finger.", "Writing 3. Response: “Is it left of 0? Then it is negative.”", tools=[NL(-5, 5)]),
        N("In this problem we count jumps.", "From 2 to 6 there are 4 jumps. We count jumps, not numbers.", ["Finger on 2.", "Jump and count: 1, 2, 3, 4.", "Write 4."],
          "Frame: “There are 4 jumps.”", "Jump a counter along.", "Writing 5 (counted 2, 3, 4, 5, 6). Response: “Count the jumps.”", tools=[NL(0, 10, jumps=[[2, 6, "?"]])]),
        N("In this problem we add.", "3 + 4 = 7. We add 2 jumps later.", ["Start at 3.", "Count on 4."], "Frame: “3 + 4 = 7.”", "Fingers.",
          "Writing 34. Response: “Add the 2 numbers.”"),
    ],
    "ido": [
        N("In this problem we count jumps through 0.", "From −2 to 3: −1, 0, 1, 2, 3 is 5 jumps. The difference is 5.",
          ["Find −2 and 3.", "Jump from −2 to 3.", "Count the hops: 5."], "Frame: “There are 5 jumps from −2 to 3.”",
          "Jump a counter along a number line.", "Writing 6 (counted numbers). Response: “Count the jumps, not the numbers.”",
          say="“How many jumps from −2 to 3?”", tools=[NL(-5, 5, jumps=[[-2, 3, "5"]])]),
        N("In this problem we jump to 0.", "−8 is 8 from 0. 9 is 9 from 0. 8 + 9 = 17.", ["Jump from −8 to 0: 8.", "Jump from 0 to 9: 9.", "8 + 9 = 17."],
          "Frame: “From −8 to 0 is 8.”", "Color the 2 jumps in different colors.", "Writing 1 (9 − 8). Response: “Do the numbers sit on the same side of 0?”",
          tools=[J(-8, 9)]),
        N("In this problem we compare temperatures.", "−7 °C to 0 °C is 7 degrees. 0 °C to 8 °C is 8 degrees. 7 + 8 = 15 degrees warmer.",
          ["Moscow to 0: 7.", "0 to London: 8.", "7 + 8 = 15."], "Frame: “London is 15 °C warmer.”", "A thermometer is a number line standing up.",
          "Writing 1 (8 − 7). Response: “Is −7 above or below 0?”", tools=[J(-7, 8)]),
    ],
    "wedo": [
        N("In this problem we count jumps.", "From −1 to 2: 0, 1, 2. That is 3 jumps.", ["Find −1 and 2.", "Jump and count.", "Write 3."], "Frame: “The difference is 3.”",
          "Jump a counter.", "Writing 4. Response: “Count the jumps, not the numbers.”", tools=[NL(-5, 5)]),
        N("In this problem we jump to 0.", "−5 to 0 is 5. 0 to 7 is 7. 5 + 7 = 12.", ["Write 5 on the first jump.", "Write 7 on the second.", "5 + 7 = 12."],
          "Frame: “From −5 to 0 is 5.”", "Color each jump.", "Writing 2 (7 − 5). Response: “We cross 0. Add the jumps.”", tools=[J(-5, 7)]),
        N("In this problem we check Khadija.", "Khadija counted −3, −2, −1, 0, 1: 5 numbers. The jumps are 4. The difference is 4.",
          ["Jump from −3 to 1.", "Count the hops: 4.", "Circle False."], "Frame: “Khadija counted the numbers, not the jumps.”",
          "Jump a counter and count only the jumps.", "Circling True. Response: “Count the jumps with your finger.”", tools=[NL(-5, 5, jumps=[[-3, 1, "?"]])]),
        N("In this problem we choose the difference.", "−11 and −7 are both below 0. From −11 to −7 is 4 jumps: a) 4. A difference is never negative.",
          ["Find −11 and −7.", "Count the jumps: 4.", "Circle a)."], "Frame: “The difference is 4.”", "Number line from −12 to 0.",
          "Circling 18 (11 + 7). Response: “Do we cross 0? Both are below 0.”", tools=[NL(-12, -6, jumps=[[-11, -7, "?"]])]),
    ],
    "youdo": [
        N("In this problem we count jumps.", "From −3 to 2 is 5 jumps.", ["Find both numbers.", "Jump and count."], "Frame: “The difference is 5.”",
          "Jump a counter.", "Writing 6. Response: “Count the jumps.”", tell="“Count the jumps, not the numbers.”", tools=[NL(-5, 5)]),
        N("In this problem we count jumps.", "From −2 to 0 is 2. From 0 to 5 is 5. 2 + 5 = 7.", ["Jump to 0: 2.", "Jump from 0: 5.", "Add: 7."],
          "Frame: “The difference is 7.”", "Jump a counter.", "Writing 3 (5 − 2). Response: “We cross 0. Add.”", tell="“Jump to 0 first.”", tools=[J(-2, 5)]),
        N("In this problem we count jumps.", "3 is 3 from 0 and −3 is 3 from 0: 3 + 3 = 6.", ["Jump to 0: 3.", "Jump from 0: 3.", "Add: 6."],
          "Frame: “The difference is 6.”", "Fold the line at 0: both are 3 away.", "Writing 0. Response: “Are they the same number? How far apart?”",
          tell="“How far is each number from 0?”", tools=[J(-3, 3)]),
        N("In this problem we jump to 0.", "−4 to 0 is 4. 0 to 8 is 8. 4 + 8 = 12.", ["Write 4 on the first jump.", "Write 8 on the second.", "Add: 12."],
          "Frame: “From −4 to 0 is 4.”", "Color each jump.", "Writing 4 (8 − 4). Response: “Add the 2 jumps.”", tell="“Write each jump, then add.”",
          tools=[J(-4, 8)]),
        N("In this problem we count floors.", "Floor −3 up to floor 0 is 3 floors. Then 18 more floors. 3 + 18 = 21.",
          ["Draw a line: −3, 0, 18.", "−3 to 0: 3 floors.", "3 + 18 = 21."], "Frame: “21 floors up.”", "Draw an up-down number line on the grid.",
          "Writing 15 (18 − 3). Response: “Floor −3 is below 0. Go up to 0 first.”", tell="“Draw a number line on the grid.”", tools=[J(-3, 18)]),
        N("In this problem we find a pair.", "−4 to 0 is 4, 0 to 6 is 6: 4 + 6 = 10. The others are 14, 2 and 9.",
          ["Find each difference.", "Which is 10?", "Circle a)."], "Frame: “−4 and 6 have a difference of 10.”", "Number line from −10 to 10.",
          "Circling c) (4 + 6). Response: “4 and 6 are both above 0. How far apart?”", tell="“Check every pair.”", tools=[J(-4, 6)]),
        N("In this problem we find a big difference.", "−32 to 0 is 32. 0 to 65 is 65. 32 + 65 = 97.", ["Jump to 0: 32.", "Jump from 0: 65.", "32 + 65 = 97."],
          "Frame: “32 + 65 = 97.”", "Draw 2 jumps on the grid. Add in columns.", "Writing 33 (65 − 32). Response: “We cross 0. Add.”",
          tell="“Do not count in 1s. Jump to 0.”", reveals="Uses jump to 0 with large numbers.", tools=[{"k": "column", "op": "+", "a": 32, "b": 65}]),
        N("In this problem we explain a faster way.", "Counting back 101 times is slow. Jump from 54 to 0 (54) and 0 to −47 (47): 54 + 47 = 101.",
          ["Jump to 0: 54.", "Jump from 0: 47.", "54 + 47 = 101."], "Frame: “Jassim can jump to 0 and add.”", "Draw the 2 jumps on the grid.",
          "Writing 7 (54 − 47). Response: “Is −47 above or below 0?”", tell="“Jump to 0, then add.”", reveals="Chooses the efficient method.",
          tools=[{"k": "column", "op": "+", "a": 54, "b": 47}]),
    ],
    "exit": [
        N("In this problem we jump to 0.", "4 + 5 = 9.", ["Jump to 0.", "Jump from 0. Add."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 1. Note it.", reveals="Jump to 0 and add."),
        N("In this problem we count jumps below 0.", "From −11 to −7 is 4.", ["Count the jumps."], "Read the question aloud.", "Read aloud.",
          "Writing 18. Note it.", reveals="Same sign: count the jumps."),
    ],
})


# ---------- QA qw5 b03 (27 Nov): tools on every problem, Visual / concrete support card, warm-up notes + tools (Tim, 25 Nov 1-3)
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def DIFF(a, b):
    """support card: walk a floor number line through 0, then 2 jumps."""
    lo, hi = min(a, b), max(a, b)
    if lo < 0 < hi:
        return SP([f"Make a floor number line with 0 in the middle.", f"Stand on {lo}. Step to 0: {-lo} steps.", f"Step on to {hi}: {hi} steps. Add: {hi - lo}."],
                  [f"Draw 2 jumps: {lo} to 0 and 0 to {hi}.", f"Write {-lo} and {hi} on the jumps. Add: {hi - lo}."],
                  "“The difference is how many steps apart. Jump to 0, then from 0.”", [J(lo, hi)])
    return SP([f"Stand on {lo} on a floor number line.", f"Step to {hi}, counting each step: {hi - lo}."],
              [f"Draw the jumps from {lo} to {hi}. Count the jumps, not the numbers."], "“Both are on the same side of 0: we do not cross 0.”", [NL(lo - 1, hi + 1, jumps=[[lo, hi, str(hi - lo)]])])


ADD_T = {("prereq", 2): [NL(0, 10, jumps=[[3, 7, "+ 4"]])], ("exit", 0): [J(-4, 5)], ("exit", 1): [NL(-12, -6, jumps=[[-11, -7, "?"]])]}
SUPP = {
    "prereq": [SP(["Walk back from 0 on a floor number line: −1, −2, −3."], ["Label the empty mark: 3 left of 0 is −3."], "“Left of 0, the numbers are negative.”", [NL(-5, 5)]),
               SP(["Jump a counter from 2 to 6. Say a number only when you land."], ["Draw the 4 jumps as arcs. Count the arcs."], "“Count the jumps, not the numbers.”", [NL(0, 10, jumps=[[2, 3, ""], [3, 4, ""], [4, 5, ""], [5, 6, ""]])]),
               SP(["Make 3 counters and 4 counters. Count all: 7."], ["Number line: start at 3, jump 4."], "“3 and 4 more is 7.”", [NL(0, 10, jumps=[[3, 7, "+ 4"]])])],
    "ido": [DIFF(-2, 3), DIFF(-8, 9),
            SP(["Use a thermometer strip: put a peg at −7 and one at 8.", "Count the degrees up to 0: 7. Then up to 8: 8."], ["Draw the thermometer. Mark 2 jumps: 7 and 8.", "7 + 8 = 15."], "“A thermometer is a number line standing up.”", [J(-7, 8)])],
    "wedo": [DIFF(-1, 2), DIFF(-5, 7), DIFF(-3, 1), DIFF(-11, -7)],
    "youdo": [DIFF(-3, 2), DIFF(-2, 5), DIFF(-3, 3), DIFF(-4, 8),
              SP(["Draw floors on a tall strip: −3 at the bottom, 0, then up to 18.", "Count floors up to 0: 3. Then up to 18: 18."], ["Vertical number line with 2 jumps: 3 and 18.", "3 + 18 = 21."], "“Go up to floor 0 first, then on up.”", [J(-3, 18)]),
              SP(["Stand on −4 on a floor line. Walk to 6: 10 steps.", "Try the other pairs the same way."], ["Draw the jumps for each pair: 10, 14, 2, 9."], "“Only −4 and 6 are 10 steps apart.”", [J(-4, 6), J(-4, 10)]),
              SP(["Use a long strip: mark −32, 0 and 65.", "Jump to 0: 32. Jump from 0: 65."], ["Draw 2 jumps, 32 and 65. Add in columns: 97."], "“Big numbers: jump to 0 and add. No counting in 1s.”", [J(-32, 65), {"k": "column", "op": "+", "a": 32, "b": 65}]),
              SP(["Mark 54, 0 and −47 on a strip.", "One jump of 54 and one of 47."], ["Draw the 2 jumps. 54 + 47 = 101."], "“2 jumps are faster than 101 small steps.”", [J(-47, 54), {"k": "column", "op": "+", "a": 54, "b": 47}])],
    "exit": [DIFF(-4, 5), DIFF(-11, -7)],
}
for sec, cards in SUPP.items():
    assert len(cards) == len(L[sec])
    for i, (p, c) in enumerate(zip(L[sec], cards)):
        kw = dict(p["guide"].kw); kw["support"] = c
        if (sec, i) in ADD_T and not kw.get("tools"): kw["tools"] = ADD_T[(sec, i)]
        p["guide"] = gd(**kw)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 by 6.", steps=["Think 10 × 6 = 60.", "Take away 1 six: 54."], point="9 × 6 is 1 six less than 10 × 6.",
       ell="Frame: “9 groups of 6 is ___.”", tier2="Multiplication chart, column 6.", watch="Writing 56. Response: “60 take away 6.”",
       tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
       support=SP(["Make 9 rows of 6 counters.", "Add 1 row: 60. Take it away: 54."], ["Draw a 10 by 6 array. Cross out 1 row."], "“9 sixes is 10 sixes take away 6.”", [{"k": "array", "rows": 9, "cols": 6}])),
    gd(intro="In this box we compare 3/8 and 5/8.", steps=["Both are eighths: same size parts.", "5 parts is more than 3 parts.", "Write 5/8."], point="With the same denominator the parts are the same size, so more parts is bigger.",
       ell="Frame: “___ is bigger because ___.”", tier2="Fraction strips: eighths.", watch="Writing 3/8. Response: “Shade both. Which shows more?”",
       tools=[{"k": "fractionlines", "dens": [8], "marks": ["3/8", "5/8"]}],
       support=SP(["Take 3 eighth strips and 5 eighth strips.", "Line them up: 5 eighths is longer."], ["Draw 2 bars in eighths. Shade 3 and 5."], "“Same size parts: 5 parts is more than 3.”", [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionbar", "den": 8, "shaded": 5}])),
    gd(intro="In this box we round 486 to the nearest 10.", steps=["486 is between 480 and 490.", "Halfway is 485.", "486 is past halfway: 490."], point="Round to the ten that is closer on the number line.",
       ell="Frame: “486 is closer to ___.”", tier2="Number line 480 to 490.", watch="Writing 480 or 500. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 480, "to": 490, "step": 1, "labels": [480, 485, 490], "marks": [486]}],
       support=SP(["Build 486: 4 hundreds, 8 tens, 6 ones.", "6 ones is more than half a ten."], ["Draw 480 to 490. Mark 485 and 486."], "“Past halfway, so it rounds up to 490.”", [{"k": "numberline", "from": 480, "to": 490, "step": 1, "labels": "all", "marks": [486]}])),
    gd(intro="In this box we find the perimeter of a square with 7 cm sides.", steps=["A square has 4 equal sides.", "7 + 7 + 7 + 7 = 28 cm."], point="Perimeter adds all 4 sides; a square's sides are equal, so 4 × 7.",
       ell="Frame: “The perimeter is ___ cm.”", tier2="Draw it on squared paper.", watch="Writing 49 (area) or 14. Response: “Go all the way around.”",
       tools=[{"k": "grid", "cols": 7, "rows": 7}],
       support=SP(["Lay 4 strips of 7 cm in a square.", "Count 7 four times: 28."], ["Draw the square. Label all 4 sides 7 cm."], "“4 sides of 7 is 28.”", [{"k": "grid", "cols": 7, "rows": 7}, {"k": "equalgroups", "groups": 4, "each": 7, "total": 28}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g


# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Differences across zero with negative numbers are Grade 6-7 (6.NS.C.7, 7.NS.A.1)."
