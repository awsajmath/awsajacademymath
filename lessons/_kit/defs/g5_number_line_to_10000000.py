"""G5 · Number line to 10,000,000.
Sources: WRM Y6 Autumn Block 1 (Place value) Step 5 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Each interval on a number line is worth (end − start) ÷ number of intervals; count the spaces, not
the marks. Then count on to label, read and mark numbers; the midpoint helps to estimate (the midpoint of 3,000,000 and
4,000,000 is 3,500,000, not 3,050,000). Lines have 10, 5 or 4 intervals. Pictures are our own number lines with red
arrows and answer boxes. Test formats practised: multiple choice, True / False with Explain. Year build yb77."""
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nl, W, wb)

NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
EACH = f"Each interval is worth {wb(9)}."
ARR = f"The arrow points to {wb(9)}."

WARM4 = [
    calc("8 × 8 =", "64", "Times tables", "fluency"),
    Wm(wq("Convert to minutes.", None, "5 hours = {B} minutes"), "300", "5 hours = ___ minutes", "Time", "last week"),
    calc("4,108 − 1,659 =", "2,449", "Subtraction", "last month"),
    Wm(wq("Circle the obtuse angle.") + choices(["45°", "90°", "120°"]), "120°", "Circle the obtuse angle: 45°, 90°, 120°", "Angles", "last term"),
]

