"""Grade 5 · Miles and kilometers (US spelling in the title and student text; the WRM step is "Miles and kilometres").
Sources: WRM Y6 Autumn Block 5 (Converting units) Step 4 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). 5 miles is approximately equal to 8 km (≈ means close, not exact), so 1 mile
is longer than 1 km. Convert by scaling both numbers by the same factor on a double number line or a ratio table
(10 miles ≈ 16 km; 40 km ≈ 25 miles), never by adding (the "+ 5" error). Compare distances and speed limits in miles
and km; a 2-step cycling problem. CCSS 5.MD.A.1 as listed on the site; the metric fact 1 km = 1,000 m is kept warm.
Test formats practised: 4-option multiple choice, True / False with "Explain why", &lt; &gt; =, a 2-step word problem
with a working grid. Pictures are our own: mile and km bars, double number lines, ratio tables, road signs. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish,
                        mk_bars, dnl2, ctable, sign, named)

CV = lambda rows: {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": rows}
NL = lambda to, n: {"k": "numberline", "from": 0, "to": to, "step": to // n, "labels": "all"}
GR = {"k": "grid", "cols": 12, "rows": 8}
MB = {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}
DNL = lambda m, to: {"k": "numberline", "from": 0, "to": to, "step": 8, "labels": "all", "marks": [m]}
MK = lambda rows: ctable(["miles", "km"], rows, cw=[200, 200])

WARM4 = [
    calc("8 × 7 =", "56", "Multiply", "fluency"),
    Wm(wq("Complete.", None, None) + fr("2 km = {B} m"), "2,000", "2 km = ___ m", "Convert metric units", "last week"),
    Wm(wq("Compare. Write <, > or =.", None, None) + fr("0.46 {B} 0.6"), "<", "0.46 ___ 0.6", "Decimals", "last term"),
    Wm(wq("Complete.", None, None) + fr("3 feet = {B} inches"), "36", "3 feet = ___ inches", "Customary length", "last month"),
]

L = dict(
    id="G5_Miles_and_kilometres", warm_h=30, check_h=46,
    tools=["convert", "numberline", "barmodel", "grid"],
    grade="Grade 5",
    title="Miles and kilometers",
    slug="g5-miles-and-kilometres",  # old title "Miles and kilometres" (UK spelling): the slug keeps the live URL
    ican="I can use 5 miles ≈ 8 km to convert between miles and kilometers.",
    ccss="5.MD.A.1",
    wrm="WRM Year 6 · Autumn Block 5 · Step 4",
    prereq=[
        calc("5 × 4 =", "20", "Multiply", "check"),
        calc("8 × 4 =", "32", "Multiply", "check"),
        dict(q=wq("Circle what ≈ means.", None, None) + choices(["exactly equal to", "approximately equal to"]), a="approximately equal to",
             slide="What does ≈ mean: exactly equal to or approximately equal to?"),
    ],
    intro=dict(
        vocab=[("mile", "a long distance: about 1.6 km"), ("kilometer (km)", "1,000 meters"), ("≈", "approximately equal to: close, not exact")],
        svg=mk_bars(),
        rule="5 miles ≈ 8 km. Multiply or divide both numbers by the same number. Never add.",
        stem="5 miles ≈ 8 km, so ___ miles ≈ ___ km.",
    ),
    ido=[
        dict(prompt="Use the bars. Circle True or False. 1 mile is longer than 1 km.", wide=True, svg=mk_bars(w=600), work=TF, a="True",
             notes="5 mile bars fill the same length as 8 km bars, so each mile bar is longer than each km bar."),
        dict(prompt="Complete. Use the double number line.", wide=True,
             svg=dnl2([0, 5, 10, 15], [0, 8, 16, None]), work=fr("15 miles ≈ {B} km"), a="24",
             notes="15 is 5 × 3, so multiply 8 by 3 too: 24. Do the same to both numbers."),
        dict(prompt="Convert 40 km to miles. Use the table.", svg=MK([[5, 8], [None, 40]]), work=fr("40 km ≈ {B} miles"), a="25",
             notes="8 × 5 = 40, so multiply 5 by 5 too: 25 miles. Find the scale factor from the km."),
    ],
    wedo=[
        dict(prompt="Convert 10 miles to km.", svg=MK([[5, 8], [10, None]]), work=fr("{B} km"), a="16"),
        dict(prompt="Convert 160 km to miles.", svg=None, multistep=True, work_grid=True, work=fr("{B} miles"), a="100 (8 × 20 = 160, 5 × 20 = 100)"),
        dict(prompt="Huda says: “5 miles ≈ 8 km, so 10 miles ≈ 13 km.” Circle True or False. Explain why.", wide=True, svg=None,
             work=TF + fr("10 miles ≈ {B} km"), a="False: she added 5; double both: 16 km"),
        dict(prompt="Road A has a 30 miles per hour limit. Road B has a 50 km per hour limit. Circle the higher speed.", wide=True,
             svg=named([sign(30, "mph"), sign(50, "km/h")], ["Road A", "Road B"]), work=fr("30 miles ≈ {B} km") + choices(["Road A", "Road B"]),
             a="48; Road B (50 km per hour is more than about 48 km per hour)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=None, work=fr("5 miles ≈ {B} km"), a="8"),
        dict(stars=1, prompt="Use the double number line.", wide=True,
             svg=dnl2([0, 5, 10, 15, 20], [0, 8, 16, 24, None]), work=fr("20 miles ≈ {B} km"), a="32"),
        dict(stars=1, prompt="Circle the true sentence.", wide=True, svg=None,
             work=mc(["1 km is longer than 1 mile.", "1 mile is longer than 1 km.", "1 mile = 1 km.", "2 km is longer than 2 miles."]), a="b) 1 mile is longer than 1 km."),
        dict(stars=2, prompt="Convert 640 km to miles.", svg=None, multistep=True, work_grid=True, work=fr("{B} miles"), a="400"),
        dict(stars=2, prompt="Convert 45 miles to km.", svg=None, multistep=True, work_grid=True, work=fr("{B} km"), a="72 (× 9)"),
        dict(stars=2, prompt="Convert 2.5 miles to km.", svg=MK([[5, 8], [2.5, None]]), work=fr("{B} km"), a="4 (half of each)"),
        dict(stars=3, prompt="Ali cycles 15 miles on Monday. He cycles 32 km on Tuesday. 1. Convert 15 miles to km. 2. Find the total in km.",
             multistep=True, work=True, a="56 km (15 miles ≈ 24 km; 24 + 32 = 56)"),
        dict(stars=3, prompt="Which is farther: 50 miles or 75 km? Explain why.", svg=None, wide=True,
             work=fr("50 miles ≈ {B} km") + choices(["50 miles", "75 km"]), a="50 miles (≈ 80 km, more than 75 km)"),
    ],
    exit=[
        dict(wide=True, prompt="5 miles ≈ 8 km. Convert 20 miles to km.", svg=None, work=fr("20 miles ≈ {B} km"), a="32"),
        dict(wide=True, prompt="Convert 40 km to miles.", svg=None, work=fr("40 km ≈ {B} miles"), a="25"),
    ],
)
L["student_intro"] = "In this lesson we will use 5 miles ≈ 8 km to convert between miles and kilometers."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a meter stick for box 2, a place value chart for box 3 and a ruler in inches for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 5 · Step 4 · Miles and kilometers"
L["guide_url"] = "https://drive.google.com/file/d/1fmDdJ277G-MgA9SlUXVMPb6zfTA9Rskh/view"
L["guide"] = guide(
    one="5 miles is approximately equal to 8 km, and we convert by multiplying or dividing both numbers by the same scale factor: “5 miles ≈ 8 km, so ___ miles ≈ ___ km.”",
    dnm="scale both numbers, never add: 10 miles is 5 × 2, so 8 × 2 = 16 km (not 13). ≈ means approximately: miles and km are close, not exact.",
    model="Two bars (5 mile blocks over 8 km blocks), a double number line (miles over km) and a ratio table.",
    avoid="Saying 1 km is longer than 1 mile; writing = for this conversion; using 1.6 before the 5 : 8 fact is secure.",
    strands=["multiply (fluency)", "convert metric units (last week)", "decimals (last term)", "customary length (last month)"],
    checks=["5 × 4 = 20.", "8 × 4 = 32.", "≈ means approximately equal to."],
    gate="if students think a kilometer is longer than a mile, stop: show the bars (5 mile blocks = 8 km blocks) before any calculating.",
    vocab=[("mile", "about 1.6 km"), ("kilometer (km)", "1,000 meters"), ("≈", "approximately equal to")],
    words=["“Which is longer, 1 mile or 1 km? How do you know?”", "“What did you do to the 5? Do the same to the 8.”",
           "“Is it exact or approximate?”"],
    routine="Read it, find the fact 5 ≈ 8, find the scale factor, scale both, say the sentence.",
    route=["Context: some countries use miles, most use km.", "Teach ≈ and the fact 5 miles ≈ 8 km with the bars.",
           "1 mile is longer than 1 km (the bars).", "Miles to km: scale both on a double number line (× 2, × 3).",
           "Km to miles: find the factor from the km (40 = 8 × 5).", "Contrast with the + 5 error; compare speed limits."],
    ido_watch=["<b>Adds 5 to both (10 miles ≈ 13 km):</b> “What did you do to the 5? Do the same to the 8.”",
               "<b>Multiplies the km by 5 for 40 km:</b> “40 is the km. How many 8s make 40?”"],
    talk="Partner A says the miles, partner B finds the factor and says the km: “10 miles ≈ 16 km.” Swap.",
    wedo_watch=["<b>Says 30 miles per hour is less than 50 km per hour without converting:</b> “Convert to the same unit first.”",
                "<b>Writes = instead of ≈:</b> “It is close, not exact: use ≈.”"],
    stuck="Give the ratio table with 5 and 8 at the top. Build the next row × 2 with them, then return to the problem.",
    indep="Check every student's first ★ problem within 2 minutes. Bars and a blank double number line on every desk. Read each question aloud.",
    skip="Protect: 5 miles ≈ 8 km and scaling both numbers. Leave the cycling problem and Explain items until scaling is secure.",
    exits=["32: scales miles to km (× 4).", "25: reverses the direction (40 = 8 × 5)."],
    show="Show 40 km. “How many 8s make 40? So how many 5s?”",
    stems="“5 miles ≈ 8 km, so ___ miles ≈ ___ km.” “I multiplied both numbers by ___.” “1 mile is longer than 1 km.”",
    support="Mile and km bars, a double number line, a ratio table, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mile, kilometer, approximately equal to.",
                      point="5 mile blocks cover the same distance as 8 km blocks, so each mile is longer and 5 miles ≈ 8 km.",
                      ell="Point to the ≈ sign: “approximately equal to: close, not exact.” Students echo and trace the sign.",
                      student="“5 miles is approximately equal to 8 kilometers.” Rehearse: choral, partner, on your own.",
                      tier2="Lay 5 long strips (miles) over 8 short strips (km) so the ends line up.",
                      watch="Students who think 1 km is longer. Response: “Count the blocks: fewer miles fill the same length.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply 5 by 4.", "4 groups of 5 is 20.", ["Count in 5s 4 times.", "Write 20."], "Frame: “5 × 4 = 20.”",
          "Use a multiplication chart.", "Writing 9 (5 + 4). Response: “4 groups of 5.”", tools=[{"k": "multchart", "col": 5, "hit": [4, 5]}, {"k": "array", "rows": 4, "cols": 5}]),
        N("In this problem we multiply 8 by 4.", "4 groups of 8 is 32: double 8 is 16, double again 32.", ["Double 8: 16.", "Double 16: 32."], "Frame: “8 × 4 = 32.”",
          "Use a multiplication chart.", "Writing 12. Response: “4 groups of 8.”", tools=[{"k": "multchart", "col": 8, "hit": [4, 8]}, {"k": "array", "rows": 4, "cols": 8}]),
        N("In this problem we read the ≈ sign.", "≈ means close, not exact.", ["Look at the wavy lines.", "Wavy means about.", "Circle approximately equal to."],
          "Frame: “≈ means approximately equal to.”", "Compare = and ≈ on cards.", "Circling exactly. Response: “The lines are wavy: about.”"),
    ],
    "ido": [
        N("In this problem we compare a mile and a km.", "5 miles fill the same length as 8 km, so each mile is longer.",
          ["Count the mile blocks: 5.", "Count the km blocks: 8.", "Same length: fewer, longer blocks.", "Circle True."],
          "Frame: “1 mile is longer than 1 km.”", "Lay strips on the bars.", "Circling False (8 is more). Response: “Fewer blocks fill the same length, so each is longer.”",
          say="“Which block is longer? How do you know?”", tools=[MB]),
        N("In this problem we scale on a double number line.", "15 is 5 × 3, so the km is 8 × 3 = 24.", ["Find the factor: 5 × 3 = 15.", "Do the same to 8: 8 × 3.", "Write 24."],
          "Frame: “5 miles ≈ 8 km, so 15 miles ≈ 24 km.”", "Count the jumps on the line.", "Writing 18 (15 + 3). Response: “Multiply, do not add.”",
          tools=[CV([5, 10, 15]), NL(15, 3)]),
        N("In this problem we convert km to miles.", "40 km is 8 × 5, so the miles are 5 × 5 = 25.", ["Find the factor: 8 × 5 = 40.", "Do the same to 5: 5 × 5.", "Write 25."],
          "Frame: “40 km ≈ 25 miles.”", "Use the ratio table.", "Writing 64 (40 × 1.6). Response: “40 is the km. Go the other way.”", tools=[CV([5, 25])]),
    ],
    "wedo": [
        N("In this problem we double both.", "10 is 5 × 2, so the km is 8 × 2 = 16.", ["Factor: × 2.", "8 × 2 = 16."], "Frame: “10 miles ≈ 16 km.”",
          "Use the table.", "Writing 13. Response: “Double both.”", tools=[CV([5, 10])]),
        N("In this problem we convert km to miles.", "160 = 8 × 20, so the miles are 5 × 20 = 100.", ["Find the factor: 160 ÷ 8 = 20.", "5 × 20 = 100.", "Write 100."],
          "Frame: “100 miles ≈ 160 km.”", "Use 16 = 8 × 2 first, then × 10.", "Writing 256. Response: “Is 160 the miles or the km?”", tools=[CV([5, 100])]),
        N("In this problem we check Huda’s idea.", "She added 5 to both. Scaling: 10 is 5 × 2, so 8 × 2 = 16.", ["10 = 5 × 2.", "8 × 2 = 16.", "Circle False."],
          "Frame: “Huda is wrong because we multiply, not add.”", "Show the bars: 2 sets of 5 miles over 2 sets of 8 km.", "Agreeing. Response: “Is 10 miles 2 sets of 5 miles?”",
          tools=[CV([5, 10])]),
        N("In this problem we compare speeds.", "30 miles ≈ 48 km, so 30 miles per hour is a bit less than 50 km per hour.",
          ["30 = 5 × 6.", "8 × 6 = 48.", "Compare 48 and 50.", "Circle Road B."], "Frame: “50 km per hour is faster than 30 miles per hour.”",
          "Use the ratio table.", "Circling A (30 miles sounds far). Response: “Convert to km first.”", tools=[CV([5, 30])]),
    ],
    "youdo": [
        N("In this problem we write the fact.", "5 miles ≈ 8 km.", ["Say the fact.", "Write 8."], "Frame: “5 miles ≈ 8 km.”", "Show the bars.",
          "Writing 5. Response: “Look at the km bars.”", tell="“5 miles ≈ 8 km is the key fact.”", tools=[CV([5])]),
        N("In this problem we use a double number line.", "20 = 5 × 4, so 8 × 4 = 32.", ["Factor: × 4.", "8 × 4 = 32."], "Frame: “20 miles ≈ 32 km.”",
          "Count the jumps of 8.", "Writing 28. Response: “Count on in 8s.”", tell="“Count on in 8s on the km line.”", tools=[CV([5, 10, 15, 20])]),
        N("In this problem we choose the true sentence.", "1 mile is longer than 1 km.", ["Read all 4.", "Think of the bars.", "Circle b."],
          "Frame: “1 mile is longer than 1 km.”", "Show the bars.", "Circling a. Response: “Fewer miles fill the same length.”", tell="“Read all 4 sentences first.”", tools=[MB]),
        N("In this problem we convert km to miles.", "640 = 8 × 80, so 5 × 80 = 400.", ["640 ÷ 8 = 80.", "5 × 80 = 400."], "Frame: “400 miles ≈ 640 km.”",
          "Use 64 = 8 × 8 first.", "Writing 1,024. Response: “640 is the km.”", tell="“Find the factor from the km.”", tools=[CV([5, 400])]),
        N("In this problem we convert miles to km.", "45 = 5 × 9, so 8 × 9 = 72.", ["45 ÷ 5 = 9.", "8 × 9 = 72."], "Frame: “45 miles ≈ 72 km.”",
          "Use a multiplication chart.", "Writing 48 (45 + 3). Response: “Multiply both.”", tell="“Find the factor first.”", tools=[CV([5, 45])]),
        N("In this problem we halve both.", "2.5 is half of 5, so half of 8 is 4.", ["2.5 = 5 ÷ 2.", "8 ÷ 2 = 4."], "Frame: “2.5 miles ≈ 4 km.”",
          "Fold the bars in half.", "Writing 5.5. Response: “Do the same to both: halve.”", tell="“You can divide both too.”", tools=[CV([2.5, 5])]),
        N("In this problem we do 2 steps.", "15 miles ≈ 24 km; 24 + 32 = 56 km.", ["Convert: 15 = 5 × 3, 8 × 3 = 24.", "Add: 24 + 32 = 56."],
          "Frame: “Ali cycles about 56 km.”", "Use a table on the grid.", "Adding 15 + 32. Response: “Make the units the same first.”",
          tell="“Do step 1, then step 2.”", reveals="Converts before adding. Skip if overloaded.", tools=[CV([5, 15]), GR]),
        N("In this problem we compare distances.", "50 miles ≈ 80 km, more than 75 km.", ["50 = 5 × 10, 8 × 10 = 80.", "Compare 80 and 75.", "Circle 50 miles."],
          "Frame: “50 miles is farther because it is about 80 km.”", "Use the table.", "Circling 75 km (75 > 50). Response: “Change to the same unit.”",
          tell="“Change to the same unit, then compare.”", tools=[CV([5, 50])]),
    ],
    "exit": [
        N("In this problem we convert miles to km.", "20 = 5 × 4; 8 × 4 = 32.", ["Find the factor.", "Scale 8."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 23. Note it.", reveals="Scales miles to km."),
        N("In this problem we convert km to miles.", "40 = 8 × 5; 5 × 5 = 25.", ["Find the factor from the km.", "Scale 5."], "Read the question aloud.",
          "Read aloud.", "Writing 64. Note it.", reveals="Reverses the direction."),
    ],
})
finish(L)


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


_add_support(L, {
    "prereq": [
        _S(["Make 4 groups of 5 cubes.", "Count in 5s: 5, 10, 15, 20."], ["Draw an array 4 rows of 5.", "Count the rows in 5s."],
           "“5 × 4 is 4 equal groups of 5.”", [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}]),
        _S(["Make 4 groups of 8 cubes.", "Put 2 groups together: 16. Double: 32."], ["Draw 4 bars of 8.", "Double 8 is 16, double 16 is 32."],
           "“× 4 is double, then double again.”", [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32}]),
        _S(["Show 2 cards: = and ≈.", "Hold 2 pencils that are nearly the same: “about the same”.", "Hold 2 the same: “equal”."],
           ["Draw = with straight lines: exact.", "Draw ≈ with wavy lines: close, not exact."],
           "“Wavy lines mean about. ≈ is approximately equal to.”", [MB]),
    ],
    "ido": [
        _S(["Lay 5 long paper strips (miles) end to end.", "Lay 8 short strips (km) under them.", "The ends line up: each long strip is longer."],
           ["Draw 5 mile blocks over 8 km blocks, the same length.", "Point to 1 mile block and 1 km block."],
           "“Fewer blocks fill the same length, so each mile is longer.”", [MB]),
        _S(["Make a 5-mile strip and an 8-km strip, the same length.", "Lay 3 of each end to end.", "Count the km: 8, 16, 24."],
           ["Double number line: miles 0, 5, 10, 15 on top.", "km 0, 8, 16, 24 below. 15 is 3 jumps, so 24."],
           "“3 jumps of 5 miles is 3 jumps of 8 km.”", [CV([5, 10, 15]), DNL(24, 24)]),
        _S(["Lay out 8-km strips until you reach 40 km: 5 strips.", "Under each, a 5-mile strip.", "Count the miles: 5, 10, 15, 20, 25."],
           ["Ratio table: 5 miles, 8 km.", "8 × 5 = 40, so 5 × 5 = 25."],
           "“We find how many 8s make 40. That many 5s too.”", [CV([5, 25]), DNL(40, 40)]),
    ],
    "wedo": [
        _S(["Lay 2 five-mile strips over 2 eight-km strips.", "Count the km: 8, 16."], ["Ratio table: 5 → 8, 10 → ?", "× 2 on both: 16."],
           "“Double the miles, double the km.”", [CV([5, 10]), DNL(16, 16)]),
        _S(["One strip pair is 5 miles and 8 km.", "160 km is 20 eight-km strips (16 is 2 strips; 160 is 10 times that).", "20 five-mile strips: 100 miles."],
           ["Ratio table: 8 km → 5 miles; × 20: 160 km → 100 miles.", "Check: 8 × 20 = 160."],
           "“Find how many 8s make 160. Do the same to 5.”", [CV([5, 100]), {"k": "barmodel", "mode": "group", "total": 160, "each": 8, "groups": "?", "answer": 20}]),
        _S(["Lay 2 five-mile strips over 2 eight-km strips.", "The km line reaches 16, not 13.", "Adding 5 does not keep the pairs."],
           ["Double number line 0 to 10 miles over 0 to 16 km.", "Mark 13: it is short of the line's end."],
           "“We multiply both by 2. We never add.”", [CV([5, 10]), {"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": [0, 8, 13, 16], "marks": [13, 16]}]),
        _S(["Lay 6 pairs of strips: 30 miles over 48 km.", "Put a 50-km mark just past the end.", "50 km per hour goes a bit farther each hour."],
           ["Ratio table: 5 → 8, × 6: 30 → 48.", "Compare 48 km and 50 km on a number line."],
           "“Change to the same unit, then compare.”", [CV([5, 30]), {"k": "numberline", "from": 40, "to": 52, "step": 1, "labels": "all", "marks": [48, 50]}]),
    ],
    "youdo": [
        _S(["Lay 5 mile strips over 8 km strips.", "Read the km: 8."], ["Draw the 2 bars, 5 blocks over 8 blocks.", "Write 5 miles ≈ 8 km."],
           "“5 miles is about 8 km.”", [CV([5]), MB]),
        _S(["Lay 4 pairs of strips.", "Count the km in 8s: 8, 16, 24, 32."], ["Double number line: 20 miles is 4 jumps.", "4 jumps of 8: 32."],
           "“4 jumps of 5 miles is 4 jumps of 8 km.”", [CV([5, 10, 15, 20]), DNL(32, 32)]),
        _S(["Lay a mile strip next to a km strip.", "Which is longer? The mile."], ["Draw 1 mile bar and 1 km bar.", "Mark the mile bar longer."],
           "“1 mile is about 1.6 km, so a mile is longer.”", [MB]),
        _S(["One pair: 5 miles and 8 km.", "64 = 8 × 8, so 640 = 8 × 80.", "80 pairs: 5 × 80 = 400 miles."],
           ["Ratio table: 8 km → 5 miles; × 80: 640 km → 400 miles."],
           "“How many 8s make 640? That many 5s.”", [CV([5, 400]), {"k": "barmodel", "mode": "group", "total": 640, "each": 8, "groups": "?", "answer": 80}]),
        _S(["One pair: 5 miles and 8 km.", "45 miles is 9 pairs (45 ÷ 5 = 9).", "9 lots of 8 km: 72."],
           ["Ratio table: 5 → 8; × 9: 45 → 72."], "“Find the factor from the miles: 45 = 5 × 9.”",
           [CV([5, 45]), {"k": "multchart", "col": 8, "hit": [9, 8]}]),
        _S(["Fold a 5-mile strip in half: 2.5 miles.", "Fold the 8-km strip in half: 4 km."], ["Ratio table: 5 → 8; ÷ 2: 2.5 → 4."],
           "“Half the miles, half the km.”", [CV([2.5, 5]), {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [4]}]),
        _S(["Lay 3 pairs of strips: 15 miles over 24 km.", "Add a 32 km strip on Tuesday.", "Count the km in all: 24 + 32 = 56."],
           ["Bar model: Monday 24 km, Tuesday 32 km, total ?", "24 + 32 = 56 km."],
           "“Make both days km first. Then add.”", [CV([5, 15]), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [24, 32], "unit": "km", "answer": 56}]),
        _S(["Lay 10 pairs of strips: 50 miles over 80 km.", "Put a 75 km mark: it is before the end."],
           ["Ratio table: × 10: 50 miles → 80 km.", "Number line: 75 is less than 80."],
           "“Change to km, then compare 80 and 75.”", [CV([5, 50]), {"k": "numberline", "from": 70, "to": 82, "step": 1, "labels": "all", "marks": [75, 80]}]),
    ],
    "exit": [
        _S(["Lay 4 pairs of strips.", "Count the km in 8s: 32."], ["Double number line: 4 jumps.", "4 × 8 = 32."],
           "“4 jumps of 5 miles is 4 jumps of 8 km.”", [CV([5, 20]), DNL(32, 32)]),
        _S(["Lay 8-km strips to 40 km: 5 strips.", "5 mile strips: 25 miles."], ["Ratio table: 8 × 5 = 40, 5 × 5 = 25."],
           "“How many 8s make 40? That many 5s.”", [CV([5, 25]), DNL(40, 40)]),
    ],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply 8 × 7.", steps=["Think 8 × 5 = 40.", "Add 2 more 8s: 16.", "40 + 16 = 56."],
          point="7 groups of 8 is 5 groups of 8 and 2 groups of 8.", ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart: column 7, row 8.",
          watch="Writing 54 or 63. Response: “5 eights is 40. Add 2 eights.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7}],
          support=_S(["Make 8 rows of 7 counters.", "Count 5 rows (35), then 3 rows (21): 56."], ["Draw an array 8 by 7.", "Split it into 5 rows and 3 rows."],
                     "“8 × 7 is 8 equal rows of 7.”", [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}])),
    _gd_s(intro="In this box we change 2 km to meters.", steps=["1 km = 1,000 m.", "2 km = 2 × 1,000.", "Write 2,000."],
          point="Kilo means 1,000, so each km is 1,000 m.", ell="Frame: “2 km is ___ m.”", tier2="Conversion table km to m.",
          watch="Writing 200 or 20. Response: “1 km is 1,000 m.”", tools=[{"k": "convert", "pair": "km-m", "rows": [1, 2]}],
          support=_S(["1 km is 1,000 big steps.", "2 km is 2 lots of 1,000 steps."], ["Draw 2 bars of 1,000 m.", "Add: 2,000 m."],
                     "“Each km is 1,000 m.”", [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 1000, "total": "?", "unit": "m", "answer": 2000}])),
    _gd_s(intro="In this box we compare 0.46 and 0.6.", steps=["Write both with hundredths: 0.46 and 0.60.", "Compare the tenths: 4 and 6.", "4 tenths is less: write <."],
          point="We compare the biggest place first: 4 tenths is less than 6 tenths.", ell="Frame: “0.46 is less than 0.6.”", tier2="Decimal grid: shade 46 and 60 hundredths.",
          watch="Writing > because 46 is more than 6. Response: “Compare the tenths first.”",
          tools=[{"k": "decimalgrid", "shaded": 46}, {"k": "decimalgrid", "shaded": 60}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.46"}],
          support=_S(["Show 0.46 and 0.6 with place value counters.", "Line up the tenths: 4 and 6.", "6 tenths is more."],
                     ["Shade 0.46 on one hundred grid, 0.6 on another.", "0.6 covers more squares."], "“We compare the tenths first.”",
                     [{"k": "decimalgrid", "shaded": 46}, {"k": "decimalgrid", "shaded": 60}])),
    _gd_s(intro="In this box we change 3 feet to inches.", steps=["1 foot = 12 inches.", "3 feet = 3 × 12.", "Write 36."],
          point="Each foot is 12 inches, so 3 feet is 3 groups of 12.", ell="Frame: “3 feet is ___ inches.”", tier2="A 12-inch ruler, laid 3 times.",
          watch="Writing 30 (10 each). Response: “1 foot is 12 inches.”", tools=[{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}],
          support=_S(["Lay a 12-inch ruler 3 times end to end.", "Count: 12, 24, 36."], ["Draw 3 bars of 12 inches.", "12 + 12 + 12 = 36."],
                     "“3 feet is 3 groups of 12 inches.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "inches", "answer": 36}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# doublenumberline convert ratiotable numberline barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 1000, "total": "?", "unit": "m", "answer": 2000}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000]]}],
        [{"k": "decimalgrid", "shaded": 46}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.46"}, {"k": "thousandgrid", "shaded": 460}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "inches", "answer": 36}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 36, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24], [3, 36]]}],
    ],
    "prereq": [
        [{"k": "multchart", "col": 5, "hit": [4, 5]}, {"k": "array", "rows": 4, "cols": 5}, {"k": "counters", "n": 20, "rows": 5}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32}, {"k": "multchart", "col": 8, "hit": [4, 8]}, {"k": "barbuilder", "story": "8 × 4 =", "target": {"mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}, {"k": "barbuilder", "story": "Circle what ≈ means. exactly equal to approximately equal to", "target": {"mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km", "k": "barmodel"}}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}, {"k": "barbuilder", "story": "Use the bars. Circle True or False. 1 mile is longer than 1 km.", "target": {"mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km", "k": "barmodel"}}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 15, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 24, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16], [15, 24]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10, 15]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [10, 16], [15, 24]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 25, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 40, "step": 8, "label": "km"}, "pairs": [[5, 8], [25, 40]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 25]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [25, 40]], "moves": True}],
    ],
    "wedo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 16, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [10, 16]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 160, "step": 8, "label": "km"}, "pairs": [[5, 8], [100, 160]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 100]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [100, 160]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 16, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [10, 16]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 30, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 48, "step": 8, "label": "km"}, "pairs": [[5, 8], [30, 48]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 30]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [30, 48]], "moves": True}],
    ],
    "youdo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 8, "step": 8, "label": "km"}, "pairs": [[5, 8]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 20, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 32, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16], [15, 24], [20, 32]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10, 15, 20]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [10, 16], [15, 24], [20, 32]], "moves": True}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}, {"k": "barbuilder", "story": "Circle the true sentence.", "target": {"mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km", "k": "barmodel"}}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 400, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 640, "step": 8, "label": "km"}, "pairs": [[5, 8], [400, 640]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 400]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [400, 640]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 45, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 72, "step": 8, "label": "km"}, "pairs": [[5, 8], [45, 72]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 45]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [45, 72]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 8, "step": 8, "label": "km"}, "pairs": [[2.5, 4.0], [5, 8]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [2.5, 5]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[2.5, 4], [5, 8]], "moves": True}],
        [{"k": "barbuilder", "story": "Ali cycles 15 miles on Monday. He cycles 32 km on Tuesday. 1. Convert 15 miles to km. 2. Find the total in km.", "target": {"mode": "partwhole", "whole": "?", "parts": [24, 32], "unit": "km", "answer": 56, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [24, 32], "unit": "km", "answer": 56}, {"k": "doublenumberline", "top": {"from": 0, "to": 15, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 24, "step": 8, "label": "km"}, "pairs": [[5, 8], [15, 24]]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 50, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 80, "step": 8, "label": "km"}, "pairs": [[5, 8], [50, 80]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 50]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [50, 80]], "moves": True}],
    ],
    "exit": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 20, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 32, "step": 8, "label": "km"}, "pairs": [[5, 8], [20, 32]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 20]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [20, 32]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 25, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 40, "step": 8, "label": "km"}, "pairs": [[5, 8], [25, 40]]}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 25]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [25, 40]], "moves": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 7}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 1000, "total": "?", "unit": "m", "answer": 2000}, {"k": "convert", "pair": "km-m", "rows": [1, 2]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.46"}, {"k": "decimalgrid", "shaded": 46}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "inches", "answer": 36}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "5", "cols": ["O"]}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 8, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}, {"k": "barbuilder", "story": "Circle what ≈ means. exactly equal to approximately equal to", "target": {"mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km", "k": "barmodel"}}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}, {"k": "barbuilder", "story": "Use the bars. Circle True or False. 1 mile is longer than 1 km.", "target": {"mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km", "k": "barmodel"}}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10, 15]}, {"k": "doublenumberline", "top": {"from": 0, "to": 15, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 24, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16], [15, 24]]}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 25]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [25, 40]], "moves": True}),
    ],
    "wedo": [
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [10, 16]], "moves": True}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 100]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [100, 160]], "moves": True}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 16, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16]]}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 30]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [30, 48]], "moves": True}),
    ],
    "youdo": [
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10, 15, 20]}, {"k": "doublenumberline", "top": {"from": 0, "to": 20, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 32, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16], [15, 24], [20, 32]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "1 mile", "value": 1.6}, {"label": "1 km", "value": 1}], "unit": "km"}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 400]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [400, 640]], "moves": True}),
        ({"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [45, 72]], "moves": True}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [2.5, 5]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[2.5, 4], [5, 8]], "moves": True}),
        ({"k": "areatiles", "cols": 12, "rows": 8}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [24, 32], "unit": "km", "answer": 56}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 50]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [50, 80]], "moves": True}),
    ],
    "exit": [
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 20]}, {"k": "doublenumberline", "top": {"from": 0, "to": 20, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 32, "step": 8, "label": "km"}, "pairs": [[5, 8], [20, 32]]}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 25]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [25, 40]], "moves": True}),
    ],
})
