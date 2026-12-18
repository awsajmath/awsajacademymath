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
        dict(wide=True, prompt="Faisal says: “100 less than 2,062 is 2,962.” Circle True or False. Explain.", svg=pvchart([2062], cols=C4, hot="H"),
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
        dict(stars=3, wide=True, prompt="Omar says: “10 more than 312,368 is 3,123,680.” Circle True or False. Explain.", work=TF + fr("10 more is {B}."),
             a="False. 312,378. Omar added a zero; 10 more changes only the tens."),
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
           "A boundary: 10 more than 2,090 is 2,100.", "Count in 100s and 1,000s; then backwards.", "Fix Faisal: 100 less than 2,062 is 1,962."],
    ido_watch=["<b>Writes 32,368 for 10,000 less:</b> “The ten thousands digit becomes 0. Keep the 0.”",
               "<b>Writes 3,000 for 10 more than 2,090:</b> “90 + 10 = 100. Only the hundreds changes.”"],
    talk="Partner A says a number and an amount (“1,000 less”). Partner B points to the column, then says the stem both ways.",
    wedo_watch=["<b>Agrees with Faisal (2,962):</b> “There are 0 hundreds. Take 1 thousand and exchange it.”",
                "<b>Picks 49,600:</b> “Is 1,000 in the hundreds? Which column?”"],
    stuck="Use a 4-digit number with counters and no exchange first. Ask: “Does the tens or the hundreds change?”",
    indep="Check every child's first ★ problem within 2 minutes. Place value charts on tables. Say the stem before writing.",
    skip="Protect: one column changes, both ways, with one boundary. Leave ★★★ (the sequence, Omar's zero) until secure.",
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
          stuck="Gate: if 4-digit more or less is not secure, use the instructional assistant pre-teach with counters first."),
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
        N("In this problem we check Faisal.", "2,062 has 0 hundreds. We exchange 1 thousand for 10 hundreds, then take 1: 1 thousand, 9 hundreds: 1,962.",
          ["Hundreds: 0. Cannot take 1.", "Exchange 1 thousand for 10 hundreds.", "Take 1 hundred: 9.", "Write 1,962. Circle False."],
          "Frame: “Faisal is wrong because ___.”", "Counters: break 1 thousand counter into 10 hundreds.", "Agreeing with Faisal. Response: “Is 2,962 less than 2,062?”",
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
        N("In this problem 100 more makes 3 exchanges.", "★★ Hundreds: 9 + 1 = 10: exchange. Thousands: 9 + 1 = 10: exchange. Ten thousands: 9 + 1 = 10: exchange. Hundred thousands: 1 + 1 = 2. 200,050.",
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
        N("In this problem Omar adds a zero.", "★★★ 10 more is 1 more ten, not 10 times. 312,378.", ["Find the tens: 6.", "Add 1: 7.", "Circle False.", "Write 312,378."],
          "Frame: “Omar is wrong because ___.”", "Counters: add 1 ten.", "Agreeing with Omar. Response: “Is 3 million just 10 more?”",
          tell="“10 more is 1 more ten.”", reveals="Rejects “add a zero”. Skip if overloaded.", tools=[PV(312368)]),
    ],
    "exit": [
        N("In this problem we find 1,000 less and 10 less.", "Thousands: 0 − 1, exchange: 19,417. Tens: 1 − 1 = 0: 20,407.", ["1,000 less: 19,417.", "10 less: 20,407."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 20,317. Note the column.", reveals="Both directions; correct place."),
        N("In this problem we find the mistake.", "9,875 + 1,000 = 10,875 (exchange to the ten thousands).", ["Check each step.", "Fix 11,875 to 10,875."], "Read the question aloud.",
          "Read aloud.", "No change found. Note it.", reveals="Crosses a boundary with an exchange."),
    ],
})


# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


TH4 = ("Th", "H", "T", "O")
_add_support(L, {
    "prereq": [
        _sup(["Build 3,684 with place value counters on a Th H T O chart.", "Add 1 tens counter.", "Count the tens: 9. Read 3,694."],
             ["Draw the chart with 3,684.", "Shade the tens column.", "Write 8 + 1 = 9 under it."],
             "“10 is 1 ten. Only the tens get 1 more.”", [PV(3684, TH4)]),
        _sup(["Build 5,210 with counters.", "Take away 1 thousands counter.", "Read 4,210."],
             ["Draw a number line 4,000 to 6,000 in 1,000s.", "Mark 5,210. Jump back 1,000 to 4,210."],
             "“1,000 is 1 thousand. Only the thousands get 1 less.”", [PV(5210, TH4), NL(4000, 6000, 1000)]),
        _sup(["Build 7,240 with counters.", "Add 1 thousands counter: 8 thousands.", "Read 8,240."],
             ["Number line 6,000 to 9,000 in 1,000s.", "Mark 7,240 and jump 1,000 forward."],
             "“Count the thousands: 7, then 8.”", [PV(7240, TH4)]),
    ],
    "ido": [
        _sup(["Build 312,368 with counters on a HTh to O chart.", "Add 1 tens counter: 7 tens.", "The other columns do not change. Read 312,378."],
             ["Write 312,368 in a chart.", "Shade the tens. Write 6 + 1 = 7.", "Copy the other digits."],
             "“10 more is 1 more ten. Which column holds the tens?”", [PV(312368)]),
        _sup(["Build 312,368 with counters.", "Take away 1 counter from the TTh column: 0 left.", "Keep the 0 in the chart. Read 302,368."],
             ["Draw the chart. Shade TTh.", "Write 1 − 1 = 0.", "Count the digits: still 6."],
             "“The 0 shows there are no ten thousands. It holds the place.”", [PV(312368)]),
        _sup(["Build 2,090: 2 thousands, 9 tens.", "Add 1 ten: now 10 tens.", "Swap 10 tens for 1 hundred counter.", "Read 2,100."],
             ["Number line 2,060 to 2,110 in 10s.", "Mark 2,090 and jump 10 to 2,100."],
             "“10 tens make 1 hundred. We exchange.”", [PV(2090, TH4), NL(2060, 2110, 10)]),
    ],
    "wedo": [
        _sup(["Build 45,420 with counters.", "Add 1 hundreds counter: 45,520.", "Add 1 more: 45,620."],
             ["Number line 45,300 to 45,700 in 100s.", "Mark each number. Jump 100 each time."],
             "“Each jump is 1 hundred. Only the hundreds digit changes.”", [NL(45300, 45700, 100), PV(45420, COLS5)]),
        _sup(["Build 274,815 with counters.", "Add 1 counter in the HTh column: 3.", "Read 374,815."],
             ["Draw the chart. Shade HTh.", "Write 2 + 1 = 3. Copy the other digits."],
             "“100,000 is 1 hundred thousand.”", [PV(274815)]),
        _sup(["Build 2,062: 2 thousands, 0 hundreds, 6 tens, 2 ones.", "No hundreds to take. Swap 1 thousand for 10 hundreds.", "Take 1 hundred: 1 thousand, 9 hundreds. Read 1,962."],
             ["Number line 1,900 to 2,100 in 100s.", "Mark 2,062. Jump back 100: 1,962.", "2,962 is more, not less."],
             "“Less must be smaller. Is 2,962 smaller than 2,062?”", [PV(2062, TH4), NL(1900, 2100, 100)]),
        _sup(["Build 49,500 with counters.", "Add 1 thousand: 10 thousands.", "Swap 10 thousands for 1 ten thousand. Read 50,500."],
             ["Number line 48,500 to 51,500 in 1,000s.", "Mark 49,500. Jump 1,000: 50,500."],
             "“10 thousands make 1 ten thousand.”", [PV(49500, COLS5), NL(48500, 51500, 1000)]),
    ],
    "youdo": [
        _sup(["Build 45,627. Add 1 tens counter.", "Read 45,637."], ["Chart: shade the tens. 2 + 1 = 3."],
             "“10 more: the tens go up by 1.”", [PV(45627, COLS5)]),
        _sup(["Build 83,950. Take 1 hundreds counter.", "Read 83,850."], ["Number line 83,800 to 84,000 in 100s.", "Jump back 100."],
             "“100 less: the hundreds go down by 1.”", [PV(83950, COLS5), NL(83800, 84000, 100)]),
        _sup(["Build 256,301. Add 1 thousands counter.", "Read 257,301."], ["Chart: shade the Th column. 6 + 1 = 7."],
             "“Find the thousands. Change only that digit.”", [PV(256301)]),
        _sup(["Build 64,309.", "Add 1 TTh counter: 74,309.", "Go back. Take 1 TTh counter: 54,309."],
             ["Number line 54,309 to 74,309: 3 marks, jumps of 10,000.", "Write the number at each end."],
             "“10,000 more and 10,000 less: the TTh digit goes up 1, then down 1.”", [PV(64309, COLS5), NL(50000, 80000, 10000)]),
        _sup(["Build 199,950.", "Add 1 hundred: 10 hundreds. Swap for 1 thousand.", "Now 10 thousands: swap. Then 10 ten thousands: swap.", "Read 200,050."],
             ["Number line 199,900 to 200,100 in 50s.", "Mark 199,950. Jump 100: 200,050."],
             "“Each 10 in a column makes 1 in the next column.”", [PV(199950), NL(199900, 200100, 50)]),
        _sup(["Build 3,950. Add 1 hundred: 10 hundreds, swap for 1 thousand: 4,050.", "Build 5,450. Add 1 hundred: 5,550. No swap.", "Do 6,920 and 12,980 the same way."],
             ["Number line 3,800 to 4,200 in 100s.", "Jump 100 from 3,950: it passes 4,000.", "Only a 9 in the hundreds passes a thousand."],
             "“The thousands change when the hundreds pass 9.”", [PV(3950, TH4), NL(3800, 4200, 100)]),
        _sup(["Build 9,492. Add 1 ten: 9,502. Add 1 ten: 9,512.", "We added tens, not hundreds."],
             ["Number line 9,490 to 9,520 in 10s.", "Mark 9,492, 9,502, 9,512. Each jump is 10."],
             "“Find the difference between 2 numbers. That is the step.”", [NL(9490, 9520, 10), PV(9492, TH4)]),
        _sup(["Build 312,368. Add 1 tens counter: 312,378.", "Build 3,123,680: it needs a millions column. Far too big."],
             ["Number line 312,360 to 312,380 in 10s.", "10 more lands on 312,378."],
             "“10 more is 1 more ten, not 10 times as many.”", [PV(312368), NL(312360, 312380, 10)]),
    ],
    "exit": [
        _sup(["Build 20,417. Take 1 thousand: no thousands, so swap 1 ten thousand for 10 thousands, take 1: 19,417.", "Build 20,417 again. Take 1 ten: 20,407."],
             ["Number line 19,000 to 21,000 in 1,000s: jump back 1,000.", "Number line 20,400 to 20,420 in 10s: jump back 10."],
             "“Less: find the column, take 1, exchange if it is 0.”", [PV(20417, COLS5), NL(19000, 21000, 1000)]),
        _sup(["Build 7,875. Add 1 thousand each time: 8,875, 9,875.", "Add 1 more: 10 thousands, swap for 1 ten thousand: 10,875."],
             ["Number line 7,000 to 12,000 in 1,000s.", "Mark the numbers. 11,875 is 2 jumps from 9,875."],
             "“Each step is 1,000. Check every jump.”", [NL(7000, 12000, 1000), PV(9875, COLS5)]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 × 7.", steps=["Find 6 rows of 7.", "Count on in 7s: 7, 14, 21, 28, 35, 42.", "Write 42."],
       point="6 × 7 means 6 groups of 7. 5 sevens are 35 and 1 more seven is 42.", ell="Frame: “6 groups of 7 is 42.”",
       tier2="Use the 5 × 7 fact: 35, then add 7.", watch="Writing 48 or 36. Response: “Count 6 groups of 7.”",
       tools=[{"k": "multchart", "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}],
       support=_sup(["Make 6 rows of 7 counters.", "Count 5 rows: 35. Add the last row: 42."], ["Draw a 6 by 7 array.", "Split it after 5 rows: 35 + 7."],
                    "“6 sevens. 5 sevens and 1 more seven.”", [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the value of the 5 in 352,410.", steps=["Write 352,410 in a chart.", "Find the 5: TTh column.", "Write 50,000."],
       point="A digit's value depends on its column. The 5 is in the ten thousands, so it is worth 5 ten thousands: 50,000.", ell="Frame: “The 5 is worth 50,000.”",
       tier2="Point to each column name from the right: ones, tens, hundreds...", watch="Writing 5 or 5,000. Response: “Which column is it in?”",
       tools=[PV(352410)],
       support=_sup(["Build 352,410 with counters.", "Count the counters in the TTh column: 5.", "5 ten thousands = 50,000."], ["Chart with the TTh column shaded."],
                    "“The column tells us what the digit is worth.”", [PV(352410)])),
    gd(intro="In this box we add 345 + 200.", steps=["Hundreds: 3 + 2 = 5.", "Tens and ones stay the same.", "Write 545."],
       point="200 is 2 hundreds, so only the hundreds change: 3 hundreds + 2 hundreds = 5 hundreds.", ell="Frame: “345 + 200 = 545.”",
       tier2="Base 10: add 2 hundred flats.", watch="Writing 365 (added to the tens). Response: “200 is hundreds.”",
       tools=[{"k": "column", "op": "+", "a": 345, "b": 200}, PV(345, ("H", "T", "O"))],
       support=_sup(["Build 345 with base 10.", "Add 2 hundred flats.", "Count: 545."], ["Number line 300 to 600 in 100s: jump 2 hundreds from 345."],
                    "“Add the hundreds to the hundreds.”", [PV(345, ("H", "T", "O")), {"k": "numberline", "from": 300, "to": 600, "step": 100, "marks": [345, 545]}])),
    gd(intro="In this box we round 46 to the nearest 10.", steps=["Find the tens before and after: 40 and 50.", "46 is past the middle, 45.", "Write 50."],
       point="46 is between 40 and 50. It is closer to 50, so it rounds to 50.", ell="Frame: “46 is closer to 50.”",
       tier2="Count the steps on the number line: 6 to 40, 4 to 50.", watch="Writing 40. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [46]}],
       support=_sup(["Make 46 with 4 tens and 6 ones.", "How many more to make 50? 4. How many back to 40? 6."], ["Number line 40 to 50. Mark 46. Mark the middle, 45."],
                    "“Closer to 50, so 46 rounds to 50.”", [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "7"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "352410"}, {"k": "arrowcards", "n": 352410, "split": True}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [352410]}],
        [{"k": "column", "op": "+", "a": 345, "b": 200}, {"k": "base10", "a": 345, "b": 200, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "345"}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [46]}, {"k": "pvchart", "digits": "46"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3684"}, {"k": "arrowcards", "n": 3684, "split": True}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3684]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "5210"}, {"k": "arrowcards", "n": 5210, "split": True}, {"k": "numberline", "from": 4000, "to": 6000, "step": 1000, "labels": "all"}],
        [{"k": "numberline", "from": 6000, "to": 9000, "step": 1000, "labels": "all"}, {"k": "arrowcards", "n": 7240, "split": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7240"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}, {"k": "arrowcards", "n": 312368, "split": True}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [312368]}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}, {"k": "arrowcards", "n": 312368, "split": True}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [312368]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2090"}, {"k": "arrowcards", "n": 2090, "split": True}, {"k": "numberline", "from": 2060, "to": 2110, "step": 10, "labels": "all"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 45300, "to": 45700, "step": 100, "labels": "all"}, {"k": "arrowcards", "n": 45420, "split": True}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45420"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "274815"}, {"k": "arrowcards", "n": 274815, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [274815]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2062"}, {"k": "arrowcards", "n": 2062, "split": True}, {"k": "numberline", "from": 1900, "to": 2100, "step": 100, "labels": "all"}],
        [{"k": "numberline", "from": 48500, "to": 51500, "step": 1000, "labels": "all"}, {"k": "arrowcards", "n": 49500, "split": True}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "49500"}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45627"}, {"k": "arrowcards", "n": 45627, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [45627]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "83950"}, {"k": "arrowcards", "n": 83950, "split": True}, {"k": "numberline", "from": 83800, "to": 84000, "step": 100, "labels": "all"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "256301"}, {"k": "arrowcards", "n": 256301, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [256301]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "64309"}, {"k": "arrowcards", "n": 64309, "split": True}, {"k": "numberline", "from": 50000, "to": 80000, "step": 10000, "labels": "all"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "199950"}, {"k": "arrowcards", "n": 199950, "split": True}, {"k": "numberline", "from": 199900, "to": 200100, "step": 50, "labels": "all"}],
        [{"k": "numberline", "from": 3800, "to": 4200, "step": 100, "labels": "all"}, {"k": "arrowcards", "n": 3950, "split": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3950"}],
        [{"k": "numberline", "from": 9490, "to": 9520, "step": 10, "labels": "all"}, {"k": "arrowcards", "n": 9492, "split": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "9492"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}, {"k": "arrowcards", "n": 312368, "split": True}, {"k": "numberline", "from": 312360, "to": 312380, "step": 10, "labels": "all"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "20417"}, {"k": "arrowcards", "n": 20417, "split": True}, {"k": "numberline", "from": 19000, "to": 21000, "step": 1000, "labels": "all"}],
        [{"k": "numberline", "from": 7000, "to": 12000, "step": 1000, "labels": "all"}, {"k": "arrowcards", "n": 9875, "split": True}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "9875"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "352410"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "352410"}),
        ([{"k": "base10", "a": 345, "b": 200, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "345"}], {"k": "numberline", "from": 300, "to": 600, "step": 100, "marks": [345, 545]}),
        ({"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3684"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3684"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "5210"}, {"k": "numberline", "from": 4000, "to": 6000, "step": 1000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7240"}, {"k": "numberline", "from": 6000, "to": 9000, "step": 1000, "labels": "all"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2090"}, {"k": "numberline", "from": 2060, "to": 2110, "step": 10, "labels": "all"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45420"}, {"k": "numberline", "from": 45300, "to": 45700, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "274815"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "274815"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2062"}, {"k": "numberline", "from": 1900, "to": 2100, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "49500"}, {"k": "numberline", "from": 48500, "to": 51500, "step": 1000, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45627"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45627"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "83950"}, {"k": "numberline", "from": 83800, "to": 84000, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "256301"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "256301"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "64309"}, {"k": "numberline", "from": 50000, "to": 80000, "step": 10000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "199950"}, {"k": "numberline", "from": 199900, "to": 200100, "step": 50, "labels": "all"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3950"}, {"k": "numberline", "from": 3800, "to": 4200, "step": 100, "labels": "all"}),
        ({"k": "numberline", "from": 9490, "to": 9520, "step": 10, "labels": "all"}, {"k": "numberline", "from": 9490, "to": 9520, "step": 10, "labels": "all"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "312368"}, {"k": "numberline", "from": 312360, "to": 312380, "step": 10, "labels": "all"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "20417"}, {"k": "numberline", "from": 19000, "to": 21000, "step": 1000, "labels": "all"}),
        ({"k": "numberline", "from": 7000, "to": 12000, "step": 1000, "labels": "all"}, {"k": "numberline", "from": 7000, "to": 12000, "step": 1000, "labels": "all"}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the tens column is found and changed; students write the new number
add_problem(L, "wedo", dict(wide=True, prompt="Find 10 more than 245,163.", svg=pvchart([245163], hot="T"),
                            work=fr("Tens: 6 + 1 = 7.") + fr("10 more than 245,163 is {B}."), a="245,173",
                            notes="Partly worked: the tens column is found and 6 + 1 = 7 is done. Students write the new number."),
            dict(intro="In this problem we finish the last step.", point="10 lives in the tens. The tens digit is done: 6 + 1 = 7. Every other digit stays the same: 245,173.",
                 steps=["Read the line: tens 6 + 1 = 7.", "Copy the other digits: 2, 4, 5, 1 and 3.", "Students write 245,173."],
                 say="“The tens are done: 7. The other digits stay the same. Write the new number.”", student="“10 more than 245,163 is 245,173.”",
                 ell="Frame: “10 more than ___ is ___.”", tier2="Place value counters on a chart: add 1 tens counter.",
                 watch="Writing 245,164 (added 1 to the ones). Response: “10 lives in the tens. Which column is yellow?”",
                 stuck="Reteach the prerequisite: 10 more with a 4-digit number. Build 3,684 with counters, add 1 tens counter, read 3,694.", tools=[PV(245163)]),
            dict(concrete=["Build 245,163 with place value counters.", "Add 1 tens counter: 7 tens.", "Read 245,173."],
                 visual=["Chart with the tens shaded. 6 + 1 = 7.", "Copy the other digits."], say="“10 more: only the tens digit changes.”", tools=[PV(245163)]),
            best=[PV(245163), {"k": "arrowcards", "n": 245163, "split": True}, {"k": "numberline", "from": 245150, "to": 245180, "step": 10, "labels": "all"}],
            tools=(PV(245163), PV(245163)), at=0)
_C = "Reteach the prerequisite: the name of each column. Point from the right: ones, tens, hundreds, thousands, ten thousands, hundred thousands."
_4 = "Reteach the prerequisite: 10, 100 or 1,000 more with a 4-digit number. Build 3,684 with counters and add 1 counter to one column."
_X = "Reteach the prerequisite: 10 in a column exchange for 1 in the next. Make 10 tens counters and swap them for 1 hundred counter."
fill_teacher(L, {
    "prereq": [("“Which column does 10 live in? Change only that digit.”", "Reteach the prerequisite: count in 10s from 3,680: 3,690, 3,700. Use a number line."),
               ("“Which column does 1,000 live in? Take 1 away.”", "Reteach the prerequisite: count back in 1,000s on a number line: 5,210, 4,210."),
               ("“Count in 1,000s: 7,240, then?”", None)],
    "ido": [(None, _4), ("“Which column does 10,000 live in? Take 1 away. Keep the 0.”", _C),
            ("“The tens has 9. Add 1 more ten. What do we exchange?”", _X)],
    "wedo": [(None, None), ("“Which digit changes each time? Say the next number.”", "Reteach the prerequisite: count in 100s: 300, 400, 500. Then 45,320, 45,420."),
             ("“Which column does 100,000 live in? Add 1.”", _C),
             ("“Is Faisal's number less? How many hundreds are there?”", "Reteach the prerequisite: 1 thousand is 10 hundreds. Swap 1 thousand counter for 10 hundreds counters."),
             ("“Which column does 1,000 live in? 9 thousands and 1 more?”", _X)],
    "youdo": [(None, _4), (None, _4), (None, _C), (None, _C), (None, _X), (None, _X),
              (None, "Reteach the prerequisite: find the step. Subtract 2 numbers next to each other: 9,502 − 9,492 = 10."),
              (None, "Reteach the prerequisite: 10 more is 1 more ten. Add 1 tens counter to 312,368 and read the number.")],
    "exit": [("“Read it yourself. Find the column first.”", _X), ("“Read it yourself. Check each jump of 1,000.”", _X)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "10, 100 or 1,000 more or less" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
