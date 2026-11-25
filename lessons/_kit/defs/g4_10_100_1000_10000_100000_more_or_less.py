"""G4 · 10 / 100 / 1,000 / 10,000 / 100,000 more or less.
Sources: WRM Y5 Autumn Block 1 (Place value) Step 7 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). To find 10, 100, 1,000, 10,000 or 100,000 more or less, find the column where that amount lives and
change only that digit; when a column goes past 9 (or below 0), exchange with the next column (2,090 + 10 = 2,100).
Pictures are our own: place value charts with the changing column in yellow, place value counters with the added counter
ringed in green. Test formats practised: multiple choice, circle all that apply, True / False with Explain. Year build yb77."""
from defs._k_w09 import trk
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvchart, pvcount,
                        COLS6, COLS5)

C4 = ("Th", "H", "T", "O")
PV = lambda d, cols=COLS6: {"k": "pvchart", "cols": list(cols), "digits": str(d)}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}

WARM4 = [
    calc("6 × 7 =", "42", "Times tables", "fluency"),
    Wm(wq("What is the value of the 5?", None, "352,410: the 5 is worth {B}."), "50,000", "What is the 5 worth in 352,410?", "Place value", "last week"),
    calc("345 + 200 =", "545", "Addition", "last term"),
    Wm(wq("Round 46 to the nearest 10.", None, "{B}"), "50", "Round 46 to the nearest 10.", "Rounding", "earlier grade"),
]

