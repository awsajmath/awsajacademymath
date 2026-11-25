"""Grade 4 · Round within 1,000,000 (G4 W03).
Sources: WRM Y5 Autumn Block 1 (Place value) Step 14 and its Guide D teaching guide (Curriculum Hub).
The same "closer to which multiple?" method rounds numbers to 1,000,000 to the nearest 10, 100, 1,000, 10,000 or
100,000: name the multiple before and after, find the halfway point (between 700,000 and 800,000 it is 750,000), decide
which is closer, then link to the digit rule (nearest 100,000: look at the ten thousands digit). Rounding in context
may not be "nearest" (84 tiles in boxes of 10 needs 9 boxes).
CCSS test type added (gaps_by_lesson, NBT Q5): round ONE 6-digit number to the nearest hundred, thousand, ten thousand
and hundred thousand in a table (547,639).
Test formats practised: 4-option multiple choice, True / False, a table of 4 places, "Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, nline, table, pvt, NL_T)

SP = "&nbsp;&nbsp;&nbsp;"
RL = lambda lo, hi, v, step, **k: nline(lo, hi, step, label_every=hi - lo, w=680, fs=26, arrows=[(v, f"{v:,}")], mid=(lo + hi) / 2, **k)
PV6 = lambda n: {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": n}
RT = lambda n: table(["Round to the nearest", f"{n:,}"], [["hundred", "?"], ["thousand", "?"], ["ten thousand", "?"], ["hundred thousand", "?"]],
                     cw=[290, 210], rh=54, fs=30)

WARM4 = [
    Wm("Round 65,124 to the nearest 10,000." + fr("{B}"), "70,000", "Round 65,124 to the nearest 10,000.", "Round to 10,000", "last week"),
    Wm("Round 4,350 to the nearest 100." + fr("{B}"), "4,400", "Round 4,350 to the nearest 100.", "Round to 100", "last month"),
    Wm("Circle the greater number." + '<p class="frame"><span class="pick">407,980</span> <span class="pick">470,980</span></p>', "470,980", "Which is greater: 407,980 or 470,980?", "Compare", "last week"),
    calc("7 × 8 =", "56", "Multiply", "fluency"),
]

L = dict(
    id="G4_Round_within_1000000", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "rounding"],
    grade="Grade 4",
    title="Round within 1,000,000",
    ican="I can round any number to 1,000,000 to the nearest 10, 100, 1,000, 10,000 or 100,000.",
    ccss="4.NBT.A.3",
    wrm="WRM Year 5 · Autumn Block 1 · Step 14",
    prereq=[
        dict(q=wq("Round 23,000 to the nearest 10,000.", RL(20000, 30000, 23000, 1000), "{B}"), a="20,000", slide="Round 23,000 to the nearest 10,000."),
        dict(q=wq("Count in 100,000s.", None, "300,000, 400,000, {B}"), a="500,000", slide="300,000, 400,000, ___"),
        dict(q=wq("What is halfway between 20,000 and 30,000?", None, "{B}"), a="25,000", slide="Halfway between 20,000 and 30,000?"),
    ],
    intro=dict(
        vocab=[("round", "find the nearest multiple"), ("nearest", "closest to"), ("halfway", "the middle point: 750,000")],
        svg=RL(700000, 800000, 704872, 10000),
        rule="704,872 is between 700,000 and 800,000. It is before halfway (750,000). It rounds to 700,000.",
        stem="___ is closer to ___ than ___, so ___ rounded to the nearest ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 370,000 to the nearest 100,000.", svg=RL(300000, 400000, 370000, 10000),
             work=fr("370,000 rounds to {B}."), a="400,000",
             notes="Before: 300,000. After: 400,000. Halfway: 350,000. 370,000 is past halfway, so it is closer to 400,000."),
        dict(wide=True, prompt="Round 350,931 to the nearest 100,000. Look at the ten thousands digit.", svg=pvt(["350931"], hl=1),
             work=fr("350,931 rounds to {B}."), a="400,000",
             notes="Nearest 100,000: box the ten thousands digit, 5. 5 or more rounds up, so 400,000. It is past 350,000, halfway."),
    ],
    wedo=[
        dict(wide=True, prompt="Round 704,872 to the nearest 100,000.", svg=RL(700000, 800000, 704872, 10000), work=fr("704,872 rounds to {B}."), a="700,000"),
        dict(wide=True, prompt="Round 547,639.", work=frs("Nearest hundred: {B}", "Nearest thousand: {B}", "Nearest ten thousand: {B}", "Nearest hundred thousand: {B}"),
             a="547,600; 548,000; 550,000; 500,000"),
        dict(prompt="Which is 82,519 to the nearest 1,000? Circle.", work=mc(["82,000", "83,000", "82,500", "80,000"]), a="b) 83,000"),
        dict(prompt="Tiles come in boxes of 10. Ali needs 84 tiles. Tiny says: “He needs 8 boxes.” Circle True or False.", work=TF,
             a="False. 8 boxes is only 80 tiles. He needs 9 boxes."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Round 230,000 to the nearest 100,000.", svg=RL(200000, 300000, 230000, 10000), work=fr("230,000 rounds to {B}."), a="200,000"),
        dict(stars=1, prompt="Round to the nearest 10,000.", work=frs("64,500 → {B}", "185,000 → {B}"), a="60,000; 190,000"),
        dict(stars=1, prompt="Round to the nearest 100,000.", work=frs("612,000 → {B}", "450,000 → {B}"), a="600,000; 500,000"),
        dict(stars=2, wide=True, prompt="Round 432,442.", work=frs("Nearest hundred: {B}", "Nearest thousand: {B}", "Nearest ten thousand: {B}", "Nearest hundred thousand: {B}"),
             a="432,400; 432,000; 430,000; 400,000"),
        dict(stars=2, prompt="Which number rounds to 300,000 (nearest 100,000)? Circle.", work=mc(["249,999", "351,000", "275,600", "350,000"]), a="c) 275,600"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("96,000 rounds to 100,000 (nearest 10,000)", "849,999 rounds to 900,000 (nearest 100,000)"),
             a="True; False (800,000)"),
        dict(stars=3, prompt="A number rounds to 600,000 to the nearest 100,000. Write the smallest and greatest whole numbers it can be.",
             work=frs("Smallest: {B}", "Greatest: {B}"), a="550,000; 649,999", multistep=True),
        dict(stars=3, prompt="Eggs come in boxes of 12. A cafe needs 100 eggs. How many boxes? Explain.", work=frs("8 × 12 = {B}", "9 × 12 = {B}", "{B} boxes"),
             a="96; 108; 9 boxes (8 boxes is only 96 eggs).", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Round 547,639 to the nearest hundred thousand and ten thousand.", work=frs("Nearest 100,000: {B}", "Nearest 10,000: {B}"), a="500,000; 550,000"),
        dict(wide=True, prompt="Round 765,210 to the nearest 1,000.", work=fr("765,210 rounds to {B}."), a="765,000"),
    ],
)
L["student_intro"] = "In this lesson we will round numbers to 1,000,000. We find the nearest multiple."

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 14 · Round within 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1Rfv-a_jRvpu3ZhNPXRsPKr-uH96Ku1CR/view"
L["guide"] = guide(
    one="The same closer-to-a-multiple method rounds numbers to 1,000,000 to any place: “___ is closer to ___ than ___, so ___ rounded to the nearest ___ is ___.”",
    dnm="name the multiple before and after and the halfway point; for the nearest 100,000 look at the ten thousands digit. Context may not round to the nearest.",
    model="A number line with the two multiples and the halfway mark; a place value table to find the deciding digit.",
    avoid="“Round up / round down” language; rounding to the nearest 1,000,000.",
    strands=["round to 10,000 (last week)", "round to 100 (last month)", "compare (last week)", "multiply (fluency)"],
    checks=["23,000 rounds to 20,000.", "500,000.", "25,000."],
    gate="round to the nearest 10,000 must be secure: rehearse 23,000 on a 20,000 to 30,000 line first.",
    vocab=[("round", "find the nearest multiple"), ("nearest", "closest to"), ("halfway", "the middle point")],
    words=["“Which 2 multiples is it between?”", "“Where is halfway?”", "“Which column decides?”", "“Does the answer make sense in the story?”"],
    routine="Say the place, name the 2 multiples, mark halfway, decide closer, say the stem, check with the digit.",
    route=["Recap round to 10,000.", "Name the place and the 2 multiples.", "Place the number; mark halfway.", "Decide which is closer; say the stem.",
           "Link to the digit rule.", "Round one number to 4 places in a table.", "Context: tiles and eggs."],
    ido_watch=["<b>Looks at the wrong column:</b> “Nearest 100,000: box the ten thousands digit.”", "<b>Writes 370,000 → 300,000:</b> “Is it past halfway?”"],
    talk="Partner A names the 2 multiples. Partner B says where halfway is and which is closer.",
    wedo_watch=["<b>Table: keeps the digits after the place (547,000 to nearest 10,000):</b> “Rounded numbers end in zeros.”", "<b>Says 8 boxes:</b> “Are 80 tiles enough?”"],
    stuck="Draw the number line with both multiples and halfway; place the number with an arrow.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and place value tables on the tables.",
    skip="Protect: round to 100,000 and the 4-place table (★, ★★). Leave the greatest/smallest and the eggs until secure.",
    exits=["500,000 and 550,000. Shows: chooses the column.", "765,000. Shows: rounds to 1,000."],
    show="Show 849,999 → 900,000. “What mistake is here? How do you know?”",
    stems="“___ is between ___ and ___.” “Halfway is ___.” “___ rounded to the nearest ___ is ___.”",
    support="Number lines, place value tables, place value counters.",
)
finish_warm(L, WARM4, "Number lines for boxes 1 and 2; place value table for box 3; multiplication chart for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, nearest and halfway.",
                      point="704,872 sits between 700,000 and 800,000; halfway is 750,000; it is far before halfway, so it is nearer 700,000.",
                      ell="Point to the 2 ends, then the middle: “halfway”. Students echo the stem.",
                      student="“704,872 is closer to 700,000 than 800,000, so it rounds to 700,000.”",
                      tier2="Draw the line yourself: 2 ends, halfway in the middle, arrow for the number.",
                      watch="Students who look at the wrong digit. Response: “Which place? Look one column to the right.”")

attach(L, {
    "prereq": [
        N("In this problem we round to 10,000.", "23,000 is before 25,000: 20,000.", ["Ends 20,000 and 30,000.", "Halfway 25,000."], "Frame: “23,000 rounds to 20,000.”",
          "Number line.", "Writing 30,000. Response: “Is it past halfway?”", stuck="Gate: if this is not secure, practice on 10,000 lines first.", tools=[NL_T(20000, 30000, 1000)]),
        N("In this problem we count in 100,000s.", "500,000.", ["Add 100,000."], "Frame: “400,000 + 100,000 = 500,000.”", "Place value chart.",
          "Writing 410,000. Response: “Which column changes?”", tools=[PV6(500000)]),
        N("In this problem we find halfway.", "25,000.", ["Middle of 20,000 and 30,000."], "Frame: “Halfway is 25,000.”", "Number line.", "Writing 50,000. Response: “Between, not double.”",
          tools=[NL_T(20000, 30000, 5000)]),
    ],
    "ido": [
        N("In this problem we round on a line.", "Halfway is 350,000; 370,000 is past it, closer to 400,000.", ["Name 300,000 and 400,000.", "Mark 350,000.", "Decide."],
          "Frame: “370,000 is closer to 400,000.”", "Draw the line.", "Writing 300,000. Response: “Past halfway?”", say="“Which 2 multiples is it between?”",
          tools=[NL_T(300000, 400000, 10000)]),
        N("In this problem we use the digit.", "Nearest 100,000: ten thousands digit 5, so 400,000.", ["Box the TTh digit.", "5 or more: next multiple."],
          "Frame: “The ten thousands digit is 5.”", "Place value table.", "Looking at the 3. Response: “Look 1 column to the right.”", tools=[PV6(350931)]),
    ],
    "wedo": [
        N("In this problem we round.", "704,872 is before 750,000: 700,000.", ["Ends.", "Halfway.", "Decide."], "Partners say the stem.", "Number line.",
          "Writing 800,000. Response: “Where is halfway?”", tools=[NL_T(700000, 800000, 10000)]),
        N("In this problem we round to 4 places.", "547,600; 548,000; 550,000; 500,000.", ["Hundred: look at tens (3).", "Thousand: hundreds (6).", "TTh: Th (7).", "HTh: TTh (4)."],
          "Frame: “To the nearest ___, look at the ___ digit.”", "Place value table, cover columns.", "Writing 547,000 for the nearest thousand. Response: “6 hundreds: past halfway.”",
          tools=[PV6(547639)]),
        N("In this problem we choose.", "82,519: hundreds 5, so 83,000.", ["Look at the hundreds."], "Frame: “82,519 rounds to 83,000.”", "Number line 82,000 to 83,000.",
          "Circling 82,500. Response: “Rounded to 1,000 ends in 000.”", tools=[NL_T(82000, 83000, 100)]),
        N("In this problem we round in context.", "8 boxes = 80 tiles, too few; 9 boxes. False.", ["8 × 10 = 80.", "Not enough.", "Circle False."],
          "Frame: “He needs 9 boxes because ___.”", "Bundles of 10.", "Circling True. Response: “Are 80 tiles enough?”", tools=[{"k": "bundles", "tens": 8, "ones": 4}]),
    ],
    "youdo": [
        N("In this problem we round on a line.", "230,000 is before 250,000: 200,000.", ["Ends.", "Halfway.", "Decide."], "Frame: “230,000 rounds to 200,000.”", "Number line.",
          "Writing 300,000. Response: “Past halfway?”", tell="“Find halfway.”", tools=[NL_T(200000, 300000, 10000)]),
        N("In this problem we round to 10,000.", "60,000; 190,000 (5 rounds up).", ["Look at the thousands."], "Frame: “___ rounds to ___.”", "Place value table.",
          "Writing 180,000. Response: “5 or more goes to the next.”", tell="“Look 1 column right.”", tools=[PV6(185000)]),
        N("In this problem we round to 100,000.", "600,000; 500,000 (halfway rounds up).", ["Look at the TTh."], "Frame: “___ rounds to ___.”", "Number line.",
          "Writing 400,000 for 450,000. Response: “Halfway rounds to the next.”", tell="“TTh digit.”", tools=[PV6(450000)]),
        N("In this problem we round to 4 places.", "432,400; 432,000; 430,000; 400,000.", ["One place at a time."], "Frame: “To the nearest ___, look at ___.”",
          "Place value table.", "Writing 433,000. Response: “4 hundreds: before halfway.”", tell="“Cover the columns.”", tools=[PV6(432442)]),
        N("In this problem we choose.", "275,600 is between 250,000 and 350,000.", ["Test each."], "Frame: “___ rounds to 300,000.”", "Number line.",
          "Circling 350,000. Response: “Halfway rounds up to 400,000.”", tell="“Test each one.”", tools=[NL_T(200000, 400000, 50000)]),
        N("In this problem we check statements.", "True; 849,999 rounds to 800,000 (TTh 4). False.", ["Check each."], "Frame: “It is false because ___.”",
          "Place value table.", "Circling True (the 9s). Response: “Which digit decides?”", tell="“Only the next column decides.”", tools=[PV6(849999)]),
        N("In this problem we find the range.", "Halfway 550,000 rounds up; 649,999 is the last before 650,000.", ["Halfways: 550,000 and 650,000."],
          "Frame: “The smallest is ___. The greatest is ___.”", "Number line 500,000 to 700,000.", "Writing 650,000. Response: “650,000 rounds to 700,000.”",
          tell="“Use the halfway points.”", reveals="Reasons with halfway. Skip if overloaded.", tools=[NL_T(500000, 700000, 50000)]),
        N("In this problem we round in context.", "8 × 12 = 96, too few; 9 boxes (108).", ["Multiply.", "Compare to 100."], "Frame: “The cafe needs ___ boxes because ___.”",
          "Bar model of 12s.", "Writing 8. Response: “Are 96 eggs enough?”", tell="“Enough for 100?”", reveals="Rounds in context. Skip if overloaded.",
          tools=[{"k": "equalgroups", "groups": 9, "each": 12, "total": 108}]),
    ],
    "exit": [
        N("In this problem we round to 2 places.", "500,000; 550,000.", ["Choose the column."], "Read aloud.", "Read aloud; no prompting.", "Writing 600,000. Note it.",
          reveals="Chooses the column."),
        N("In this problem we round to 1,000.", "765,000.", ["Hundreds digit 2."], "Read aloud.", "Read aloud.", "Writing 766,000. Note it.", reveals="Rounds to 1,000."),
    ],
})
