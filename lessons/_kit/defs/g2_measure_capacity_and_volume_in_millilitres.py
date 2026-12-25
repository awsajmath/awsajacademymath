"""Grade 2 · Measure capacity and volume in milliliters (support block; US spelling in the title and text, the
WRM step is "Measure capacity and volume in millilitres").
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 7 teaching slides, worksheet, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Volume is how much liquid is in a container now; capacity is the most it can hold. To read a
scale, count the equal parts between 2 numbers, share the number by the parts to find 1 interval (1,000 ÷ 10 = 100,
1,000 ÷ 4 = 250, 200 ÷ 10 = 20), then count up to the liquid; halfway between 2 marks is half an interval. Stay in mL
(liters and mL together is the next step). The site lists no CCSS code for this support lesson; we label it 2.MD.B.6
(read a number-line scale) and 3.MD.A.2. Pictures are our own measuring pitchers. Test formats practiced: multiple choice,
True / False with "Explain", shade a scale, a 2-step problem with its own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, jugw, W)

JG = lambda v, m=1000, st=100: {"k": "jug", "value": v, "max": m, "step": st, "minor": 1, "unit": "ml"}


_K = [0]


def J(v, maxv=1000, n=10, labels=None, write=False):
    """a measuring pitcher in mL (room on the left for "1,000 mL"); write=True: students shade it."""
    _K[0] += 1
    s = jugw(v, maxv=maxv, n=n, labels=labels, fs=30, h=300, w=140 + _K[0])   # 1 px apart: each pitcher sized on its own
    return W(s) if write else s


IV = lambda: frs("1 interval = {B} mL", "Volume = {B} mL")
ML = fr("{B} mL")

WARM4 = [
    calc("4 × 10 =", "40", "Multiplication facts", "fluency"),
    calc("20 ÷ 2 =", "10", "Divide", "last week"),
    Wm(wq("Circle the greatest number.") + choices(["615", "651", "156"]), "651", "Which is greatest: 615, 651 or 156?", "Order numbers", "last month"),
    dict(q='<p class="big">45 + 26</p>', a="71", slide="45 + 26 = ___ (column method)", strand="Add 2-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G2_Measure_capacity_and_volume_in_millilitres", warm_h=30, check_h=46,
    tools=["jug", "numberline", "convert"],
    grade="Grade 2",
    title="Measure capacity and volume in milliliters",
    slug="g2-measure-capacity-and-volume-in-millilitres",  # old title "Measure capacity and volume in millilitres" (UK spelling): the slug keeps the live URL
    ican="I can read a scale in milliliters. I find what 1 interval is worth.",
    ccss="2.MD.B.6, 3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 7",
    prereq=[
        dict(q=wq("Write how many mL make 1 liter.") + fr("{B} mL"), a="1,000", slide="1 liter = ___ milliliters"),
        calc("1,000 ÷ 10 =", "100", "Divide", "check"),
        dict(q=wq("Count in 50s: 50, 100, 150. What comes next? Circle it.") + mc(["160", "200", "250"]), a="b) 200", slide="Count in 50s: 50, 100, 150, ___"),
    ],
    intro=dict(
        vocab=[("volume", "how much liquid is in it now"), ("capacity", "the most a container can hold"),
               ("interval", "the gap between 2 marks")],
        svg=J(400, labels=[5, 10]),
        rule="Count the equal parts. Share the number by the parts: that is 1 interval. Count up in intervals to the liquid.",
        stem="The scale has ___ equal parts, so each interval is ___ mL. The volume is ___ mL.",
    ),
    ido=[
        dict(wide=True, prompt="Read the volume.", svg=J(700, labels=[5, 10]), work=IV(), a="100 mL; 700 mL",
             notes="0 to 1,000 mL has 10 equal parts. 1,000 ÷ 10 = 100, so each interval is 100 mL. Count up: 100, 200 ... 700 mL."),
        dict(wide=True, prompt="Read the volume.", svg=J(750, n=4), work=IV(), a="250 mL; 750 mL",
             notes="Now there are only 4 parts. 1,000 ÷ 4 = 250 mL each. Count 250, 500, 750 mL. Not every mark is 100 mL."),
        dict(wide=True, prompt="Read the volume.", svg=J(650, labels=[5, 10]), work=ML, a="650 mL",
             notes="Each interval is 100 mL. The liquid is halfway between 600 and 700. Half of 100 is 50: 650 mL."),
    ],
    wedo=[
        dict(wide=True, prompt="Read the volume.", svg=J(600, n=5, labels=[5]), work=ML, a="600 mL"),
        dict(wide=True, prompt="Read the volume.", svg=J(80, maxv=200, labels=[5, 10]), work=ML, a="80 mL"),
        dict(wide=True, prompt="Shade the pitcher to show 300 mL.", svg=J(None, labels=[5, 10], write=True), work="", a="Shade up to the 3rd mark (300 mL)."),
        dict(wide=True, prompt="Fatima says: “Every mark is 100 mL, so the volume is 200 mL.” Circle True or False. Explain.", svg=J(500, n=4, labels=[4]),
             work=TF + fr("Each interval is {B} mL."), a="250 · False: each interval is 250 mL, so the volume is 500 mL"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Read the volume.", svg=J(300, labels=[5, 10]), work=ML, a="300 mL"),
        dict(wide=True, stars=1, prompt="Read the volume.", svg=J(800, labels=[5, 10]), work=ML, a="800 mL"),
        dict(wide=True, stars=1, prompt="Find what each interval is worth.", svg=J(None, n=5, labels=[5]), work=fr("1,000 mL ÷ 5 = {B} mL"), a="200 mL"),
        dict(wide=True, stars=2, prompt="Read the volume.", svg=J(500, n=4, labels=[4]), work=ML, a="500 mL"),
        dict(wide=True, stars=2, prompt="Read the volume.", svg=J(140, maxv=200, labels=[5, 10]), work=ML, a="140 mL"),
        dict(stars=2, prompt="A pitcher shows 1,000 mL in 4 equal parts. Circle what each interval is worth.",
             work=mc(["100 mL", "250 mL", "400 mL", "4 mL"]), a="b) 250 mL"),
        dict(wide=True, stars=3, prompt="The liquid is halfway between 2 marks. Read the volume.", svg=J(500, n=5, labels=[5]), work=ML,
             a="500 mL (halfway between 400 and 600)"),
        dict(stars=3, prompt="A pitcher has 1,000 mL of water. Ali pours 300 mL into a glass. Then he pours 200 mL into a cup. Find how much water is left.",
             work=ML, a="500 mL (1,000 take away 300 is 700; 700 take away 200 is 500)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="The pitcher has 10 equal parts. Read the volume.", svg=J(400, labels=[10]), work=ML, a="400 mL"),
        dict(wide=True, prompt="Read the volume.", svg=J(70, maxv=200, labels=[5, 10]), work=ML, a="70 mL (halfway between 60 and 80)"),
    ],
)
L["student_intro"] = "In this lesson we will read scales in milliliters. We find what 1 interval is worth, then count up."
finish_warm(L, WARM4, "Give 10 rods for box 1, 20 counters and 2 plates for box 2, place value cards for box 3 and base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 7 · Measure capacity and volume in milliliters"
L["guide_url"] = "https://drive.google.com/file/d/1oliriOSS51IuKvyptTtRTAlGdbPNHq6c/view"
L["guide"] = guide(
    one="To read a scale, first find how much 1 interval is worth, then count up in that amount: “The scale is split into ___ equal parts, so each interval is ___ mL.”",
    dnm="not every mark is 100 mL: count the equal parts and share the number (1,000 ÷ 4 = 250). Halfway is half of 1 interval.",
    model="A measuring pitcher scale as a number line standing up: label the marks, count the gaps, value 1 gap before reading.",
    avoid="Liters and mL together (next step); counting the marks as the answer; “taller holds more”.",
    strands=["multiplication facts (fluency)", "divide (last week)", "order numbers (last month)", "add 2-digit numbers (last term)"],
    checks=["1 liter = 1,000 mL.", "1,000 ÷ 10 = 100.", "Count in 50s."],
    gate="if students read every mark as 100 mL, stop: “How many equal parts between 0 and 1,000? Share 1,000 between them.”",
    vocab=[("volume", "how much liquid is in it now"), ("capacity", "the most a container can hold"), ("interval", "the gap between 2 marks")],
    words=["“How many equal parts are there between the numbers?”", "“What is 1 interval worth? Share the number between the parts.”",
           "“Now count up in ___ mL to the liquid.”", "“Is this the volume in it, or the capacity it can hold?”"],
    routine="Find 2 numbers. Count the equal parts between them. Divide to find 1 interval. Count up to the liquid. Say mL.",
    route=["Volume and capacity; 1,000 mL = 1 liter.", "10 parts: 1,000 ÷ 10 = 100 mL each.", "4 parts: 1,000 ÷ 4 = 250 mL each.",
           "Halfway between marks: half an interval (650 mL).", "A different scale: 200 mL in 10 parts (20 each).", "Shade a pitcher to a volume."],
    ido_watch=["<b>Reads 300 for 750 mL (counted marks):</b> “Count up in 250s, not in 1s.”", "<b>Says 600 or 700 for 650:</b> “Halfway is half of 100.”"],
    talk="Partner A says how many parts and what 1 interval is worth. Partner B counts up to the liquid. Swap.",
    wedo_watch=["<b>Reads 8 or 800 on the 200 mL beaker:</b> “The top is 200. 200 ÷ 10?”", "<b>Agrees with Fatima:</b> “Count the parts: 4. 1,000 ÷ 4?”"],
    stuck="Pour real water to a labeled mark first, then read an unlabeled mark. Write the value next to every mark.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. The water problem has a grid to work on.",
    skip="Protect: find 1 interval and count up. Leave halfway (★★★ 7) and the 2-step problem (★★★ 8) until whole intervals are secure.",
    exits=["400 mL (10 parts of 100).", "70 mL (20 each, halfway between 60 and 80)."],
    show="Show a pitcher from 0 to 1,000 mL in 4 equal parts, liquid at the 3rd mark. “What is 1 interval? What is the volume?” 250 mL; 750 mL.",
    stems="“The scale has ___ equal parts.” “Each interval is ___ mL.” “The volume is ___ mL.” “1,000 mL is 1 liter.”",
    support="Measuring pitchers and beakers, water or rice, a vertical number line, sticky notes to label marks.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, capacity and interval.",
                      point="The pitcher can hold 1,000 mL: that is its capacity. The water in it now is the volume. 10 equal intervals share 1,000 mL, so each one is 100 mL, and the water is at 400 mL.",
                      ell="Point to the top: “capacity”. Point to the water: “volume”. Point to a gap: “interval”. Students echo and point.",
                      student="“The scale has 10 equal parts, so each interval is 100 mL.” Choral, partner, alone.",
                      tier2="Write the value on every mark of a paper pitcher before reading the water.",
                      watch="Students who call the volume the capacity. Response: “Is the pitcher full? In it now is the volume.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a fact.", "1 liter is the same as 1,000 milliliters.", ["Say “1 liter is 1,000 milliliters.”"], "Choral: “1 liter is 1,000 mL.”",
          "Show a 1 L bottle labeled 1,000 mL.", "Writing 100. Response: “Milli means 1 thousandth: 1,000 in 1 liter.”",
          tools=[{"k": "convert", "pair": "l-ml", "rows": [1]}]),
        N("In this problem we divide.", "1,000 shared into 10 equal parts: 100 each.", ["10 hundreds make 1,000.", "100."], "Frame: “1,000 ÷ 10 = ___.”",
          "10 hundred squares.", "Writing 10. Response: “How many hundreds in 1,000?”"),
        N("In this problem we count in 50s.", "50 more each time: 200.", ["50, 100, 150, 200."], "Choral count.", "Number line in 50s.",
          "Writing 160. Response: “Add 50, not 10.”", tools=[{"k": "numberline", "from": 0, "to": 300, "step": 50}]),
    ],
    "ido": [
        N("In this problem we find 1 interval.", "10 equal parts share 1,000 mL: 100 mL each. The water is at the 7th mark: 700 mL.",
          ["Count the parts: 10.", "1,000 ÷ 10 = 100.", "Count 100, 200 ... 700."], "Frame: “10 equal parts, so each interval is 100 mL.”",
          "Write 100, 200 ... next to each mark.", "Writing 7 (counted marks). Response: “Each mark is worth 100.”",
          say="“How many equal parts are there?”", tools=[JG(700)]),
        N("In this problem there are 4 parts.", "4 equal parts share 1,000 mL: 250 mL each. The water is at the 3rd mark: 750 mL.",
          ["Count the parts: 4.", "1,000 ÷ 4 = 250.", "250, 500, 750."], "Frame: “4 equal parts, so each interval is 250 mL.”",
          "Halve 1,000, then halve again.", "Reading 300 (every mark 100). Response: “Count the parts first.”", tools=[JG(750, 1000, 250)]),
        N("In this problem we read halfway.", "Each interval is 100 mL. The water is halfway between 600 and 700. Half of 100 is 50: 650 mL.",
          ["Interval: 100 mL.", "Between 600 and 700.", "600 + 50 = 650 mL."], "Frame: “Halfway between 600 and 700 is ___.”",
          "Number line 600 to 700.", "Reading 600 or 700. Response: “Is the water on a mark?”", tools=[JG(650)]),
    ],
    "wedo": [
        N("In this problem there are 5 parts.", "1,000 ÷ 5 = 200 mL each. The water is at the 3rd mark: 600 mL.", ["5 parts.", "200 each.", "200, 400, 600."],
          "Frame: “5 equal parts, so each interval is 200 mL.”", "Count in 200s.", "Reading 300. Response: “Each mark is 200.”", tools=[JG(600, 1000, 200)]),
        N("In this problem the top is 200 mL.", "200 mL in 10 parts: 20 mL each. The water is at the 4th mark: 80 mL.", ["Top: 200.", "200 ÷ 10 = 20.", "20, 40, 60, 80."],
          "Frame: “Each interval is 20 mL.”", "Count in 20s on fingers.", "Reading 400 or 8. Response: “What is the top number?”", tools=[JG(80, 200, 20)]),
        N("In this problem we shade a pitcher.", "Each interval is 100 mL. 300 mL is the 3rd mark. Shade from the bottom up to it.",
          ["Interval: 100 mL.", "300 is the 3rd mark.", "Shade up to it."], "Frame: “300 mL is the 3rd mark.”",
          "Finger walk 100, 200, 300.", "Shading from the top. Response: “Liquid fills from the bottom.”", tools=[JG(300)]),
        N("In this problem we check Fatima's idea.", "4 parts share 1,000: 250 each. The water is at the 2nd mark: 500 mL, not 200.",
          ["Count the parts: 4.", "1,000 ÷ 4 = 250.", "250, 500: circle False."], "Frame: “Each interval is 250 mL.”",
          "Write the value on each mark.", "Circling True. Response: “Count the parts first.”", tools=[JG(500, 1000, 250)]),
    ],
    "youdo": [
        N("In this problem we read a 100 mL scale.", "Each interval is 100 mL: 3rd mark, 300 mL.", ["1. 10 parts: 100 each.", "2. Count to the water.", "3. Write mL."],
          "Frame: “The volume is ___ mL.”", "Write values on the marks.", "Writing 3. Response: “Each mark is 100.”",
          tell="“Find 1 interval first.”", tools=[JG(300)]),
        N("In this problem we read a 100 mL scale.", "8th mark: 800 mL.", ["1. 100 each.", "2. Count 100s to the water.", "3. 800 mL."],
          "Frame: “The volume is ___ mL.”", "Count back from 1,000: 900, 800.", "Writing 700 (counted lines from the top wrong). Response: “Count up from 0.”",
          tell="“Count up from the bottom.”", tools=[JG(800)]),
        N("In this problem we find 1 interval.", "5 equal parts share 1,000 mL: 200 mL each.", ["1. Count the parts: 5.", "2. 1,000 ÷ 5.", "3. 200 mL."],
          "Frame: “5 equal parts, so each interval is ___ mL.”", "Count in 200s to 1,000: 5 jumps.", "Writing 5 or 100. Response: “Share 1,000 into 5.”",
          tell="“Count the gaps, not the lines.”"),
        N("In this problem there are 4 parts.", "250 each. 2nd mark: 500 mL.", ["1. 4 parts.", "2. 1,000 ÷ 4 = 250.", "3. 250, 500."],
          "Frame: “Each interval is 250 mL.”", "Halve, then halve again.", "Writing 200. Response: “Each mark is 250, not 100.”",
          tell="“Not every mark is 100.”", tools=[JG(500, 1000, 250)]),
        N("In this problem the top is 200 mL.", "20 each. 7th mark: 140 mL.", ["1. 200 ÷ 10 = 20.", "2. Count in 20s.", "3. 140 mL."],
          "Frame: “Each interval is 20 mL.”", "Count in 20s on a number line.", "Writing 700. Response: “What is the top number?”",
          tell="“Look at the top number.”", tools=[JG(140, 200, 20)]),
        N("In this problem we choose the interval.", "1,000 ÷ 4 = 250 mL.", ["1. Share 1,000 into 4.", "2. Halve 1,000: 500. Halve again: 250.", "3. Circle b)."],
          "Frame: “1,000 ÷ 4 = ___.”", "Draw a bar of 1,000 in 4 parts.", "Circling a) 100. Response: “4 parts, not 10.”", tell="“Divide by the parts.”"),
        N("In this problem we read halfway.", "200 each. Halfway between 400 and 600 is 500 mL.", ["1. 200 each.", "2. Between 400 and 600.", "3. Half of 200 is 100: 500 mL."],
          "Frame: “Halfway between 400 and 600 is ___.”", "Number line 400 to 600.", "Writing 400 or 450. Response: “Half of 200?”",
          tell="“Half of 1 interval.”", tools=[JG(500, 1000, 200)], reveals="Reads between marks."),
        N("In this problem we do 2 steps.", "1,000 − 300 = 700. 700 − 200 = 500 mL left.", ["1. 1,000 − 300 = 700.", "2. 700 − 200 = 500.", "3. 500 mL."],
          "Frame: “First ___ mL is left. Then ___ mL is left.”", "Draw a pitcher and shade it down.", "Writing 500 + ... or 1,500 (added). Response: “Pours out: is there more or less?”",
          tell="“Write each step on the grid.”", tools=[JG(500)], reveals="Solves a 2-step volume problem."),
    ],
    "exit": [
        N("In this problem we read a 100 mL scale.", "4th mark: 400 mL.", ["100 each.", "400 mL."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4. Note it.", reveals="Finds the interval and counts up."),
        N("In this problem we read a 200 mL scale.", "20 each; halfway between 60 and 80: 70 mL.", ["20 each.", "Halfway: 70."], "Read the question aloud.",
          "Read aloud.", "Writing 700 or 60. Note it.", reveals="Reads a different scale and between marks."),
    ],
})

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


VNL = lambda top, st, v: {"k": "numberline", "from": 0, "to": top, "step": st, "labels": "all", "marks": [v]}
RD = lambda v, top=1000, parts=10: _S([f"Put a sticky note on every mark of a real pitcher ({top:,} mL top, {parts} parts).", f"Write the value on each: {top // parts}, {2 * top // parts} ...",
                                       f"Pour water to {v} mL and read the note."],
                                      [f"Draw the scale as a number line from 0 to {top:,}.", f"Each gap is {top:,} ÷ {parts} = {top // parts} mL.", f"Count up to the water: {v} mL."],
                                      f"“Each interval is {top // parts} mL. Count up to the water.”", [JG(v, top, top // parts), VNL(top, top // parts, v)])
HF = lambda v, lo, hi, top=1000, parts=10: _S([f"Pour water between the {lo} and {hi} marks.", "Fold a paper strip of 1 interval in half.", f"Halfway: {v} mL."],
                                              [f"Draw a number line from {lo} to {hi}.", f"Mark the middle: {v}."], "“Halfway is half of 1 interval.”",
                                              [JG(v, top, top // parts), {"k": "numberline", "from": lo, "to": hi, "step": (hi - lo) // 2, "labels": "all", "marks": [v]}])
IV = lambda parts: _S([f"Cut a 1,000 mL paper strip into {parts} equal parts.", f"Write {1000 // parts} on each part."], [f"Draw a bar of 1,000 in {parts} equal parts.", f"1,000 ÷ {parts} = {1000 // parts}."],
                      "“Share the number between the parts.”", [{"k": "barmodel", "mode": "share", "total": 1000, "groups": parts, "each": "?"}])
_add_support(L, {
    "prereq": [
        _S(["Pour a 1 liter bottle into a pitcher marked in mL.", "Read the top: 1,000 mL."], ["Draw 10 boxes of 100 mL in a bar.", "Count in 100s to 1,000."], "“1 liter is 1,000 mL.”",
           [{"k": "convert", "pair": "l-ml", "rows": [1]}, JG(1000)]),
        _S(["Put 10 hundred flats in a row: 1,000.", "Share them into 10 groups: 1 flat each, 100."], ["Draw a bar of 1,000 in 10 parts.", "Each part: 100."], "“1,000 shared into 10 is 100.”",
           [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 10, "each": "?"}]),
        _S(["Lay QR 50 notes in a row.", "Count in 50s: 50, 100, 150, 200."], ["Draw jumps of 50 on a number line.", "The next is 200."], "“Add 50 each time.”",
           [{"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all", "jumps": [[100, 150, "+50"], [150, 200, "+50"]]}]),
    ],
    "ido": [RD(700), RD(750, 1000, 4), HF(650, 600, 700)],
    "wedo": [RD(600, 1000, 5), RD(80, 200, 10), RD(300),
             _S(["Put a sticky note on each of the 4 marks.", "Write 250, 500, 750, 1,000.", "The water is at 500."], ["Draw a bar of 1,000 in 4 parts: 250 each.", "Count 250, 500."],
                "“Count the parts first. Every mark is 250.”", [JG(500, 1000, 250), {"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": "?"}])],
    "youdo": [RD(300), RD(800), IV(5), RD(500, 1000, 4), RD(140, 200, 10), IV(4), HF(500, 400, 600, 1000, 5),
              _S(["Fill a pitcher to 1,000 mL.", "Pour 300 mL into a glass: 700 left.", "Pour 200 mL into a cup: 500 left."], ["Draw a bar of 1,000.", "Cut off 300, then 200.", "The rest: 500."],
                 "“Pours out: the water gets less.”", [{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [300, 200, "?"], "unit": "mL", "answer": 500}, JG(500)])],
    "exit": [RD(400), HF(70, 60, 80, 200, 10)],
})

L["warm4_guides"] = [
    _G26(intro="In this box we multiply 4 by 10.", steps=["Count in 10s 4 times.", "10, 20, 30, 40.", "Write 40."], point="4 × 10 is 4 groups of 10: 4 tens is 40.",
         ell="Frame: “4 tens is 40.”", tier2="4 ten rods.", watch="Writing 14. Response: “4 groups of 10.”", tools=[{"k": "equalgroups", "groups": 4, "each": 10}],
         support=dict(concrete=["Lay out 4 ten rods.", "Count in 10s: 40."], visual=["Draw 4 jumps of 10.", "Read the end: 40."], say="“4 groups of 10 is 40.”",
                      tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[0, 10, "10"], [10, 20, "10"], [20, 30, "10"], [30, 40, "10"]]}])),
    _G26(intro="In this box we divide 20 by 2.", steps=["Share 20 into 2 equal groups.", "10 in each.", "Write 10."], point="Dividing by 2 is halving: 20 shared into 2 equal groups is 10 and 10.",
         ell="Frame: “20 shared into 2 groups is 10.”", tier2="20 counters, 2 plates.", watch="Writing 40 (doubled). Response: “Divide makes groups smaller.”",
         tools=[{"k": "equalgroups", "groups": 2, "each": 10}],
         support=dict(concrete=["Deal 20 counters onto 2 plates.", "Count 1 plate: 10."], visual=["Draw a bar of 20 in 2 parts.", "10 in each."], say="“Share equally into 2.”",
                      tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?"}])),
    _G26(intro="In this box we find the greatest number.", steps=["Look at the hundreds: 6, 6, 1.", "Same hundreds? Look at the tens: 1 and 5.", "651 is the greatest."],
         point="We compare the biggest place first: hundreds, then tens.", ell="Frame: “651 is greater than 615.”", tier2="Build 615 and 651 with base 10.",
         watch="Circling 615 (sees 1 and 5). Response: “Compare the tens.”", tools=[{"k": "pvchart", "digits": 651}],
         support=dict(concrete=["Build 615 and 651 with base 10.", "Same flats. Compare the rods: 5 rods is more."], visual=["Write the numbers in a place value chart.", "Compare column by column."],
                      say="“Hundreds first, then tens.”", tools=[{"k": "compare", "a": 615, "b": 651}])),
    _G26(intro="In this box we add 45 and 26 in columns.", steps=["Ones: 5 + 6 = 11. Write 1, exchange 1 ten.", "Tens: 4 + 2 + 1 = 7.", "Write 71."],
         point="11 ones is 1 ten and 1 one, so the new ten goes in the tens column.", ell="Frame: “45 and 26 make 71.”", tier2="Base 10 on a place value chart.",
         watch="Writing 611. Response: “11 ones: exchange 10 for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 45, "b": 26}],
         support=dict(concrete=["Make 45 and 26 with base 10.", "Join the cubes: 11. Swap 10 for 1 rod.", "Count: 7 rods, 1 cube: 71."], visual=["Draw a number line from 45.", "Jump 20, then 5, then 1."],
                      say="“Ones first. Exchange 10 ones for 1 ten.”", tools=[{"k": "numberline", "from": 40, "to": 75, "step": 5, "labels": "all", "jumps": [[45, 65, "+20"], [65, 70, "+5"], [70, 71, "+1"]]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Liquid volume in milliliters is Grade 3 (3.MD.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 10 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'equalgroups', 'groups': 4, 'each': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 20 ÷ 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[615, 651, 156], answer=651, correct_when='Points to or taps 651: 651', tool={'k': 'pvchart', 'digits': 651}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 26 with your number cards.', choices=[70, 71, 72], answer=71, correct_when='Shows 71 (the number cards): 71'),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'l-ml', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 ÷ 10 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100'),
        dict(mode='say', prompt='Tell me your answer.', frame='b) ___.', correct_when='Says it (or points while the adult says it): b) 200', tool={'k': 'numberline', 'from': 0, 'to': 300, 'step': 50}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': '100 and ___.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 100 mL; 700 mL', tool={'k': 'jug', 'value': 700, 'max': 1000, 'step': 100, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [249, 250, 251], 'answer': 250, 'card': 'number'}, {'prompt': '250 and ___.', 'choices': [749, 750, 751], 'answer': 750, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 250 mL; 750 mL', tool={'k': 'jug', 'value': 750, 'max': 1000, 'step': 250, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[640, 650, 660], answer=650, correct_when='Shows 650 mL (number cards, arrow cards or base ten): 650 mL', tool={'k': 'jug', 'value': 650, 'max': 1000, 'step': 100, 'minor': 1, 'unit': 'ml'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 mL (number cards, arrow cards or base ten): 600 mL', tool={'k': 'jug', 'value': 600, 'max': 1000, 'step': 200, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[70, 80, 90], answer=80, correct_when='Shows 80 mL (the number cards): 80 mL', tool={'k': 'jug', 'value': 80, 'max': 200, 'step': 20, 'minor': 1, 'unit': 'ml'}),
        dict(mode='build', prompt='Use the pitcher to show 300 mL.', correct_when='Builds it: Shade up to the 3rd mark (300 mL).', tool={'k': 'jug', 'value': 300, 'max': 1000, 'step': 100, 'minor': 1, 'unit': 'ml'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 250 · False: each interval is 250 mL, so the volume is 500 mL', tool={'k': 'jug', 'value': 500, 'max': 1000, 'step': 250, 'minor': 1, 'unit': 'ml'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 mL (number cards, arrow cards or base ten): 300 mL', tool={'k': 'jug', 'value': 300, 'max': 1000, 'step': 100, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[700, 800, 900], answer=800, correct_when='Shows 800 mL (number cards, arrow cards or base ten): 800 mL', tool={'k': 'jug', 'value': 800, 'max': 1000, 'step': 100, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 mL ÷ 5 with your number cards.', choices=[100, 200, 300], answer=200, correct_when='Shows 200 mL (number cards, arrow cards or base ten): 200 mL'),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 mL (number cards, arrow cards or base ten): 500 mL', tool={'k': 'jug', 'value': 500, 'max': 1000, 'step': 250, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[130, 140, 150], answer=140, correct_when='Shows 140 mL (number cards, arrow cards or base ten): 140 mL', tool={'k': 'jug', 'value': 140, 'max': 200, 'step': 20, 'minor': 1, 'unit': 'ml'}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['100 mL', '250 mL', '400 mL', '4 mL'], answer='250 mL', correct_when='Points to or taps 250 mL: b) 250 mL'),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 mL (number cards, arrow cards or base ten): 500 mL (halfway between 400 and 600)', tool={'k': 'jug', 'value': 500, 'max': 1000, 'step': 200, 'minor': 1, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 mL (number cards, arrow cards or base ten): 500 mL (1,000 take away 300 is 700; 700 take away 200 is 500)', tool={'k': 'jug', 'value': 500, 'max': 1000, 'step': 100, 'minor': 1, 'unit': 'ml'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 mL (number cards, arrow cards or base ten): 400 mL'),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 mL (the number cards): 70 mL (halfway between 60 and 80)'),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 40, 160, which=[('wedo', 3)])
