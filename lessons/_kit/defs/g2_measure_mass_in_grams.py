"""Grade 2 · Measure mass in grams.
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 2 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Mass is how heavy something is; we measure it in grams (g).
A dial scale is a number line bent into a circle: find the start and the end, count the intervals, work out what 1
interval is worth (50 ÷ 5 = 10), then count on to the arrow; halfway between 600 g and 700 g is 650 g. Balance scales:
level means equal, so total the weights. Kilograms wait for the next step. Pictures are our own: dial scales with an
object on the pan, a level balance with weights. CCSS test items (3.MD.A.2): a one-step mass word problem in grams
(164 g − 96 g) and a best-estimate multiple choice. Test formats: multiple choice, column subtraction, True / False
with "Explain", a 2-step word problem with its own working grid. Year build yb68."""
from defs._yb68_m import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, nline, jugw, dscale,
                          wbal, col_sum, W)

DIAL = lambda v, mx=1000, st=100: {"k": "scale", "mode": "dial", "value": v, "max": mx, "step": st, "minor": 2, "unit": "g"}
NL = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all"}
BARP = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "g"}

D1000 = dict(maxv=1000, major=100, minor=50, r=150, fs=28)
D1000b = dict(maxv=1000, major=100, minor=100, r=150, fs=28)
D500 = dict(maxv=500, major=50, minor=10, r=150, fs=28)

WARM4 = [
    calc("5 × 4 =", "20", "Multiplication facts", "fluency"),
    Wm(wq("Read the pitcher.", jugw(300, maxv=500, n=5, labels="all", h=300, w=150, fs=34)) + fr("{B} mL"), "300 mL", "Read the pitcher. How many milliliters?", "Capacity", "last week"),
    calc("30 ÷ 5 =", "6", "Divide by 5", "last month"),
    calc("52 + 40 =", "92", "Add tens", "last term"),
]