L = dict(
    id="G4_10_100_1000_10000_100000_more_or_less", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "counters"],
    grade="Grade 4",
    title="10 / 100 / 1,000 / 10,000 / 100,000 more or less",
    ican="I can find 10, 100, 1,000, 10,000 or 100,000 more or less than a number.",
    ccss="4.NBT.A.1",
    wrm="WRM Year 5 · Autumn Block 1 · Step 7",
    prereq=[
        dict(q=big("10 more than 3,684 is {B}."), a="3,694", slide="10 more than 3,684 is ___"),
        dict(q=big("1,000 less than 5,210 is {B}."), a="4,210", slide="1,000 less than 5,210 is ___"),
        dict(q=big("1,000 more than 7,240 is {B}."), a="8,240", slide="1,000 more than 7,240 is ___"),
    ],
    intro=dict(
        vocab=[("more", "add: the number gets greater"), ("less", "subtract: the number gets smaller"), ("place", "the column a digit is in")],
        svg=pvchart([312368, 312378], hot="T", labels=["", "+10"], lw=90),
        rule="10 lives in the tens column. To find 10 more, add 1 to the tens digit only: 312,368 → 312,378.",
        stem="___ more than ___ is ___. ___ less than ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 10 more than 312,368.", svg=pvchart([312368], hot="T"), work=fr("10 more than 312,368 is {B}."), a="312,378",
             notes="10 lives in the tens. Tens: 6 + 1 = 7. Every other digit stays the same."),
        dict(wide=True, prompt="Find 10,000 less than 312,368.", svg=pvchart([312368], hot="TTh"), work=fr("10,000 less than 312,368 is {B}."), a="302,368",
             notes="10,000 lives in the ten thousands. 1 − 1 = 0. The 0 stays: 302,368, not 32,368."),
        dict(wide=True, prompt="Find 10 more than 2,090.", svg=pvcount(2090, cols=C4, add="T", r=30, gap=8), work=fr("10 more than 2,090 is {B}."), a="2,100",
             notes="The tens has 9. Add 1 more: 10 tens. Exchange 10 tens for 1 hundred: 2,100."),
    ],
    wedo=[
        dict(wide=True, prompt="The numbers go up by 100. Complete.", work=big("45,320 · 45,420 · {B} · {B}"), a="45,520 · 45,620",
             notes="100 lives in the hundreds. Only the hundreds digit goes up: 3, 4, 5, 6."),
        dict(wide=True, prompt="Find 100,000 more than 274,815.", svg=pvchart([274815], hot="HTh"), work=fr("100,000 more than 274,815 is {B}."), a="374,815",
             notes="100,000 lives in the hundred thousands: 2 + 1 = 3."),
        dict(wide=True, prompt="Tiny says: “100 less than 2,062 is 2,962.” Circle True or False. Explain.", svg=pvchart([2062], cols=C4, hot="H"),
             work=TF + fr("100 less than 2,062 is {B}."), a="False. 1,962",
             notes="There are 0 hundreds. Exchange 1 thousand for 10 hundreds: 1 thousand, 9 hundreds left. 1,962."),
        dict(wide=True, prompt="Which number is 1,000 more than 49,500? Circle it.", work=mc(["49,600", "50,500", "59,500"]), a="b) 50,500",
             notes="Thousands: 9 + 1 = 10. Exchange: 10 thousands = 1 ten thousand. 50,500."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", work=big("10 more than 45,627 is {B}."), a="45,637"),
        dict(stars=1, prompt="Complete.", work=big("100 less than 83,950 is {B}."), a="83,850"),
        dict(stars=1, prompt="Complete.", work=big("1,000 more than 256,301 is {B}."), a="257,301"),
        dict(stars=2, wide=True, prompt="Complete for 64,309.", svg=pvchart([64309], cols=COLS5, hot="TTh"),
             work=frs("10,000 more is {B}.", "10,000 less is {B}."), a="74,309; 54,309"),
        dict(stars=2, prompt="Complete.", work=big("100 more than 199,950 is {B}."), a="200,050"),
        dict(stars=2, prompt="Add 100 to each number. Circle all the numbers where the thousands digit changes.", work=choices(["3,950", "5,450", "6,920", "12,980"]),
             a="3,950, 6,920 and 12,980"),
        dict(stars=3, wide=True, prompt="“These numbers go up by 100: 9,492 · 9,502 · 9,512.” Circle True or False. Explain.", work=TF,
             a="False. They go up by 10: the tens digit changes."),
        dict(stars=3, wide=True, prompt="Ali says: “10 more than 312,368 is 3,123,680.” Circle True or False. Explain.", work=TF + fr("10 more is {B}."),
             a="False. 312,378. Ali added a zero; 10 more changes only the tens."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("1,000 less than 20,417 is {B}.", "{B} is 10 less than 20,417."), a="19,417; 20,407"),
        dict(wide=True, prompt="The numbers go up by 1,000. Find the mistake. Write the correct number.", work=big("7,875 · 8,875 · 9,875 · 11,875") + fr("It should be {B}."),
             a="10,875 (not 11,875)"),
    ],
)
L["student_intro"] = "In this lesson we will find 10, 100, 1,000, 10,000 or 100,000 more or less. We change only one column."
finish_warm(L, WARM4, "A multiplication chart for box 1; a place value chart for box 2; base 10 for box 3; a 40 to 50 number line for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 7 · 10/100/1,000/10,000/100,000 more or less"
L["guide_url"] = ""
L["guide"] = guide(
    one="To find 10, 100, 1,000, 10,000 or 100,000 more or less, change only the digit in that column: “___ more than ___ is ___.”",
    dnm="find the column first, then change only that digit. When a column passes 9 (or 0), exchange with the next column: 10 more than 2,090 is 2,100. 10 more is not “add a zero”.",
    model="A place value chart (HTh TTh Th | H T O) with the changing column shaded; place value counters for the exchange.",
    avoid="“Add a zero” (312,368 becomes 3,123,680). Changing more than one digit when no column crosses 9.",
    strands=["times tables (fluency)", "place value (last week)", "addition (last term)", "rounding (earlier grade)"],
    checks=["10 more than 3,684 is 3,694.", "1,000 less than 5,210 is 4,210.", "1,000 more than 7,240 is 8,240."],
    gate="if a child cannot find 10, 100 or 1,000 more or less with a 4-digit number, stay there. Build 3,684 with counters, add one tens counter, read the new number.",
    vocab=[("more", "add: the number gets greater"), ("less", "subtract: the number gets smaller"), ("place", "the column a digit is in")],
    words=["“Which column does 10,000 live in?”", "“Change only that digit. What stays the same?”", "“The column has 10. What do we exchange?”",
           "“Say it two ways.”"],
    routine="Read the number, find the column, change one digit, say the stem, check for an exchange.",
    route=["Name the column for each power of 10.", "10 more: tens + 1 (312,378).", "10,000 less: ten thousands − 1 (302,368).",
           "A boundary: 10 more than 2,090 is 2,100.", "Count in 100s and 1,000s; then backwards.", "Fix Tiny: 100 less than 2,062 is 1,962."],
    ido_watch=["<b>Writes 32,368 for 10,000 less:</b> “The ten thousands digit becomes 0. Keep the 0.”",
               "<b>Writes 3,000 for 10 more than 2,090:</b> “90 + 10 = 100. Only the hundreds changes.”"],
    talk="Partner A says a number and an amount (“1,000 less”). Partner B points to the column, then says the stem both ways.",
    wedo_watch=["<b>Agrees with Tiny (2,962):</b> “There are 0 hundreds. Take 1 thousand and exchange it.”",
                "<b>Picks 49,600:</b> “Is 1,000 in the hundreds? Which column?”"],
    stuck="Use a 4-digit number with counters and no exchange first. Ask: “Does the tens or the hundreds change?”",
    indep="Check every child's first ★ problem within 2 minutes. Place value charts on tables. Say the stem before writing.",
    skip="Protect: one column changes, both ways, with one boundary. Leave ★★★ (Tiny's sequence, Ali's zero) until secure.",
    exits=["19,417 and 20,407: both directions, correct column.", "10,875: crosses 9,875 to 10,875 (exchange)."],
    show="“What is 100 more than 199,950? Which columns change and why?” (200,050: exchange twice.)",
    stems="“___ more than ___ is ___.” “___ is ___ less than ___.” “Only the ___ digit changes.” “10 in this column exchanges for 1 in the next.”",
    support="Place value charts to HTh, place value counters, number lines.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: more, less and place.",
                      point="Each column holds one power of 10. Adding 10 adds 1 ten, so only the tens digit changes: 312,368 becomes 312,378. The other columns do not change.",
                      ell="Point to the tens column: “10 lives here.” Students echo: “10 more than 312,368 is 312,378.”",
                      student="“10 more than 312,368 is 312,378.” Choral, partner, alone.",
                      tier2="Place value counters on a chart: add one tens counter and read the new number.",
                      watch="Children who add a zero (3,123,680). Response: “10 more is 1 more ten. Which column?”")

attach(L, {
    "prereq": [
        N("In this problem we find 10 more.", "10 more changes the tens: 8 + 1 = 9.", ["Find the tens: 8.", "Add 1: 9.", "Write 3,694."], "Frame: “10 more than 3,684 is 3,694.”",
          "Counters on a Th H T O chart.", "Writing 3,685. Response: “10 lives in the tens.”", tools=[PV(3684, ("Th", "H", "T", "O"))]),
        N("In this problem we find 1,000 less.", "1,000 less changes the thousands: 5 − 1 = 4.", ["Find the thousands: 5.", "Take 1: 4.", "Write 4,210."],
          "Frame: “1,000 less than 5,210 is 4,210.”", "Counters on a chart.", "Writing 5,200. Response: “Which column is 1,000?”", tools=[PV(5210, ("Th", "H", "T", "O"))]),
        N("In this problem we count in 1,000s.", "Only the thousands digit goes up: 6, 7, 8.", ["Look at the thousands: 7.", "Add 1: 8.", "Write 8,240."], "Frame: “1,000 more than 7,240 is 8,240.”",
          "Number line in 1,000s.", "Writing 7,250. Response: “We count in 1,000s.”", tools=[NL(6000, 9000, 1000)],
          stuck="Gate: if 4-digit more or less is not secure, use the TA pre-teach with counters first."),
    ],
    "ido": [
        N("In this problem we find 10 more than a 6-digit number.", "10 is 1 ten, so only the tens column gets 1 more: 6 tens become 7 tens. 312,378.",
          ["Point to the tens column: 6.", "Add 1: 7.", "Copy the other digits.", "Say the stem."], "Frame: “10 more than 312,368 is 312,378.”",
          "Add 1 tens counter on a chart.", "Writing 3,123,680 (added a zero). Response: “10 more is 1 more ten, not 10 times.”",
          say="“Which place does 10 live in? Change only that digit.”", tools=[PV(312368)]),
        N("In this problem we find 10,000 less.", "10,000 is 1 ten thousand, so the ten thousands digit goes down by 1: 1 becomes 0. The 0 stays as a place holder.",
          ["Point to the ten thousands: 1.", "Take 1: 0.", "Keep the 0: 302,368."], "Frame: “10,000 less than 312,368 is 302,368.”",
          "Take away 1 counter from the TTh column.", "Writing 32,368 (dropped the 0). Response: “Count the digits: still 6.”", tools=[PV(312368)]),
        N("In this problem 10 more crosses a hundred.", "9 tens and 1 more ten make 10 tens. 10 tens = 1 hundred, so the tens become 0 and the hundreds go up: 2,100.",
          ["Tens: 9 + 1 = 10.", "Exchange 10 tens for 1 hundred.", "Hundreds: 0 + 1 = 1. Tens: 0.", "Write 2,100."],
          "Frame: “10 tens exchange for 1 hundred.”", "Counters: make 10 tens, swap them for 1 hundred counter.",
          "Writing 2,0100 or 3,000. Response: “90 + 10 = 100. Only the hundreds changes.”", tools=[PV(2090, ("Th", "H", "T", "O"))]),
    ],
    "wedo": [
        N("In this problem we count in 100s.", "Each step adds 1 hundred, so only the hundreds digit goes up: 5, then 6.", ["Hundreds: 3, 4.", "Next: 5, then 6.", "Write 45,520 and 45,620."],
          "Frame: “The numbers go up by 100.”", "Number line in 100s.", "Writing 45,430. Response: “Which digit changes each time?”", tools=[NL(45300, 45700, 100)]),
        N("In this problem we find 100,000 more.", "100,000 lives in the hundred thousands: 2 becomes 3.", ["Point to HTh: 2.", "Add 1: 3.", "Write 374,815."],
          "Frame: “100,000 more than 274,815 is 374,815.”", "Chart with the HTh column shaded.", "Writing 284,815. Response: “Is 100,000 in the TTh column?”", tools=[PV(274815)]),
        N("In this problem we check Tiny.", "2,062 has 0 hundreds. We exchange 1 thousand for 10 hundreds, then take 1: 1 thousand, 9 hundreds: 1,962.",
          ["Hundreds: 0. Cannot take 1.", "Exchange 1 thousand for 10 hundreds.", "Take 1 hundred: 9.", "Write 1,962. Circle False."],
          "Frame: “Tiny is wrong because ___.”", "Counters: break 1 thousand counter into 10 hundreds.", "Agreeing with Tiny. Response: “Is 2,962 less than 2,062?”",
          tools=[PV(2062, ("Th", "H", "T", "O"))]),
        N("In this problem we choose 1,000 more.", "Thousands: 9 + 1 = 10, so exchange 10 thousands for 1 ten thousand: 50,500.", ["Thousands: 9.", "Add 1: 10. Exchange.", "Circle b) 50,500."],
          "Frame: “1,000 more than 49,500 is 50,500.”", "Number line 48,000 to 51,000.", "Circling a). Response: “a) is 100 more.”", tools=[NL(48500, 51500, 1000)]),
    ],
    "youdo": [
        N("In this problem we find 10 more.", "Tens: 2 + 1 = 3.", ["Find the tens.", "Add 1.", "Write 45,637."], "Frame: “10 more than 45,627 is 45,637.”", "Place value chart.",
          "Writing 45,628. Response: “10, not 1.”", tell="“Find the tens column first.”", tools=[PV(45627, COLS5)]),
        N("In this problem we find 100 less.", "Hundreds: 9 − 1 = 8.", ["Find the hundreds.", "Take 1.", "Write 83,850."], "Frame: “100 less than 83,950 is 83,850.”", "Place value chart.",
          "Writing 83,940. Response: “100 lives in the hundreds.”", tell="“Less means take away.”", tools=[PV(83950, COLS5)]),
        N("In this problem we find 1,000 more.", "Thousands: 6 + 1 = 7.", ["Find the thousands.", "Add 1.", "Write 257,301."], "Frame: “1,000 more than 256,301 is 257,301.”",
          "Place value chart.", "Writing 266,301. Response: “Is that the thousands?”", tell="“Count the columns from the right.”", tools=[PV(256301)]),
        N("In this problem we find 10,000 more and less.", "★★ Ten thousands: 6 + 1 = 7 and 6 − 1 = 5.", ["Find the TTh digit: 6.", "More: 74,309.", "Less: 54,309."],
          "Frame: “10,000 more than 64,309 is 74,309.”", "Shaded chart.", "Changing the thousands. Response: “Which column is 10,000?”",
          tell="“The yellow column changes.”", tools=[PV(64309, COLS5)]),
        N("In this problem 100 more crosses 2 columns.", "★★ Hundreds: 9 + 1 = 10: exchange. Then thousands 9 + 1 = 10: exchange. 200,050.",
          ["Hundreds: 9 + 1 = 10, exchange.", "Thousands: 9 + 1 = 10, exchange.", "Ten thousands: 9 + 1 = 10, exchange.", "Write 200,050."],
          "Frame: “10 hundreds exchange for 1 thousand.”", "Counters on a chart.", "Writing 1,991,050. Response: “One column at a time. Exchange each 10.”",
          tell="“Check for 10 in a column.”", tools=[PV(199950)]),
        N("In this problem we circle all that apply.", "★★ 100 more changes the thousands only when the hundreds digit is 9: 10 hundreds exchange for 1 thousand. 3,950, 6,920 and 12,980.",
          ["Add 100 to each number.", "Did the thousands digit change?", "Circle 3,950, 6,920 and 12,980."], "Frame: “3,950 + 100 = 4,050, so the thousands changed.”",
          "Counters: add 1 hundred to 9 hundreds and exchange.", "Circling only one. Response: “There may be more than 1.”", tell="“Look for a 9 in the hundreds.”",
          tools=[NL(3800, 4200, 100)]),
        N("In this problem we check a sequence.", "★★★ 9,492 to 9,502: the tens go 9 to 10 (exchange). The step is 10, not 100.",
          ["Find 9,502 − 9,492 = 10.", "Check the next step: 10.", "Circle False.", "Explain."], "Frame: “It is false because the step is 10.”", "Number line 9,490 to 9,520.",
          "Circling True (the hundreds change). Response: “What is the difference between the numbers?”", tell="“Find the difference between 2 numbers.”",
          reveals="Sees an exchange in a sequence. Skip if overloaded.", tools=[NL(9490, 9520, 10)]),
        N("In this problem Ali adds a zero.", "★★★ 10 more is 1 more ten, not 10 times. 312,378.", ["Find the tens: 6.", "Add 1: 7.", "Circle False.", "Write 312,378."],
          "Frame: “Ali is wrong because ___.”", "Counters: add 1 ten.", "Agreeing with Ali. Response: “Is 3 million just 10 more?”",
          tell="“10 more is 1 more ten.”", reveals="Rejects “add a zero”. Skip if overloaded.", tools=[PV(312368)]),
    ],
    "exit": [
        N("In this problem we find 1,000 less and 10 less.", "Thousands: 0 − 1, exchange: 19,417. Tens: 1 − 1 = 0: 20,407.", ["1,000 less: 19,417.", "10 less: 20,407."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 20,317. Note the column.", reveals="Both directions; correct place."),
        N("In this problem we find the mistake.", "9,875 + 1,000 = 10,875 (exchange to the ten thousands).", ["Check each step.", "Fix 11,875 to 10,875."], "Read the question aloud.",
          "Read aloud.", "No change found. Note it.", reveals="Crosses a boundary with an exchange."),
    ],
})
