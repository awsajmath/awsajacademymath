"""Grade 1 · Measure in milliliters (support block; US spelling in the title and text, the WRM step is
"Measure in millilitres").
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 6 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Cups and glasses give different answers, so we use a standard unit: the
milliliter (mL). Read the volume on the scale of a beaker: find what each line is worth (10 or 5), read on a line and
between lines (halfway: 45 mL), draw the level for a target volume, total spoons of 5 mL. All amounts 100 mL or less;
no liters yet. Pictures are our own: measuring beakers with a scale in mL. Test formats: multiple choice, true or
false, "Explain why". Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, labeled,
                        beaker, glasses, wbal)
from defs._k_w09 import trk

B10 = lambda v, **k: beaker(v, major=10, minor=10, **k)
B5 = lambda v, **k: beaker(v, major=10, minor=5, **k)
VOL = fr("{B} mL")
JG = lambda v, st=10: {"k": "jug", "value": v, "max": 100, "step": 10, "minor": 2 if st == 5 else 1, "unit": "ml"}

WARM4 = [
    calc("7 + 8 =", "15", "Add within 20", "fluency"),
    Wm(wq("Write the number.") + big("5 tens and 2 ones = {B}"), "52", "5 tens and 2 ones = ___", "Place value", "last month"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=60, fs=30)), "20", "Count in 5s: 5, 10, 15, ___", "Counting", "last week"),
    calc("40 + 30 =", "70", "Add tens", "last term"),
]

L = dict(
    id="G1_Measure_in_millilitres", warm_h=30, check_h=46,
    tools=["jug", "numberline", "counters"],
    grade="Grade 1",
    title="Measure in milliliters",
    slug="g1-measure-in-millilitres",  # old title "Measure in millilitres" (UK spelling): the slug keeps the live URL
    ican="I can measure volume in milliliters. I can read the scale on a beaker.",
    ccss="K.MD.A.2, 3.MD.A.2 (readiness)",
    wrm="WRM Year 2 · Spring Block 4 · Step 6",
    prereq=[
        dict(q=wq("Circle the full glass.", glasses([1, 0.4], labels="AB", s=0.8)) + choices(["A", "B"]), a="A", slide="Which glass is full?"),
        dict(q=wq("Count in 10s.", trk([10, 20, 30, None], cell=64, h=60, fs=30)), a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q=big("40 + 5 = {B}"), a="45", slide="40 + 5 = ___"),
    ],
    intro=dict(
        vocab=[("volume", "how much liquid is in it"), ("milliliter", "a small unit of volume. We write mL."), ("interval", "the gap between 2 lines")],
        svg=B10(60),
        rule="We measure liquid in milliliters (mL). Find what each line is worth. Then read the level of the water.",
        stem="Each line is worth ___. The volume is ___ mL.",
    ),
    ido=[
        dict(prompt="Read the volume.", svg=B10(80), work=VOL, a="80 mL",
             notes="The lines go up in 10. The water is on the 80 line. The volume is 80 mL."),
        dict(prompt="Read the volume.", svg=B5(45), work=VOL, a="45 mL",
             notes="The water is between 40 and 50. It is halfway. Halfway between 40 and 50 is 45 mL."),
        dict(prompt="Read the volume.", svg=B5(35), work=VOL, a="35 mL",
             notes="Now there is a line between each number. 2 jumps make 10, so each line is 5. 30, then 35."),
    ],
    wedo=[
        dict(prompt="Read the volume.", svg=B10(60), work=VOL, a="60 mL"),
        dict(prompt="Read the volume.", svg=B5(25), work=VOL, a="25 mL"),
        dict(prompt="Draw a line to show 70 mL.", svg=B10(0, write=True), work="", a="A line on the 70 mark"),
        dict(prompt="1 spoon holds 5 mL. Count 3 spoons.", svg=None, work=big("5, 10, {B}") + VOL, a="15; 15 mL", multistep=False),
    ],
    youdo=[
        dict(stars=1, prompt="Read the volume.", svg=B10(30), work=VOL, a="30 mL"),
        dict(stars=1, prompt="Read the volume.", svg=B10(90), work=VOL, a="90 mL"),
        dict(stars=1, prompt="Circle the volume.", svg=B10(50), work=mc(["5 mL", "50 mL", "15 mL"]), a="b) 50 mL"),
        dict(stars=2, prompt="Read the volume.", svg=B10(65), work=VOL, a="65 mL"),
        dict(stars=2, prompt="Read the volume.", svg=B5(15), work=VOL, a="15 mL"),
        dict(stars=2, prompt="Draw a line to show 40 mL.", svg=B10(0, write=True), work="", a="A line on the 40 mark"),
        dict(stars=3, wide=True, prompt="Circle the beaker with more water.", svg=labeled([B5(55), B5(75)], gap=40),
             work=choices(["A", "B"]), a="B (75 mL)"),
        dict(stars=3, wide=True, prompt="Fatima says: “The water is on the line after 20, so it is 21 mL.” Explain why Fatima is wrong.",
             svg=B5(25), work=frs("Each line is worth {B}.", "The volume is {B} mL."), a="5; 25"),
    ],
    exit=[
        dict(wide=True, prompt="Read the volume.", svg=B10(20), work=VOL, a="20 mL"),
        dict(wide=True, prompt="Read the volume.", svg=B5(85), work=VOL, a="85 mL"),
    ],
)
L["student_intro"] = "In this lesson we will measure liquid in milliliters. We read the scale on a beaker."
finish_warm(L, WARM4, "Give cubes for box 1, 5 rods and 2 cubes for box 2, a number line for box 3 and ten rods for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 6 · Measure in milliliters"
L["guide_url"] = "https://drive.google.com/file/d/1whQ1SJZMkCo18lZLC1_us1myaFEGai8m/view"
L["guide"] = guide(
    one="The volume of a liquid is read on the scale of a beaker in milliliters (mL): find the interval, then read the level: “Each line is worth ___. The volume is ___ mL.”",
    dnm="not every scale goes up in 10: count the lines between 2 numbers first. Read the line the water touches, not the line below it.",
    model="A clear measuring beaker with a printed mL scale and water; a teaspoon (about 5 mL).",
    avoid="Liters and 1 L = 1,000 mL (later); amounts over 100 mL; reading from the top of the beaker down.",
    strands=["add within 20 (fluency)", "place value (last month)", "counting in 5s (last week)", "add tens (last term)"],
    checks=["Full or not full.", "Count in 10s.", "40 + 5 = 45."],
    gate="if counting in 10s and 5s is not secure, count up a beaker's scale aloud from the bottom before reading levels.",
    vocab=[("volume", "how much liquid is in it"), ("milliliter", "a small unit of volume. We write mL."), ("interval", "the gap between 2 lines")],
    words=["“4 cups or 5 glasses? We need one fair unit: milliliters.”", "“How much is each line worth?”",
           "“The volume of water in the beaker is ___ mL.”"],
    routine="Find 0 at the bottom. Count the lines between 2 numbers. Find the water level. Read it. Say mL.",
    route=["Capacity is the most it holds; volume is what is in it now.", "Cups and glasses disagree: we need mL.",
           "Lines go up in 10: read on a line (80 mL).", "Between 2 lines: halfway is 45 mL.", "Lines worth 5: count 30, 35.",
           "Draw the level for a volume; total spoons of 5 mL."],
    ido_watch=["<b>Reads 40 for 45:</b> “Is the water on 40 or above it? What is halfway?”",
               "<b>Counts each line as 10:</b> “How many lines from 30 to 40? 2 jumps make 10.”"],
    talk="Partner A says what each line is worth. Partner B reads the level: “The volume is ___ mL.” Swap.",
    wedo_watch=["<b>Draws the line at 7:</b> “Which number shows 70 mL? Count up in 10s.”", "<b>Counts spoons 1, 2, 3:</b> “Each spoon is 5 mL. Count in 5s.”"],
    stuck="Give a beaker strip to lay next to the picture. Put a finger on the water line and count up in 10s from the bottom.",
    indep="Check every student's first ★ problem within 2 minutes. Beakers, water and a teaspoon at a station. Read each question aloud.",
    skip="Protect: read a level on a line worth 10. Leave lines worth 5 and Explain why until that is secure.",
    exits=["20 mL: reads a level on a line.", "85 mL: reads a line worth 5 (80, 85)."],
    show="Show the beaker at 25 mL with lines worth 5. “Fatima says 21 mL. Who is right?”",
    stems="“Each line is worth ___.” “The volume is ___ mL.” “Halfway between ___ and ___ is ___.”",
    support="Clear beakers with an mL scale, water or rice, a teaspoon, a number line in 5s and 10s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, milliliter, interval.",
                      point="A milliliter is a standard unit, so everyone's answer matches; the interval tells what each line on the beaker is worth.",
                      ell="Pour a teaspoon of water: “about 5 milliliters, mL”. Point to the lines: “interval”. Students echo.",
                      student="“The volume is ___ mL.” Rehearse: choral, partner, on your own.",
                      tier2="Students pour water to the 50 mL line on a real beaker, then read it aloud.",
                      watch="Students who read the line below the water. Response: “Which line does the water touch?”")

attach(L, {
    "prereq": [
        N("In this problem we find full.", "Full means no more water can go in.", ["Look at the top.", "Circle A."], "Frame: “A is full.”",
          "Fill a real cup.", "Circling B. Response: “Can more water go in?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0.4]}]),
        N("In this problem we count in 10s.", "A beaker scale often counts in 10s.", ["Say 10, 20, 30.", "Write 40."], "Choral count.",
          "Use ten rods.", "Writing 31. Response: “Each jump is 10.”", tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[30, 40, "+10"]]}]),
        N("In this problem we add 5.", "40 and 5 more is 45, like halfway between 40 and 50.", ["Start at 40.", "Count on 5.", "Write 45."],
          "Frame: “40 and 5 is 45.”", "Use a number line.", "Writing 44. Response: “Count 5 jumps.”", tools=[{"k": "numberline", "from": 40, "to": 50, "marks": [45], "jumps": [[40, 45, "+5"]]}]),
    ],
    "ido": [
        N("In this problem the water is on a line.", "The lines go up in 10. The water is on 80.", ["Start at 0.", "Count up in 10s.", "Write 80 mL."],
          "Frame: “The volume is 80 mL.”", "Trace the scale with a finger.", "Writing 8. Response: “Read the whole number.”",
          say="“How much is each line worth?”", tools=[JG(80)]),
        N("In this problem the water is between lines.", "Halfway between 40 and 50 is 45.", ["Find 40 and 50.", "The water is halfway.", "Write 45 mL."],
          "Frame: “Halfway between 40 and 50 is 45.”", "Use a number line from 40 to 50.", "Writing 40. Response: “Is it on 40 or above it?”", tools=[JG(45)]),
        N("In this problem each line is worth 5.", "2 jumps from 30 to 40, so each line is 5: 30, 35.", ["Count the lines from 30 to 40.", "Each is 5.", "Write 35 mL."],
          "Frame: “Each line is worth 5.”", "Count in 5s on a number line.", "Writing 31. Response: “What is each line worth?”",
          say="“Count the jumps from 30 to 40.”", tools=[JG(35, 5)]),
    ],
    "wedo": [
        N("In this problem we read on a line.", "The water is on 60.", ["Count up in 10s.", "Write 60 mL."], "Partner reads aloud.",
          "Trace with a finger.", "Writing 50. Response: “Which line does the water touch?”", tools=[JG(60)]),
        N("In this problem each line is worth 5.", "20, then 1 more line: 25.", ["Find 20.", "Count 1 line: 25.", "Write 25 mL."],
          "Frame: “Each line is worth 5.”", "Count in 5s.", "Writing 21. Response: “Count in 5s.”", tools=[JG(25, 5)]),
        N("In this problem we draw the level.", "Count up in 10s to 70 and draw the water line there.", ["Count 10, 20 ... 70.", "Find the 70 line.", "Draw a line across."],
          "Frame: “I drew the line at 70.”", "Pour real water to 70 mL.", "Drawing at 7 mL or at 60. Response: “Count up again.”", tools=[JG(70)]),
        N("In this problem we count spoons.", "Each spoon is 5 mL, so count in 5s: 5, 10, 15.", ["Say 5 for spoon 1.", "Count in 5s.", "Write 15 mL."],
          "Frame: “3 spoons is 15 mL.”", "Pour 3 real teaspoons into a beaker.", "Writing 3. Response: “Each spoon is 5 mL.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}]),
    ],
    "youdo": [
        N("In this problem the water is on a line.", "The water is on 30.", ["Count up in 10s.", "Write 30 mL."], "Frame: “The volume is 30 mL.”",
          "Trace with a finger.", "Writing 3. Response: “Read the whole number.”", tell="“Start at the bottom. Count up.”", tools=[JG(30)]),
        N("In this problem the water is on a line.", "The water is on 90.", ["Count up in 10s.", "Write 90 mL."], "Frame: “The volume is 90 mL.”",
          "Trace with a finger.", "Writing 100. Response: “Is it full?”", tell="“Read the line the water touches.”", tools=[JG(90)]),
        N("In this problem we choose the volume.", "The water is on 50.", ["Read the level.", "Circle b."], "Frame: “The volume is 50 mL.”",
          "Trace with a finger.", "Circling 5 mL. Response: “Read the whole number.”", tell="“Read the number, then circle.”", tools=[JG(50)]),
        N("In this problem the water is halfway.", "Halfway between 60 and 70 is 65.", ["Find 60 and 70.", "Halfway.", "Write 65 mL."],
          "Frame: “Halfway is 65.”", "Use a number line from 60 to 70.", "Writing 60. Response: “Is it above 60?”", tell="“Halfway between 2 tens ends in 5.”", tools=[JG(65)]),
        N("In this problem each line is worth 5.", "10, then 1 more line: 15.", ["Find 10.", "Count 1 line.", "Write 15 mL."], "Frame: “Each line is worth 5.”",
          "Count in 5s.", "Writing 11. Response: “Count in 5s.”", tell="“Check what each line is worth.”", tools=[JG(15, 5)]),
        N("In this problem we draw the level.", "Count up to 40 and draw the line there.", ["Count 10, 20, 30, 40.", "Draw a line across."],
          "Frame: “I drew the line at 40.”", "Pour real water to 40 mL.", "Drawing at 4 small lines. Response: “Count in 10s.”",
          tell="“Draw straight across the beaker.”", tools=[JG(40)]),
        N("In this problem we compare 2 volumes.", "A is 55 mL, B is 75 mL. 75 is more, so B has more.", ["Read A.", "Read B.", "Circle B."],
          "Frame: “B has more water than A.”", "Read each with a partner.", "Circling A. Response: “Which number is greater?”",
          tell="“Read both first.”", reveals="Reads and compares. Skip if overloaded.", tools=[JG(55, 5), JG(75, 5)]),
        N("In this problem Fatima is wrong.", "Each line is worth 5, not 1. The line after 20 is 25.", ["Count the lines from 20 to 30.", "Write 5.", "Write 25."],
          "Frame: “Each line is worth 5.”", "Count in 5s on a number line.", "Agreeing with Fatima. Response: “Is each line worth 1?”",
          tell="“Check the interval.”", reveals="Explains the interval. Skip if overloaded.", tools=[JG(25, 5)]),
    ],
    "exit": [
        N("In this problem we read on a line.", "The water is on 20.", ["Count up in 10s.", "Write 20 mL."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 2. Note it.", reveals="Reads a scale in 10s.", tools=[JG(20)]),
        N("In this problem the water is between numbers.", "Lines worth 5: 80, then 85.", ["Find 80.", "Count 1 line.", "Write 85 mL."], "Read the question aloud.",
          "Read aloud.", "Writing 81. Note it.", reveals="Reads lines worth 5.", tools=[JG(85, 5)]),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)



def READ(v, st=10, mid=False):
    c = ["Pour water into a real beaker with an mL scale.", f"Count the lines between 2 numbers: each line is {st} mL.", f"Count up from 0 to the water: {v} mL."]
    if mid: c[-1] = f"The water is halfway between {v - 5} and {v + 5}: {v} mL."
    return SUP(c, [f"Draw a number line from 0 to 100 standing up, in {st}s.", f"Mark the water at {v}."],
               f"“Each line is worth {st}, so we count in {st}s. The volume is {v} mL.”",
               [JG(v, st), {"k": "numberline", "from": max(0, v - 20 - v % 10), "to": min(100, v + 20 - v % 10), "step": st, "labels": "all", "marks": [v]}])


def DRAWV(v):
    return SUP(["Pour water into a real beaker.", f"Count up in 10s and stop at {v}.", "Hold a ruler across at the water line."],
               [f"Put a finger on 0 and count up the lines in 10s to {v}.", "Draw a straight line across there."], f"“The water line goes on the {v} mark: {v} mL.”", [JG(v)])


add_support(L, {
    "prereq": [
        SUP(["Fill a real cup to the top.", "Try to pour more: it spills. Full."], ["Draw a line at the top of each glass.", "A reaches the top line."], "“Full means no more can go in.”",
            [{"k": "jug", "scale": False, "jugs": [1, 0.4]}]),
        SUP(["Lay ten rods one at a time.", "Count: 10, 20, 30, 40."], ["Jump in 10s on a number line to 40."], "“Each jump is 10 more.”",
            [{"k": "bundles", "tens": 4, "ones": 0}]),
        SUP(["Lay 4 ten rods and 5 cubes.", "Count: 10, 20, 30, 40, then 41 to 45."], ["Jump 5 ones on a number line from 40 to 45."], "“40 and 5 more is 45.”",
            [{"k": "bundles", "tens": 4, "ones": 5}]),
    ],
    "ido": [READ(80), READ(45, mid=True), READ(35, 5)],
    "wedo": [READ(60), READ(25, 5), DRAWV(70),
             SUP(["Pour 3 teaspoons of water into a beaker, 5 mL each.", "Count in 5s: 5, 10, 15."], ["Draw 3 spoons; write 5 on each.", "Jump in 5s: 5, 10, 15."],
                 "“Each spoon is 5 mL, so 3 spoons is 15 mL.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": 15, "unit": "mL"}])],
    "youdo": [READ(30), READ(90), READ(50), READ(65, mid=True), READ(15, 5), DRAWV(40),
              SUP(["Pour 55 mL into one beaker and 75 mL into another.", "Stand them side by side: B is higher."], ["Mark 55 and 75 on a number line.", "75 is further: more."],
                  "“75 is more than 55, so B has more water.”", [JG(55, 5), JG(75, 5)]),
              SUP(["Count the lines from 20 to 30 on a real beaker: 2 jumps.", "So each line is 5, not 1.", "The line after 20 is 25."], ["Jump in 5s on a number line: 20, 25, 30."],
                  "“Each line is worth 5. The line after 20 is 25, not 21.”", [JG(25, 5), {"k": "numberline", "from": 20, "to": 30, "step": 5, "labels": "all", "marks": [25]}])],
    "exit": [READ(20), READ(85, 5)],
})
L["warm4_guides"] = [
    gd(intro="In this box we add 7 and 8.", steps=["8 needs 2 to make 10.", "Take 2 from 7: 5 left.", "10 + 5 = 15."], point="We make 10 first: 7 + 8 is the same as 10 + 5.",
       ell="Frame: “7 and 8 make 15.”", tier2="7 and 8 counters on 2 ten frames.", watch="Writing 14. Response: “Count on 7 from 8.”", tools=[{"k": "tenframe", "count": 7, "count2": 8}],
       support=SUP(["Put 7 counters on a ten frame and 8 on another.", "Move 2 from the 7 to fill the 8 frame.", "10 and 5: 15."], ["Jump from 8: 2 to 10, then 5 to 15."], "“Make 10 first.”",
                   [{"k": "numberline", "from": 5, "to": 20, "marks": [8, 15], "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    gd(intro="In this box we write a number from tens and ones.", steps=["5 tens is 50.", "2 ones is 2.", "Write 52."],
       point="The tens digit tells how many tens and the ones digit how many ones, so 5 tens and 2 ones is 52.", ell="Frame: “5 tens and 2 ones is 52.”",
       tier2="Build 5 rods and 2 cubes.", watch="Writing 25. Response: “Tens digit first.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 52}],
       support=SUP(["Build 5 ten rods and 2 cubes.", "Count the rods: 10 to 50.", "Count on: 51, 52."], ["Draw 5 lines and 2 dots.", "Count: 50, 51, 52."], "“5 tens is 50. 2 more ones make 52.”",
                   [{"k": "bundles", "tens": 5, "ones": 2}])),
    gd(intro="In this box we count in 5s.", steps=["Say 5, 10, 15.", "Next: 20."], point="Each step adds 5, so 15 and 5 more is 20.", ell="Frame: “After 15 comes 20.”",
       tier2="Hands of 5 fingers.", watch="Writing 16. Response: “We count in 5s.”", tools=[{"k": "hundred", "multiples": 5, "window": [1, 30]}],
       support=SUP(["Show 4 hands of 5 fingers.", "Count: 5, 10, 15, 20."], ["Jump in 5s on a number line to 20."], "“Each jump is 5 more.”",
                   [{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}])),
    gd(intro="In this box we add 40 and 30.", steps=["40 is 4 tens.", "30 is 3 tens.", "7 tens: 70."], point="4 tens and 3 tens make 7 tens, just like 4 + 3 = 7, so 70.",
       ell="Frame: “40 and 30 make 70.”", tier2="4 rods and 3 rods.", watch="Writing 7. Response: “7 tens is 70.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}],
       support=SUP(["Lay 4 ten rods, then 3 more.", "Count in 10s: 70."], ["Jump 3 tens on a number line from 40: 50, 60, 70."], "“4 tens and 3 tens is 7 tens: 70.”",
                   [{"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Measuring volume in milliliters is Grade 3 (3.MD.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 8 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 7, 'count2': 8}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[51, 52, 53], answer=52, correct_when='Shows 52 (the number cards): 52', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 52}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'multiples': 5, 'window': [1, 30]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the full glass.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.4]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all', 'jumps': [[30, 40, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 5 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 50, 'marks': [45], 'jumps': [[40, 45, '+5']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80 mL', tool={'k': 'jug', 'value': 80, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45 mL', tool={'k': 'jug', 'value': 45, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35 mL', tool={'k': 'jug', 'value': 35, 'max': 100, 'step': 10, 'minor': 2, 'unit': 'ml'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60 mL', tool={'k': 'jug', 'value': 60, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25 mL', tool={'k': 'jug', 'value': 25, 'max': 100, 'step': 10, 'minor': 2, 'unit': 'ml'}),
        dict(mode='build', prompt='Use water in the pitcher to show 70 mL.', correct_when='Builds it: A line on the 70 mark', tool={'k': 'jug', 'value': 70, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '___ mL.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 15 and 15 (or holds up the cards): 15; 15 mL', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30 mL', tool={'k': 'jug', 'value': 30, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[89, 90, 91], answer=90, correct_when='Shows 90 (the number cards): 90 mL', tool={'k': 'jug', 'value': 90, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['5 mL', '50 mL', '15 mL'], answer='50 mL', correct_when='Points to or taps 50 mL: b) 50 mL', tool={'k': 'jug', 'value': 50, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[64, 65, 66], answer=65, correct_when='Shows 65 (the number cards): 65 mL', tool={'k': 'jug', 'value': 65, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15 mL', tool={'k': 'jug', 'value': 15, 'max': 100, 'step': 10, 'minor': 2, 'unit': 'ml'}),
        dict(mode='build', prompt='Use water in the pitcher to show 40 mL.', correct_when='Builds it: A line on the 40 mark', tool={'k': 'jug', 'value': 40, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='point', prompt='Point to the beaker with more water.', at=2, correct_when='Points to B (75 mL)', tool={'k': 'jug', 'value': 55, 'max': 100, 'step': 10, 'minor': 2, 'unit': 'ml'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Each line is worth ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'The volume is ___ mL.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 5 and 25 (or holds up the cards): 5; 25', tool={'k': 'jug', 'value': 25, 'max': 100, 'step': 10, 'minor': 2, 'unit': 'ml'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 mL', tool={'k': 'jug', 'value': 20, 'max': 100, 'step': 10, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[84, 85, 86], answer=85, correct_when='Shows 85 (the number cards): 85 mL', tool={'k': 'jug', 'value': 85, 'max': 100, 'step': 10, 'minor': 2, 'unit': 'ml'}),
    ],
})
