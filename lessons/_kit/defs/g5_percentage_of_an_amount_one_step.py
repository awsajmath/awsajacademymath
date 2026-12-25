"""Grade 5 · Percentage of an amount – one step (G5 W36).
Sources: WRM Year 6 Spring Block 4 (Fractions, decimals and percentages) Step 7 teaching slides, worksheet, answers,
true or false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). The percent tells how many equal parts
the whole splits into: 50% ÷ 2, 25% ÷ 4, 10% ÷ 10, 1% ÷ 100, and 20% is 2 lots of 10% (never ÷ 20).
Pictures: a percent bar model (100% on top, equal parts with their percent under them). Test formats practised:
4-option multiple choice, circle all that apply, True / False rows, "Explain why", a 2-step word problem with its own
working grid. Year build yb70."""
from lessons import lines
from defs._yb70 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, tf_rows, cq
from defs._yb70_pct import pb, SF, BAR_T, GRID_T, COL_T, MC_T

WARM4 = [
    calc("480 ÷ 4 =", "120", "Divide", "fluency"),
    Wm(wq("Convert to milliliters.", None, "4 L = {B} mL"), "4,000", "4 L = ___ mL", "Measurement", "last week"),
    Wm(wq("Solve.", None, "x + 15 = 40&nbsp;&nbsp; x = {B}"), "25", "Solve x + 15 = 40.", "Equations", "last month"),
    Wm(wq("How many vertices does a cube have?", None, "{B}"), "8", "How many vertices does a cube have?", "Geometry", "last term"),
]

