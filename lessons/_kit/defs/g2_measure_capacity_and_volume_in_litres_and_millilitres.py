"""Grade 2 · Measure capacity and volume in litres and millilitres.
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 8 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A pitcher scale is a number line: 1 L = 1,000 mL; count the intervals, divide
1,000 mL to find each one (100, 200 or 250 mL), then read the level, saying "___ L and ___ mL" above 1 liter (no
decimals, no changing to mL only); read halfway between marks; shade a pitcher to an amount. Lesson text uses US spelling
(liter, milliliter); the title keeps the site's spelling. Simplified for Grade 2 (SPED / ELL). Support lesson: the site
lists no CCSS code; we label it 2.MD.B.6 (read a number-line scale) with 3.MD.A.2 (liters) as the next step. Test
formats practised: True / False, "Explain why", read and shade a scale. Pictures are our own measuring pitchers. Year build yb47."""
import svg
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, nc,
                        jug, L_lab, labeled, trk, clock)

JG = lambda v, m=1000, st=100: {"k": "jug", "value": v, "max": m, "step": st, "minor": 2, "unit": "ml"}
CV = {"k": "convert", "pair": "l-ml", "rows": [1, 2]}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s}


def J(v, n=10, maxv=1000, labels=None, **k):
    """a pitcher in mL / L with the scale labeled in L and mL."""
    return jug(v, maxv=maxv, n=n, labels=labels, lab=L_lab, **k)


WARM4 = [
    calc("3 × 10 =", "30", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(9, 20, r=96), "{B} p.m."), "9:20", "What time does the clock show? It is night.", "Time", "last week"),
    dict(q='<p class="big">64 + 29</p>', a="93", slide="64 + 29 = ___ (column method)", strand="Add 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Complete.", None, "1 kg = {B} g"), "1,000", "1 kg = ___ g", "Mass", "last month"),
]

