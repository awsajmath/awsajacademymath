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
        dict(wide=True, prompt="What number is at the arrow?", svg=nl(200000, 400000, 10, labels="ends", arrows=(260000,)), work=frs(EACH, ARR), a="20,000; 260,000",
             notes="Difference 200,000. 10 intervals: 200,000 ÷ 10 = 20,000. Count up 3: 220,000, 240,000, 260,000."),
        dict(wide=True, prompt="What number is at the arrow?", svg=nl(60000, 70000, 5, labels="ends", arrows=(64000,)), work=frs(EACH, ARR), a="2,000; 64,000",
             notes="Only 5 intervals. 10,000 ÷ 5 = 2,000. Count up 2: 62,000, 64,000."),
    ],
    wedo=[
        dict(wide=True, prompt="Label the marks.", svg=nl(4000, 5000, 4, labels="ends", boxes=(1, 2, 3)), work=fr(EACH), a="250; 4,250, 4,500, 4,750",
             notes="4 intervals: 1,000 ÷ 4 = 250. Count up in 250s."),
        dict(wide=True, prompt="Estimate the number at the arrow.", svg=nl(0, 100000, 10, labels={0, 3, 4, 10}, arrows=(35500,)), work=fr(f"The arrow is about {wb(7)}."),
             a="about 35,000", notes="The arrow is between 30,000 and 40,000. The midpoint is 35,000. The arrow is very near it."),
        dict(wide=True, prompt="Tiny says: “The arrow points to 750,000.” Circle True or False. Explain.", svg=nl(0, 1000000, 5, labels="ends", arrows=(600000,)),
             work=TF + fr(ARR), a="False. 1,000,000 ÷ 5 = 200,000. The arrow is at 600,000.",
             notes="Tiny counted 4 marks between the ends. There are 5 spaces. Each is 200,000; 3 spaces is 600,000."),
        dict(wide=True, prompt="What is the midpoint of 400,000 and 500,000? Circle it.", work=mc(["400,500", "450,000", "405,000"]), a="b) 450,000",
             notes="The difference is 100,000. Half of 100,000 is 50,000. 400,000 + 50,000 = 450,000."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="What number is at the arrow?", svg=nl(0, 100000, 10, labels="ends", arrows=(70000,)), work=frs(EACH, ARR), a="10,000; 70,000"),
        dict(stars=1, wide=True, prompt="What number is at the arrow?", svg=nl(0, 1000000, 10, labels="ends", arrows=(400000,)), work=fr(ARR), a="400,000"),
        dict(stars=1, wide=True, prompt="Label the marks.", svg=nl(500000, 600000, 10, labels="ends", boxes=(3, 7)), work="", a="530,000 and 570,000"),
        dict(stars=2, wide=True, prompt="What number is at the arrow?", svg=nl(0, 1000000, 4, labels="ends", arrows=(750000,)), work=frs(EACH, ARR), a="250,000; 750,000"),
        dict(stars=2, wide=True, prompt="Draw an arrow at 550,000.", svg=W(nl(0, 1000000, 10, labels="ends")), work="", a="Arrow halfway between 500,000 and 600,000"),
        dict(stars=2, wide=True, prompt="Estimate the number at the arrow. Circle it.", svg=nl(200000, 300000, 10, labels="ends", arrows=(281000,)),
             work=mc(["220,000", "250,000", "280,000"]), a="c) 280,000"),
        dict(stars=3, wide=True, prompt="Ali says: “The midpoint of 1,000 and 2,000 is 1,005.” Circle True or False. Explain.", work=TF + fr("The midpoint is {B}."),
             a="False. 1,500"),
        dict(stars=3, wide=True, prompt="The line has 5 intervals. Each interval is worth 20,000. Find the end point.", svg=nl(0, 100000, 5, labels={0}, boxes=(5,)),
             work="", a="100,000"),
    ],
    exit=[
        dict(wide=True, prompt="A line from 0 to 100,000 has 10 intervals.", svg=nl(0, 100000, 10, labels="ends"), work=fr(EACH), a="10,000"),
        dict(wide=True, prompt="What number is at the arrow?", svg=nl(50000, 60000, 10, labels="ends", arrows=(53000,)), work=fr(ARR), a="53,000"),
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
           "4,000 to 5,000 with 4 intervals: 250 each.", "Estimate with the midpoint.", "Fix Tiny: count the spaces."],
    ido_watch=["<b>Counts marks (11) not spaces (10):</b> “Point to each space. How many?”", "<b>Says 230,000 for 3 steps:</b> “What is one interval worth? 20,000.”"],
    talk="Partner A points to each interval and counts the spaces. Partner B says the stem: “The difference is ___. There are ___ intervals. It counts up in ___.”",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count the spaces with your finger: 5.”", "<b>Midpoint 400,500:</b> “Half of 100,000 is ___?”"],
    stuck="Use a 0 to 100 line counting in 10s first, then come back to the big line.",
    indep="Check every child's first ★ problem within 2 minutes. Read each line's end points aloud. Write the interval value before reading the arrow.",
    skip="Protect: find the interval, count up, read and label. Leave estimating and ★★★ (Ali, missing end) until reading marks is secure.",
    exits=["0 to 100,000 in 10 intervals: 10,000 each.", "50,000 to 60,000: the arrow is at 53,000."],
    show="Show Tiny's line (0 to 1,000,000, 5 intervals, arrow on the 3rd mark). “Tiny says 750,000. What did Tiny count wrong?” (600,000.)",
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
          "Place value chart.", "Writing 1,000. Response: “Count the zeros.”", tools=[{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "100000"}],
          stuck="Gate: if these divisions are not secure, no interval can be found. Practise them first."),
        N("In this problem we halve 10,000.", "Half of 10 thousand is 5 thousand.", ["Half of 10 is 5.", "Write 5,000."], "Frame: “Half of 10,000 is 5,000.”", "Number line 0 to 10,000.",
          "Writing 500. Response: “10 thousand, half is 5 thousand.”", tools=[NL(0, 10000, 1000)]),
        N("In this problem we divide 1,000,000 by 10.", "Each digit moves one place right: 100,000.", ["1,000,000 ÷ 10.", "Write 100,000."],
          "Frame: “1,000,000 ÷ 10 = 100,000.”", "Place value chart to M.", "Writing 10,000. Response: “Count the zeros: one fewer.”", tools=[NL(0, 1000000, 100000)]),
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
        N("In this problem we estimate.", "Between 30,000 and 40,000 the midpoint is 35,000. The arrow is almost on it: about 35,000.",
          ["Find the 2 marks: 30,000 and 40,000.", "Midpoint: 35,000.", "Left or right? Very close.", "About 35,000."], "Frame: “The midpoint is ___, so the arrow is about ___.”",
          "Mark the midpoint first.", "Writing 30,000. Response: “Is it on the mark, or between?”", tools=[NL(30000, 40000, 1000)]),
        N("In this problem we check Tiny.", "Tiny counted 4 marks between the ends. There are 5 spaces: 200,000 each, so 600,000.",
          ["Count the spaces: 5.", "1,000,000 ÷ 5 = 200,000.", "3 spaces: 600,000.", "Circle False."], "Frame: “Tiny is wrong because ___.”", "Count the spaces with a finger.",
          "Agreeing with Tiny. Response: “Count the spaces, not the marks.”", tools=[NL(0, 1000000, 200000)]),
        N("In this problem we find a midpoint.", "Half of the difference 100,000 is 50,000: 450,000.", ["Difference: 100,000.", "Half: 50,000.", "400,000 + 50,000.", "Circle b)."],
          "Frame: “The midpoint of ___ and ___ is ___.”", "Number line 400,000 to 500,000.", "Circling 400,500. Response: “Half of 100,000?”", tools=[NL(400000, 500000, 10000)]),
    ],
    "youdo": [
        N("In this problem we read an arrow.", "100,000 ÷ 10 = 10,000. 7 intervals: 70,000.", ["Each interval: 10,000.", "Count 7.", "Write 70,000."], "Frame: “It counts up in 10,000s.”",
          "Count spaces with a finger.", "Writing 7,000. Response: “What is each worth?”", tell="“Find one interval first.”", tools=[NL(0, 100000, 10000)]),
        N("In this problem we read an arrow.", "1,000,000 ÷ 10 = 100,000. 4 intervals: 400,000.", ["Each: 100,000.", "Count 4.", "Write 400,000."], "Frame: “The arrow points to 400,000.”",
          "Number line.", "Writing 40,000. Response: “Count the zeros.”", tell="“Read the end points first.”", tools=[NL(0, 1000000, 100000)]),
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
          "Frame: “Ali is wrong because ___.”", "Number line 1,000 to 2,000.", "Writing 1,050. Response: “Half of 1,000?”", tell="“Halve the difference.”",
          reveals="Finds a midpoint. Skip if overloaded.", tools=[NL(1000, 2000, 100)]),
        N("In this problem we find the end point.", "★★★ 5 intervals of 20,000: 5 × 20,000 = 100,000.", ["Count the spaces: 5.", "5 × 20,000.", "Write 100,000."],
          "Frame: “5 intervals of 20,000 make ___.”", "Count up in 20,000s along the line.", "Writing 120,000 (6 marks). Response: “Count the spaces.”",
          tell="“Count up in 20,000s.”", reveals="Works back from an interval. Skip if overloaded.", tools=[NL(0, 100000, 20000)]),
    ],
    "exit": [
        N("In this problem we find one interval.", "100,000 ÷ 10 = 10,000.", ["Difference ÷ intervals."], "Read the question aloud.", "Read aloud; no prompting.",
          "Dividing by 11. Note it.", reveals="Finds the interval value."),
        N("In this problem we read an arrow.", "10,000 ÷ 10 = 1,000. 3 intervals: 53,000.", ["Each: 1,000.", "Count 3."], "Read the question aloud.", "Read aloud.",
          "Writing 80,000. Note it.", reveals="Counts up to read a mark."),
    ],
})