L = dict(
    id="G5_Percentage_of_an_amount_one_step", warm_h=30, check_h=46,
    tools=["barmodel", "decimalgrid", "column", "multchart"],
    grade="Grade 5",
    title="Percentage of an amount – one step",
    ican="I can find 50%, 25%, 10%, 20% and 1% of an amount.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 7",
    prereq=[
        calc("624 ÷ 2 =", "312", "Divide", "check"),
        dict(q=big(f"{SF(1, 4)} of 20 = {{B}}"), a="5", slide="Find 1 quarter of 20."),
        dict(q=fr("10% = 1/{S}"), a="1 tenth (1 over 10)", slide="Write 10% as a fraction."),
    ],
    intro=dict(
        vocab=[("percent", "out of 100: 25% is 25 out of 100"), ("the whole", "all of it: 100%"),
               ("divide", "share into equal parts")],
        svg=pb(10, top="120", cells=["12"] * 10, shade=1, brace=(0, 0, "10% = 12")),
        rule="The percent tells how many equal parts. 50%: 2 parts, divide by 2. 25%: divide by 4. 10%: divide by 10. 1%: divide by 100.",
        stem="There are ___ lots of ___% in 100%. To find ___%, I divide by ___.",
    ),
    ido=[
        dict(prompt="Find 50% of 120.", svg=pb(2, top="120", cells=["?", None], shade=1), work=fr("50% of 120 = {B}"), a="60",
             notes="100% is all 120. There are 2 lots of 50% in 100%, so divide by 2: 120 ÷ 2 = 60."),
        dict(prompt="Find 25% of 120.", svg=pb(4, top="120", cells=["?", None, None, None], shade=1), work=fr("25% of 120 = {B}"), a="30",
             notes="4 lots of 25% make 100%, so divide by 4. Halve, then halve again: 60, 30."),
        dict(wide=True, prompt="Find 10% of 120. Then find 20%.", svg=pb(10, top="120", shade=2, brace=(0, 1, "20% = ?")),
             work=frs("10% of 120 = {B}", "20% of 120 = {B}"), a="12; 24",
             notes="10 lots of 10% make 100%: 120 ÷ 10 = 12. 20% is 2 lots of 10%: 12 × 2 = 24. Not 120 ÷ 20."),
    ],
    wedo=[
        dict(wide=True, prompt="A school trip costs QR 380. Find 10% of QR 380.", svg=pb(10, top="QR 380", cells=["?"] + [None] * 9, shade=1),
             work=fr("10% of QR 380 = QR {B}"), a="QR 38", notes="Divide by 10: QR 38."),
        dict(prompt="Find 1% of 4,000.", work=fr("1% of 4,000 = {B}"), a="40",
             notes="100 lots of 1% make 100%. 4,000 ÷ 100 = 40."),
        dict(prompt="Saad says: “To find 50%, I divide by 50.” Circle True or False.", work=TF + fr("To find 50%, I divide by {B}."),
             a="False. Divide by 2.", notes="There are 2 lots of 50% in 100%, so divide by 2. Dividing by 50 finds 2%."),
        dict(prompt="Which finds 25% of 640? Circle one.", work=mc(["640 ÷ 25", "640 ÷ 4", "640 ÷ 2", "640 × 25"]), a="b) 640 ÷ 4 = 160",
             notes="4 lots of 25% make 100%, so divide by 4: 160."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 50% of 624.", svg=pb(2, top="624", cells=["?", None], shade=1), work=fr("50% of 624 = {B}"), a="312"),
        dict(stars=1, prompt="Find 25% of 624.", svg=pb(4, top="624", cells=["?", None, None, None], shade=1), work=fr("25% of 624 = {B}"), a="156"),
        dict(stars=1, **cq("Find 10% of 3,420.", "10% of 3,420 =", "342")),
        dict(stars=2, prompt="Complete.", work=frs("50% of 3,000 = {B}", "50% of 1,500 = {B}", "50% of 500 = {B}"), a="1,500; 750; 250"),
        dict(stars=2, prompt="Circle all that equal 10% of 250.", work=choices(["250 ÷ 10", "250 ÷ 100", "25", "half of 50"]),
             a="250 ÷ 10, 25, half of 50"),
        dict(stars=2, wide=True, prompt="Circle True or False.", work=tf_rows("1% of 600 = 6", "25% of 80 = 4", "20% of 90 = 18"),
             a="True. False (20). True."),
        dict(stars=3, prompt="The library has 2,560 books to label. On Sunday, they label 50%. On Monday, they label 10%. Find how many books are left.",
             work=frs("50% of 2,560 = {B}", "10% of 2,560 = {B}", "Left: {B} books"), a="1,280; 256; 1,024 books", multistep=True),
        dict(stars=3, prompt="Explain why 20% of 150 is not 150 ÷ 20.", work=frs("10% of 150 = {B}", "20% of 150 = {B}") + fr("because") + lines(1),
             a="15; 30. 20% is 2 groups of 10%, so 15 × 2 = 30. 150 ÷ 20 = 7.5 is only 5%.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 25% and 10% of 240.", work=fr("25% of 240 = {B}&nbsp;&nbsp;&nbsp; 10% of 240 = {B}"), a="60; 24"),
        dict(wide=True, prompt="Find 20% of 380. Show how.", work=fr("10% = {B}&nbsp;&nbsp;&nbsp; 20% = {B}"), a="38; 76"),
    ],
)
L["student_intro"] = "In this lesson we will find a percent of an amount. The percent tells us how many equal parts to make."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a 1 L pitcher for box 2, cubes and counters for box 3 and a cube to touch for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 7 · Percentage of an amount – one step"
L["guide_url"] = "https://drive.google.com/file/d/1QL0W1iKHhhj3n5UZTdcqD0SqjtxyAlvr/view"
L["guide"] = guide(
    one="A percent of an amount is found by splitting the whole into equal parts: “There are ___ lots of ___% in 100%, so to find ___% I divide by ___.”",
    dnm="the percent tells how many equal parts, not always the number to divide by: 20% is 2 lots of 10% (÷ 5 or find 10% and double), never ÷ 20.",
    model="A bar for 100% split into 2, 4 or 10 equal parts, the percent under each part, the shaded part is the answer.",
    avoid="Dividing by the percent number for every percent; “÷ 100 then ×” when one step (halve, ÷ 10) is simpler; percent increase and decrease (later).",
    strands=["divide (fluency)", "measurement (last week)", "equations (last month)", "geometry (last term)"],
    checks=["624 ÷ 2 = 312.", "1 quarter of 20 = 5.", "10% = 1 tenth."],
    gate="if fraction of an amount is not secure, share a bar of 20 into 4 equal parts first (instructional assistant pre-teach).",
    vocab=[("percent", "out of 100"), ("the whole", "all of it: 100%"), ("divide", "share into equal parts")],
    words=["“How many lots of 25% are in 100%?”", "“So what do we divide by? Why 4?”", "“Find 10% first. How do we get 20%?”",
           "“Show me on the bar.”"],
    routine="Read the percent, draw the bar, say how many lots in 100%, divide, check on the bar.",
    route=["100% is the whole: 120.", "50%: 2 parts, ÷ 2 = 60.", "25%: 4 parts, ÷ 4 = 30 (halve, halve again).",
           "10%: 10 parts, ÷ 10 = 12; 20% = 2 lots of 10% = 24.", "1%: 100 parts, ÷ 100.", "Use it in a story."],
    ido_watch=["<b>÷ 20 for 20%:</b> “How many 20s in 100? 5. Or find 10% and double.”", "<b>÷ 50 for 50%:</b> “2 lots of 50% in 100%. ÷ 2.”"],
    talk="Partner A says the stem “There are ___ lots of ___% in 100%”, partner B says the division. Swap for each problem.",
    wedo_watch=["<b>Agrees with Saad:</b> “50% is half. Half means ÷ 2.”", "<b>1% of 4,000 = 4:</b> “÷ 100, not ÷ 1,000.”"],
    stuck="Draw the bar with the right number of parts. Write the whole on top. Share the whole into the parts.",
    indep="Check every student's first ★ bar within 2 minutes. Bar strips and hundred squares on the tables.",
    skip="Protect: 50%, 25%, 10% and 1% with a bar (★). Leave the library story and Explain until the 4 divisions are secure.",
    exits=["60 and 24. Shows: ÷ 4 and ÷ 10 in one step.", "38, then 76. Shows: 20% from 10%, not ÷ 20."],
    show="Saad: “To find 50% I divide by 50.” “Explain the mistake. What should Saad divide by?” (÷ 2; ÷ 50 gives 2%.)",
    stems="“There are ___ lots of ___% in 100%.” “To find ___%, I divide by ___.” “To find 20%, I find 10% and double it.”",
    support="Bar model strips (2, 4 and 10 parts), a hundred square, a multiplication chart, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: percent, the whole and divide.",
                      point="The whole bar is 100% = 120. It has 10 equal parts, so each part is 10%: 120 ÷ 10 = 12.",
                      ell="Point to the whole bar: “100%, all of it.” Point to 1 part: “10%.” Students echo.",
                      student="“There are 10 lots of 10% in 100%. To find 10%, I divide by 10.” Choral, partner, alone.",
                      tier2="Give a paper strip. Fold it in 2, then in 4. Name each part: 50%, 25%.",
                      watch="Students who think percent is always ÷ 100. Response: “How many equal parts? Divide by that.”")

attach(L, {
    "prereq": [
        N("In this problem we halve a number.", "Divide by 2 means 2 equal parts: 600 ÷ 2 = 300, 24 ÷ 2 = 12, so 312.",
          ["Halve the hundreds.", "Halve the tens and ones.", "Add."], "Frame: “624 ÷ 2 = ___.”", "Place value counters in 2 groups.",
          "Writing 322. Response: “Half of 20 is 10.”", tools=[COL_T("÷", 624, 2)]),
        N("In this problem we find a fraction of an amount.", "1 quarter is 1 of 4 equal parts: 20 ÷ 4 = 5.",
          ["Divide by the bottom number: 4.", "20 ÷ 4 = 5."], "Frame: “1 quarter of 20 is ___.”", "Share 20 counters into 4 groups.",
          "Writing 80. Response: “A quarter is smaller than the whole.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach.",
          tools=[BAR_T(20, 4)]),
        N("In this problem we link percent and fraction.", "10% is 10 out of 100, the same as 1 out of 10: 1 tenth.",
          ["10% = 10 out of 100.", "10 parts of 10% make the whole.", "Write 10 under the 1."], "Frame: “10% is 1 ___.”",
          "Hundred square: shade 1 column.", "Writing 10 over 100 only. Response: “Yes, and simpler: 1 tenth.”", tools=[GRID_T(10)]),
    ],
    "ido": [
        N("In this problem we find 50%.", "100% is all 120. 2 lots of 50% make 100%, so 120 ÷ 2 = 60.",
          ["Write 120 on top.", "Split the bar in 2.", "120 ÷ 2 = 60."], "Frame: “There are 2 lots of 50% in 100%.”",
          "Fold a paper strip in half.", "Dividing by 50. Response: “How many parts? 2.”", say="“How many lots of 50% are in 100%?”",
          tools=[BAR_T(120, 2)]),
        N("In this problem we find 25%.", "4 lots of 25% make 100%, so divide by 4. Halve 120 to 60, halve again to 30.",
          ["Split the bar in 4.", "Halve: 60.", "Halve again: 30."], "Frame: “To find 25%, I divide by 4.”",
          "Fold the strip in half, then half again.", "Dividing by 25. Response: “Count the parts: 4.”", tools=[BAR_T(120, 4)]),
        N("In this problem we find 10% and 20%.", "10 parts of 10%: 120 ÷ 10 = 12. 20% is 2 parts: 12 × 2 = 24.",
          ["Split the bar in 10.", "120 ÷ 10 = 12.", "2 parts: 12 × 2 = 24."], "Frame: “To find 20%, I find 10% and double it.”",
          "Point to 2 shaded parts.", "Dividing by 20 (gives 6). Response: “6 is 5%. Count the 20% parts.”", tools=[BAR_T(120, 10)]),
    ],
    "wedo": [
        N("In this problem we find 10% of money.", "10 equal parts: QR 380 ÷ 10 = QR 38.", ["Write QR 380 on top.", "÷ 10.", "Write QR 38."],
          "Frame: “10% of QR 380 is QR ___.”", "Place value chart: move each digit 1 place right.", "Writing QR 3.80. Response: “÷ 10, not ÷ 100.”",
          tools=[BAR_T(380, 10, unit="QR")]),
        N("In this problem we find 1%.", "100 lots of 1% make 100%: 4,000 ÷ 100 = 40.", ["1% is 1 of 100 parts.", "4,000 ÷ 100 = 40."],
          "Frame: “To find 1%, I divide by 100.”", "Hundred square: 1 small square is 1%.", "Writing 4. Response: “÷ 100: 2 places right.”",
          tools=[GRID_T(1)]),
        N("In this problem we check Saad.", "50% is half: 2 parts, so ÷ 2. ÷ 50 makes 50 parts, which is 2%.",
          ["Count lots of 50% in 100%: 2.", "Circle False.", "Write 2."], "Frame: “Saad is wrong because ___.”", "Fold a strip in half.",
          "Circling True. Response: “Is 50% half or 50 parts?”", tools=[BAR_T(100, 2)]),
        N("In this problem we choose the calculation.", "25% is 1 of 4 equal parts, so 640 ÷ 4 = 160.",
          ["How many lots of 25% in 100%? 4.", "Circle b)."], "Frame: “I divide by ___ because ___.”", "Forced choice: ÷ 4 or ÷ 25?",
          "Circling a). Response: “4 lots of 25% make 100%.”", tools=[BAR_T(640, 4)]),
    ],
    "youdo": [
        N("In this problem we find 50% on a bar.", "2 equal parts: 624 ÷ 2 = 312.", ["Look at the 2 parts.", "624 ÷ 2.", "Write 312."],
          "Frame: “50% of 624 is ___.”", "Halve with place value counters.", "Writing 322. Response: “Halve each digit.”",
          tell="“2 parts: divide by 2.”", tools=[BAR_T(624, 2)]),
        N("In this problem we find 25% on a bar.", "4 equal parts: halve 624 to 312, halve again to 156.", ["Halve: 312.", "Halve again: 156."],
          "Frame: “25% of 624 is ___.”", "Fold a strip in 4.", "Writing 312. Response: “That is 50%. Halve again.”",
          tell="“4 parts: halve, then halve again.”", tools=[BAR_T(624, 4)]),
        N("In this problem we find 10% on grid paper.", "10 equal parts: 3,420 ÷ 10 = 342.", ["÷ 10.", "Each digit moves 1 place right."],
          "Frame: “10% of 3,420 is ___.”", "Place value chart.", "Writing 34.2. Response: “÷ 10 once, not twice.”", tell="“10%: divide by 10.”",
          tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3420"}]),
        N("In this problem we spot a pattern.", "Each whole is half the one before, so each answer is half: 1,500, 750, 250.",
          ["Halve 3,000.", "Halve 1,500.", "Halve 500."], "Frame: “When the whole halves, the answer ___.”", "Bar strips.",
          "Writing 250 for 50% of 1,500. Response: “Halve 1,500.”", tell="“50% is half.”", tools=[BAR_T(3000, 2)]),
        N("In this problem we circle all the answers.", "10% of 250 = 250 ÷ 10 = 25. Half of 50 is also 25.",
          ["Find 10%: 25.", "Check each card.", "Circle every one that makes 25."], "Frame: “___ equals 25, so I circle it.”",
          "Work out each card on paper.", "Circling 250 ÷ 100. Response: “That is 1%: 2.5.”", tell="“Circle all, not just 1.”",
          tools=[BAR_T(250, 10)]),
        N("In this problem we check 3 statements.", "600 ÷ 100 = 6 True. 25% of 80 = 80 ÷ 4 = 20, not 4. 20% of 90 = 9 × 2 = 18 True.",
          ["Work out each one.", "Compare.", "Circle True or False."], "Frame: “It is false because ___.”", "Bar strips.",
          "25% of 80 = 4 (÷ 20). Response: “How many lots of 25% in 100%?”", tell="“Work it out before you circle.”", tools=[BAR_T(80, 4)]),
        N("In this problem we solve a 2-step story.", "50% = 1,280 and 10% = 256. Labeled: 1,536. Left: 2,560 − 1,536 = 1,024.",
          ["50%: ÷ 2 = 1,280.", "10%: ÷ 10 = 256.", "Add: 1,536.", "Subtract from 2,560: 1,024."], "Pre-teach “label”, “left”. Frame: “___ books are left.”",
          "Bar of 10 parts: shade 5 parts, then 1 more.", "Stopping at 1,536. Response: “How many are left?”",
          tell="“3 steps: find 50%, find 10%, then subtract.”", reveals="Two one-step percents in a story. Skip if overloaded.",
          tools=[BAR_T(2560, 10)]),
        N("In this problem we explain a mistake.", "20% is 2 lots of 10%: 15 × 2 = 30. 150 ÷ 20 = 7.5 makes 20 parts, which is 5%.",
          ["10% = 15.", "Double: 30.", "Write why."], "Frame: “20% is ___ lots of 10%, so ___.”", "Bar of 10 parts: shade 2.",
          "Writing 7.5. Response: “How many 20% parts in 100%? 5.”", tell="“Find 10% first.”", reveals="Knows the percent is not the divisor."),
    ],
    "exit": [
        N("In this problem we find 25% and 10%.", "240 ÷ 4 = 60. 240 ÷ 10 = 24.", ["÷ 4.", "÷ 10."], "Read the question aloud.", "Read aloud; no prompting.",
          "Dividing by 25. Note it.", reveals="One-step ÷ 4 and ÷ 10."),
        N("In this problem we find 20%.", "10% = 38, 20% = 76.", ["Find 10%.", "Double."], "Read the question aloud.", "Read aloud.",
          "380 ÷ 20 = 19. Note it.", reveals="20% from 10%, not ÷ 20."),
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


def PS(pct, whole, parts, ans, take=1, unit="", say=None):
    """pct% of whole: fold a paper strip (the whole = 100%) into equal parts, share counters, then the bar."""
    u = f"{unit} " if unit else ""
    t = f"Take {take} part{'s' if take > 1 else ''}: {u}{ans}." if take > 1 else f"One part is {u}{ans}."
    return _S([f"Fold a paper strip into {parts} equal parts. Write {u}{whole:,} on the whole strip: 100%.", f"Share {u}{whole:,} (place value counters) equally into the {parts} parts.", t],
              [f"Draw a bar of {u}{whole:,} in {parts} equal parts. Write the percent under each part.", f"Shade {pct}%: {u}{ans}."],
              say or f"“There are {parts} lots of {100 // parts}% in 100%, so I divide by {parts}.”",
              [BAR_T(whole, parts, **({"unit": unit} if unit else {})), GRID_T(pct)])


_add_support(L, {
    "prereq": [
        _S(["Show 624 with place value counters.", "Share them into 2 groups: 3 hundreds, 1 ten, 2 ones each.", "312 in each group."], ["Bar of 624 in 2 parts: 312 each."],
           "“Halving shares into 2 equal groups.”", [BAR_T(624, 2), {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 624}]),
        _S(["Take 20 counters.", "Share into 4 groups: 5 each."], ["Bar of 20 in 4 parts: 5 each."], "“1 quarter: 4 equal parts, take 1.”", [BAR_T(20, 4), {"k": "equalgroups", "groups": 4, "each": 5}]),
        _S(["Shade 1 column of a hundred square: 10 of 100 squares.", "Count the columns: 10. 1 column is 1 of 10."], ["Hundred square with 1 column shaded."],
           "“10% is 10 out of 100, the same as 1 out of 10.”", [GRID_T(10), {"k": "fractionbar", "den": 10, "shaded": 1}]),
    ],
    "ido": [PS(50, 120, 2, 60), PS(25, 120, 4, 30, say="“4 lots of 25% make 100%: halve, then halve again.”"),
            PS(20, 120, 10, 24, take=2, say="“10% is 12. 20% is 2 lots of 10%: 24.”")],
    "wedo": [PS(10, 380, 10, 38, unit="QR", say="“10 lots of 10% make 100%: QR 380 ÷ 10 = QR 38.”"),
             _S(["Take a hundred square for 4,000: each small square is 40.", "1 square is 1%: 40."], ["Bar of 4,000 in 100 tiny parts; or 4,000 on a place value chart moved 2 places right."],
                "“100 lots of 1% make 100%: ÷ 100.”", [GRID_T(1), {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4000}]),
             _S(["Fold a strip in half: 2 parts, each 50%.", "Fold another into 50 parts? Each would be only 2%."], ["Bar in 2 parts: 50%, 50%."],
                "“50% is half: divide by 2.”", [BAR_T(100, 2), GRID_T(50)]),
             PS(25, 640, 4, 160)],
    "youdo": [PS(50, 624, 2, 312), PS(25, 624, 4, 156), PS(10, 3420, 10, 342),
              _S(["Fold 3 strips in half.", "Write 3,000, 1,500, 500 on them.", "Half of each: 1,500, 750, 250."], ["3 bars, each in 2 parts."],
                 "“50% is half of the whole.”", [BAR_T(3000, 2), BAR_T(1500, 2), BAR_T(500, 2)]),
              PS(10, 250, 10, 25, say="“10% of 250 is 25. Half of 50 is also 25.”"),
              _S(["Use a strip for each: 600 in 100 parts, 80 in 4 parts, 90 in 10 parts.", "Find one part each: 6, 20, 9. Double 9 for 20%: 18."], ["Draw the 3 bars and shade the percent."],
                 "“Work it out, then decide true or false.”", [BAR_T(80, 4), BAR_T(90, 10)]),
              _S(["Make 2,560 with place value counters on a 10-part strip: 256 in each part.", "Sunday: 5 parts (1,280). Monday: 1 part (256).", "4 parts are left: 1,024."],
                 ["Bar of 2,560 in 10 parts. Shade 5, then 1 more. Count the empty parts."], "“50% and 10% are 6 of 10 parts. 4 parts are left.”", [BAR_T(2560, 10)]),
              PS(20, 150, 10, 30, take=2, say="“150 ÷ 20 makes 20 parts: that is 5% each. 20% is 2 lots of 10%.”")],
    "exit": [PS(25, 240, 4, 60, say="“25%: ÷ 4 = 60. 10%: ÷ 10 = 24.”"), PS(20, 380, 10, 76, take=2)],
})

L["warm4_guides"] = [
    gd(intro="In this box we divide 480 by 4.", steps=["Halve 480: 240.", "Halve again: 120.", "Write 120."],
       point="÷ 4 shares into 4 equal groups: halving twice does it, because 4 = 2 × 2.", ell="Frame: “480 divided by 4 is ___.”", tier2="Place value counters in 4 groups.",
       watch="Writing 12 or 1,200. Response: “48 tens ÷ 4 is 12 tens.”", tools=[COL_T("÷", 480, 4), BAR_T(480, 4)],
       support=_S(["Show 480 as 48 ten rods.", "Share them into 4 groups: 12 rods each.", "12 tens = 120."], ["Bar of 480 in 4 parts."], "“48 tens shared into 4 is 12 tens.”",
                  [{"k": "bundles", "tens": 48, "ones": 0}, BAR_T(480, 4)])),
    gd(intro="In this box we convert liters to milliliters.", steps=["1 L = 1,000 mL.", "4 L = 4 × 1,000 mL.", "Write 4,000."],
       point="Each liter is 1,000 milliliters, so 4 liters is 4 groups of 1,000.", ell="Frame: “4 liters is ___ milliliters.”", tier2="Conversion table: 1, 2, 3, 4 L.",
       watch="Writing 400. Response: “1 liter is 1,000 milliliters.”", tools=[{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}],
       support=_S(["Pour 1 L of water into a pitcher marked 1,000 mL.", "Do it 4 times: 4,000 mL."], ["Draw 4 pitchers of 1,000 mL."], "“4 liters is 4 thousand milliliters.”",
                  [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "jug", "value": 1000, "max": 1000, "step": 100}])),
    gd(intro="In this box we solve x + 15 = 40.", steps=["What adds to 15 to make 40?", "Undo + 15: 40 − 15 = 25.", "Check: 25 + 15 = 40."],
       point="Subtraction undoes addition, so x = 40 − 15.", ell="Frame: “x is ___ because ___ + 15 = 40.”", tier2="Bar model: 40 split into x and 15.",
       watch="Writing 55 (40 + 15). Response: “Check: is 55 + 15 equal to 40?”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": ["?", 15], "answer": 25}],
       support=_S(["Put 40 cubes in a cup. Take out 15.", "25 are left: that is x."], ["Bar of 40: parts x and 15."], "“The parts make the whole: x + 15 = 40.”",
                  [{"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": ["?", 15], "answer": 25}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "jumps": [[25, 40, "+ 15"]]}])),
    gd(intro="In this box we count the vertices of a cube.", steps=["Count the 4 vertices on the top face.", "Count the 4 on the bottom face.", "4 + 4 = 8."],
       point="A vertex is a corner point where edges meet; a cube has 4 on top and 4 on the bottom.", ell="Frame: “A cube has ___ vertices.”", tier2="A real cube: put a sticker on each vertex.",
       watch="Writing 6 (faces) or 12 (edges). Response: “Vertices are the corner points.”", tools=[{"k": "shapes3d", "shape": "cube", "show": ["vertices"]}],
       support=_S(["Hold a cube. Put a small sticker on each corner point.", "Count the stickers: 8."], ["Draw a cube. Dot each vertex."], "“Vertices are where the edges meet.”",
                  [{"k": "shapes3d", "shape": "cube", "show": ["vertices"]}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel doublenumberline percentgrid decimalgrid column (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "column", "op": "÷", "a": "480", "b": "4"}, {"k": "barmodel", "mode": "share", "total": 480, "groups": 4, "each": 120.0}, {"k": "pvchart", "digits": "480", "cols": ["H", "T", "O"]}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "jug", "value": 1000, "max": 1000, "step": 100}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "L"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}, "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": ["?", 15], "answer": 25}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "jumps": [[25, 40, "+ 15"]]}, {"k": "barbuilder", "story": "Solve. x + 15 = 40 x =", "target": {"mode": "partwhole", "whole": 40, "parts": ["?", 15], "answer": 25, "k": "barmodel"}}],
        [{"k": "shapes3d", "shape": "cube", "show": ["vertices"]}, {"k": "nets", "shape": "cube", "fold": 0.5}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "share", "total": 624, "groups": 2, "each": 312.0}, {"k": "column", "op": "÷", "a": "624", "b": "2"}, {"k": "barbuilder", "story": "624 ÷ 2 =", "target": {"mode": "share", "total": 624, "groups": 2, "each": 312.0, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5.0}, {"k": "equalgroups", "groups": 4, "each": 5}, {"k": "barbuilder", "story": "1 4 of 20 =", "target": {"mode": "share", "total": 20, "groups": 4, "each": 5.0, "k": "barmodel"}}],
        [{"k": "percentgrid", "shaded": 10}, {"k": "decimalgrid", "grid": 100, "shaded": 10}, {"k": "thousandgrid", "shaded": 100}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "share", "total": 120, "groups": 2, "each": 60.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 120, "step": 12, "label": "amount"}, "pairs": [[100, 120], [50, "?"]], "answers": [60]}, {"k": "percentgrid", "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": 120, "groups": 4, "each": 30.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 120, "step": 12, "label": "amount"}, "pairs": [[100, 120], [25, "?"]], "answers": [30]}, {"k": "percentgrid", "shaded": 25}],
        [{"k": "barmodel", "mode": "share", "total": 120, "groups": 10, "each": 12.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 120, "step": 12, "label": "amount"}, "pairs": [[100, 120], [10, "?"]], "answers": [12]}, {"k": "percentgrid", "shaded": 20}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 380, "groups": 10, "each": 38.0, "unit": "QR"}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 380, "step": 38, "label": "amount"}, "pairs": [[100, 380], [10, "?"]], "answers": [38]}, {"k": "percentgrid", "shaded": 10}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 4000, "step": 400, "label": "amount"}, "pairs": [[100, 4000], [1, "?"]], "answers": [40]}, {"k": "percentgrid", "shaded": 1}, {"k": "decimalgrid", "grid": 100, "shaded": 1}],
        [{"k": "barmodel", "mode": "share", "total": 100, "groups": 2, "each": 50.0}, {"k": "percentgrid", "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": 640, "groups": 4, "each": 160.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 640, "step": 64, "label": "amount"}, "pairs": [[100, 640], [25, "?"]], "answers": [160]}, {"k": "percentgrid", "shaded": 25}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "share", "total": 624, "groups": 2, "each": 312.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 624, "step": 62.4, "label": "amount"}, "pairs": [[100, 624], [50, "?"]], "answers": [312]}, {"k": "percentgrid", "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": 624, "groups": 4, "each": 156.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 624, "step": 62.4, "label": "amount"}, "pairs": [[100, 624], [25, "?"]], "answers": [156]}, {"k": "percentgrid", "shaded": 25}],
        [{"k": "barmodel", "mode": "share", "total": 3420, "groups": 10, "each": 342.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 3420, "step": 342, "label": "amount"}, "pairs": [[100, 3420], [10, "?"]], "answers": [342]}, {"k": "percentgrid", "shaded": 10}],
        [{"k": "barmodel", "mode": "share", "total": 3000, "groups": 2, "each": 1500.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 3000, "step": 300, "label": "amount"}, "pairs": [[100, 3000], [50, "?"]], "answers": [1500]}, {"k": "percentgrid", "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": 250, "groups": 10, "each": 25.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 250, "step": 25, "label": "amount"}, "pairs": [[100, 250], [10, "?"]], "answers": [25]}, {"k": "percentgrid", "shaded": 10}],
        [{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": 20.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 600, "step": 60, "label": "amount"}, "pairs": [[100, 600], [1, "?"]], "answers": [6]}, {"k": "percentgrid", "shaded": 1}],
        [{"k": "barmodel", "mode": "share", "total": 2560, "groups": 10, "each": 256.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 2560, "step": 256, "label": "amount"}, "pairs": [[100, 2560], [50, "?"]], "answers": [1280]}, {"k": "percentgrid", "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": 150, "groups": 10, "each": 15.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 150, "step": 15, "label": "amount"}, "pairs": [[100, 150], [20, "?"]], "answers": [30]}, {"k": "percentgrid", "shaded": 20}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "share", "total": 240, "groups": 4, "each": 60.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 240, "step": 24, "label": "amount"}, "pairs": [[100, 240], [10, "?"]], "answers": [24]}, {"k": "percentgrid", "shaded": 25}],
        [{"k": "barmodel", "mode": "share", "total": 380, "groups": 10, "each": 38.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 380, "step": 38, "label": "amount"}, "pairs": [[100, 380], [20, "?"]], "answers": [76]}, {"k": "percentgrid", "shaded": 20}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "pvchart", "digits": "480", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 480, "groups": 4, "each": 120.0}),
        ({"k": "jug", "value": 1000, "max": 1000, "step": 100}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": ["?", 15], "answer": 25}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "jumps": [[25, 40, "+ 15"]]}),
        ({"k": "shapes3d", "shape": "cube", "show": ["vertices"]}, {"k": "nets", "shape": "cube", "fold": 0.5}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 624}, {"k": "barmodel", "mode": "share", "total": 624, "groups": 2, "each": 312.0}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5.0}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 10}, {"k": "fractionbar", "den": 10, "shaded": 1}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 2, "each": 60.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 4, "each": 30.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 10, "each": 12.0}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 380, "groups": 10, "each": 38.0, "unit": "QR"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 1}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4000}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 100, "groups": 2, "each": 50.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 640, "groups": 4, "each": 160.0}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 624, "groups": 2, "each": 312.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 624, "groups": 4, "each": 156.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 3420, "groups": 10, "each": 342.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 3000, "groups": 2, "each": 1500.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 250, "groups": 10, "each": 25.0}),
        ({"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": 20.0}, {"k": "barmodel", "mode": "share", "total": 90, "groups": 10, "each": 9.0}),
        ({"k": "barmodel", "mode": "share", "total": 2560, "groups": 10, "each": 256.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 2560, "step": 256, "label": "amount"}, "pairs": [[100, 2560], [50, "?"]], "answers": [1280]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 2}, {"k": "barmodel", "mode": "share", "total": 150, "groups": 10, "each": 15.0}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 240, "groups": 4, "each": 60.0}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 2}, {"k": "barmodel", "mode": "share", "total": 380, "groups": 10, "each": 38.0}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