L = dict(
    id="G2_Measure_capacity_and_volume_in_litres_and_millilitres", warm_h=30, check_h=46,
    tools=["jug", "convert", "numberline", "grid"],
    grade="Grade 2",
    title="Measure capacity and volume in liters and milliliters",
    slug="g2-measure-capacity-and-volume-in-litres-and-millilitres",  # old title "Measure capacity and volume in litres and millilitres" (UK spelling): the slug keeps the live URL
    ican="I can read the volume in a pitcher in liters and milliliters.",
    ccss="2.MD.B.6, 3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 8",
    prereq=[
        dict(q=wq("Write the milliliters in 1 liter.", None, "{B} mL"), a="1,000", slide="1 liter = ___ milliliters"),
        calc("1,000 ÷ 5 =", "200", "Divide", "check"),
        dict(q=wq("Count in 250s.", trk([250, 500, 750, None], cell=88, h=60, fs=28)), a="1,000", slide="250, 500, 750, ___"),
    ],
    intro=dict(
        vocab=[("liter", "a unit of liquid volume (L): 1 L = 1,000 mL"), ("milliliter", "a small unit of liquid volume (mL)"),
               ("interval", "the gap between 2 marks")],
        svg=J(700, labels=[5, 10]),
        rule="1 L = 1,000 mL. Count the intervals. 1,000 mL ÷ the intervals = 1 interval. Then read the level.",
        stem="There are ___ intervals. Each interval is ___ mL. The volume is ___ L and ___ mL.",
    ),
    ido=[
        dict(prompt="Find the volume.", svg=J(800, n=5), work=fr("Each interval is {B} mL.") + fr("The volume is {B} mL."), a="200 mL; 800 mL",
             notes="5 intervals share 1,000 mL: 200 mL each. The water is at the 4th mark: 200, 400, 600, 800 mL."),
        dict(prompt="Write the volume.", svg=J(750, n=4), work=fr("{B} mL"), a="750 mL",
             notes="4 intervals: 1,000 ÷ 4 = 250 mL each. The water is at the 3rd mark: 250, 500, 750 mL."),
        dict(prompt="Write the volume.", svg=J(1400, maxv=2000, n=10, labels=[5, 10]), work=fr("{B} L {B} mL"), a="1 L 400 mL",
             notes="Each liter has 5 intervals: 200 mL each. The water is 2 marks past 1 L: 1 L and 400 mL."),
    ],
    wedo=[
        dict(prompt="Write the volume.", svg=J(400), work=fr("{B} mL"), a="400 mL"),
        dict(prompt="Write the volume.", svg=J(1600, maxv=2000, n=10, labels=[5, 10]), work=fr("{B} L {B} mL"), a="1 L 600 mL"),
        dict(prompt="Shade the pitcher to show 600 mL.", svg=J(None, n=5, labels="all", write=True), work="", a="Shade up to the 600 mL mark (the 3rd mark)."),
        dict(prompt="Dhiyab says: “300 mL is more than 3 L.” Circle True or False.", svg=None, work=TF + fr("3 L = {B} mL"), a="False; 3,000"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Write the volume.", svg=J(300), work=fr("{B} mL"), a="300 mL"),
        dict(wide=True, stars=1, prompt="Write the volume.", svg=J(600, n=5), work=fr("{B} mL"), a="600 mL"),
        dict(wide=True, stars=1, prompt="Find what each interval is worth.", svg=J(None, n=4), work=fr("1,000 mL ÷ 4 = {B} mL"), a="250 mL"),
        dict(wide=True, stars=2, prompt="Write the volume.", svg=J(500, n=4), work=fr("{B} mL"), a="500 mL"),
        dict(wide=True, stars=2, prompt="Write the volume.", svg=J(1800, maxv=2000, n=10, labels=[5, 10]), work=fr("{B} L {B} mL"), a="1 L 800 mL"),
        dict(wide=True, stars=2, prompt="Shade the pitcher to show 750 mL.", svg=J(None, n=4, labels="all", write=True), work="", a="Shade up to the 3rd mark (750 mL)."),
        dict(wide=True, stars=3, prompt="The water is halfway between 2 marks. Write the volume.", svg=J(300, n=5, labels="all"), work=fr("{B} mL"),
             a="300 mL (halfway between 200 and 400)"),
        dict(wide=True, stars=3, prompt="Circle the pitcher with more water. Explain.", svg=nc(labeled([J(700, h=220), J(1200, maxv=2000, n=10, labels=[5, 10], h=220)], gap=20)),
             work=fr("A: {B} mL. B: {B} L {B} mL.") + choices(["A", "B"]), a="700 mL; 1 L 200 mL; B"),
    ],
    exit=[
        dict(wide=True, prompt="Find the volume.", svg=J(750, n=4), work=fr("Each interval is {B} mL.") + fr("The volume is {B} mL."), a="250 mL; 750 mL"),
        dict(wide=True, prompt="Write the volume.", svg=J(1200, maxv=2000, n=10, labels=[5, 10]), work=fr("{B} L {B} mL"), a="1 L 200 mL"),
    ],
)
L["student_intro"] = "In this lesson we will read pitchers in liters and milliliters. We find what 1 interval is worth."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and a kg and g chart for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 8 · Measure capacity and volume in liters and milliliters"
L["guide_url"] = "https://drive.google.com/file/d/1vQ7IUscq3DFVmijBTyEawa6-HjwT-Z44/view"
L["guide"] = guide(
    one="A pitcher scale is a number line: 1 L = 1,000 mL, so we find what 1 interval is worth, then read the level: “There are ___ intervals; each is ___ mL; the volume is ___ L and ___ mL.”",
    dnm="count the intervals (gaps), not the lines, and divide 1,000 mL: not every scale goes up in 100 mL. Above 1 liter say “1 L and 300 mL”, not 1,300 mL or 1.3 L.",
    model="A pitcher scale turned on its side as a number line, next to the pitcher.",
    avoid="Decimals (1.3 L); changing to mL only (1,300 mL); counting the lines instead of the gaps.",
    strands=["multiply (fluency)", "time (last week)", "add 2-digit numbers (last term)", "mass (last month)"],
    checks=["1 L = 1,000 mL.", "1,000 ÷ 5 = 200.", "Counts in 250s to 1,000."],
    gate="if students cannot find the interval, practice 1,000 ÷ 10, ÷ 5, ÷ 4 on a 1,000 bar before any pitcher.",
    vocab=[("liter", "a unit of liquid volume (L): 1 L = 1,000 mL"), ("milliliter", "a small unit of liquid volume (mL)"),
           ("interval", "the gap between 2 marks")],
    words=["“How many intervals are there between 0 and 1 liter?”", "“What is 1,000 divided by the number of intervals?”",
           "“Read the level: how much water is in the pitcher?”"],
    routine="Count the gaps, divide 1,000, label each mark, read the level.",
    route=["Recall: 1,000 mL = 1 L.", "Count the intervals between 0 and 1 L.", "Each interval = 1,000 ÷ the intervals.",
           "Read levels below 1 L first.", "Above 1 L: say “1 L and ___ mL”.", "Then halfway marks and shading a pitcher."],
    ido_watch=["<b>Says every mark is 100 mL:</b> “Count the parts. 1,000 ÷ 5 is what?”",
               "<b>Writes 1,300 mL or 1.3 L:</b> “Say it: 1 L and 300 mL.”"],
    talk="Partner A counts the intervals, partner B says “each is ___ mL”. Together read the level.",
    wedo_watch=["<b>Shades to the 6th mark:</b> “Each mark is 200 mL. 200, 400, 600: the 3rd mark.”",
                "<b>Agrees with Dhiyab:</b> “3 L is 3,000 mL. Which is more?”"],
    stuck="Forced choice: “100 or 200 each?” then “How do you know?” Start with a 10-interval pitcher.",
    indep="Check every student's first ★ problem within 2 minutes. A measuring pitcher and water at a station. Read each question aloud.",
    skip="Protect: find the interval, read below 1 L, read “1 L and ___ mL”. Leave halfway marks and comparing pitchers until reading is secure.",
    exits=["250 mL and 750 mL: finds the interval and reads below 1 L.", "1 L and 200 mL: reads above 1 L without changing units."],
    show="Show a pitcher with 5 intervals and water at the 3rd mark. “What is each interval worth? What is the volume?” (200 mL each, 600 mL.)",
    stems="“There are ___ intervals.” “Each interval is ___ mL.” “The volume is ___ L and ___ mL.”",
    support="Measuring pitchers, water, 100 mL cups, a 1,000 bar, a pitcher scale strip.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: liter, milliliter, interval.",
                      point="1 liter is 1,000 mL, so the marks up to 1 L split 1,000 mL into equal intervals; each one is worth the same, so we can count up.",
                      ell="Pour 10 cups of 100 mL into a 1 L pitcher: “1 liter”. Point to a gap: “interval”. Students echo.",
                      student="“1 L is 1,000 mL.” Rehearse: choral, partner, on your own.",
                      tier2="Students pour ten 100 mL cups into a 1 L pitcher and count 100, 200 ... 1,000.",
                      watch="Students who say 300 mL is more than 3 L. Response: “3 L is 3,000 mL.”")

attach(L, {
    "prereq": [
        N("In this problem we use 1 L = 1,000 mL.", "Milli means a thousandth: 1,000 mL make 1 L.", ["Remember 1 L = 1,000 mL.", "Write 1,000."],
          "Frame: “1 L is 1,000 mL.”", "Pour ten 100 mL cups into a 1 L pitcher.", "Writing 100. Response: “Count the cups: 100, 200 ... 1,000.”", tools=[CV]),
        N("In this problem we divide 1,000 by 5.", "1,000 in 5 equal parts is 200 each.", ["Think 10 ÷ 5 = 2.", "So 1,000 ÷ 5 = 200.", "Write 200."],
          "Frame: “1,000 ÷ 5 = 200.”", "Use a 1,000 bar cut into 5.", "Writing 20. Response: “Hundreds: 2 hundreds.”", tools=[NL(0, 1000, 200)]),
        N("In this problem we count in 250s.", "750 and 250 more is 1,000.", ["Say 250, 500, 750.", "Add 250.", "Write 1,000."],
          "Frame: “After 750 comes 1,000.”", "Count on a number line in 250s.", "Writing 1,250 or 800. Response: “Each jump is 250.”", tools=[NL(0, 1000, 250)]),
    ],
    "ido": [
        N("In this problem we find 1 interval, then read.", "5 intervals share 1,000 mL: 200 mL each; the water is at the 4th mark: 800 mL.", ["Count the intervals: 5.", "1,000 ÷ 5 = 200.", "Count 200, 400, 600, 800."],
          "Frame: “There are 5 intervals. Each interval is 200 mL.”", "Turn the pitcher scale into a number line.", "Counting in 100s. Response: “How many gaps?”",
          say="“How many intervals are there between 0 and 1 liter?”", tools=[JG(800, 1000, 200)]),
        N("In this problem 1 L has 4 intervals.", "1,000 ÷ 4 = 250 mL each; the 3rd mark is 750 mL.", ["Count the intervals: 4.", "1,000 ÷ 4 = 250.", "Count 250, 500, 750."],
          "Frame: “Each interval is 250 mL.”", "Use a 1,000 bar in 4 parts.", "Writing 300. Response: “Count in 250s.”", tools=[JG(750, 1000, 250)]),
        N("In this problem the water is above 1 L.", "Each liter has 5 intervals of 200 mL; 2 marks past 1 L: 1 L and 400 mL.", ["Find 1 L.", "Each interval: 200 mL.", "Count on 200, 400."],
          "Frame: “The volume is 1 L and 400 mL.”", "Count on from 1 L with a finger.", "Writing 1,400 mL or 14. Response: “Say L and mL.”",
          student="“1 L and 400 mL.”", tools=[JG(1400, 2000, 200)]),
    ],
    "wedo": [
        N("In this problem 1 L has 10 intervals.", "1,000 ÷ 10 = 100 mL each; the 4th mark is 400 mL.", ["Count the intervals: 10.", "Each is 100 mL.", "Count to the level."],
          "Frame: “The volume is 400 mL.”", "Count the marks with a finger.", "Writing 4. Response: “Each interval is 100 mL.”", tools=[JG(400)]),
        N("In this problem we read above 1 L.", "Each liter has 5 intervals of 200 mL; 3 marks past 1 L: 1 L and 600 mL.", ["Find 1 L.", "Each interval: 200 mL.", "Count on 200, 400, 600."],
          "Frame: “The volume is 1 L and 600 mL.”", "Turn the scale into a number line.", "Writing 1 L 300 mL. Response: “Each interval is 200 mL.”", tools=[JG(1600, 2000, 200)]),
        N("In this problem we shade a pitcher.", "Each interval is 200 mL; 600 mL is the 3rd mark.", ["1,000 ÷ 5 = 200.", "Count 200, 400, 600.", "Shade up to that mark."],
          "Frame: “600 mL is 3 intervals.”", "Put a finger on each mark as you count.", "Shading to the 6th mark. Response: “Each mark is 200.”", tools=[JG(600, 1000, 200)]),
        N("In this problem we check Dhiyab's idea.", "3 L is 3,000 mL, which is much more than 300 mL.", ["Change 3 L to mL: 3,000.", "Compare 300 and 3,000.", "Circle False."],
          "Frame: “3 L is 3,000 mL, so it is more.”", "Show a 3 L bottle and a cup.", "Circling True. Response: “Which unit is bigger?”", tools=[CV]),
    ],
    "youdo": [
        N("In this problem 1 L has 10 intervals.", "Each interval is 100 mL; the 3rd mark is 300 mL.", ["Each interval: 100 mL.", "Count to the level.", "Write 300."],
          "Frame: “The volume is 300 mL.”", "Count the marks.", "Writing 3. Response: “Each interval is 100 mL.”", tell="“Find 1 interval first.”", tools=[JG(300)]),
        N("In this problem 1 L has 5 intervals.", "Each interval is 200 mL; 3 marks: 600 mL.", ["1,000 ÷ 5 = 200.", "Count 200, 400, 600.", "Write 600."],
          "Frame: “The volume is 600 mL.”", "Count in 200s.", "Writing 300. Response: “How many gaps?”", tell="“Count the gaps, not the lines.”", tools=[JG(600, 1000, 200)]),
        N("In this problem we find 1 interval.", "4 intervals share 1,000 mL: 250 mL each.", ["Count the intervals: 4.", "1,000 ÷ 4 = 250.", "Write 250."],
          "Frame: “Each interval is 250 mL.”", "Use a 1,000 bar in 4 parts.", "Writing 4 or 100. Response: “Share 1,000 into 4.”", tell="“Divide 1,000.”", tools=[JG(0, 1000, 250)]),
        N("In this problem the intervals are 250 mL.", "2 marks of 250: 500 mL.", ["Each interval: 250.", "Count 250, 500.", "Write 500."],
          "Frame: “The volume is 500 mL.”", "Count in 250s.", "Writing 200. Response: “Each interval is 250.”", tell="“Count in 250s.”", tools=[JG(500, 1000, 250)]),
        N("In this problem the water is above 1 L.", "4 marks of 200 mL past 1 L: 1 L and 800 mL.", ["Find 1 L.", "Count on in 200s.", "Write 1 L 800 mL."],
          "Frame: “The volume is 1 L and 800 mL.”", "Count on with a finger.", "Writing 1,800 mL. Response: “Say L and mL.”", tell="“Find 1 L, then count on.”", tools=[JG(1800, 2000, 200)]),
        N("In this problem we shade a pitcher.", "Each interval is 250 mL; 750 mL is the 3rd mark.", ["1,000 ÷ 4 = 250.", "Count 250, 500, 750.", "Shade to that mark."],
          "Frame: “750 mL is 3 intervals.”", "Finger on each mark.", "Shading to the top. Response: “Count in 250s.”", tell="“Shade from the bottom up.”", tools=[JG(750, 1000, 250)]),
        N("In this problem the level is between marks.", "Each interval is 200 mL; halfway between 200 and 400 is 300 mL.", ["Each interval: 200.", "The level is between 200 and 400.", "Halfway: 300."],
          "Frame: “Halfway between 200 and 400 is 300.”", "Use a number line 200 to 400.", "Writing 200 or 400. Response: “It is between them.”",
          tell="“Halfway is half of 1 interval.”", reveals="Reads between marks. Skip if overloaded.", tools=[JG(300, 1000, 200), NL(200, 400, 100)]),
        N("In this problem we compare 2 pitchers.", "A is 700 mL; B is 1 L and 200 mL, more than 1 L, so B has more.", ["Read A.", "Read B.", "B is more than 1 L."],
          "Frame: “B has more because it is more than 1 L.”", "Cover one pitcher at a time.", "Circling A (water looks higher). Response: “Read the numbers.”",
          tell="“Read the scale, not how high it looks.”", reveals="Compares volumes. Skip if overloaded.", tools=[JG(700), JG(1200, 2000, 200)]),
    ],
    "exit": [
        N("In this problem we find 1 interval, then read.", "1,000 ÷ 4 = 250; the 3rd mark is 750 mL.", ["Divide.", "Count."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 300. Note it.", reveals="Finds the interval and reads below 1 L."),
        N("In this problem the water is above 1 L.", "1 mark of 200 mL past 1 L: 1 L and 200 mL.", ["Find 1 L.", "Count on."], "Read the question aloud.",
          "Read aloud.", "Writing 1,200 mL or 1.2 L. Note it.", reveals="Reads above 1 L in L and mL."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; tools on every problem; warm-up wording
from defs._g2gap import S, close_gaps, CONV, NLJ, BUN, COL, CLK  # noqa: E402


def _jug(v, mx, step):
    return {"k": "jug", "value": v, "max": mx, "step": step, "minor": 2, "unit": "ml"}


def _read(v, mx, step, say=None):
    n = mx // step
    over = v > 1000
    first = f"Pour water into a real measuring pitcher up to {v} mL." if not over else "Fill a 1 L bottle. Pour more into a pitcher up to the mark."
    words = f"{v // 1000} L {v % 1000} mL" if over else f"{v} mL"
    return S([first, f"Count up the marks in {step}s to the water line."],
             [f"Draw the pitcher. Write {step}, {2 * step} ... by each mark.", f"Stop at the water: {words}."],
             say or f"“Each mark is {step} mL. Count up to the water.”", [_jug(v, mx, step)])


close_gaps(L, {
    "prereq": [
        S(["Pour a 1 L bottle into small 100 mL cups: 10 cups.", "10 × 100 mL = 1,000 mL."], ["Draw 1 L as 10 cups of 100 mL."], "“1 liter is 1,000 milliliters.”", [CONV("l-ml", [1, 2]), _jug(1000, 1000, 100)]),
        S(["Share 10 flats into 5 equal groups: 2 flats each."], ["Draw a 1,000 bar. Split it into 5 parts."], "“10 hundreds shared by 5 is 2 hundreds.”", [NLJ(0, 1000, 200, [[i * 200, i * 200 + 200, ""] for i in range(5)])]),
        S(["Pour 250 mL 4 times into a 1 L pitcher.", "It is full: 1,000 mL."], ["Draw a line in 250s. Jump 4 times."], "“4 groups of 250 make 1,000.”", [NLJ(0, 1000, 250, [[750, 1000, "+250"]]), _jug(1000, 1000, 250)]),
    ],
    "ido": [
        _read(800, 1000, 200, "“5 marks make 1,000, so each mark is 200 mL.”"),
        _read(750, 1000, 250),
        _read(1400, 2000, 200, "“Past 1,000 mL: 1 L and the rest.”"),
    ],
    "wedo": [
        _read(400, 1000, 100), _read(1600, 2000, 200, "“1,000 mL is 1 L. 600 mL more.”"),
        S(["Pour water into a pitcher up to 600 mL: count the marks in 200s.", "Stop at the 3rd mark."], ["Draw the pitcher. Write 200, 400, 600. Shade to 600."], "“Count up the marks to 600.”", [_jug(600, 1000, 200)]),
        S(["Pour 3 L bottles into a big bowl. Then pour a 300 mL cup.", "3 L is much more."], ["Draw 3 L as 3 bottles of 1,000 mL."], "“3 L is 3,000 mL.”", [CONV("l-ml", [1, 2, 3])]),
    ],
    "youdo": [
        _read(300, 1000, 100), _read(600, 1000, 200),
        S(["Pour 1 L into a pitcher with 4 equal parts. Each part is the same."], ["Draw the pitcher. Split 1,000 into 4 equal parts."], "“1,000 shared into 4 is 250.”", [_jug(0, 1000, 250), NLJ(0, 1000, 250, [[i * 250, i * 250 + 250, "+250"] for i in range(4)])]),
        _read(500, 1000, 250, "“2 marks of 250 is 500.”"),
        _read(1800, 2000, 200, "“1 L and 800 mL.”"),
        S(["Pour water into a pitcher: count the marks in 250s to 750."], ["Draw the pitcher. Write 250, 500, 750. Shade to 750."], "“3 marks of 250 is 750.”", [_jug(750, 1000, 250)]),
        S(["Pour water to half way between 200 and 400.", "Half way between is 300."], ["Draw a line 200 to 400. Mark the middle."], "“Half way between 200 and 400 is 300.”", [_jug(300, 1000, 200), NLJ(200, 400, 100, [[200, 300, "+100"]])]),
        S(["Fill pitcher A to 700 mL and pitcher B to 1 L 200 mL.", "Pour each into the same tall pitcher. Which is higher?"], ["Write both in mL: 700 and 1,200."], "“Change to the same unit, then compare.”", [_jug(700, 1000, 100), _jug(1200, 2000, 200)]),
    ],
    "exit": [_read(750, 1000, 250, "“4 marks make 1,000, so each is 250 mL.”"), _read(1200, 2000, 200, "“1 L and 200 mL.”")],
}, [
    dict(intro="In this box we find 3 × 10.", steps=["3 groups of 10.", "Count in 10s: 10, 20, 30."], point="3 tens is 30.",
         ell="Frame: “3 × 10 = ___.”", tier2="Use 3 rods.", watch="Writing 13. Response: “3 groups of 10. Count in 10s.”", tools=[BUN(30)],
         support=S(["Put out 3 rods. Count in 10s."], ["Draw 3 sticks of 10."], "“3 tens is 30.”", [BUN(30)])),
    dict(intro="In this box we read the time.", steps=["The short hand is past 9: the hour is 9.", "The long hand is on 4: 20 minutes.", "Write 9:20."], point="The short hand has not reached 10 yet, so the hour is 9.",
         ell="Frame: “It is ___ at night.”", tier2="Count in 5s around a clock.", watch="Writing 9:04. Response: “Count in 5s to the long hand: 5, 10, 15, 20.”", tools=[CLK("9:20")],
         support=S(["Set a clock to 9:00. Move the long hand to 4, counting in 5s: 20."], ["Draw the clock. Write the 5s by the numbers."], "“Long hand on 4: 20 minutes.”", [CLK("9:20")])),
    dict(intro="In this box we add 64 + 29.", steps=["Ones: 4 + 9 = 13. Exchange.", "Tens: 6 + 2 + 1 = 9.", "Write 93."], point="13 ones is 1 ten and 3 ones.",
         ell="Frame: “64 + 29 = ___.”", tier2="Build with base 10.", watch="Writing 83. Response: “Add the exchanged ten.”", tools=[COL("+", 64, 29)],
         support=S(["Build 64 and 29. Swap 10 cubes for a rod: 93."], ["Draw sticks and dots. Ring 10 dots."], "“10 ones make 1 ten.”", [BUN(93), COL("+", 64, 29)])),
    dict(intro="In this box we change 1 kg to grams.", steps=["1 kg is 1,000 g.", "Write 1,000."], point="Kilo means 1,000: 1 kg = 1,000 g.",
         ell="Frame: “1 kg = ___ g.”", tier2="Hold a 1 kg bag.", watch="Writing 100. Response: “1 kg is 10 groups of 100 g.”", tools=[CONV("kg-g", [1])],
         support=S(["Put ten 100 g weights on a scale: 1 kg."], ["Draw 10 blocks of 100 g. Count in 100s."], "“10 hundreds make 1,000.”", [CONV("kg-g", [1])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Liquid volume in liters and milliliters is Grade 3 (3.MD.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 10 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['9:15', '9:20', '9:25'], answer='9:20', correct_when='Points to or taps 9:20: 9:20', tool={'k': 'clock', 'time': '9:20'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 64 + 29 with your number cards.', choices=[92, 93, 94], answer=93, correct_when='Shows 93 (the number cards): 93'),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'l-ml', 'rows': [1, 2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 ÷ 5 with your number cards.', choices=[100, 200, 300], answer=200, correct_when='Shows 200 (number cards, arrow cards or base ten): 200', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 200}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 250}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}, {'prompt': '200 and ___.', 'choices': [799, 800, 801], 'answer': 800, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 200 mL; 800 mL', tool={'k': 'jug', 'value': 800, 'max': 1000, 'step': 200, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[740, 750, 760], answer=750, correct_when='Shows 750 mL (number cards, arrow cards or base ten): 750 mL', tool={'k': 'jug', 'value': 750, 'max': 1000, 'step': 250, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 L ___ mL.', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}], correct_when='Says 1 L 400 mL (or holds up 1 and 400): 1 L 400 mL', tool={'k': 'jug', 'value': 1400, 'max': 2000, 'step': 200, 'minor': 2, 'unit': 'ml'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 mL (number cards, arrow cards or base ten): 400 mL', tool={'k': 'jug', 'value': 400, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 L ___ mL.', 'choices': [599, 600, 601], 'answer': 600, 'card': 'number'}], correct_when='Says 1 L 600 mL (or holds up 1 and 600): 1 L 600 mL', tool={'k': 'jug', 'value': 1600, 'max': 2000, 'step': 200, 'minor': 2, 'unit': 'ml'}),
        dict(mode='build', prompt='Use the pitcher to show 600 mL.', correct_when='Builds it: Shade up to the 600 mL mark (the 3rd mark).', tool={'k': 'jug', 'value': 600, 'max': 1000, 'step': 200, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False; 3,000', tool={'k': 'convert', 'pair': 'l-ml', 'rows': [1, 2]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 mL (number cards, arrow cards or base ten): 300 mL', tool={'k': 'jug', 'value': 300, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 mL (number cards, arrow cards or base ten): 600 mL', tool={'k': 'jug', 'value': 600, 'max': 1000, 'step': 200, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 mL ÷ 4 with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 mL (number cards, arrow cards or base ten): 250 mL', tool={'k': 'jug', 'value': 0, 'max': 1000, 'step': 250, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 mL (number cards, arrow cards or base ten): 500 mL', tool={'k': 'jug', 'value': 500, 'max': 1000, 'step': 250, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 L ___ mL.', 'choices': [799, 800, 801], 'answer': 800, 'card': 'number'}], correct_when='Says 1 L 800 mL (or holds up 1 and 800): 1 L 800 mL', tool={'k': 'jug', 'value': 1800, 'max': 2000, 'step': 200, 'minor': 2, 'unit': 'ml'}),
        dict(mode='build', prompt='Use the pitcher to show 750 mL.', correct_when='Builds it: Shade up to the 3rd mark (750 mL).', tool={'k': 'jug', 'value': 750, 'max': 1000, 'step': 250, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 mL (number cards, arrow cards or base ten): 300 mL (halfway between 200 and 400)', tool={'k': 'jug', 'value': 300, 'max': 1000, 'step': 200, 'minor': 2, 'unit': 'ml'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 700 mL; 1 L 200 mL; B', tool={'k': 'jug', 'value': 700, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'ml'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [249, 250, 251], 'answer': 250, 'card': 'number'}, {'prompt': '250 and ___.', 'choices': [749, 750, 751], 'answer': 750, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 250 mL; 750 mL'),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 L ___ mL.', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}], correct_when='Says 1 L 200 mL (or holds up 1 and 200): 1 L 200 mL'),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 45, 130, which=[('ido', 0), ('youdo', 7)])
