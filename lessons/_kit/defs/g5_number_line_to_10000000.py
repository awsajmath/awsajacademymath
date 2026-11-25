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
    Wm(wq("In 6,250,000, what is the 2 worth?", None, "{B}"), "200,000", "In 6,250,000, what is the 2 worth?", "Place value", "last week"),
    calc("1,000,000 ÷ 5 =", "200,000", "Division", "last term"),
    calc("100,000 ÷ 4 =", "25,000", "Division", "last term"),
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
        dict(wide=True, prompt="What number is at the arrow?", svg=nl(0, 1000000, 10, labels="ends", arrows=(700000,)), work=frs(EACH, ARR), a="100,000; 700,000",
             notes="Same structure, smaller scale: 1,000,000 ÷ 10 = 100,000. Count up 7."),
        dict(wide=True, prompt="What number is at the arrow?", svg=nl(0, 10000000, 5, labels="ends", arrows=(6000000,)), work=frs(EACH, ARR), a="2,000,000; 6,000,000",
             notes="Only 5 intervals: 10,000,000 ÷ 5 = 2,000,000. Count up 3: 6,000,000."),
    ],
    wedo=[
        dict(wide=True, prompt="Label the marks.", svg=nl(5000000, 10000000, 4, labels="ends", boxes=(1, 2, 3), fs=22), work=fr(EACH),
             a="1,250,000; 6,250,000, 7,500,000, 8,750,000", notes="Difference 5,000,000. 4 intervals: 1,250,000 each."),
        dict(wide=True, prompt="Estimate the number at the arrow.", svg=nl(1000000, 2000000, 1, labels="ends", arrows=(1500000,)), work=fr(f"The arrow is about {wb(9)}."),
             a="1,500,000", notes="The arrow is halfway between 1,000,000 and 2,000,000: the midpoint, 1,500,000."),
        dict(wide=True, prompt="Tiny says: “The midpoint of 3,000,000 and 4,000,000 is 3,050,000.” Circle True or False. Explain.",
             svg=nl(3000000, 4000000, 10, labels="ends"), work=TF + fr(f"The midpoint is {wb(9)}."), a="False. 3,500,000",
             notes="Half of 1,000,000 is 500,000, not 50,000. 3,000,000 + 500,000 = 3,500,000."),
        dict(wide=True, prompt="The line goes from 0 to 10,000,000 in 5 equal parts. Is the arrow at 7,500,000? Circle it.",
             svg=nl(0, 10000000, 5, labels="ends", arrows=(8000000,)), work=mc(["Yes, 7,500,000", "No, 8,000,000", "No, 4,000,000"]), a="b) No, 8,000,000",
             notes="10,000,000 ÷ 5 = 2,000,000. The arrow is on the 4th mark: 8,000,000."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="What number is at the arrow?", svg=nl(0, 10000000, 10, labels="ends", arrows=(4000000,)), work=fr(ARR), a="4,000,000"),
        dict(stars=1, wide=True, prompt="What number is at the arrow?", svg=nl(0, 1000000, 10, labels="ends", arrows=(300000,)), work=frs(EACH, ARR), a="100,000; 300,000"),
        dict(stars=1, wide=True, prompt="Label the marks.", svg=nl(2000000, 3000000, 10, labels="ends", boxes=(2, 6), fs=22), work="", a="2,200,000 and 2,600,000"),
        dict(stars=2, wide=True, prompt="What number is at the arrow?", svg=nl(0, 10000000, 4, labels="ends", arrows=(7500000,)), work=frs(EACH, ARR), a="2,500,000; 7,500,000"),
        dict(stars=2, wide=True, prompt="Draw an arrow at 4,500,000.", svg=W(nl(0, 10000000, 10, labels="ends")), work="", a="Halfway between 4,000,000 and 5,000,000"),
        dict(stars=2, wide=True, prompt="Estimate the number at the arrow. Circle it.", svg=nl(6000000, 7000000, 10, labels="ends", arrows=(6820000,)),
             work=mc(["6,200,000", "6,500,000", "6,800,000"]), a="c) 6,800,000"),
        dict(stars=3, wide=True, prompt="A is 2,000,000. B is 5,500,000. Find the difference.", svg=nl(0, 10000000, 10, labels="ends", arrows=(2000000, 5500000), arrow_labels=("A", "B")),
             work=frs(f"A = {wb(9)}", f"B = {wb(9)}", f"B − A = {wb(9)}"), a="A = 2,000,000; B = 5,500,000; B − A = 3,500,000"),
        dict(stars=3, wide=True, prompt="The midpoint of a line is 6,000,000. The start is 4,000,000. Find the end.", work=fr(f"The end is {wb(9)}."), a="8,000,000"),
    ],
    exit=[
        dict(wide=True, prompt="A line from 0 to 10,000,000 has 5 equal parts.", svg=nl(0, 10000000, 5, labels="ends"), work=fr(EACH), a="2,000,000"),
        dict(wide=True, prompt="Find the midpoint of 3,000,000 and 4,000,000.", work=fr(f"The midpoint is {wb(9)}."), a="3,500,000"),
    ],
)
L["student_intro"] = "In this lesson we will read and mark numbers on number lines to 10,000,000. We find what one interval is worth."
finish_warm(L, WARM4, "A multiplication chart for box 1; a place value chart to M for box 2; known facts (10 ÷ 5) for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 5 · Number line to 10,000,000"
L["guide_url"] = ""
L["guide"] = guide(
    one="Each interval on a number line is worth (end − start) ÷ number of intervals: “The difference is ___. There are ___ intervals. Each interval is worth ___.”",
    dnm="count the intervals (gaps), not the marks. Read the end points first: not every line counts in millions. Half of 1,000,000 is 500,000, so the midpoint of 3 and 4 million is 3,500,000.",
    model="A number line with the end points labeled; one interval shaded and its value written in it.",
    avoid="Reading the arrow before finding the interval; assuming every line jumps in 1,000,000s.",
    strands=["times tables (fluency)", "place value (last week)", "division (last term)", "division (last term)"],
    checks=["10,000,000 ÷ 10 = 1,000,000.", "Half of 1,000,000 is 500,000.", "1,000,000 ÷ 10 = 100,000."],
    gate="if “each interval is worth the difference ÷ the intervals” is not secure on a 0 to 1,000,000 line, stay there first.",
    vocab=[("interval", "the space between 2 marks"), ("difference", "end − start"), ("midpoint", "halfway")],
    words=["“What are the values at the start and the end?”", "“What is the difference? How many intervals?”", "“Difference ÷ intervals: what is each worth?”",
           "“Where is the midpoint? Half of a million is ___?”"],
    routine="Read the ends, find one interval, say the stem, then mark or read the point.",
    route=["0 to 10,000,000 in 10: 1,000,000 each.", "0 to 1,000,000: the same structure.", "5 intervals: 2,000,000 each.",
           "5,000,000 to 10,000,000 in 4: 1,250,000 each.", "Midpoints and estimates.", "Fix Tiny's midpoint."],
    ido_watch=["<b>Counts 11 marks:</b> “Count the jumps between the marks.”", "<b>Assumes 1,000,000 jumps on a 5-part line:</b> “Read the ends. Divide.”"],
    talk="Partner A reads the end points and the difference. Partner B counts the intervals and divides. Both say the stem.",
    wedo_watch=["<b>Agrees with Tiny (3,050,000):</b> “What is half of 1,000,000?”", "<b>Says 7,500,000 for the 4th mark:</b> “What is each interval worth?”"],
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
        N("In this problem we check Tiny.", "Half of 1,000,000 is 500,000, so the midpoint is 3,500,000. Tiny added 50,000.", ["Difference: 1,000,000.", "Half: 500,000.", "Circle False.", "3,500,000."],
          "Frame: “Tiny is wrong because ___.”", "Number line 3,000,000 to 4,000,000 in 10 gaps.", "Agreeing with Tiny. Response: “Where is 3,050,000 on the line?”",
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