L = dict(
    id="G2_Measure_mass_in_grams", warm_h=30, check_h=46,
    tools=["scale", "numberline", "barmodel", "column"],
    grade="Grade 2",
    title="Measure mass in grams",
    ican="I can read a scale and measure mass in grams.",
    ccss="3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 2",
    prereq=[
        dict(q=wq("Write the number at the arrow.", nline(0, 100, 10, label_list=[0, 100], arrows=[(60, "")], w=560, fs=30)) + fr("{B}"),
             a="60", slide="The line goes from 0 to 100 in 10s. What number is at the arrow?"),
        dict(q=wq("Count on in 50s.") + fr("100, 150, 200, {B}, {B}"), a="250, 300", slide="100, 150, 200, ___, ___"),
        calc("50 ÷ 5 =", "10", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is"), ("gram", "a unit of mass: g"), ("interval", "1 gap between 2 marks on a scale")],
        svg=dscale("melon", 300, **D1000b),
        rule="Find the start and the end. Count the intervals. Find what 1 interval is worth. Then count on to the arrow.",
        stem="There are ___ intervals. The scale counts up in ___s. The mass is ___ g.",
    ),
    ido=[
        dict(prompt="What is the mass of the melon?", svg=dscale("melon", 300, **D1000b), work=fr("{B} g"), a="300 g",
             notes="The scale goes from 0 g to 1,000 g in 100s. Count 100, 200, 300. The arrow is on 300: 300 g."),
        dict(prompt="What is the mass of the apples?", svg=dscale("apple", 650, **D1000), work=fr("{B} g"), a="650 g",
             notes="The arrow is halfway between 600 and 700. Halfway is 650: 650 g."),
        dict(prompt="What is the mass of the box? Find 1 interval first.", svg=dscale("parcel", 30, **D500),
             work=frs("50 ÷ 5 = {B} g", "The mass is {B} g"), a="10 g; 30 g",
             notes="From 0 to 50 there are 5 intervals. 50 ÷ 5 = 10, so it counts in 10s: 10, 20, 30. 30 g."),
    ],
    wedo=[
        dict(prompt="What is the mass of the rice?", svg=dscale("rice", 800, **D1000), work=fr("{B} g"), a="800 g"),
        dict(prompt="What is the mass of the book?", svg=dscale("book", 170, **D500), work=fr("{B} g"), a="170 g"),
        dict(prompt="The apples have a mass of 650&nbsp;g. Draw an arrow on the scale.", svg=W(dscale("apples", None, **D1000)),
             a="An arrow halfway between 600 g and 700 g"),
        dict(prompt="The scales balance. What is the mass of the apple?", svg=wbal(["apple"], ["100 g", "50 g", "50 g", "50 g"]),
             work=fr("{B} g"), a="250 g (100 + 50 + 50 + 50)"),
    ],
    youdo=[
        dict(stars=1, prompt="What is the mass of the can?", svg=dscale("can", 200, **D1000b), work=fr("{B} g"), a="200 g"),
        dict(stars=1, prompt="What is the mass of the bag?", svg=dscale("bag", 450, **D1000), work=fr("{B} g"), a="450 g"),
        dict(stars=1, wide=True, prompt="What is the mass of the eraser? Find 1 interval first.", svg=dscale("eraser", 60, **D500),
             work=frs("1 interval = {B} g", "The mass is {B} g"), a="10 g; 60 g"),
        dict(stars=2, prompt="What is the best estimate for the mass of an apple? Circle it.", work=mc(["2 g", "200 g", "2,000 g"]),
             a="b) 200 g"),
        dict(stars=2, prompt="Noor has 164&nbsp;g of dates. She eats 96&nbsp;g. How many grams are left?", svg=col_sum(164, 96, "−"),
             work=fr("{B} g"), a="68 g"),
        dict(stars=2, prompt="Talal says: “The mass is 700&nbsp;g.” Circle True or False. Explain.", svg=dscale("melon", 650, **D1000),
             work=TF + fr("{B} g"), a="False. The arrow is halfway between 600 g and 700 g: 650 g."),
        dict(stars=3, prompt="3 equal boxes balance 100&nbsp;g and 50&nbsp;g. Find the mass of 1 box.", svg=wbal(["box", "box", "box"], ["100 g", "50 g"]),
             work=frs("100 + 50 = {B} g", "{B} ÷ 3 = {B} g"), a="150 g; 150 ÷ 3 = 50 g", multistep=True),
        dict(stars=3, prompt="Sara has 250&nbsp;g of rice. She buys 140&nbsp;g more. Then she uses 90&nbsp;g. How much rice is left?",
             work=frs("250 + 140 = {B} g", "{B} − 90 = {B} g"), a="390 g; 390 − 90 = 300 g", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 1 interval. Then find the mass.", svg=dscale("eraser", 40, **D500),
             work=frs("1 interval = {B} g", "The mass is {B} g"), a="10 g; 40 g"),
        dict(wide=True, prompt="The arrow is halfway between 600&nbsp;g and 700&nbsp;g. Find the mass.", svg=dscale(None, 650, **D1000), work=fr("{B} g"), a="650 g"),
    ],
)
L["student_intro"] = "In this lesson we will read scales. We measure mass in grams."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a real measuring pitcher for box 2, counters for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 2 · Measure mass in grams"
L["guide_url"] = "https://drive.google.com/file/d/1i5E6JyXVtK1G_1kEsOGREe8_4ZALPBX7/view"
L["guide"] = guide(
    one="Mass is how heavy something is, measured in grams (g); we read a dial by working out 1 interval first: “There are ___ intervals. The scale counts up in ___s. The mass is ___ g.”",
    dnm="find what 1 interval is worth before reading: (end − start) ÷ number of intervals. Not every mark is 100 g. Count the gaps, not the lines.",
    model="A dial scale “unrolled” into a straight number line; then a level balance with weights.",
    avoid="Kilograms and 1 kg = 1,000 g (next step); adding and subtracting masses as the main focus.",
    strands=["multiplication facts (fluency)", "capacity (last week)", "divide 2-digit numbers (last month)", "add 3-digit numbers (last term)"],
    checks=["The arrow is at 60.", "100, 150, 200, 250, 300.", "50 ÷ 5 = 10."],
    gate="if students cannot find what 1 interval is worth on a straight number line, stay there first. A dial is a number line bent into a circle.",
    vocab=[("mass", "how heavy something is"), ("gram", "a unit of mass: g"), ("interval", "1 gap between 2 marks on a scale")],
    words=["“What are the start and the end of the scale?”", "“How many intervals? What is 1 interval worth?”",
           "“Let's draw the dial as a straight number line.”", "“Count on from the number. Where does the arrow point?”"],
    routine="Point to the start and the end, count the gaps, find 1 interval, count on to the arrow, say the mass with g.",
    route=["Mass in grams: which is heavier?", "Dial in 100s: count 100, 200, 300.", "Halfway between 600 and 700: 650.",
           "A dial in 10s: 50 ÷ 5 = 10.", "Count on from a number: 150, 160, 170.", "Last: a level balance, total the weights."],
    ido_watch=["<b>Every mark is 100 g:</b> “Find the start and the end. How many gaps?”", "<b>Reads 700 for halfway:</b> “Halfway between 600 and 700 is …?”"],
    talk="Partner A points to the start, the end and the arrow. Partner B says the stem: “The scale counts up in ___s. The mass is ___ g.”",
    wedo_watch=["<b>Draws the arrow on 600 or 700:</b> “Halfway: between the 2 numbers.”", "<b>Counts only 100 g:</b> “Level means equal. Add every weight.”"],
    stuck="Give the interval value (“each gap is 10 g”), let them count on, then ask them to explain.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. 2-step problems have a grid to work on.",
    skip="Protect: find 1 interval, read a 100s dial, read a 10s dial. Leave the balance sharing (★★★ 7) until dials are secure.",
    exits=["10 g; 40 g.", "650 g."],
    show="Show grapes on a dial with the arrow halfway between 600 g and 700 g. “Talal says 700 g. True or false? Prove it.”",
    stems="“There are ___ intervals.” “The scale counts up in ___s.” “The mass of the ___ is ___ g.” “The scales balance, so the masses are equal.”",
    support="A real kitchen scale, 100 g and 50 g weights, a straight number line to 1,000, base 10.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, gram and interval.",
                      point="Mass is how heavy something is. A dial scale is a number line in a circle: the arrow points to the mass. We find what 1 interval is worth, then count on.",
                      ell="Hold a melon and a pencil: “heavy”, “light”. Point to 1 gap on the dial: “interval”. Students echo.",
                      student="“The scale counts up in 100s. The mass is 300 g.” Choral, partner, alone.",
                      tier2="Put real objects on a kitchen scale. Trace the dial with a finger from 0.",
                      watch="Students who count the lines, not the gaps. Response: “Put your finger in each gap and count.”")

attach(L, {
    "prereq": [
        N("In this problem we read a number line.", "0 to 100 in 10 gaps: each gap is 10. The arrow is on the 6th mark: 60.",
          ["Each gap is 10.", "Count 10, 20 … 60."], "Frame: “The arrow is on ___.”", "Point to each mark and count in 10s.",
          "Writing 6. Response: “Each gap is worth 10.”", tools=[NL(100, 10)]),
        N("In this problem we count in 50s.", "Each step adds 50: 200, 250, 300.", ["Say the numbers.", "Add 50 each time."],
          "Frame: “___ and 50 more is ___.”", "Number line in 50s.", "Writing 210. Response: “Add 50, not 10.”"),
        N("In this problem we divide.", "Share 50 into 5 equal parts: 10 each. This is how we find 1 interval.", ["5 × 10 = 50.", "So 50 ÷ 5 = 10."],
          "Frame: “50 ÷ 5 = ___.”", "5 tens shared into 5 groups.", "Writing 5. Response: “How many in each group?”"),
    ],
    "ido": [
        N("In this problem we read a dial in 100s.", "The scale goes from 0 g to 1,000 g in 100s. The arrow is on 300: 300 g.",
          ["Point to 0. Point to 1,000.", "Count in 100s to the arrow.", "300 g."], "Frame: “The scale counts up in 100s. The mass is ___ g.”",
          "Draw the dial as a straight number line beside it.", "Writing 3. Response: “Each number is 100 g.”",
          say="“What are the start and the end of the scale?”", tools=[DIAL(300)]),
        N("In this problem we read halfway.", "The arrow is between 600 and 700, in the middle. Halfway is 650: 650 g.",
          ["Find the 2 numbers: 600 and 700.", "The arrow is in the middle.", "Halfway is 650 g."], "Frame: “It is halfway between ___ and ___.”",
          "Straight number line from 600 to 700 with the middle marked.", "Writing 700. Response: “Is it on 700 or before it?”", tools=[DIAL(650)]),
        N("In this problem we find 1 interval.", "0 to 50 has 5 gaps. 50 ÷ 5 = 10, so each gap is 10 g. Count 10, 20, 30: 30 g.",
          ["Start 0, end 50.", "5 gaps: 50 ÷ 5 = 10.", "Count in 10s: 30 g."], "Frame: “There are 5 intervals. The scale counts up in 10s.”",
          "Put a finger in each gap and count.", "Counting 6 lines. Response: “Count the gaps, not the lines.”", tools=[DIAL(30, 500, 50)]),
    ],
    "wedo": [
        N("In this problem we read a dial.", "Each number is 100 g. The arrow is on 800: 800 g.", ["Count in 100s.", "800 g."],
          "Frame: “The mass is ___ g.”", "Trace the dial from 0 with a finger.", "Writing 8. Response: “Each number is 100 g.”", tools=[DIAL(800)]),
        N("In this problem we count on in 10s.", "Each gap is 10 g. From 150, count 160, 170: 170 g.", ["Find 1 interval: 10 g.", "Start at 150.", "Count on: 160, 170."],
          "Frame: “I start at 150 and count on in 10s.”", "Unroll: a number line from 150 to 200 in 10s.", "Writing 152. Response: “Each gap is 10 g.”",
          tools=[DIAL(170, 500, 50)]),
        N("In this problem we draw an arrow.", "650 g is halfway between 600 g and 700 g. Draw the arrow in the middle.",
          ["Find 600 and 700.", "Find the middle.", "Draw the arrow to it."], "Frame: “650 is halfway between ___ and ___.”",
          "Point to 600, point to 700, then the middle.", "Drawing it on 600. Response: “650 is more than 600.”", tools=[DIAL(650)]),
        N("In this problem we read a balance.", "Level means equal. The weights are 100 + 50 + 50 + 50 = 250 g, so the apple is 250 g.",
          ["Level: the same mass.", "Add the weights.", "250 g."], "Frame: “The scales balance, so the masses are equal.”",
          "Real balance with weights.", "Writing 100. Response: “Add every weight.”"),
    ],
    "youdo": [
        N("In this problem we read a dial in 100s.", "The arrow is on 200: 200 g.", ["Count in 100s.", "200 g."], "Frame: “The mass is ___ g.”",
          "Trace from 0 with a finger.", "Writing 2. Response: “Each number is 100 g.”", tell="“Start at 0. Count in 100s.”", tools=[DIAL(200)]),
        N("In this problem we read halfway.", "The arrow is halfway between 400 and 500: 450 g.", ["Find the 2 numbers.", "Halfway is 450 g."],
          "Frame: “It is halfway between ___ and ___.”", "Straight number line from 400 to 500.", "Writing 500. Response: “Halfway, not on 500.”",
          tell="“Look for halfway.”", tools=[DIAL(450)]),
        N("In this problem we find 1 interval.", "0 to 50 has 5 gaps: 50 ÷ 5 = 10. Count 10, 20 … 60: 60 g.", ["50 ÷ 5 = 10.", "Count in 10s to the arrow.", "60 g."],
          "Frame: “The scale counts up in 10s.”", "Finger in each gap.", "Writing 12 (counting gaps). Response: “Each gap is 10 g.”",
          tell="“Find 1 interval first.”", tools=[DIAL(60, 500, 50)]),
        N("In this problem we estimate.", "An apple is light, but not as light as a paper clip (1 g). 200 g is the best estimate.",
          ["Think: a paper clip is about 1 g.", "An apple is much heavier.", "Circle b)."], "Frame: “An apple is about ___ g.”",
          "Hold an apple and a 100 g weight.", "Circling 2 g. Response: “2 g is like 2 paper clips.”", tell="“Think of a real apple.”"),
        N("In this problem we subtract mass.", "She eats some, so subtract: 164 − 96 = 68 g. Exchange 1 ten and 1 hundred.",
          ["Ones: 4 − 6: exchange 1 ten.", "Tens: 5 − 9: exchange 1 hundred.", "68 g."], "Frame: “___ g are left.”",
          "Base 10 on a place value mat.", "Writing 132 (smaller from larger). Response: “Can we take 6 from 4? Exchange.”",
          tell="“Start with the ones. Exchange if you need to.”", tools=[{"k": "column", "op": "−", "a": 164, "b": 96}]),
        N("In this problem we check Talal.", "The arrow is halfway between 600 and 700, not on 700. The mass is 650 g.",
          ["Find the 2 numbers.", "Halfway: 650 g.", "Circle False."], "Frame: “Talal is wrong. The mass is ___ g.”",
          "Straight number line from 600 to 700.", "Circling True. Response: “Is the arrow on 700?”", tell="“Look where the arrow is.”",
          tools=[DIAL(650)]),
        N("In this problem we share on a balance.", "The 3 boxes balance 150 g. Equal boxes: 150 ÷ 3 = 50 g each.",
          ["Add the weights: 150 g.", "Share by 3: 50 g."], "Frame: “3 boxes are 150 g, so 1 box is ___ g.”",
          "Share 15 tens into 3 groups: 5 tens each.", "Writing 150. Response: “That is 3 boxes. Find 1.”",
          tell="“Find the total first. Then share.”", tools=[BARP(150, [50, 50, 50])]),
        N("In this problem we do 2 steps.", "She buys more: 250 + 140 = 390 g. She uses some: 390 − 90 = 300 g.",
          ["Step 1: 250 + 140 = 390.", "Step 2: 390 − 90 = 300."], "Frame: “First ___. Then ___.”",
          "Bar model: 250 and 140 make the whole; then take 90.", "Answering 390. Response: “Then she uses 90 g.”",
          tell="“Do 1 step at a time.”", tools=[BARP(390, [90, "?"])], reveals="Solves a 2-step mass problem."),
    ],
    "exit": [
        N("In this problem we find 1 interval.", "50 ÷ 5 = 10 g. Count 10, 20, 30, 40: 40 g.", ["50 ÷ 5 = 10.", "40 g."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 4 or 200. Note it.", reveals="Interval value and count on."),
        N("In this problem we read halfway.", "Halfway between 600 and 700 is 650 g.", ["650 g."], "Read the question aloud.",
          "Read aloud.", "Writing 700. Note it.", reveals="Reads between marks."),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL as NLn, PW, EQ, ARR, COL, BUN, DIAL as DL, JUG, SHARE, MCH


def _d100(v, what):
    return S([f"Put the {what} (or a bag of {v} g) on a kitchen scale.", "Read the start and the end: 0 g and 1,000 g.", f"Count in 100s to the arrow: {v} g."],
             ["Unroll the dial: draw a line from 0 to 1,000 in 100s.", f"Mark the arrow at {v}."], "“The scale counts in 100s. Count to the arrow.”",
             [DL(v), NLn(0, 1000, 100, marks=[v])])


def _half(v, what):
    lo = v - 50
    return S([f"Put the {what} on a kitchen scale.", f"The arrow is between {lo} and {lo + 100}.", f"Half way between is {v}."],
             [f"Draw a line from {lo} to {lo + 100}. Fold it in half.", f"The middle is {v}."], f"“Half way between {lo} and {lo + 100} is {v}.”",
             [DL(v), NLn(lo, lo + 100, 10, marks=[v])])


def _d50(v, what):
    return S(["Look at 0 to 50 on the scale. Count the gaps: 5.", "50 ÷ 5 = 10: each gap is 10 g.", f"Count in 10s to the arrow: {v} g."],
             ["Draw a line from 0 to 50 with 5 gaps.", f"Jump in 10s: 10, 20 ... {v}."], "“Count the gaps, not the lines. Each gap is 10 g.”",
             [DL(v, 500, 50, minor=5), NLn(0, 100, 10, marks=[v])])


sup(L, {
    "prereq": [
        S(["Put a counter on 0 on a number line in 10s.", "Jump in 10s to the arrow: 10, 20 ... 60."], ["Draw the line. Write the missing 10s under the marks."],
          "“Each jump is 10. Count the jumps.”", [NLn(0, 100, 10, marks=[60])]),
        S(["Lay out QR 50 notes (or bags of 50 g) one at a time.", "Count on: 100, 150, 200, 250, 300."], ["Draw jumps of 50 on a number line from 100."],
          "“Each jump is 50.”", [NLn(0, 300, 50, marks=[250, 300])]),
        S(["Share 50 cubes into 5 equal piles.", "Count one pile: 10."], ["Draw a bar of 50. Split it into 5 equal parts of 10."],
          "“50 shared into 5 groups is 10 each.”", [SHARE(50, 5, 10), EQ(5, 10)]),
    ],
    "ido": [_d100(300, "melon"), _half(650, "apples"), _d50(30, "box")],
    "wedo": [
        _d100(800, "rice"), S(["Look at 100 to 150 on the scale: 5 gaps of 10 g.", "Count from 150 in 10s: 160, 170."],
                              ["Draw a line from 150 to 200 with 5 gaps.", "Mark 170."], "“Each gap is 10 g. Count on from 150.”",
                              [DL(170, 500, 50, minor=5), NLn(150, 200, 10, marks=[170])]),
        S(["Find 600 and 700 on the scale.", "Put a finger half way between them: 650."], ["Draw a line from 600 to 700. Fold it in half. Mark 650."],
          "“650 is half way between 600 and 700.”", [DL(650), NLn(600, 700, 10, marks=[650])]),
        S(["Put an apple on one side of a balance.", "Add weights on the other side: 100 g, 50 g, 50 g, 50 g. It balances.", "Add the weights: 250 g."],
          ["Draw the weights as bars end to end: 100, 50, 50, 50.", "The whole bar is 250."], "“The scale balances, so the apple has the same mass as the weights.”",
          [PW(250, [100, 50, 50, 50], "g"), NLn(0, 300, 50, marks=[100, 150, 200, 250])]),
    ],
    "youdo": [
        _d100(200, "can"), _half(450, "bag"), _d50(60, "eraser"),
        S(["Hold a real apple. Hold a 2 g paper clip and a 1 kg bag of rice.", "The apple is much heavier than a clip, much lighter than the bag."],
          ["Draw 3 bars: 2 g (tiny), 200 g, 2,000 g (very long). Circle 200 g."], "“An apple is about as heavy as 200 paper clips.”", [DL(200)]),
        S(["Build 164 with base 10.", "Take away 96: exchange a ten, then a hundred.", "68 is left."], ["Draw a bar of 164. Cut off 96. The rest is ?"],
          "“Not enough ones or tens: exchange.”", [COL("-", 164, 96), PW(164, [96, "?"], "g", answer=68)]),
        _half(650, "melon"),
        S(["Put 3 equal boxes on one side, 100 g and 50 g on the other.", "The weights make 150 g. Share 150 g into 3 equal parts: 50 g."],
          ["Draw a bar of 150 g. Split it into 3 equal parts.", "Each part is 50."], "“3 equal boxes share 150 g.”", [SHARE(150, 3, 50, "g"), PW(150, [50, 50, 50], "g")]),
        S(["Pour 250 g of rice. Add 140 g: 390 g.", "Scoop out 90 g. 300 g is left."], ["Draw a bar of 250 and 140: 390.", "Cut off 90: 300 is left."],
          "“First add. Then take away.”", [PW(390, [250, 140], "g"), PW(390, [90, "?"], "g", answer=300)]),
    ],
    "exit": [
        _d50(40, "eraser"),
        S(["Find 600 and 700 on a kitchen scale.", "Put a finger half way between: 650."], ["Draw a line from 600 to 700. Fold it in half. Mark 650."],
          "“Half way between 600 and 700 is 650.”", [DL(650), NLn(600, 700, 10, marks=[650])]),
    ],
})

warm(L, [
    Wn("In this box we find 5 × 4.", ["4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
       "5 × 4 is 4 equal groups of 5, so we count in 5s.", "Frame: “4 groups of 5 is ___.”", "Hold up 4 hands. Count the fingers in 5s.",
       "Writing 9 (5 + 4). Response: “× means groups. Count in 5s 4 times.”", [EQ(4, 5), MCH(5, 4)],
       S(["Make 4 groups of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 rows of 5 dots. Write 5, 10, 15, 20."], "“4 fives is 20.”", [ARR(4, 5)])),
    Wn("In this box we read the pitcher.", ["Find the marks: 100, 200, 300.", "Look at the top of the water.", "It is at 300: 300 mL."],
       "Read the number at the top of the water.", "Frame: “There is ___ mL in the pitcher.”", "Pour water into a real pitcher to the 300 mL mark.",
       "Reading the bottom of the pitcher. Response: “Look at the top of the water.”", [JUG(300)],
       S(["Pour water to 300 mL in a measuring pitcher.", "Put your finger on the top of the water. Read the mark."], ["Draw the pitcher. Shade the water to 300."],
         "“Read the top of the water.”", [JUG(300)])),
    Wn("In this box we find 30 ÷ 5.", ["Share 30 into 5 equal groups.", "Or count in 5s to 30: 6 fives.", "Write 6."],
       "30 ÷ 5 asks: how many 5s make 30?", "Frame: “There are ___ fives in 30.”", "Give 30 counters. Make groups of 5.",
       "Writing 25 (30 − 5). Response: “÷ means share or group. How many groups of 5?”", [EQ(6, 5, 30), NLn(0, 30, 5, marks=[30])],
       S(["Put 30 counters in groups of 5.", "Count the groups: 6."], ["Jump in 5s on a number line to 30.", "Count the jumps: 6."],
         "“6 jumps of 5 make 30.”", [EQ(6, 5, 30), NLn(0, 30, 5, jumps=[[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"], [20, 25, "5"], [25, 30, "5"]])])),
    Wn("In this box we add 4 tens to 52.", ["52 is 5 tens and 2 ones.", "Add 4 tens: 9 tens.", "The ones stay 2: 92."],
       "Adding tens changes only the tens digit.", "Frame: “5 tens and 4 tens is 9 tens.”", "Build 52 with base 10. Add 4 rods.",
       "Writing 56 (added 4 ones). Response: “40 is 4 tens. Add 4 rods.”", [BUN(52), {"k": "hundred", "shade": [52, 62, 72, 82, 92]}],
       S(["Build 52 with 5 rods and 2 cubes.", "Add 4 rods. Count in 10s from 52: 62, 72, 82, 92."], ["Find 52 on a 100 square. Jump down 4 rows: 92."],
         "“Only the tens change.”", [BUN(92), {"k": "hundred", "shade": [52, 62, 72, 82, 92]}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Mass in grams is Grade 3 (3.MD.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': '?', 'answer': 20}),
        dict(mode='hold_up', card='number', prompt='Show how many milliliters with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 mL (number cards, arrow cards or base ten): 300 mL', tool={'k': 'jug', 'value': 300, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 5 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 + 40 with your number cards.', choices=[91, 92, 93], answer=92, correct_when='Shows 92 (the number cards): 92', tool={'k': 'bundles', 'tens': 5, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[50, 60, 70], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [249, 250, 251], 'answer': 250, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [299, 300, 301], 'answer': 300, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 250, 300', tool={'k': 'numberline', 'from': 0, 'to': 300, 'step': 50, 'labels': 'all', 'marks': [250, 300]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 50 ÷ 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'barmodel', 'mode': 'share', 'total': 50, 'groups': 5, 'each': 10}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 g (number cards, arrow cards or base ten): 300 g', tool={'k': 'scale', 'mode': 'dial', 'value': 300, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[640, 650, 660], answer=650, correct_when='Shows 650 g (number cards, arrow cards or base ten): 650 g', tool={'k': 'scale', 'mode': 'dial', 'value': 650, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='fingers', prompt='Read the scale and show each answer, one at a time.', steps=[{'prompt': 'How many grams is 1 interval?', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'What is the mass of the box?', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 10 g; 30 g', tool={'k': 'scale', 'mode': 'dial', 'value': 30, 'max': 500, 'step': 50, 'minor': 2, 'unit': 'g'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[700, 800, 900], answer=800, correct_when='Shows 800 g (number cards, arrow cards or base ten): 800 g', tool={'k': 'scale', 'mode': 'dial', 'value': 800, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[160, 170, 180], answer=170, correct_when='Shows 170 g (number cards, arrow cards or base ten): 170 g', tool={'k': 'scale', 'mode': 'dial', 'value': 170, 'max': 500, 'step': 50, 'minor': 2, 'unit': 'g'}),
        dict(mode='build', prompt='Use the tool to make an arrow on the scale.', correct_when='Builds it: An arrow halfway between 600 g and 700 g', tool={'k': 'scale', 'mode': 'dial', 'value': 650, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 g (number cards, arrow cards or base ten): 250 g (100 + 50 + 50 + 50)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 250, 'parts': [100, 50, 50, 50], 'unit': 'g'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[100, 200, 300], answer=200, correct_when='Shows 200 g (number cards, arrow cards or base ten): 200 g', tool={'k': 'scale', 'mode': 'dial', 'value': 200, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[440, 450, 460], answer=450, correct_when='Shows 450 g (number cards, arrow cards or base ten): 450 g', tool={'k': 'scale', 'mode': 'dial', 'value': 450, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='fingers', prompt='Read the scale on your page and show each answer, one at a time.', steps=[{'prompt': 'How many grams is 1 interval?', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'What is the mass of the eraser?', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 10 g; 60 g', tool={'k': 'scale', 'mode': 'dial', 'value': 60, 'max': 500, 'step': 50, 'minor': 2, 'unit': 'g'}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['2 g', '200 g', '2,000 g'], answer='200 g', correct_when='Points to or taps 200 g: b) 200 g', tool={'k': 'scale', 'mode': 'dial', 'value': 200, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show how many grams with your number cards.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 g (the number cards): 68 g'),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The arrow is halfway between 600 g and 700 g: 650 g.', tool={'k': 'scale', 'mode': 'dial', 'value': 650, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='3 equal boxes balance 100 g and 50 g: show each answer, one at a time.', steps=[{'prompt': '100 g + 50 g = ___ g', 'choices': [140, 150, 160], 'answer': 150, 'card': 'number'}, {'prompt': '1 box is ___ g.', 'choices': [40, 50, 60], 'answer': 50, 'card': 'number'}], correct_when='Shows 150, then 50: 150 g; 150 ÷ 3 = 50 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 150, 'parts': [50, 50, 50], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 250 + 140 with your number cards.', choices=[380, 390, 400], answer=390, correct_when='Shows 390 (number cards, arrow cards or base ten): 390 g; 390 − 90 = 300 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 390, 'parts': [90, '?'], 'unit': 'g'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Read the scale and show each answer, one at a time.', steps=[{'prompt': 'How many grams is 1 interval?', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'What is the mass of the eraser?', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 10 g; 40 g', tool={'k': 'scale', 'mode': 'dial', 'value': 40, 'max': 500, 'step': 50, 'minor': 5, 'unit': 'g'}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[640, 650, 660], answer=650, correct_when='Points to or taps 650: 650 g', tool={'k': 'scale', 'mode': 'dial', 'value': 650, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 50, 160, which=[('ido', 2)])
