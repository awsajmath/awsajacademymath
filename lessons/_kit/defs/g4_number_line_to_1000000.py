"""G4 · Number line to 1,000,000.
Sources: WRM Y5 Autumn Block 1 (Place value) Step 9 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). An interval is the space between two marks. One interval is worth (end − start) ÷ number of
intervals: count the spaces, not the marks. Then count up to read, label, place and estimate numbers; the midpoint
helps to estimate. Lines have 10, 5 or 4 intervals. Pictures are our own number lines with red arrows and answer boxes.
Test formats practised: multiple choice, True / False with Explain, missing end point. Year build yb77."""
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nl, W, wb)

NL = lambda a, b, s, **k: dict({"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}, **k)
EACH = f"Each interval is worth {wb(8)}."
ARR = f"The arrow points to {wb(8)}."

WARM4 = [
    calc("9 × 7 =", "63", "Times tables", "fluency"),
    Wm(big("100 more than 83,950 is {B}."), "84,050", "100 more than 83,950 is ___", "Place value", "last week"),
    calc("600 + 350 =", "950", "Addition", "last term"),
    Wm(big("36 ÷ 4 = {B}"), "9", "36 ÷ 4 = ___", "Division", "last term"),
]

L = dict(
    id="G4_Number_line_to_1000000", warm_h=30, check_h=46,
    tools=["numberline", "pvchart"],
    grade="Grade 4",
    title="Number line to 1,000,000",
    ican="I can read and place numbers on a number line to 1,000,000.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 9",
    prereq=[
        dict(q=big("100,000 ÷ 10 = {B}"), a="10,000", slide="100,000 ÷ 10 = ___"),
        dict(q=big("10,000 ÷ 2 = {B}"), a="5,000", slide="10,000 ÷ 2 = ___"),
        dict(q=big("1,000,000 ÷ 10 = {B}"), a="100,000", slide="1,000,000 ÷ 10 = ___"),
    ],
    intro=dict(
        vocab=[("interval", "the space between 2 marks"), ("end point", "the number at each end"), ("midpoint", "halfway")],
        svg=nl(0, 1000000, 10, labels="ends", hl=(0, 0)),
        rule="The difference is 1,000,000 − 0 = 1,000,000. Count the spaces: 10 intervals. 1,000,000 ÷ 10 = 100,000. Each interval is worth 100,000.",
        stem="The difference is ___. There are ___ intervals. The number line counts up in ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find the value of each interval.", svg=nl(0, 1000000, 10, labels="ends", hl=(0, 0)), work=fr(EACH), a="100,000",
             notes="Difference 1,000,000. Count the spaces: 10. 1,000,000 ÷ 10 = 100,000. The shaded space is one interval."),
        dict(wide=True, prompt="Write the number at the arrow.", svg=nl(200000, 400000, 10, labels="ends", arrows=(260000,)), work=frs(EACH, ARR), a="20,000; 260,000",
             notes="Difference 200,000. 10 intervals: 200,000 ÷ 10 = 20,000. Count up 3: 220,000, 240,000, 260,000."),
        dict(wide=True, prompt="Write the number at the arrow.", svg=nl(60000, 70000, 5, labels="ends", arrows=(64000,)), work=frs(EACH, ARR), a="2,000; 64,000",
             notes="Only 5 intervals. 10,000 ÷ 5 = 2,000. Count up 2: 62,000, 64,000."),
    ],
    wedo=[
        dict(wide=True, prompt="Label the marks.", svg=nl(4000, 5000, 4, labels="ends", boxes=(1, 2, 3)), work=fr(EACH), a="250; 4,250, 4,500, 4,750",
             notes="4 intervals: 1,000 ÷ 4 = 250. Count up in 250s."),
        dict(wide=True, prompt="Estimate the number at the arrow.", svg=nl(30000, 40000, 2, labels="all", arrows=(35500,)), work=fr(f"The arrow is about {wb(7)}."),
             a="about 35,500", notes="The arrow is between 30,000 and 40,000. The midpoint is 35,000. The arrow is a little to the right of it: about 35,500."),
        dict(wide=True, prompt="Eman says: “The arrow points to 750,000.” Circle True or False. Explain.", svg=nl(0, 1000000, 5, labels="ends", arrows=(600000,)),
             work=TF + fr(ARR), a="False. 1,000,000 ÷ 5 = 200,000. The arrow is at 600,000.",
             notes="Eman counted 4 marks between the ends. There are 5 spaces. Each is 200,000; 3 spaces is 600,000."),
        dict(wide=True, prompt="Circle the midpoint of 400,000 and 500,000.", work=mc(["400,500", "450,000", "405,000"]), a="b) 450,000",
             notes="The difference is 100,000. Half of 100,000 is 50,000. 400,000 + 50,000 = 450,000."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the number at the arrow.", svg=nl(0, 100000, 10, labels="ends", arrows=(70000,)), work=frs(EACH, ARR), a="10,000; 70,000"),
        dict(stars=1, wide=True, prompt="Write the number at the arrow.", svg=nl(0, 1000000, 10, labels="ends", arrows=(400000,)), work=fr(ARR), a="400,000"),
        dict(stars=1, wide=True, prompt="Label the marks.", svg=nl(500000, 600000, 10, labels="ends", boxes=(3, 7)), work="", a="530,000 and 570,000"),
        dict(stars=2, wide=True, prompt="Write the number at the arrow.", svg=nl(0, 1000000, 4, labels="ends", arrows=(750000,)), work=frs(EACH, ARR), a="250,000; 750,000"),
        dict(stars=2, wide=True, prompt="Draw an arrow at 550,000.", svg=W(nl(0, 1000000, 10, labels="ends")), work="", a="Arrow halfway between 500,000 and 600,000"),
        dict(stars=2, wide=True, prompt="Estimate the number at the arrow. Circle it.", svg=nl(200000, 300000, 10, labels="ends", arrows=(281000,)),
             work=mc(["220,000", "250,000", "280,000"]), a="c) 280,000"),
        dict(stars=3, wide=True, prompt="Noor says: “The midpoint of 1,000 and 2,000 is 1,005.” Circle True or False. Explain.", work=TF + fr("The midpoint is {B}."),
             a="False. 1,500"),
        dict(stars=3, wide=True, prompt="The line has 5 intervals. Each interval is worth 20,000. Find the end point.", svg=nl(0, 100000, 5, labels={0}, boxes=(5,)),
             work="", a="100,000"),
    ],
    exit=[
        dict(wide=True, prompt="Find the value of each interval.", svg=nl(0, 80000, 4, labels="ends"), work=fr(EACH), a="20,000"),
        dict(wide=True, prompt="Write the number at the arrow.", svg=nl(50000, 60000, 10, labels="ends", arrows=(53000,)), work=fr(ARR), a="53,000"),
    ],
)
L["student_intro"] = "In this lesson we will read and place numbers on number lines to 1,000,000. We find what one interval is worth."
finish_warm(L, WARM4, "A multiplication chart for box 1; a place value chart for box 2; base 10 for box 3; 36 counters in 4 groups for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 9 · Number line to 1,000,000"
L["guide_url"] = ""
L["guide"] = guide(
    one="A number line is shared equally between its intervals, so we “divide the difference by the number of intervals to find what one interval is worth,” then count up.",
    dnm="count the intervals (spaces), not the marks: 5 marks make 4 intervals. Read the end points first; lines can count in 10,000s, 20,000s, 250s and more.",
    model="A labeled number line with one interval shaded and its value written inside; the midpoint to estimate.",
    avoid="Reading arrows by eye before finding the interval; assuming every line counts in 1s or 10s.",
    strands=["times tables (fluency)", "place value (last week)", "addition (last term)", "division (last term)"],
    checks=["100,000 ÷ 10 = 10,000.", "10,000 ÷ 2 = 5,000.", "1,000,000 ÷ 10 = 100,000."],
    gate="if children cannot do 100,000 ÷ 10 or 10,000 ÷ 4, they cannot find an interval. Secure these divisions first, with the 0 to 10,000 line.",
    vocab=[("interval", "the space between 2 marks"), ("end point", "the number at each end"), ("midpoint", "halfway")],
    words=["“What is the start? What is the end?”", "“What is the difference?”", "“How many intervals? Count the spaces.”",
           "“Difference divided by intervals: what is one worth?”", "“Is the arrow left or right of the midpoint?”"],
    routine="Read the ends, find the difference, count the spaces, divide, count up, check you reach the end.",
    route=["0 to 1,000,000 with 10 intervals: 100,000 each.", "200,000 to 400,000: 20,000 each.", "60,000 to 70,000 with 5 intervals: 2,000 each.",
           "4,000 to 5,000 with 4 intervals: 250 each.", "Estimate with the midpoint.", "Fix Eman: count the spaces."],
    ido_watch=["<b>Counts marks (11) not spaces (10):</b> “Point to each space. How many?”", "<b>Says 230,000 for 3 steps:</b> “What is one interval worth? 20,000.”"],
    talk="Partner A points to each interval and counts the spaces. Partner B says the stem: “The difference is ___. There are ___ intervals. It counts up in ___.”",
    wedo_watch=["<b>Agrees with Eman:</b> “Count the spaces with your finger: 5.”", "<b>Midpoint 400,500:</b> “Half of 100,000 is ___?”"],
    stuck="Use a 0 to 100 line counting in 10s first, then come back to the big line.",
    indep="Check every child's first ★ problem within 2 minutes. Read each line's end points aloud. Write the interval value before reading the arrow.",
    skip="Protect: find the interval, count up, read and label. Leave estimating and ★★★ (Noor, missing end) until reading marks is secure.",
    exits=["0 to 80,000 in 4 intervals: 20,000 each.", "50,000 to 60,000: the arrow is at 53,000."],
    show="Show Eman's line (0 to 1,000,000, 5 intervals, arrow on the 3rd mark). “Eman says 750,000. What did Eman count wrong?” (600,000.)",
    stems="“The difference is ___.” “There are ___ equal intervals.” “The number line counts up in ___.” “The midpoint is ___, so the arrow is about ___.”",
    support="Number lines, a 0 to 100 line, place value charts, division facts.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: interval, end point and midpoint.",
                      point="The whole line, 1,000,000, is shared equally between 10 spaces, so each space is 1,000,000 ÷ 10 = 100,000. We count spaces because each space is one equal part.",
                      ell="Shade one space: “interval.” Point to each end: “end point.” Point halfway: “midpoint.” Students echo.",
                      student="“The difference is 1,000,000. There are 10 intervals. The number line counts up in 100,000s.” Choral, partner, alone.",
                      tier2="Count the spaces with a finger and write a tally; then divide.",
                      watch="Children who count the marks (11). Response: “Count the spaces, not the lines.”")

attach(L, {
    "prereq": [
        N("In this problem we divide by 10.", "Dividing by 10 moves each digit one place right: 10,000.", ["100,000 ÷ 10.", "Write 10,000."], "Frame: “100,000 ÷ 10 = 10,000.”",
          "Place value chart.", "Writing 1,000. Response: “÷ 10 moves each digit 1 place right, not 2.”", tools=[{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "100000"}],
          stuck="Gate: if these divisions are not secure, no interval can be found. Practice them first."),
        N("In this problem we halve 10,000.", "Half of 10 thousand is 5 thousand.", ["Half of 10 is 5.", "Write 5,000."], "Frame: “Half of 10,000 is 5,000.”", "Number line 0 to 10,000.",
          "Writing 500. Response: “10 thousand, half is 5 thousand.”", tools=[NL(0, 10000, 1000)]),
        N("In this problem we divide 1,000,000 by 10.", "Each digit moves one place right: 100,000.", ["1,000,000 ÷ 10.", "Write 100,000."],
          "Frame: “1,000,000 ÷ 10 = 100,000.”", "Place value chart to M.", "Writing 10,000. Response: “÷ 10: each digit moves 1 place right.”", tools=[NL(0, 1000000, 100000)]),
    ],
    "ido": [
        N("In this problem we find one interval.", "1,000,000 is shared equally between 10 spaces, so one space is 100,000.",
          ["Start 0, end 1,000,000.", "Difference: 1,000,000.", "Count the spaces: 10.", "1,000,000 ÷ 10 = 100,000."],
          "Frame: “The difference is ___. There are ___ intervals.”", "Shade one interval; write 100,000 inside it.",
          "Dividing by 11 (marks). Response: “Count the spaces, not the marks.”", say="“How many intervals? Count the spaces.”", tools=[NL(0, 1000000, 100000)]),
        N("In this problem the line does not start at 0.", "Difference 400,000 − 200,000 = 200,000. 10 spaces: 20,000 each. 3 spaces from 200,000: 260,000.",
          ["Difference: 200,000.", "10 intervals: 20,000 each.", "Count up 3.", "Write 260,000."], "Frame: “It counts up in 20,000s.”", "Write the value of each mark lightly.",
          "Counting in 10,000s. Response: “Find the difference first.”", tools=[NL(200000, 400000, 20000)]),
        N("In this problem there are 5 intervals.", "10,000 ÷ 5 = 2,000. Count up 2 from 60,000: 64,000.", ["Difference: 10,000.", "Count the spaces: 5.", "10,000 ÷ 5 = 2,000.", "Count up: 62,000, 64,000."],
          "Frame: “There are 5 intervals. Each is worth 2,000.”", "Count spaces with a finger.", "Dividing by 10. Response: “How many spaces are there?”", tools=[NL(60000, 70000, 2000)]),
    ],
    "wedo": [
        N("In this problem we label a line with 4 intervals.", "1,000 ÷ 4 = 250, so the marks are 4,250, 4,500, 4,750.", ["Difference: 1,000.", "4 intervals: 250.", "Count up in 250s."],
          "Frame: “It counts up in 250s.”", "Use 1,000 ÷ 4 with 4 groups of 250.", "Writing 4,100, 4,200. Response: “How many spaces?”", tools=[NL(4000, 5000, 250)]),
        N("In this problem we estimate.", "Between 30,000 and 40,000 the midpoint is 35,000. The arrow is a little to the right of it: about 35,500.",
          ["Find the 2 marks: 30,000 and 40,000.", "Midpoint: 35,000.", "Left or right? A little to the right.", "About 35,500."], "Frame: “The midpoint is ___, so the arrow is about ___.”",
          "Mark the midpoint first.", "Writing 30,000. Response: “Is it on the mark, or between?”", tools=[NL(30000, 40000, 1000)]),
        N("In this problem we check Eman.", "Eman counted 4 marks between the ends. There are 5 spaces: 200,000 each, so 600,000.",
          ["Count the spaces: 5.", "1,000,000 ÷ 5 = 200,000.", "3 spaces: 600,000.", "Circle False."], "Frame: “Eman is wrong because ___.”", "Count the spaces with a finger.",
          "Agreeing with Eman. Response: “Count the spaces, not the marks.”", tools=[NL(0, 1000000, 200000)]),
        N("In this problem we find a midpoint.", "Half of the difference 100,000 is 50,000: 450,000.", ["Difference: 100,000.", "Half: 50,000.", "400,000 + 50,000.", "Circle b)."],
          "Frame: “The midpoint of ___ and ___ is ___.”", "Number line 400,000 to 500,000.", "Circling 400,500. Response: “Half of 100,000?”", tools=[NL(400000, 500000, 10000)]),
    ],
    "youdo": [
        N("In this problem we read an arrow.", "100,000 ÷ 10 = 10,000. 7 intervals: 70,000.", ["Each interval: 10,000.", "Count 7.", "Write 70,000."], "Frame: “It counts up in 10,000s.”",
          "Count spaces with a finger.", "Writing 7,000. Response: “What is each worth?”", tell="“Find one interval first.”", tools=[NL(0, 100000, 10000)]),
        N("In this problem we read an arrow.", "1,000,000 ÷ 10 = 100,000. 4 intervals: 400,000.", ["Each: 100,000.", "Count 4.", "Write 400,000."], "Frame: “The arrow points to 400,000.”",
          "Number line.", "Writing 40,000. Response: “Each interval is worth 100,000. 4 of them?”", tell="“Read the end points first.”", tools=[NL(0, 1000000, 100000)]),
        N("In this problem we label marks.", "100,000 ÷ 10 = 10,000. Mark 3: 530,000. Mark 7: 570,000.", ["Each: 10,000.", "Count 3: 530,000.", "Count 7: 570,000."],
          "Frame: “It counts up in 10,000s.”", "Write every mark lightly.", "Writing 503,000. Response: “What is each interval worth?”", tell="“Count the spaces from 500,000.”",
          tools=[NL(500000, 600000, 10000)]),
        N("In this problem there are 4 intervals.", "★★ 1,000,000 ÷ 4 = 250,000. 3 intervals: 750,000.", ["Count the spaces: 4.", "Divide: 250,000.", "Count 3: 750,000."],
          "Frame: “Each interval is worth 250,000.”", "4 groups of 250,000 make 1,000,000.", "Dividing by 5 (marks). Response: “Count the spaces.”",
          tell="“Count the spaces, not the marks.”", tools=[NL(0, 1000000, 250000)]),
        N("In this problem we place a number.", "★★ Each interval is 100,000. 550,000 is halfway between 500,000 and 600,000.", ["Each: 100,000.", "Find 500,000 and 600,000.", "Draw the arrow halfway."],
          "Frame: “550,000 is the midpoint of 500,000 and 600,000.”", "Label every mark first.", "Arrow at 500,000. Response: “Is 550,000 on a mark?”",
          tell="“Label the marks first.”", tools=[NL(0, 1000000, 100000)]),
        N("In this problem we estimate.", "★★ Each interval is 10,000. The arrow is just after 280,000: about 280,000.", ["Each: 10,000.", "Find the nearest mark: 280,000.", "Circle c)."],
          "Frame: “The arrow is about ___.”", "Label every mark.", "Circling 250,000 (midpoint). Response: “Is it near the middle?”",
          tell="“Find the nearest mark.”", tools=[NL(200000, 300000, 10000)]),
        N("In this problem we check a midpoint.", "★★★ The difference is 1,000. Half is 500. 1,000 + 500 = 1,500, not 1,005.", ["Difference: 1,000.", "Half: 500.", "1,500.", "Circle False."],
          "Frame: “Noor is wrong because ___.”", "Number line 1,000 to 2,000.", "Writing 1,050. Response: “Half of 1,000?”", tell="“Halve the difference.”",
          reveals="Finds a midpoint. Skip if overloaded.", tools=[NL(1000, 2000, 100)]),
        N("In this problem we find the end point.", "★★★ 5 intervals of 20,000: 5 × 20,000 = 100,000.", ["Count the spaces: 5.", "5 × 20,000.", "Write 100,000."],
          "Frame: “5 intervals of 20,000 make ___.”", "Count up in 20,000s along the line.", "Writing 120,000 (6 marks). Response: “Count the spaces.”",
          tell="“Count up in 20,000s.”", reveals="Works back from an interval. Skip if overloaded.", tools=[NL(0, 100000, 20000)]),
    ],
    "exit": [
        N("In this problem we find one interval.", "80,000 ÷ 4 = 20,000.", ["Difference ÷ intervals."], "Read the question aloud.", "Read aloud; no prompting.",
          "Dividing by 5 (marks). Note it.", reveals="Finds the interval value.", tools=[NL(0, 80000, 20000)]),
        N("In this problem we read an arrow.", "10,000 ÷ 10 = 1,000. 3 intervals: 53,000.", ["Each: 1,000.", "Count 3."], "Read the question aloud.", "Read aloud.",
          "Writing 80,000. Note it.", reveals="Counts up to read a mark.", tools=[NL(50000, 60000, 1000)]),
    ],
})


# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            if "gsupport" not in g:
                p["guide"] = g + _gd0(support=s)


def RD(a, b, n, x=None, extra=""):
    """support card: a line from a to b with n intervals (and an arrow at x)."""
    step = (b - a) // n
    tail = f" Count up to the arrow: {x:,}." if x is not None else ""
    return SP([f"Lay a string or a strip of paper for the line from {a:,} to {b:,}.", f"Fold it into {n} equal parts and put a counter on each space.",
               f"{b - a:,} shared into {n} equal parts: each part is {step:,}.{tail}{extra}"],
              [f"Draw the line. Shade 1 space and write {step:,} inside.", f"Write the value under every mark: {', '.join(f'{a + i * step:,}' for i in range(1, min(n, 5)))}..."],
              "“Count the spaces, not the marks. The whole difference is shared equally between the spaces.”",
              [NL(a, b, step, **({"marks": [x]} if x is not None else {}))])


add_support(L, {
    "prereq": [
        SP(["Put 1 counter in the hundred thousands of a place value chart (100,000).", "÷ 10: slide it 1 place right: 10,000."], ["Draw 100,000 as 10 equal bars.", "Each bar is 10,000."], "“÷ 10 makes it 10 times smaller.”",
           [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "100000"}]),
        SP(["Count out 10 thousand cubes (or 10 cards of 1,000).", "Share them into 2 equal groups: 5 each = 5,000."], ["Draw a 0 to 10,000 line.", "Mark the middle: 5,000."], "“Half of 10 thousands is 5 thousands.”", [NL(0, 10000, 1000, marks=[5000])]),
        SP(["Put 1 counter in the millions column.", "÷ 10: slide it 1 place right: 100,000."], ["Draw 1,000,000 as 10 equal bars.", "Each bar is 100,000."], "“1 million shared into 10 equal parts.”", [NL(0, 1000000, 100000)]),
    ],
    "ido": [RD(0, 1000000, 10), RD(200000, 400000, 10, 260000), RD(60000, 70000, 5, 64000)],
    "wedo": [RD(4000, 5000, 4, extra=" Write 4,250, 4,500, 4,750."),
             SP(["Fold a paper strip from 30,000 to 40,000 in half: the fold is 35,000.", "Put the arrow's counter on the strip: a little to the right of the fold."], ["Draw the line, mark the midpoint 35,000.", "The arrow is a little to the right of it: about 35,500."],
                "“The midpoint helps us estimate.”", [NL(30000, 40000, 1000, marks=[35500])]),
             RD(0, 1000000, 5, 600000, extra=" Eman said 750,000: Eman used 4 parts."),
             SP(["Fold a 400,000 to 500,000 strip in half.", "The fold is 50,000 from each end: 450,000."], ["Draw the line; halve the difference 100,000: 50,000.", "400,000 + 50,000 = 450,000."], "“Halfway: half of the difference, added to the start.”",
                [NL(400000, 500000, 10000, marks=[450000])])],
    "youdo": [RD(0, 100000, 10, 70000), RD(0, 1000000, 10, 400000), RD(500000, 600000, 10, extra=" Mark 3 is 530,000; mark 7 is 570,000."), RD(0, 1000000, 4, 750000),
              SP(["Label every 100,000 on a 0 to 1,000,000 line.", "Fold the 500,000 to 600,000 space in half: the fold is 550,000."], ["Draw the arrow halfway between 500,000 and 600,000."], "“550,000 is the midpoint of 500,000 and 600,000.”",
                 [NL(0, 1000000, 100000, marks=[550000])]),
              RD(200000, 300000, 10, 281000, extra=" 281,000 is just past 280,000: about 280,000."),
              SP(["Fold a 1,000 to 2,000 strip in half.", "The fold is 500 from each end: 1,500."], ["Draw the line; halve 1,000: 500.", "1,000 + 500 = 1,500, not 1,005."], "“Half of 1,000 is 500, not 5.”", [NL(1000, 2000, 100, marks=[1500])]),
              SP(["Lay 5 strips, each labeled 20,000, end to end from 0.", "Count along: 20,000, 40,000, 60,000, 80,000, 100,000."], ["Draw 5 equal jumps of 20,000.", "5 × 20,000 = 100,000."], "“5 spaces of 20,000 make the whole line.”",
                 [NL(0, 100000, 20000, marks=[100000])])],
    "exit": [RD(0, 80000, 4), RD(50000, 60000, 10, 53000)],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 7.", steps=["Find the 9 column on the multiplication chart.", "Read down to 7: 63.", "Write 63."],
         point="9 × 7 is 1 seven less than 10 × 7 = 70: 63.", ell="Frame: “9 times 7 is ___.”", tier2="Use an array of 9 rows of 7.",
         watch="Writing 56 or 72. Response: “10 × 7 = 70. Take away 7.”", tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}],
         support=SP(["Make 10 rows of 7 counters (70).", "Take 1 row away: 63."], ["Draw a 10 by 7 array, cross out 1 row."], "“9 sevens is 1 seven less than 70.”", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd0(intro="In this box we find 100 more than 83,950.", steps=["Find the hundreds digit: 9.", "1 more hundred makes 10 hundreds: exchange for 1 thousand.", "Write 84,050."],
         point="10 hundreds make 1 thousand, so the thousands digit goes up and the hundreds digit becomes 0.", ell="Frame: “100 more than 83,950 is ___.”", tier2="Put 83,950 on a place value chart.",
         watch="Writing 83,1050 or 83,050. Response: “10 hundreds: exchange for 1 thousand.”", tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 83950}],
         support=SP(["Put 83,950 on a place value chart with counters.", "Add 1 hundred counter: 10 hundreds.", "Swap them for 1 thousand: 84,050."], ["Draw a number line 83,900 to 84,100.", "Jump +100 from 83,950."], "“10 hundreds make 1 thousand.”",
                    [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 83950}, NL(83900, 84100, 50, marks=[84050])])),
    _gd0(intro="In this box we add 600 + 350.", steps=["Add the hundreds: 600 + 300 = 900.", "Add the 50: 950.", "Write 950."],
         point="Adding hundreds to hundreds and tens to tens keeps each place right.", ell="Frame: “600 plus 350 is ___.”", tier2="Use hundred flats and ten rods.",
         watch="Writing 9,050 or 410. Response: “Hundreds with hundreds.”", tools=[{"k": "column", "op": "+", "a": 600, "b": 350}],
         support=SP(["Show 600 and 350 with hundred flats and ten rods.", "Count the flats: 9 hundreds. Rods: 5 tens. 950."], ["Draw a number line from 600: jump +300 to 900, +50 to 950."], "“Hundreds with hundreds, tens with tens.”",
                    [NL(600, 1000, 50, marks=[950])])),
    _gd0(intro="In this box we divide 36 ÷ 4.", steps=["Share 36 into 4 equal groups.", "Or: 4 × what = 36?", "Write 9."],
         point="Division is sharing equally; 4 × 9 = 36, so each group has 9.", ell="Frame: “36 divided by 4 is ___.”", tier2="Share 36 counters into 4 groups.",
         watch="Writing 8 or 32. Response: “Check: 4 × 9 = 36.”", tools=[{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}],
         support=SP(["Share 36 counters into 4 cups, 1 at a time.", "Count 1 cup: 9."], ["Draw 4 circles and share 36 dots.", "Or draw a 4 by 9 array."], "“Divide means share equally.”", [{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 83950}, {"k": "arrowcards", "n": 83950, "split": True}, {"k": "numberline", "from": 83900, "to": 84100, "step": 50, "labels": "all", "marks": [84050]}],
        [{"k": "column", "op": "+", "a": 600, "b": 350}, {"k": "base10", "a": 600, "b": 350, "op": "+"}, {"k": "pvchart", "digits": "600"}],
        [{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}, {"k": "sharemat", "total": 36, "groups": 4, "mode": "share", "answer": 9}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "100000"}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [100000]}, {"k": "arrowcards", "n": 100000, "split": True}],
        [{"k": "numberline", "from": 0, "to": 10000, "step": 1000, "labels": "all"}, {"k": "pvchart", "digits": "10,000"}, {"k": "barmodel", "mode": "share", "total": 10000, "groups": 2, "each": "?", "answer": 5000}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "pvchart", "digits": "1,000,000"}, {"k": "barmodel", "mode": "share", "total": 1000000, "groups": 10, "each": "?", "answer": 100000}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "countingstick", "step": 100000, "from": 0}, {"k": "pvchart", "digits": 100000}],
        [{"k": "numberline", "from": 200000, "to": 400000, "step": 20000, "labels": "all"}, {"k": "estimateline", "from": 200000, "to": 400000, "n": "?", "at": 260000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 260000}],
        [{"k": "numberline", "from": 60000, "to": 70000, "step": 2000, "labels": "all"}, {"k": "estimateline", "from": 60000, "to": 70000, "n": "?", "at": 64000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 64000}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 250, "labels": "all"}, {"k": "zoomline", "n": 4250, "from": 4000, "to": 5000, "levels": 1}, {"k": "barmodel", "mode": "equal", "total": 1000, "groups": 4, "each": "?", "answer": 250}],
        [{"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "all"}, {"k": "estimateline", "from": 30000, "to": 40000, "n": "?", "at": 35500, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 35500}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 200000, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 1000000, "n": "?", "at": 600000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 600000}],
        [{"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all"}, {"k": "estimateline", "from": 400000, "to": 500000, "n": "?", "at": 450000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 450000}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 100000, "n": "?", "at": 70000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 70000}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 1000000, "n": "?", "at": 400000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 400000}],
        [{"k": "numberline", "from": 500000, "to": 600000, "step": 10000, "labels": "all"}, {"k": "pvchart", "digits": 530000}, {"k": "countingstick", "step": 10000, "from": 500000}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 250000, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 1000000, "n": "?", "at": 750000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 750000}],
        [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 1000000, "n": 550000, "at": 550000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 550000}],
        [{"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "all"}, {"k": "estimateline", "from": 200000, "to": 300000, "n": "?", "at": 281000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 281000}],
        [{"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "all"}, {"k": "estimateline", "from": 1000, "to": 2000, "n": "?", "at": 1500, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 1500}],
        [{"k": "numberline", "from": 0, "to": 100000, "step": 20000, "labels": "all"}, {"k": "countingstick", "step": 20000, "from": 0}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 20000, "total": "?", "answer": 100000}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 80000, "step": 20000, "labels": "all"}, {"k": "barmodel", "mode": "equal", "total": 80000, "groups": 4, "each": "?", "answer": 20000}, {"k": "countingstick", "step": 20000, "from": 0}],
        [{"k": "numberline", "from": 50000, "to": 60000, "step": 1000, "labels": "all"}, {"k": "estimateline", "from": 50000, "to": 60000, "n": "?", "at": 53000, "half": True, "ticks": "all"}, {"k": "pvchart", "digits": 53000}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 83950}, {"k": "numberline", "from": 83900, "to": 84100, "step": 50, "labels": "all", "marks": [84050]}),
        ([{"k": "base10", "a": 600, "b": 350, "op": "+"}, {"k": "pvchart", "digits": "600"}], {"k": "numberline", "from": 600, "to": 1000, "step": 50, "labels": "all", "marks": [950]}),
        ([{"k": "sharemat", "total": 36, "groups": 4, "mode": "share", "answer": 9}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}], {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "100000"}, {"k": "barmodel", "mode": "share", "total": 100000, "groups": 10, "each": "?", "answer": 10000}),
        ({"k": "barmodel", "mode": "share", "total": 10000, "groups": 2, "each": "?", "answer": 5000}, {"k": "numberline", "from": 0, "to": 10000, "step": 1000, "labels": "all", "marks": [5000]}),
        ({"k": "pvchart", "digits": "1,000,000"}, {"k": "barmodel", "mode": "share", "total": 1000000, "groups": 10, "each": "?", "answer": 100000}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}),
        ({"k": "numberline", "from": 200000, "to": 400000, "step": 20000, "labels": "all", "marks": [260000]}, {"k": "numberline", "from": 200000, "to": 400000, "step": 20000, "labels": "all", "marks": [260000]}),
        ({"k": "numberline", "from": 60000, "to": 70000, "step": 2000, "labels": "all", "marks": [64000]}, {"k": "numberline", "from": 60000, "to": 70000, "step": 2000, "labels": "all", "marks": [64000]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 4000, "to": 5000, "step": 250, "labels": "all"}, {"k": "numberline", "from": 4000, "to": 5000, "step": 250, "labels": "all"}),
        ({"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "all", "marks": [35500]}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "all", "marks": [35500]}),
        ({"k": "numberline", "from": 0, "to": 1000000, "step": 200000, "labels": "all", "marks": [600000]}, {"k": "numberline", "from": 0, "to": 1000000, "step": 200000, "labels": "all", "marks": [600000]}),
        ({"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all", "marks": [450000]}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all", "marks": [450000]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [70000]}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [70000]}),
        ({"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all", "marks": [400000]}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all", "marks": [400000]}),
        ({"k": "numberline", "from": 500000, "to": 600000, "step": 10000, "labels": "all"}, {"k": "numberline", "from": 500000, "to": 600000, "step": 10000, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 1000000, "step": 250000, "labels": "all", "marks": [750000]}, {"k": "numberline", "from": 0, "to": 1000000, "step": 250000, "labels": "all", "marks": [750000]}),
        ({"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all", "marks": [550000]}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": "all"}),
        ({"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "all", "marks": [281000]}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "all", "marks": [281000]}),
        ({"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "all", "marks": [1500]}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "all", "marks": [1500]}),
        ({"k": "numberline", "from": 0, "to": 100000, "step": 20000, "labels": "all", "marks": [100000]}, {"k": "numberline", "from": 0, "to": 100000, "step": 20000, "labels": "all", "marks": [100000]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 0, "to": 80000, "step": 20000, "labels": "all"}, {"k": "numberline", "from": 0, "to": 80000, "step": 20000, "labels": "all"}),
        ({"k": "numberline", "from": 50000, "to": 60000, "step": 1000, "labels": "all", "marks": [53000]}, {"k": "numberline", "from": 50000, "to": 60000, "step": 1000, "labels": "all", "marks": [53000]}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 2 type): the interval is found; students count up and write the number at the arrow
add_problem(L, "wedo", dict(wide=True, prompt="Write the number at the arrow.", svg=nl(0, 500000, 10, labels="ends", arrows=(300000,)),
                            work=fr("500,000 ÷ 10 = 50,000. Each interval is worth 50,000.") + fr(ARR), a="300,000",
                            notes="Partly worked: the interval is found (50,000). Students count up 6 intervals and write 300,000."),
            dict(intro="In this problem we finish the last step.", point="The first step is done: 500,000 ÷ 10 = 50,000, so each interval is 50,000. Count up 6 intervals: 300,000.",
                 steps=["Read the line: each interval is worth 50,000.", "Count up the spaces to the arrow: 50,000, 100,000 ... 300,000.", "Students write 300,000."],
                 say="“Each interval is worth 50,000. Count up to the arrow with me.”", student="“The arrow points to 300,000.”",
                 ell="Frame: “The arrow points to ___.”", tier2="Touch each space with a finger and count in 50,000s.",
                 watch="Writing 6 or 60,000 (counts the spaces only). Response: “Each space is 50,000. 6 spaces is?”",
                 stuck="Reteach the prerequisite: count in 50s: 50, 100, 150 ... 300 on a 0 to 500 line. Then in 50,000s.", tools=[NL(0, 500000, 50000)]),
            RD(0, 500000, 10, 300000),
            best=[NL(0, 500000, 50000), {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "300000"}],
            tools=(NL(0, 500000, 50000), NL(0, 500000, 50000)), at=0)
# decision 7: 3 ★ problems of one type in a row (write the number at the arrow): 70,000, 400,000 and a new 360,000; "Label the marks" follows
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Write the number at the arrow.", svg=nl(300000, 400000, 10, labels="ends", arrows=(360000,)),
                             work=frs(EACH, ARR), a="10,000; 360,000"),
            dict(intro="In this problem we read an arrow.", point="Difference 100,000. 100,000 ÷ 10 = 10,000. 6 intervals from 300,000: 360,000.",
                 steps=["Difference: 100,000.", "Each interval: 10,000.", "Count up 6: 360,000."], ell="Frame: “It counts up in 10,000s.”", tier2="Count spaces with a finger.",
                 watch="Writing 306,000. Response: “What is each interval worth?”", tell="“The line starts at 300,000. Count up from there.”",
                 stuck="Reteach the prerequisite: 100,000 ÷ 10 = 10,000. Then count in 10,000s from 300,000.", tools=[NL(300000, 400000, 10000)]),
            RD(300000, 400000, 10, 360000),
            best=[NL(300000, 400000, 10000), {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "360000"}],
            tools=(NL(300000, 400000, 10000), NL(300000, 400000, 10000)), at=2)
_I = "Reteach the prerequisite: count the spaces, not the marks. Use a 0 to 100 line in 10s: 10 spaces, 11 marks."
_D = "Reteach the prerequisite: divide by 10. 100,000 ÷ 10 = 10,000: each digit moves 1 place right in a place value chart."
_C = "Reteach the prerequisite: count up in equal steps from a start that is not 0: 200,000, 220,000, 240,000."
_M = "Reteach the prerequisite: halve a number. Half of 10 is 5; half of 100,000 is 50,000. Fold a paper strip."
fill_teacher(L, {
    "prereq": [("“÷ 10: each digit moves 1 place to the right.”", None),
               ("“Half of 10 is 5. Half of 10 thousand is?”", "Reteach the prerequisite: half of 10 is 5. Share 10 cubes into 2 groups."),
               ("“1,000,000 ÷ 10: move each digit 1 place right.”", _D)],
    "ido": [(None, _I), ("“What is the start? What is the end? Find the difference.”", _C), ("“How many spaces? 5. Divide by 5.”", _I)],
    "wedo": [(None, None), ("“How many spaces? Divide 1,000 by 4.”", "Reteach the prerequisite: 1,000 ÷ 4 = 250. Share 4 groups of 250 to make 1,000."),
             ("“Where is the midpoint? Is the arrow near it?”", _M), ("“Is Eman right? Count the spaces with your finger.”", _I),
             ("“What is half of the difference?”", _M)],
    "youdo": [(None, _D), (None, _D), (None, None), (None, _C), (None, _I), (None, _M), (None, _C), (None, _M),
              (None, "Reteach the prerequisite: multiply by a multiple of 10,000. 5 × 2 = 10, so 5 × 20,000 = 100,000.")],
    "exit": [("“Read it yourself. Count the spaces.”", _I), ("“Read it yourself. Find one interval first.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the number at the arrow" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