L = dict(
    id="G5_Number_line_to_10000000", warm_h=30, check_h=46,
    tools=["numberline", "pvchart"],
    grade="Grade 5",
    title="Number line to 10,000,000",
    ican="I can read and mark numbers on number lines to 10,000,000.",
    ccss="5.NBT.A.1",
    wrm="WRM Year 6 · Autumn Block 1 · Step 5",
    prereq=[
        dict(q=big("10,000,000 ÷ 10 = {B}"), a="1,000,000", slide="10,000,000 ÷ 10 = ___"),
        dict(q=big("1,000,000 ÷ 2 = {B}"), a="500,000", slide="1,000,000 ÷ 2 = ___"),
        dict(q=big("1,000,000 ÷ 10 = {B}"), a="100,000", slide="1,000,000 ÷ 10 = ___"),
    ],
    intro=dict(
        vocab=[("interval", "the space between 2 marks"), ("difference", "end − start"), ("midpoint", "halfway")],
        svg=nl(0, 10000000, 10, labels="ends", hl=(0, 0)),
        rule="The difference is 10,000,000 − 0 = 10,000,000. There are 10 intervals. 10,000,000 ÷ 10 = 1,000,000. Each interval is worth 1,000,000.",
        stem="The difference is ___. There are ___ intervals. Each interval is worth ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find the value of each interval.", svg=nl(0, 10000000, 10, labels="ends", hl=(0, 0)), work=fr(EACH), a="1,000,000",
             notes="Difference 10,000,000. Count the spaces: 10. Each is 1,000,000."),
        dict(wide=True, prompt="Write the number at the arrow.", svg=nl(0, 1000000, 10, labels="ends", arrows=(700000,)), work=frs(EACH, ARR), a="100,000; 700,000",
             notes="Same structure, smaller scale: 1,000,000 ÷ 10 = 100,000. Count up 7."),
        dict(wide=True, prompt="Write the number at the arrow.", svg=nl(0, 10000000, 5, labels="ends", arrows=(6000000,)), work=frs(EACH, ARR), a="2,000,000; 6,000,000",
             notes="Only 5 intervals: 10,000,000 ÷ 5 = 2,000,000. Count up 3: 6,000,000."),
    ],
    wedo=[
        dict(wide=True, prompt="Label the marks.", svg=nl(5000000, 10000000, 4, labels="ends", boxes=(1, 2, 3), fs=22), work=fr(EACH),
             a="1,250,000; 6,250,000, 7,500,000, 8,750,000", notes="Difference 5,000,000. 4 intervals: 1,250,000 each."),
        dict(wide=True, prompt="Estimate the number at the arrow.", svg=nl(1000000, 2000000, 1, labels="ends", arrows=(1500000,)), work=fr(f"The arrow is about {wb(9)}."),
             a="1,500,000", notes="The arrow is halfway between 1,000,000 and 2,000,000: the midpoint, 1,500,000."),
        dict(wide=True, prompt="Amna says: “The midpoint of 3,000,000 and 4,000,000 is 3,050,000.” Circle True or False. Explain.",
             svg=nl(3000000, 4000000, 10, labels="ends"), work=TF + fr(f"The midpoint is {wb(9)}."), a="False. 3,500,000",
             notes="Half of 1,000,000 is 500,000, not 50,000. 3,000,000 + 500,000 = 3,500,000."),
        dict(wide=True, prompt="The line goes from 0 to 10,000,000 in 5 equal parts. Is the arrow at 7,500,000? Circle it.",
             svg=nl(0, 10000000, 5, labels="ends", arrows=(8000000,)), work=mc(["Yes, 7,500,000", "No, 8,000,000", "No, 4,000,000"]), a="b) No, 8,000,000",
             notes="10,000,000 ÷ 5 = 2,000,000. The arrow is on the 4th mark: 8,000,000."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the number at the arrow.", svg=nl(0, 10000000, 10, labels="ends", arrows=(4000000,)), work=fr(ARR), a="4,000,000"),
        dict(stars=1, wide=True, prompt="Write the number at the arrow.", svg=nl(0, 1000000, 10, labels="ends", arrows=(300000,)), work=frs(EACH, ARR), a="100,000; 300,000"),
        dict(stars=1, wide=True, prompt="Label the marks.", svg=nl(2000000, 3000000, 10, labels="ends", boxes=(2, 6), fs=22), work="", a="2,200,000 and 2,600,000"),
        dict(stars=2, wide=True, prompt="Write the number at the arrow.", svg=nl(0, 10000000, 4, labels="ends", arrows=(7500000,)), work=frs(EACH, ARR), a="2,500,000; 7,500,000"),
        dict(stars=2, wide=True, prompt="Draw an arrow at 4,500,000.", svg=W(nl(0, 10000000, 10, labels="ends")), work="", a="Halfway between 4,000,000 and 5,000,000"),
        dict(stars=2, wide=True, prompt="Estimate the number at the arrow. Circle it.", svg=nl(6000000, 7000000, 10, labels="ends", arrows=(6820000,)),
             work=mc(["6,200,000", "6,500,000", "6,800,000"]), a="c) 6,800,000"),
        dict(stars=3, wide=True, prompt="A is 2,000,000. B is 5,500,000. Find the difference.", svg=nl(0, 10000000, 10, labels="ends", arrows=(2000000, 5500000), arrow_labels=("A", "B")),
             work=frs(f"A = {wb(9)}", f"B = {wb(9)}", f"B − A = {wb(9)}"), a="A = 2,000,000; B = 5,500,000; B − A = 3,500,000"),
        dict(stars=3, wide=True, prompt="The midpoint of a line is 6,000,000. The start is 4,000,000. Find the end.", work=fr(f"The end is {wb(9)}."), a="8,000,000"),
    ],
    exit=[
        dict(wide=True, prompt="A line from 0 to 10,000,000 has 5 equal parts. Find the value of each interval.", svg=nl(0, 10000000, 5, labels="ends"), work=fr(EACH), a="2,000,000"),
        dict(wide=True, prompt="Find the midpoint of 3,000,000 and 4,000,000.", work=fr(f"The midpoint is {wb(9)}."), a="3,500,000"),
    ],
)
L["student_intro"] = "In this lesson we will read and mark numbers on number lines to 10,000,000. We find what one interval is worth."
finish_warm(L, WARM4, "A multiplication chart for box 1; a clock for box 2; place value counters for box 3; a paper right angle to compare for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 5 · Number line to 10,000,000"
L["guide_url"] = ""
L["guide"] = guide(
    one="Each interval on a number line is worth (end − start) ÷ number of intervals: “The difference is ___. There are ___ intervals. Each interval is worth ___.”",
    dnm="count the intervals (gaps), not the marks. Read the end points first: not every line counts in millions. Half of 1,000,000 is 500,000, so the midpoint of 3 and 4 million is 3,500,000.",
    model="A number line with the end points labeled; one interval shaded and its value written in it.",
    avoid="Reading the arrow before finding the interval; assuming every line jumps in 1,000,000s.",
    strands=["times tables (fluency)", "time (last week)", "subtraction (last month)", "angles (last term)"],
    checks=["10,000,000 ÷ 10 = 1,000,000.", "Half of 1,000,000 is 500,000.", "1,000,000 ÷ 10 = 100,000."],
    gate="if “each interval is worth the difference ÷ the intervals” is not secure on a 0 to 1,000,000 line, stay there first.",
    vocab=[("interval", "the space between 2 marks"), ("difference", "end − start"), ("midpoint", "halfway")],
    words=["“What are the values at the start and the end?”", "“What is the difference? How many intervals?”", "“Difference ÷ intervals: what is each worth?”",
           "“Where is the midpoint? Half of a million is ___?”"],
    routine="Read the ends, find one interval, say the stem, then mark or read the point.",
    route=["0 to 10,000,000 in 10: 1,000,000 each.", "0 to 1,000,000: the same structure.", "5 intervals: 2,000,000 each.", "We Do 1, partly worked: 0 to 1,000,000 in 5; each interval (200,000) is found; students write 600,000.",
           "5,000,000 to 10,000,000 in 4: 1,250,000 each.", "Midpoints and estimates.", "Fix Amna's midpoint."],
    ido_watch=["<b>Counts 11 marks:</b> “Count the jumps between the marks.”", "<b>Assumes 1,000,000 jumps on a 5-part line:</b> “Read the ends. Divide.”"],
    talk="Partner A reads the end points and the difference. Partner B counts the intervals and divides. Both say the stem.",
    wedo_watch=["<b>Agrees with Amna (3,050,000):</b> “What is half of 1,000,000?”", "<b>Says 7,500,000 for the 4th mark:</b> “What is each interval worth?”"],
    stuck="Give the interval value first, then ask: “So what is the arrow pointing to?”",
    indep="Check every child's first ★ problem within 2 minutes. Write the interval value next to each line before answering.",
    skip="Protect: read the ends, find one interval, read and mark a point. Leave the difference and the missing end (★★★) until secure.",
    exits=["5 equal parts: 2,000,000 each.", "The midpoint of 3,000,000 and 4,000,000 is 3,500,000."],
    show="Show a 0 to 10,000,000 line in 5 parts with the arrow on the 4th mark: “The arrow is at 7,500,000. True or false?” (False: 8,000,000.)",
    stems="“The difference in value is ___.” “There are ___ intervals. Each is worth ___.” “The midpoint of ___ and ___ is ___.”",
    support="Number lines, place value charts to M, division facts.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: interval, difference and midpoint.",
                      point="10,000,000 is shared equally between 10 spaces, so one space is 1,000,000. It is the same idea as 0 to 10: only the scale changes.",
                      ell="Shade one gap: “interval.” Point from start to end: “difference.” Point halfway: “midpoint.” Students echo.",
                      student="“The difference is 10,000,000. There are 10 intervals. Each interval is worth 1,000,000.” Choral, partner, alone.",
                      tier2="Start with a 0 to 10 line, then 0 to 10,000,000: same marks, bigger numbers.",
                      watch="Children who count the marks. Response: “Count the gaps.”")

attach(L, {
    "prereq": [
        N("In this problem we divide by 10.", "Each digit moves one place right: 1,000,000.", ["10,000,000 ÷ 10.", "Write 1,000,000."], "Frame: “10,000,000 ÷ 10 = 1,000,000.”",
          "Place value chart.", "Writing 100,000. Response: “Count the zeros.”", tools=[NL(0, 10000000, 1000000)],
          stuck="Gate: secure the 0 to 1,000,000 line first if this is not secure."),
        N("In this problem we halve a million.", "Half of 10 hundred thousands is 5 hundred thousands: 500,000.", ["Half of 10 is 5.", "Write 500,000."], "Frame: “Half of 1,000,000 is 500,000.”",
          "Number line 0 to 1,000,000.", "Writing 50,000. Response: “Half of 1,000 is 500. Half of 1,000,000?”", tools=[NL(0, 1000000, 100000)]),
        N("In this problem we divide by 10.", "1,000,000 ÷ 10 = 100,000.", ["Move each digit one place right.", "Write 100,000."], "Frame: “1,000,000 ÷ 10 = 100,000.”",
          "Place value chart.", "Writing 10,000. Response: “Count the zeros.”", tools=[NL(0, 1000000, 100000)]),
    ],
    "ido": [
        N("In this problem we find one interval.", "10,000,000 is shared between 10 equal gaps, so one gap is 1,000,000.", ["Start 0, end 10,000,000.", "Difference: 10,000,000.", "Count the gaps: 10.", "Divide: 1,000,000."],
          "Frame: “There are 10 intervals. Each is worth 1,000,000.”", "Shade one gap and write its value.", "Dividing by 11. Response: “Count the gaps.”",
          say="“What is the difference? How many intervals?”", tools=[NL(0, 10000000, 1000000)]),
        N("In this problem the scale is smaller.", "Same 10 gaps, but the end is 1,000,000: each gap is 100,000. 7 gaps: 700,000.", ["Read the ends.", "1,000,000 ÷ 10 = 100,000.", "Count up 7."],
          "Frame: “It counts up in 100,000s.”", "Write each mark lightly.", "Writing 7,000,000. Response: “Read the end point.”", tools=[NL(0, 1000000, 100000)]),
        N("In this problem there are 5 intervals.", "10,000,000 ÷ 5 = 2,000,000. 3 gaps: 6,000,000.", ["Count the gaps: 5.", "Divide: 2,000,000.", "Count up 3."],
          "Frame: “There are 5 intervals.”", "Count the gaps with a finger.", "Writing 3,000,000. Response: “Is each gap 1,000,000?”", tools=[NL(0, 10000000, 2000000)]),
    ],
    "wedo": [
        N("In this problem we label a line with 4 intervals.", "Difference 5,000,000 ÷ 4 = 1,250,000. Count up: 6,250,000, 7,500,000, 8,750,000.",
          ["Difference: 5,000,000.", "4 gaps: 1,250,000.", "Count up."], "Frame: “Each interval is worth 1,250,000.”", "5,000,000 ÷ 4: half, then half again.",
          "Counting in 1,000,000s. Response: “Read the ends. How many gaps?”", tools=[NL(5000000, 10000000, 1250000)]),
        N("In this problem we estimate with a midpoint.", "The arrow is halfway between 1,000,000 and 2,000,000: 1,500,000.", ["Find the marks either side.", "Midpoint: 1,500,000."],
          "Frame: “The midpoint is 1,500,000.”", "Shade the gap and fold it in half.", "Writing 1,050,000. Response: “Half of 1,000,000?”", tools=[NL(1000000, 2000000, 100000)]),
        N("In this problem we check Amna.", "Half of 1,000,000 is 500,000, so the midpoint is 3,500,000. Amna added 50,000.", ["Difference: 1,000,000.", "Half: 500,000.", "Circle False.", "3,500,000."],
          "Frame: “Amna is wrong because ___.”", "Number line 3,000,000 to 4,000,000 in 10 gaps.", "Agreeing with Amna. Response: “Where is 3,050,000 on the line?”",
          tools=[NL(3000000, 4000000, 100000)]),
        N("In this problem we check an arrow.", "10,000,000 ÷ 5 = 2,000,000. The 4th mark is 8,000,000.", ["Count the gaps: 5.", "2,000,000 each.", "Count 4: 8,000,000.", "Circle b)."],
          "Frame: “The arrow is at 8,000,000 because ___.”", "Label every mark.", "Circling a). Response: “Is any mark at 7,500,000?”", tools=[NL(0, 10000000, 2000000)]),
    ],
    "youdo": [
        N("In this problem we read an arrow.", "1,000,000 each; 4 gaps: 4,000,000.", ["Each: 1,000,000.", "Count 4."], "Frame: “The arrow points to 4,000,000.”", "Number line.",
          "Writing 400,000. Response: “Read the end point.”", tell="“Find one interval first.”", tools=[NL(0, 10000000, 1000000)]),
        N("In this problem we read a smaller scale.", "100,000 each; 3 gaps: 300,000.", ["Read the ends.", "Each: 100,000.", "Count 3."], "Frame: “It counts up in 100,000s.”",
          "Number line.", "Writing 3,000,000. Response: “What is the end point?”", tell="“Read the end points first.”", tools=[NL(0, 1000000, 100000)]),
        N("In this problem we label marks.", "Difference 1,000,000 ÷ 10 = 100,000. Marks 2 and 6: 2,200,000 and 2,600,000.", ["Each: 100,000.", "Count 2 and 6."],
          "Frame: “It counts up in 100,000s.”", "Write each mark lightly.", "Writing 2,020,000. Response: “What is each gap?”", tell="“Count up from 2,000,000.”",
          tools=[NL(2000000, 3000000, 100000)]),
        N("In this problem there are 4 intervals.", "★★ 10,000,000 ÷ 4 = 2,500,000. 3 gaps: 7,500,000.", ["Count the gaps: 4.", "Divide: 2,500,000.", "Count 3."],
          "Frame: “Each interval is worth 2,500,000.”", "Halve twice.", "Dividing by 5. Response: “Count the gaps.”", tell="“Count the gaps, not the marks.”",
          tools=[NL(0, 10000000, 2500000)]),
        N("In this problem we mark a number.", "★★ 4,500,000 is the midpoint of 4,000,000 and 5,000,000.", ["Each gap: 1,000,000.", "Find 4,000,000 and 5,000,000.", "Arrow halfway."],
          "Frame: “4,500,000 is halfway between ___ and ___.”", "Label the marks first.", "Arrow at 4,000,000. Response: “Is 4,500,000 on a mark?”",
          tell="“Label the marks first.”", tools=[NL(0, 10000000, 1000000)]),
        N("In this problem we estimate.", "★★ Each gap is 100,000. The arrow is just past 6,800,000: about 6,800,000.", ["Each: 100,000.", "Nearest mark: 6,800,000.", "Circle c)."],
          "Frame: “The arrow is about ___.”", "Label every mark.", "Circling 6,500,000. Response: “Is it near the middle?”", tell="“Find the nearest mark.”",
          tools=[NL(6000000, 7000000, 100000)]),
        N("In this problem we find a difference.", "★★★ B − A = 5,500,000 − 2,000,000 = 3,500,000: 3 and a half gaps.", ["Read A: 2,000,000.", "Read B: 5,500,000.", "Subtract: 3,500,000."],
          "Frame: “The difference is ___.”", "Count the gaps from A to B.", "Writing 7,500,000 (added). Response: “Difference means subtract.”", tell="“Count the gaps from A to B.”",
          reveals="Finds a difference on a line. Skip if overloaded.", tools=[NL(0, 10000000, 500000)]),
        N("In this problem we work back from a midpoint.", "★★★ Start to midpoint is 2,000,000. The end is 2,000,000 more: 8,000,000.", ["6,000,000 − 4,000,000 = 2,000,000.", "6,000,000 + 2,000,000."],
          "Frame: “The midpoint is halfway, so ___.”", "Sketch a line: start, midpoint, end.", "Writing 10,000,000. Response: “Is 6,000,000 halfway to 10,000,000 from 4,000,000?”",
          tell="“Draw a line first.”", reveals="Reasons with a midpoint. Skip if overloaded.", tools=[NL(4000000, 8000000, 1000000)]),
    ],
    "exit": [
        N("In this problem we find one interval.", "10,000,000 ÷ 5 = 2,000,000.", ["Difference ÷ intervals."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 1,000,000. Note it.", reveals="Difference ÷ intervals."),
        N("In this problem we find a midpoint.", "3,500,000.", ["Half of 1,000,000: 500,000."], "Read the question aloud.", "Read aloud.", "Writing 3,050,000. Note it.",
          reveals="Half a million, not 50,000."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


f_ = lambda n: f"{n:,}"


def LS(a, b, k, find, say=None, marks=None):
    """a line from a to b in k intervals: a paper strip folded into k equal parts, then the labeled number line."""
    each = (b - a) // k
    t = {"k": "numberline", "from": a, "to": b, "step": each, "labels": "all"}
    if marks: t["marks"] = marks
    return _S([f"Take a paper strip. Write {f_(a)} at one end and {f_(b)} at the other.", f"Fold it into {k} equal parts. Count the parts (gaps), not the folds.",
               f"Each part is ({f_(b)} − {f_(a)}) ÷ {k} = {f_(each)}. {find}"],
              [f"Draw the line with {k} gaps. Write {f_(each)} in one gap.", "Label every mark by counting on."],
              say or f"“The difference is {f_(b - a)}. There are {k} intervals. Each interval is worth {f_(each)}.”", [t, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": each}])


_add_support(L, {
    "prereq": [
        _S(["Show 10,000,000 on a place value chart with 1 counter in the ten millions (TM).", "Share it into 10: each counter moves 1 column right: 1,000,000."], ["Bar of 10,000,000 in 10 equal parts: 1,000,000 each."],
           "“÷ 10: the digits move 1 place to the right.”", [{"k": "barmodel", "mode": "share", "total": 10000000, "groups": 10, "each": "?", "answer": 1000000}]),
        _S(["Show 1,000,000 as 10 hundred thousand counters.", "Share them into 2 groups: 5 each = 500,000."], ["Bar of 1,000,000 in 2 parts: 500,000 each."],
           "“Half of 10 hundred thousands is 5 hundred thousands.”", [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "barmodel", "mode": "share", "total": 1000000, "groups": 2, "each": "?", "answer": 500000}]),
        _S(["Show 1,000,000 with 1 counter in the millions.", "Share into 10: exchange for 10 hundred thousands, 1 in each group."], ["Bar of 1,000,000 in 10 parts: 100,000 each."],
           "“÷ 10: 1 place to the right.”", [{"k": "barmodel", "mode": "share", "total": 1000000, "groups": 10, "each": "?", "answer": 100000}]),
    ],
    "ido": [LS(0, 10000000, 10, "Each part is 1,000,000."), LS(0, 1000000, 10, "Count 7 parts: 700,000.", marks=[700000]), LS(0, 10000000, 5, "Count 3 parts: 6,000,000.", marks=[6000000])],
    "wedo": [LS(5000000, 10000000, 4, "Count on: 6,250,000, 7,500,000, 8,750,000."),
             LS(1000000, 2000000, 2, "The fold is the midpoint: 1,500,000.", "“Halfway between 1,000,000 and 2,000,000 is 1,500,000.”", marks=[1500000]),
             LS(3000000, 4000000, 2, "Fold in half: the fold is at 3,500,000, not 3,050,000.", "“Half of 1,000,000 is 500,000, not 50,000.”", marks=[3500000]),
             LS(0, 10000000, 5, "Count 4 parts: 8,000,000.", "“Each part is 2,000,000, so no mark is at 7,500,000.”", marks=[8000000])],
    "youdo": [LS(0, 10000000, 10, "Count 4 parts: 4,000,000.", marks=[4000000]), LS(0, 1000000, 10, "Count 3 parts: 300,000.", marks=[300000]),
              LS(2000000, 3000000, 10, "Count 2 and 6 parts: 2,200,000 and 2,600,000."), LS(0, 10000000, 4, "Count 3 parts: 7,500,000.", marks=[7500000]),
              LS(0, 10000000, 10, "Find 4,000,000 and 5,000,000; fold that part in half: 4,500,000.", marks=[4500000]),
              LS(6000000, 7000000, 10, "The arrow is just past the 8th fold: about 6,800,000.", marks=[6800000]),
              LS(0, 10000000, 10, "A is at 2 parts, B at 5 and a half parts. Count from A to B: 3 and a half parts = 3,500,000.", marks=[2000000, 5500000]),
              _S(["Put a counter at 4,000,000 and one at 6,000,000 on a strip.", "The gap is 2,000,000.", "The end is the same gap past the midpoint: 8,000,000."],
                 ["Sketch: start 4,000,000, midpoint 6,000,000, end ?. Mark 2 equal jumps."], "“A midpoint is halfway: the 2 halves are equal.”",
                 [{"k": "numberline", "from": 4000000, "to": 8000000, "step": 1000000, "labels": "all", "jumps": [[4000000, 6000000, "+ 2,000,000"], [6000000, 8000000, "+ 2,000,000"]]}])],
    "exit": [LS(0, 10000000, 5, "Each part is 2,000,000."), LS(3000000, 4000000, 2, "The fold is 3,500,000.", marks=[3500000])],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 8.", steps=["Think 8 × 4 = 32.", "Double it: 64.", "Write 64."],
       point="8 groups of 8 is double 8 groups of 4.", ell="Frame: “8 times 8 is ___.”", tier2="Multiplication chart: column 8, down to row 8.",
       watch="Writing 56 or 72. Response: “8 fours is 32. Double it.”", tools=[{"k": "multchart", "col": 8, "hit": [8, 8]}, {"k": "array", "rows": 8, "cols": 8}],
       support=_S(["Make 8 rows of 8 counters.", "Split it down the middle: 32 and 32."], ["Draw an 8 by 8 array split in half."], "“8 × 8 = double 8 × 4.”", [{"k": "array", "rows": 8, "cols": 8}])),
    gd(intro="In this box we convert 5 hours to minutes.", steps=["1 hour = 60 minutes.", "5 hours = 5 × 60.", "Write 300."],
       point="Each hour is 60 minutes, so 5 hours is 5 groups of 60.", ell="Frame: “5 hours is ___ minutes.”", tier2="Conversion table: 1 to 5 hours.",
       watch="Writing 500 (100 minutes in an hour). Response: “An hour has 60 minutes.”", tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2, 3, 4, 5]}],
       support=_S(["Turn the minute hand of a clock all the way around 5 times.", "Count 60 each time: 60, 120, 180, 240, 300."], ["Bar of 5 parts, 60 each."], "“5 hours is 5 groups of 60 minutes.”",
                  [{"k": "convert", "pair": "h-min", "rows": [1, 2, 3, 4, 5]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 60, "total": "?", "answer": 300}])),
    gd(intro="In this box we subtract 1,659 from 4,108.", steps=["Ones: 8 − 9. 0 tens: exchange 1 hundred, then 1 ten. 18 − 9 = 9.", "Tens: 9 − 5 = 4.", "Hundreds: 0 − 6: exchange 1 thousand. 10 − 6 = 4.", "Thousands: 3 − 1 = 2. Write 2,449."],
       point="When a place does not have enough, we exchange 1 from the next place.", ell="Frame: “4,108 minus 1,659 is ___.”", tier2="Place value counters on a chart.",
       watch="Writing 3,551 (smaller digit from bigger). Response: “8 − 9: do we have enough ones? Exchange.”",
       tools=[{"k": "column", "op": "-", "a": "4,108", "b": "1,659"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4108}],
       support=_S(["Show 4,108 with place value counters.", "Exchange where a place does not have enough.", "Take away 1,659 one place at a time."],
                  ["Number line: 1,659 to 2,000 (341), to 4,000 (2,000), to 4,108 (108)."], "“341 + 2,000 + 108 = 2,449.”",
                  [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4108}, {"k": "numberline", "from": 1600, "to": 4200, "step": 100, "labels": [1659, 2000, 4000, 4108], "jumps": [[1659, 2000, "+ 341"], [2000, 4000, "+ 2,000"], [4000, 4108, "+ 108"]]}])),
    gd(intro="In this box we find the obtuse angle.", steps=["A right angle is 90°.", "Acute is less than 90°. Obtuse is between 90° and 180°.", "Circle 120°."],
       point="An obtuse angle is more than a right angle and less than a straight line.", ell="Frame: “120° is obtuse because it is more than 90°.”", tier2="Compare each angle with a paper square corner.",
       watch="Circling 90°. Response: “90° is a right angle. Obtuse is more.”", tools=[{"k": "angle", "deg": 120}],
       support=_S(["Make 45°, 90° and 120° with 2 rulers or the angle tool.", "Hold a square corner on each: 120° is wider."], ["Draw the 3 angles. Mark the right angle with a square."],
                  "“Obtuse: wider than a square corner.”", [{"k": "angle", "deg": 120}, {"k": "angle", "deg": 90}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# numberline zoomline pvchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [8, 8]}, {"k": "array", "rows": 8, "cols": 8}, {"k": "areamodel", "a": 8, "b": 8, "split": [[8], [5, 3]]}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2, 3, 4, 5]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 60, "total": "?", "answer": 300}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 300, "step": 60, "label": "min"}, "pairs": [[1, 60], [2, 120], [3, 180], [4, 240], [5, 300]]}],
        [{"k": "column", "op": "-", "a": "4,108", "b": "1,659"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4108}, {"k": "base10", "a": 4108, "b": 1659, "op": "-"}],
        [{"k": "angle", "deg": 120}, {"k": "protractor", "deg": 120}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all"}, {"k": "pvchart", "digits": "10,000,000", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "digits": "1,000,000", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "arrowcards", "n": "1000000"}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "arrowcards", "n": "100000"}],
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 2000000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2000000}, {"k": "arrowcards", "n": "2000000"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 5000000, "to": 10000000, "step": 1250000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1250000}, {"k": "arrowcards", "n": "1250000"}],
        [{"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "arrowcards", "n": "500000"}],
        [{"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "arrowcards", "n": "500000"}],
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 2000000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2000000}, {"k": "arrowcards", "n": "2000000"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "arrowcards", "n": "1000000"}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "arrowcards", "n": "100000"}],
        [{"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "arrowcards", "n": "100000"}],
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 2500000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2500000}, {"k": "arrowcards", "n": "2500000"}],
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "arrowcards", "n": "1000000"}],
        [{"k": "numberline", "from": 6000000, "to": 7000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "arrowcards", "n": "100000"}],
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 500000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "arrowcards", "n": "1000000"}],
        [{"k": "numberline", "from": 4000000, "to": 8000000, "step": 1000000, "labels": "all"}, {"k": "numberline", "from": 4000000, "to": 8000000, "step": 1000000, "labels": "all", "jumps": [[4000000, 6000000, "+ 2,000,000"], [6000000, 8000000, "+ 2,000,000"]]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 10000000, "step": 2000000, "labels": "all"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2000000}, {"k": "arrowcards", "n": "2000000"}],
        [{"k": "numberline", "from": 3000000, "to": 4000000, "step": 500000, "labels": "all", "marks": [3500000]}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "arrowcards", "n": "500000"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 64, "rows": 8}, {"k": "array", "rows": 8, "cols": 8}),
        ({"k": "convert", "pair": "h-min", "rows": [1, 2, 3, 4, 5]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 60, "total": "?", "answer": 300}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4108}, {"k": "numberline", "from": 1600, "to": 4200, "step": 100, "labels": [1659, 2000, 4000, 4108], "jumps": [[1659, 2000, "+ 341"], [2000, 4000, "+ 2,000"], [4000, 4108, "+ 108"]]}),
        ({"k": "protractor", "deg": 120}, {"k": "angle", "deg": 120}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "10,000,000", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 10000000, "groups": 10, "each": "?", "answer": 1000000}),
        ({"k": "barmodel", "mode": "share", "total": 1000000, "groups": 2, "each": "?", "answer": 500000}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}),
        ({"k": "barmodel", "mode": "share", "total": 1000000, "groups": 10, "each": "?", "answer": 100000}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all", "marks": [700000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2000000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 2000000, "labels": "all", "marks": [6000000]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1250000}, {"k": "numberline", "from": 5000000, "to": 10000000, "step": 1250000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 500000, "labels": "all", "marks": [1500000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 500000, "labels": "all", "marks": [3500000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2000000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 2000000, "labels": "all", "marks": [8000000]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all", "marks": [4000000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all", "marks": [300000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2500000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 2500000, "labels": "all", "marks": [7500000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all", "marks": [4500000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 100000}, {"k": "numberline", "from": 6000000, "to": 7000000, "step": 100000, "labels": "all", "marks": [6800000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 1000000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 1000000, "labels": "all", "marks": [2000000, 5500000]}),
        ({"k": "numberline", "from": 4000000, "to": 8000000, "step": 1000000, "labels": "all", "jumps": [[4000000, 6000000, "+ 2,000,000"], [6000000, 8000000, "+ 2,000,000"]]}, {"k": "numberline", "from": 4000000, "to": 8000000, "step": 1000000, "labels": "all"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 2000000}, {"k": "numberline", "from": 0, "to": 10000000, "step": 2000000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": 500000}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 500000, "labels": "all", "marks": [3500000]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
_C7 = ["M", "HTh", "TTh", "Th", "H", "T", "O"]


def _bt(a, b, k, at):
    each = (b - a) // k
    line = {"k": "numberline", "from": a, "to": b, "step": each, "labels": "all"}
    pv = {"k": "pvchart", "cols": _C7, "digits": each}
    return [line, pv, {"k": "arrowcards", "n": str(each)}], (pv, dict(line, marks=[at]))


# decision 7: a partly worked We Do 1 (the I Do 2 and 3 type): the interval is found; students write the number at the arrow
_b, _t = _bt(0, 1000000, 5, 600000)
add_problem(L, "wedo", dict(wide=True, prompt="Write the number at the arrow.", svg=nl(0, 1000000, 5, labels="ends", arrows=(600000,)),
                            work=fr("Each interval is worth 200,000.") + fr(ARR), a="600,000",
                            notes="Partly worked: each interval (200,000) is found. Students count 3 intervals and write the number."),
            dict(intro="In this problem we finish the last step.", point="1,000,000 ÷ 5 = 200,000, so each interval is 200,000. The arrow is 3 intervals from 0: 600,000.",
                 steps=["Read the first line: each interval is worth 200,000.", "Count the gaps to the arrow: 200,000, 400,000, 600,000.", "Students write 600,000."],
                 say="“Each interval is 200,000. Count the gaps to the arrow. What number is it?”", student="“The arrow points to 600,000.”",
                 ell="Frame: “The arrow points to ___.”", tier2="Write 200,000 in each gap first. Count on with a finger.",
                 watch="Writing 300,000 (counts 100,000 a gap) or 3. Response: “Each gap is 200,000. Count in 200,000s.”",
                 stuck="Reteach the prerequisite: count in equal steps on a number line. Count in 2s on a 0 to 10 line in 5 gaps: 2, 4, 6.", tools=[NL(0, 1000000, 200000)]),
            LS(0, 1000000, 5, "Count 3 parts: 600,000.", marks=[600000]), best=_b, tools=_t, at=0)
# decision 7: 3 ★ problems of one type in a row (write the number at the arrow); a new one with 5 intervals
_b, _t = _bt(0, 10000000, 5, 4000000)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Write the number at the arrow.", svg=nl(0, 10000000, 5, labels="ends", arrows=(4000000,)), work=frs(EACH, ARR),
                             a="2,000,000; 4,000,000"),
            dict(intro="In this problem there are 5 intervals.", point="★ 10,000,000 ÷ 5 = 2,000,000. 2 gaps: 4,000,000.", steps=["Count the gaps: 5.", "Divide: 2,000,000.", "Count 2 gaps."],
                 tell="“Count the gaps, not the marks.”", ell="Frame: “Each interval is worth 2,000,000.”", tier2="Count the gaps with a finger.",
                 watch="Writing 2,000,000 (1 gap) or 4. Response: “How many gaps to the arrow?”",
                 stuck="Reteach the prerequisite: 10,000,000 ÷ 5. Share 10 million counters into 5 groups: 2 million each.", tools=[NL(0, 10000000, 2000000)]),
            LS(0, 10000000, 5, "Count 2 parts: 4,000,000.", marks=[4000000]), best=_b, tools=_t, at=2)
set_stars(L["youdo"][3], 2)     # "Label the marks" follows as ★★
_I = "Reteach the prerequisite: count the gaps, not the marks. On a 0 to 10 line in 5 gaps, touch each gap: 5 gaps, 2 each."
_D = "Reteach the prerequisite: ÷ 10 moves the digits 1 place right. Show 1,000,000 ÷ 10 on a place value chart."
_H = "Reteach the prerequisite: half of 1,000,000 is 500,000. Fold a 0 to 1,000,000 strip in half."
fill_teacher(L, {
    "prereq": [("“Move each digit 1 place right.”", None), ("“Half of 10 is 5. Half of 10 hundred thousands?”", _H), ("“Move each digit 1 place right.”", _D)],
    "ido": [(None, _I), ("“Read the end point. What is each gap?”", _D), ("“Count the gaps. Divide.”", _I)],
    "wedo": [(None, None), ("“What is the difference? How many gaps?”", _I), ("“Which marks is it between? Where is halfway?”", _H),
             ("“What is half of 1,000,000?”", _H), ("“What is each interval worth?”", _I)],
    "youdo": [(None, _I), (None, _D), (None, _I), (None, _D), (None, _I), (None, _H), (None, _D),
              (None, "Reteach the prerequisite: difference means subtract. Count the gaps from A to B on the line."), (None, _H)],
    "exit": [("“Read it yourself. Difference ÷ intervals.”", _I), ("“Read it yourself. Half of 1,000,000 is ___?”", _H)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the number at the arrow" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
