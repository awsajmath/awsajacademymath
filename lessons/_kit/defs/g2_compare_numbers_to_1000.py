"""Grade 2 · Compare numbers to 1,000.
Sources: WRM Y3 Autumn Block 1 (Place value) Step 12 teaching slides, worksheet, answers, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). Pictures redrawn: place value counters in a Hundreds / Tens / Ones
chart, H T O tables with a circle for the sign, number rows to circle. CCSS test items added (NBT test Q7: 476 ___ 467,
153 ___ 160) and test formats: "circle all", 4-option multiple choice, "Explain why". Year build yb19 (24 Nov)."""
from lessons import lines
from defs._yb19 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, wq, Wm, calc, choices,
                        pvt, pvt2, num_row, cmp_line, named_rows)
from defs._w07_g2 import pvc

PICK3 = pick("is less than", "is greater than")

WARM4 = [
    calc("45 + 30 =", "75", "Addition", "fluency"),
    Wm(big("3 × 5 = {B}"), "15", "3 × 5 = ___", "Multiplication", "last week"),
    Wm(wq("Count in 50s.", None, "50 more than 150 is {B}"), "200", "Count in 50s: 50 more than 150 is ___", "Counting", "last month"),
    Wm(big("10 more than 46 = {B}"), "56", "10 more than 46 = ___", "Place value", "last term"),
]

L = dict(
    id="G2_Compare_numbers_to_1000", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "hundred", "pv100"],
    grade="Grade 2",
    title="Compare numbers to 1,000",
    ican="I can compare numbers to 1,000 with <, > and =.",
    ccss="2.NBT.A.4",
    wrm="WRM Year 3 · Autumn Block 1 · Step 12",
    prereq=[
        dict(q=wq("Circle the greater number.", num_row([46, 64], fs=40, gap=60)), a="64", slide="Which is greater: 46 or 64?"),
        dict(q=wq("Write the number.", pvt(305), "{B}"), a="305", slide="3 hundreds, 0 tens, 5 ones. Write the number."),
        dict(q=wq("Write &lt; or &gt;.", None, "38 {B} 83"), a="<", slide="38 ___ 83: write < or >"),
    ],
    intro=dict(
        vocab=[("greater than", "more than (&gt;)"), ("less than", "fewer than (&lt;)"), ("place value", "what a digit is worth")],
        svg=pvt2(476, 467),
        rule="Compare the hundreds first. The same? Compare the tens. Then the ones. 476 &gt; 467 because 7 tens is more than 6 tens.",
        stem="___ is greater than ___ because ___.",
    ),
    ido=[
        dict(prompt="Which number is greater? Circle A or B.", svg=named_rows([("A", pvc([(3, 2, 4)])), ("B", pvc([(2, 6, 7)]))], lw=50),
             work=fr(pick("A", "B")), a="A. 324 is greater than 267: 3 hundreds is more than 2 hundreds.",
             notes="Look at the hundreds first: 3 and 2. 3 hundreds is more, so 324 is greater. We do not need the tens."),
        dict(prompt="Write &lt;, &gt; or =.", svg=pvt2(401, 426), a="401 &lt; 426",
             notes="Hundreds: 4 and 4, the same. Tens: 0 and 2. 0 tens is less, so 401 is less than 426. The open mouth faces the greater number."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", svg=pvt2(476, 467), a="476 &gt; 467", notes="Hundreds the same. Tens: 7 and 6. 476 is greater."),
        dict(prompt="Circle all the numbers greater than 350.", svg=num_row([700, 396, 299, 167, 342, 400]), a="700, 396 and 400",
             notes="Check the hundreds first: 7, 3, 2, 1, 3, 4. 299 and 167 are less. 396 and 342 have 3 hundreds: compare the tens with 350."),
        dict(prompt="Circle the missing words.", work=fr("328 " + PICK3 + " 344"), a="328 is less than 344",
             notes="Hundreds the same. Tens: 2 and 4. 328 is less than 344."),
        dict(prompt="Write &lt;, &gt; or =.", work=cmp_line(153, 160), a="153 &lt; 160", notes="Hundreds the same. Tens: 5 and 6. 153 is less."),
    ],
    youdo=[
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=pvt2(295, 372), a="295 &lt; 372"),
        dict(stars=1, prompt="Which number is greater? Circle A or B.", svg=named_rows([("A", pvc([(2, 0, 3)])), ("B", pvc([(1, 9, 8)]))], lw=50),
             work=fr(pick("A", "B")), a="A (203 &gt; 198)"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=cmp_line(757, 747), a="757 &gt; 747"),
        dict(stars=2, prompt="Circle all the numbers less than 718.", svg=num_row([634, 800, 715, 720, 66, 1000]), a="634, 715 and 66"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=big("392 {B}") + big("300 + 90 + 2"), a="= (300 + 90 + 2 = 392)"),
        dict(stars=2, prompt="Which number is the greatest? Circle.", work=choices(["489", "498", "849", "839"]), a="849"),
        dict(stars=3, prompt="Movie A is 200 minutes long. Movie B is 185 minutes long. Which movie is longer?",
             work=fr("Movie {S} is longer."), a="Movie A. 200 has 2 hundreds; 185 has 1 hundred."),
        dict(stars=3, prompt="Write a digit to make it true.", work=big("621 &gt; 6{B}4"), a="0 or 1 (the tens must be less than 2)"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=cmp_line(538, 583), a="538 &lt; 583"),
        dict(wide=True, prompt="Circle all the numbers greater than 450.", svg=num_row([405, 540, 454, 445], per_row=4), a="540 and 454"),
    ],
)
L["student_intro"] = "In this lesson we will compare numbers to 1,000. We will use greater than, less than and the signs &lt;, &gt; and =."
finish_warm(L, WARM4, "Use rods and cubes for 45 + 30; draw 3 groups of 5; count in 50s on a number line; add 1 rod to 46.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 12 · Compare numbers to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/16WYRIedAWhiE-x5JxDXydO9nOF5Ymr_X/view"
L["guide"] = guide(
    one="To compare 3-digit numbers we look at the greatest place value first: hundreds, then tens, then ones. “___ is greater than ___ because ___.”",
    dnm="start with the hundreds. Only if they are the same do we look at the tens. The sign's open side faces the greater number.",
    model="Place value counters in a chart, then H T O tables side by side with a circle for the sign.",
    avoid="Comparing the ones first or the first digit you see. The “crocodile” story: say “greater than” and “less than”.",
    strands=["addition (fluency)", "multiplication (last week)", "counting (last month)", "place value (last term)"],
    checks=["64 is greater than 46.", "3 hundreds 0 tens 5 ones = 305.", "38 &lt; 83."],
    gate="if a student cannot read a 3-digit number in a place value chart, stop: run the instructional assistant pre-teach (make 2 numbers with counters and compare the hundreds).",
    vocab=[("greater than", "more than (&gt;)"), ("less than", "fewer than (&lt;)"), ("place value", "what a digit is worth")],
    words=["“Look at the hundreds first.”", "“The hundreds are the same. What next?”", "“Which is greater? How do you know?”", "“Read it: 476 is greater than 467.”"],
    routine="Line up the numbers, compare hundreds, then tens, then ones; say the sentence, then write the sign.",
    route=["Make 324 and 267 with counters.", "Hundreds: 3 and 2. 3 is more.", "Say “324 is greater than 267.”",
           "Same hundreds: 401 and 426. Compare the tens.", "Write the sign: the open side faces the greater number."],
    ido_watch=["<b>Picks 267 (7 is big):</b> “Which place is worth the most? Start there.”", "<b>Writes the sign backward:</b> read it aloud left to right."],
    talk="Partner A says the hundreds, then the tens. Partner B says the full sentence and writes the sign. Swap.",
    wedo_watch=["<b>Circles 342 as greater than 350:</b> “Hundreds the same. Tens: 4 or 5?”", "<b>Reads &lt; as greater:</b> point to the small, closed end."],
    stuck="Build both numbers with counters and line them up; take away the matching hundreds and tens until one is clearly more.",
    indep="Check every student's first ★ problem within 2 minutes. Keep counters and H T O charts on the tables. Read each question aloud.",
    skip="Protect: compare 2 numbers with different hundreds, then same hundreds. Leave the ★★★ movie and missing digit until comparing is secure.",
    exits=["538 &lt; 583: compares the tens when the hundreds are the same.", "540 and 454: picks all numbers greater than 450."],
    show="Show 476 and 467 on charts. “Which is greater? How do you know?” (Hundreds the same; 7 tens is more than 6 tens.)",
    stems="“___ is greater than ___.” “___ is less than ___.” “The hundreds are the same, so I look at the tens.”",
    support="Place value counters, base 10, H T O charts and a 0 to 1,000 number line on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than, place value.",
                      point="The hundreds are worth the most, so we compare them first. Only when they are the same do we look at the tens.",
                      ell="Act out “greater than” with 2 towers of cubes. Point to the open side of &gt; and say “greater”. Students echo.",
                      student="“476 is greater than 467 because 7 tens is more than 6 tens.” Choral, partner, alone.",
                      tier2="Build both numbers with counters in 2 rows of a chart. Cover the tens and ones; compare the hundreds first.")

PV = lambda n: {"k": "pvchart", "digits": n}
NL = lambda a, b, m: {"k": "numberline", "from": a, "to": b, "step": 10 if b - a <= 200 else 100, "labels": [a, b], "marks": m}
attach(L, {
    "prereq": [
        N("In this problem we compare 2-digit numbers.", "Compare the tens first: 6 tens is more than 4 tens.", ["Look at the tens: 4 and 6.", "6 is more.", "Circle 64."],
          "Frame: “64 is greater than 46.”", "Build both with rods.", "Circling 46 (6 ones). Response: “Tens first.”", tools=[PV(64)]),
        N("In this problem we read a place value table.", "3 hundreds, 0 tens, 5 ones: 305.", ["Read the hundreds: 3.", "Tens: 0.", "Ones: 5.", "Write 305."],
          "Say “3 hundreds, 0 tens, 5 ones”.", "Make it with counters.", "Writing 35. Response: “There are 0 tens. Write 0.”", tools=[PV(305)]),
        N("In this problem we write a sign.", "3 tens is less than 8 tens, so 38 &lt; 83.", ["Tens: 3 and 8.", "3 is less.", "Write &lt;."],
          "Frame: “38 is less than 83.”", "Give a sign card to turn.", "Writing &gt;. Response: “Read it aloud. Is 38 greater?”",
          stuck="Gate: if place value is not secure, run the instructional assistant pre-teach first.", tools=[NL(0, 100, [38, 83])]),
    ],
    "ido": [
        N("In this problem we compare 2 numbers in charts.", "The hundreds are worth the most: 3 hundreds beats 2 hundreds.",
          ["Read A: 324. Read B: 267.", "Hundreds: 3 and 2.", "3 is more, so A.", "We do not need the tens."], "Frame: “324 is greater than 267.”",
          "Cover the tens and ones with a card.", "Choosing B (6 tens, 7 ones). Response: “Which place is worth most?”",
          say="“Look at the hundreds first.”", student="“324 is greater than 267.”", tools=[PV(324), PV(267)]),
        N("In this problem the hundreds are the same.", "Same hundreds, so the tens decide: 0 tens is less than 2 tens.",
          ["Hundreds: 4 and 4. The same.", "Tens: 0 and 2.", "0 is less.", "Write &lt;."], "Frame: “The hundreds are the same, so I look at the tens.”",
          "Line up 401 and 426 with counters.", "Writing &gt; (6 ones more). Response: “Tens before ones.”", student="“401 is less than 426.”",
          tools=[PV(401), NL(400, 430, [401, 426])]),
    ],
    "wedo": [
        N("In this problem we compare 476 and 467.", "Same hundreds; 7 tens is more than 6 tens.", ["Hundreds: same.", "Tens: 7 and 6.", "Write &gt;."],
          "Partner A says hundreds and tens, B writes.", "Make both with counters.", "Writing &lt; (6 ones more). Response: “Tens first.”", tools=[PV(476), PV(467)]),
        N("In this problem we circle all the greater numbers.", "Greater than 350: 4 or more hundreds, or 3 hundreds and more than 5 tens.",
          ["Check each hundreds digit.", "7, 4: greater. 2, 1: less.", "3 hundreds: compare the tens with 5.", "Circle 700, 396, 400."],
          "Frame: “___ is greater than 350.”", "Use a number line with 350 marked.", "Circling 342. Response: “Tens: 4 or 5?”", tools=[NL(0, 1000, [350])]),
        N("In this problem we choose the words.", "Same hundreds; 2 tens is less than 4 tens.", ["Hundreds: same.", "Tens: 2 and 4.", "Circle “is less than”."],
          "Read both choices aloud.", "Build both numbers.", "Choosing greater (8 ones). Response: “Tens first.”", tools=[PV(328), PV(344)]),
        N("In this problem we write a sign.", "Same hundreds; 5 tens is less than 6 tens.", ["Hundreds: same.", "Tens: 5 and 6.", "Write &lt;."],
          "Frame: “153 is less than 160.”", "Use a number line 150 to 160.", "Writing &gt; (3 ones vs 0). Response: “Tens before ones.”", tools=[NL(150, 170, [153, 160])]),
    ],
    "youdo": [
        N("In this problem we compare different hundreds.", "2 hundreds is less than 3 hundreds.", ["Hundreds: 2 and 3.", "2 is less.", "Write &lt;."],
          "Frame: “295 is less than 372.”", "Cover the tens and ones.", "Writing &gt; (9 tens). Response: “Hundreds first.”", tell="“Look at the hundreds first.”", tools=[PV(295)]),
        N("In this problem we compare counters.", "2 hundreds beats 1 hundred, even with 9 tens.", ["Count A: 203.", "Count B: 198.", "Hundreds: 2 and 1.", "Circle A."],
          "Frame: “203 is greater than 198.”", "Count the 100 counters only.", "Choosing B (more counters). Response: “What is each counter worth?”",
          tell="“Count the value, not the counters.”", tools=[PV(203), PV(198)]),
        N("In this problem we compare tens.", "Same hundreds; 5 tens is more than 4 tens.", ["Hundreds: same.", "Tens: 5 and 4.", "Write &gt;."],
          "Frame: “757 is greater than 747.”", "Build both.", "Writing =. Response: “Look at every place.”", tell="“If the hundreds match, look at the tens.”", tools=[PV(757)]),
        N("In this problem we circle all the smaller numbers.", "Less than 718: fewer hundreds, or 7 hundreds and fewer than 1 ten.",
          ["66: 0 hundreds, less.", "634: 6 hundreds, less.", "715: same hundreds and tens, 5 ones less than 8.", "Circle 634, 715, 66."],
          "Frame: “___ is less than 718.”", "Mark 718 on a number line.", "Missing 66 (short number). Response: “How many hundreds?”", tell="“Check every number.”",
          tools=[NL(0, 1000, [718])]),
        N("In this problem one side is in parts.", "300 + 90 + 2 is 392, so the sides are equal.", ["Add the parts: 392.", "392 and 392.", "Write =."],
          "Frame: “392 is equal to 392.”", "Make 300 + 90 + 2 with counters.", "Writing &gt; (more digits). Response: “Add the parts first.”",
          tell="“Find the number first.”", tools=[PV(392)]),
        N("In this problem we choose the greatest.", "Look at the hundreds: 8 is most. 849 and 839: 4 tens beats 3 tens.", ["Hundreds: 4, 4, 8, 8.", "8 is most.", "Tens: 4 and 3.", "Circle 849."],
          "Read each number aloud.", "Cross out 489 and 498 first.", "Circling 498 (9 tens). Response: “Hundreds first.”", tell="“Hundreds first, then tens.”", tools=[PV(849)]),
        N("In this problem we compare times.", "200 has 2 hundreds; 185 has 1 hundred. A is longer.", ["Hundreds: 2 and 1.", "200 is greater.", "Write A and explain."],
          "Frame: “Movie A lasts longer because 200 is greater than 185.”", "Give the frame on a card.", "Choosing B (8 tens). Response: “Hundreds first.”",
          tell="“Explain with hundreds.”", reveals="Explains a comparison. Skip if overloaded.", tools=[NL(100, 200, [185, 200])]),
        N("In this problem we find a missing digit.", "The hundreds match. The tens of 621 is 2, so the missing tens digit must be less than 2.",
          ["Hundreds: 6 and 6.", "Tens: 2 and ?.", "? must be 0 or 1.", "Check: 604 and 614 are less."],
          "Frame: “The digit can be ___.”", "Try each digit with counters.", "Writing 3. Response: “Is 634 less than 621?”", tell="“Try a digit. Check it.”",
          reveals="Reasons with place value. Skip if overloaded.", tools=[PV(621)]),
    ],
    "exit": [
        N("In this problem we write a sign.", "Same hundreds; 3 tens is less than 8 tens.", ["Hundreds same.", "Tens: 3 and 8.", "Write &lt;."], "Read the question aloud.",
          "Read aloud.", "Writing &gt;. Note it; do not correct now.", reveals="Compares tens when hundreds match."),
        N("In this problem we circle all the greater numbers.", "540 and 454 are greater than 450.", ["Check each number.", "Circle 540 and 454."], "Read the question aloud.",
          "Read aloud.", "Circling 445. Note it for tomorrow.", reveals="Compares many numbers to one."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, NLJ, COL, ARR, EQG, HUND  # noqa: E402


def _cmp(a, b):
    return {"k": "compare", "a": a, "b": b, "towers": False}


def _nl(lo, hi, step, marks):
    return {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": [lo, hi], "marks": marks}


close_gaps(L, {
    "prereq": [
        S(["Build 46 and 64 with base 10.", "Count the rods: 4 and 6."], ["Draw sticks for each. 6 sticks is more."], "“More tens: greater.”", [PV(64), PV(46)]),
        S(["Put 3 flats and 5 cubes on the chart. No rods.", "Write 3, 0, 5."], ["Draw the H T O chart. Write 0 in the tens."], "“0 tens: write a 0.”", [PV(305)]),
        S(["Build 38 and 83 with base 10.", "3 rods and 8 rods: 83 has more."], ["Mark both on a 0 to 100 line. 38 is further left."], "“Further left is less.”", [_nl(0, 100, 10, [38, 83]), _cmp(38, 83)]),
    ],
    "ido": [
        S(["Build 324 and 267 with base 10.", "Compare the flats: 3 and 2."], ["Draw both on a chart. Ring the hundreds."], "“Start with the hundreds.”", [PV(324), PV(267)]),
        S(["Build 401 and 426. Flats are the same: 4 and 4.", "Rods: 0 and 2."], ["Mark both on a 400 to 430 line."], "“Same hundreds. Compare the tens.”", [PV(401), _nl(400, 430, 10, [401, 426])]),
    ],
    "wedo": [
        S(["Build 476 and 467. Same flats.", "Rods: 7 and 6. 476 has more."], ["Draw both on a chart. Ring the tens."], "“Same hundreds: look at the tens.”", [PV(476), PV(467)]),
        S(["Mark 350 on a 0 to 1,000 line.", "Put each number card on the line: right of 350 is greater."], ["Compare each number with 350: hundreds first."], "“Greater than 350: further right.”", [_nl(0, 1000, 100, [350, 396, 400, 700])]),
        S(["Build 328 and 344. Same flats.", "Rods: 2 and 4. 328 has fewer."], ["Draw both. Ring the tens."], "“Fewer tens: less than.”", [PV(328), PV(344)]),
        S(["Mark 153 and 160 on a line 150 to 170.", "153 is further left."], ["Draw both on the line. The mouth eats the bigger number."], "“Further left is less.”", [_nl(150, 170, 1, [153, 160]), _cmp(153, 160)]),
    ],
    "youdo": [
        S(["Build 295 and 372 with base 10.", "Flats: 2 and 3."], ["Draw both. Ring the hundreds."], "“Hundreds first.”", [PV(295), PV(372)]),
        S(["Build 203 and 198. Flats: 2 and 1.", "198 has more rods, but fewer flats."], ["Draw both. Ring the hundreds."], "“The hundreds decide first.”", [PV(203), PV(198)]),
        S(["Build 757 and 747. Same flats.", "Rods: 5 and 4."], ["Draw both. Ring the tens."], "“Same hundreds: compare the tens.”", [PV(757), PV(747)]),
        S(["Mark 718 on a 0 to 1,000 line.", "Put each number card on the line: left of 718 is less."], ["Compare each number with 718: hundreds first."], "“Less than 718: further left.”", [_nl(0, 1000, 100, [66, 634, 715, 718])]),
        S(["Build 300 + 90 + 2 with base 10.", "Read it: 392. The same."], ["Write 300, 90, 2 in the H T O chart."], "“The parts make the same number.”", [PV(392)]),
        S(["Build all 4 numbers. Find the most flats: 849 and 839.", "Then the most rods: 849."], ["Write them in a chart, one under the other."], "“Hundreds first, then tens.”", [PV(849), PV(839)]),
        S(["Build 200 and 185 with base 10.", "200 has 2 flats. 185 has 1 flat."], ["Mark both on a 100 to 200 line."], "“More hundreds: longer.”", [_nl(100, 200, 10, [185, 200]), PV(185)]),
        S(["Build 621. Build 6 _ 4 with 6 flats.", "Try 0, 1, 2 rods. Which are less than 2 rods?"], ["Write both in a chart. Compare the tens."], "“Same hundreds: the tens must be smaller.”", [PV(621), PV(614)]),
    ],
    "exit": [
        S(["Build 538 and 583. Same flats.", "Rods: 3 and 8."], ["Draw both. Ring the tens."], "“Same hundreds: compare the tens.”", [PV(538), PV(583)]),
        S(["Mark 450 on a 0 to 1,000 line.", "Put each number on the line."], ["Compare each number with 450: hundreds first."], "“Greater than 450: further right.”", [_nl(0, 1000, 100, [450, 454, 540])]),
    ],
}, [
    dict(intro="In this box we add 30 to 45.", steps=["4 tens and 3 tens is 7 tens.", "The ones stay 5.", "Write 75."], point="Adding tens changes the tens digit only.",
         ell="Frame: “45 + 30 = ___.”", tier2="Build 45. Add 3 rods.", watch="Writing 48. Response: “30 is 3 tens.”", tools=[BUN(45), HUND([45, 55, 65, 75])],
         support=S(["Build 45. Add 3 rods.", "Count in 10s: 55, 65, 75."], ["Find 45 on a hundred square. Move down 3 rows."], "“3 tens more.”", [BUN(75), HUND([45, 55, 65, 75])])),
    dict(intro="In this box we find 3 × 5.", steps=["3 groups of 5.", "Count in 5s: 5, 10, 15."], point="3 × 5 is 3 groups of 5.",
         ell="Frame: “3 groups of 5 is ___.”", tier2="Count in 5s on one hand at a time.", watch="Writing 8 (adds). Response: “3 groups. Count in 5s.”", tools=[EQG(3, 5)],
         support=S(["Make 3 towers of 5 cubes.", "Count in 5s: 15."], ["Draw 3 rows of 5 dots."], "“3 fives is 15.”", [ARR(3, 5)])),
    dict(intro="In this box we count on 50 from 150.", steps=["150 and 50 more.", "50 and 50 make 100.", "150 + 50 = 200."], point="2 fifties make 100, so 150 + 50 = 200.",
         ell="Frame: “50 more than 150 is ___.”", tier2="Count in 50s on a number line.", watch="Writing 155. Response: “50 more, not 5 more.”", tools=[NLJ(0, 300, 50, [[150, 200, "+50"]])],
         support=S(["Use 50 dh coins: 3 coins is 150.", "Add 1 more coin: 200."], ["Draw a line in 50s. Jump 1 step from 150."], "“2 fifties make 100.”", [{"k": "coins", "coins": [50, 50, 50, 50]}])),
    dict(intro="In this box we find 10 more than 46.", steps=["Add 1 ten.", "4 tens become 5 tens.", "Write 56."], point="10 more: the tens digit goes up by 1.",
         ell="Frame: “10 more than 46 is ___.”", tier2="Build 46. Add 1 rod.", watch="Writing 47. Response: “10 more, not 1 more.”", tools=[BUN(46), HUND([46, 56])],
         support=S(["Build 46. Add 1 rod: 56."], ["Find 46 on a hundred square. Move down 1 row."], "“The tens go up by 1.”", [BUN(56), HUND([46, 56])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The place value chart (compare from the hundreds) first, then base-ten blocks, then the number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "hundred", "shade": [45, 55, 65, 75]}, {"k": "base10", "a": 45, "b": 30, "op": "+"}],
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all", "jumps": [[150, 200, "+50"]]}, {"k": "coins", "coins": [50, 50, 50, 50]}, {"k": "base10", "a": 150, "b": 50, "op": "+"}],
        [{"k": "bundles", "tens": 4, "ones": 6}, {"k": "hundred", "shade": [46, 56]}, {"k": "base10", "a": 46, "op": "show"}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 64}, {"k": "base10", "a": 64, "op": "show"}],
        [{"k": "pvchart", "digits": 305}, {"k": "base10", "a": 305, "op": "show"}],
        [{"k": "pvchart", "digits": 38}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [38, 83]}, {"k": "compare", "a": 38, "b": 83, "towers": False}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 324}, {"k": "base10", "a": 324, "op": "show"}],
        [{"k": "pvchart", "digits": 401}, {"k": "base10", "a": 401, "op": "show"}, {"k": "numberline", "from": 400, "to": 430, "step": 10, "labels": [400, 430], "marks": [401, 426]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 476}, {"k": "base10", "a": 476, "op": "show"}],
        [{"k": "pvchart", "digits": 350}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [350]}],
        [{"k": "pvchart", "digits": 328}, {"k": "base10", "a": 328, "op": "show"}],
        [{"k": "pvchart", "digits": 153}, {"k": "numberline", "from": 150, "to": 170, "step": 10, "labels": [150, 170], "marks": [153, 160]}, {"k": "compare", "a": 153, "b": 160, "towers": False}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 295}, {"k": "base10", "a": 295, "op": "show"}],
        [{"k": "pvchart", "digits": 203}, {"k": "base10", "a": 203, "op": "show"}],
        [{"k": "pvchart", "digits": 757}, {"k": "base10", "a": 757, "op": "show"}],
        [{"k": "pvchart", "digits": 718}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [718]}],
        [{"k": "pvchart", "digits": 392}, {"k": "base10", "a": 392, "op": "show"}],
        [{"k": "pvchart", "digits": 849}, {"k": "base10", "a": 849, "op": "show"}],
        [{"k": "pvchart", "digits": 185}, {"k": "base10", "a": 185, "op": "show"}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 200], "marks": [185, 200]}],
        [{"k": "pvchart", "digits": 621}, {"k": "base10", "a": 621, "op": "show"}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 538}, {"k": "base10", "a": 538, "op": "show"}],
        [{"k": "pvchart", "digits": 450}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [450, 454, 540]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 45, "b": 30, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "hundred", "shade": [45, 55, 65, 75]}),
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "coins", "coins": [50, 50, 50, 50]}, {"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all", "jumps": [[150, 200, "+50"]]}),
        ([{"k": "base10", "a": 46, "op": "show"}, {"k": "bundles", "tens": 4, "ones": 6}], {"k": "hundred", "shade": [46, 56]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 64, "op": "show"}, {"k": "bundles", "tens": 6, "ones": 4}], {"k": "pvchart", "digits": 64}),
        ([{"k": "base10", "a": 305, "op": "show"}, {"k": "pvchart", "digits": 305}], {"k": "pvchart", "digits": 305}),
        ({"k": "pvchart", "digits": 38}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [38, 83]}),
    ],
    "ido": [
        ([{"k": "base10", "a": 324, "op": "show"}, {"k": "pvchart", "digits": 324}], {"k": "pvchart", "digits": 324}),
        ([{"k": "base10", "a": 401, "op": "show"}, {"k": "pvchart", "digits": 401}], {"k": "numberline", "from": 400, "to": 430, "step": 10, "labels": [400, 430], "marks": [401, 426]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 476, "op": "show"}, {"k": "pvchart", "digits": 476}], {"k": "pvchart", "digits": 476}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [350, 396, 400, 700]}, {"k": "pvchart", "digits": 350}),
        ([{"k": "base10", "a": 328, "op": "show"}, {"k": "pvchart", "digits": 328}], {"k": "pvchart", "digits": 328}),
        ({"k": "numberline", "from": 150, "to": 170, "step": 1, "labels": [150, 170], "marks": [153, 160]}, {"k": "compare", "a": 153, "b": 160, "towers": False}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 295, "op": "show"}, {"k": "pvchart", "digits": 295}], {"k": "pvchart", "digits": 295}),
        ([{"k": "base10", "a": 203, "op": "show"}, {"k": "pvchart", "digits": 203}], {"k": "pvchart", "digits": 203}),
        ([{"k": "base10", "a": 757, "op": "show"}, {"k": "pvchart", "digits": 757}], {"k": "pvchart", "digits": 757}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [66, 634, 715, 718]}, {"k": "pvchart", "digits": 718}),
        ([{"k": "base10", "a": 392, "op": "show"}, {"k": "pvchart", "digits": 392}], {"k": "pvchart", "digits": 392}),
        ([{"k": "base10", "a": 849, "op": "show"}, {"k": "pvchart", "digits": 849}], {"k": "pvchart", "digits": 849}),
        ([{"k": "base10", "a": 185, "op": "show"}, {"k": "pvchart", "digits": 185}], {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 200], "marks": [185, 200]}),
        ([{"k": "base10", "a": 621, "op": "show"}, {"k": "pvchart", "digits": 621}], {"k": "pvchart", "digits": 621}),
    ],
    "exit": [
        ([{"k": "base10", "a": 538, "op": "show"}, {"k": "pvchart", "digits": 538}], {"k": "pvchart", "digits": 538}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [450, 454, 540]}, {"k": "pvchart", "digits": 450}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 30 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[100, 200, 300], answer=200, correct_when='Shows 200 (number cards, arrow cards or base ten): 200', tool={'k': 'numberline', 'from': 0, 'to': 300, 'step': 50, 'labels': 'all', 'jumps': [[150, 200, '+50']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'bundles', 'tens': 4, 'ones': 6}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[46, 64], answer=64, correct_when='Points to or taps 64: 64', tool={'k': 'pvchart', 'digits': 64}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[304, 305, 306], answer=305, correct_when='Shows 305 (number cards, arrow cards or base ten): 305', tool={'k': 'pvchart', 'digits': 305}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): <', tool={'k': 'pvchart', 'digits': 38}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='A is 3 hundreds, 2 tens and 4 ones, and B is 2 hundreds, 6 tens and 7 ones: show the greater number, A or B.', choices=['A', 'B'], answer='A', correct_when='Shows A: A. 324 is greater than 267: 3 hundreds is more than 2 hundreds.', tool={'k': 'pvchart', 'digits': 324}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 401 < 426', tool={'k': 'pvchart', 'digits': 401}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 476 > 467', tool={'k': 'pvchart', 'digits': 476}),
        dict(mode='tap', card='number', prompt='Point to all the numbers greater than 350.', choices=[700, 396, 299, 167, 342, 400], answers=[700, 396, 400], correct_when='Points to 700, 396 and 400', tool={'k': 'pvchart', 'digits': 350}),
        dict(mode='tap', card='word', prompt='328 ___ 344: point to the missing words.', choices=['is less than', 'is greater than'], answer='is less than', correct_when='Points to is less than: 328 is less than 344', tool={'k': 'pvchart', 'digits': 328}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 153 < 160', tool={'k': 'pvchart', 'digits': 153}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 295 < 372', tool={'k': 'pvchart', 'digits': 295}),
        dict(mode='hold_up', card='word', prompt='A is 2 hundreds, 0 tens and 3 ones, and B is 1 hundred, 9 tens and 8 ones: show the greater number, A or B.', choices=['A', 'B'], answer='A', correct_when='Shows A: A (203 > 198)', tool={'k': 'pvchart', 'digits': 203}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 757 > 747', tool={'k': 'pvchart', 'digits': 757}),
        dict(mode='tap', card='number', prompt='Point to all the numbers less than 718.', choices=[634, 800, 715, 720, 66, 1000], answers=[634, 715, 66], correct_when='Points to 634, 715 and 66', tool={'k': 'pvchart', 'digits': 718}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows = (equal to): = (300 + 90 + 2 = 392)', tool={'k': 'pvchart', 'digits': 392}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[848, 849, 850], answer=849, correct_when='Points to or taps 849: 849', tool={'k': 'pvchart', 'digits': 849}),
        dict(mode='say', prompt='Movie A is 200 minutes and movie B is 185 minutes, so tell me which movie is longer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): Movie A. 200 has 2 hundreds; 185 has 1 hundred.', tool={'k': 'pvchart', 'digits': 185}),
        dict(mode='tap', card='number', prompt='621 > 6___4: point to the digits that make it true.', choices=[0, 1, 2, 3], answers=[0, 1], correct_when='Points to 0 and 1 (the tens must be less than 2)', tool={'k': 'pvchart', 'digits': 621}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 538 < 583', tool={'k': 'pvchart', 'digits': 538}),
        dict(mode='tap', card='number', prompt='Point to all the numbers greater than 450.', choices=[405, 540, 454, 445], answers=[540, 454], correct_when='Points to 540 and 454', tool={'k': 'pvchart', 'digits': 450}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_SIGN = lambda a, b: dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>' if a > b else '<',
                          correct_when=f'Shows {">" if a > b else "<"} ({"greater" if a > b else "less"} than): {a} {">" if a > b else "<"} {b}', tool={'k': 'pvchart', 'digits': a})
# decision 7: a partly worked We Do 1 (the I Do 2 type): the hundreds and tens are compared; students write the sign
add_problem(L, "wedo", dict(prompt="Write &lt;, &gt; or =.", svg=pvt2(531, 517),
                            work=fr("Hundreds: 5 and 5. The same.") + fr("Tens: 3 and 1. 3 tens is more."), a="531 &gt; 517",
                            notes="Partly worked: the hundreds and tens are compared. Students write the sign."),
            dict(intro="In this problem we finish the last step.", point="The hundreds are the same. 3 tens is more than 1 ten, so 531 is greater: 531 > 517.",
                 steps=["Read the first line: hundreds 5 and 5, the same.", "Read the second line: 3 tens is more.", "Students write > in the circle."],
                 say="“The hundreds are the same. 3 tens is more. Which number is greater? Write the sign.”", student="“531 is greater than 517.”",
                 ell="Frame: “___ is greater than ___.”", tier2="Build both numbers with base 10.", watch="Writing < (looks at the ones: 1 and 7). Response: “Tens first. 3 tens or 1 ten?”",
                 stuck="Reteach the prerequisite: compare 2-digit numbers by the tens first: 31 and 17 with rods.", tools=[PV(531), PV(517)]),
            dict(concrete=["Build 531 and 517 with base 10.", "Hundreds: 5 and 5. Tens: 3 rods and 1 rod."], visual=["Write both in H T O. Ring the first place that is different."],
                 say="“More tens: greater.”", tools=[PV(531), PV(517)]),
            best=[{"k": "pvchart", "digits": 531}, {"k": "base10", "a": 531, "op": "show"}],
            tools=({"k": "base10", "a": 531, "op": "show"}, {"k": "pvchart", "digits": 531}),
            nopencil=_SIGN(531, 517), at=0)
# decision 7: 3 ★ problems of one type in a row (write <, > or =): 295 and 372, 757 and 747, and a new 614 and 641
move(L, "youdo", 2, 1)          # 757 and 747
set_stars(L["youdo"][2], 2)     # "Which number is greater? Circle A or B." follows as ★★
add_problem(L, "youdo", dict(stars=1, prompt="Write &lt;, &gt; or =.", work=cmp_line(614, 641), a="614 &lt; 641"),
            dict(intro="In this problem we compare 614 and 641.", steps=["Hundreds: 6 and 6, the same.", "Tens: 1 and 4. 1 ten is less.", "Write <."],
                 point="★ Hundreds first. If they are the same, the tens.", tell="“Hundreds first, then tens.”", ell="Frame: “614 is less than 641.”", tier2="Build both with base 10.",
                 watch="Writing = (the same digits). Response: “Which place is different?”",
                 stuck="Reteach the prerequisite: compare 2-digit numbers by the tens first: 14 and 41 with rods.", tools=[PV(614), PV(641)]),
            dict(concrete=["Build 614 and 641 with base 10.", "Hundreds the same. Tens: 1 rod and 4 rods."], visual=["Write both in H T O. Ring the tens."], say="“Fewer tens: less.”", tools=[PV(614), PV(641)]),
            best=[{"k": "pvchart", "digits": 614}, {"k": "base10", "a": 614, "op": "show"}],
            tools=({"k": "base10", "a": 614, "op": "show"}, {"k": "pvchart", "digits": 641}),
            nopencil=_SIGN(614, 641), at=2)
_H = "Reteach the prerequisite: compare by the greatest place first. Build both numbers with base 10 and compare the flats."
_T = "Reteach the prerequisite: compare 2-digit numbers by the tens first, with rods."
_S = "Reteach the prerequisite: the words greater than and less than. Point to the bigger tower of cubes: greater."
fill_teacher(L, {
    "prereq": [("“Which has more tens?”", _T), ("“How many tens? Write 0 if none.”", "Reteach the prerequisite: 0 holds a place. Build 305 with no rods."),
               ("“38 or 83: which is greater?”", _T)],
    "ido": [(None, _H), (None, _T)],
    "wedo": [(None, None), ("“Hundreds first. Then tens. Which is greater?”", _T), ("“Check the hundreds first. Then the tens.”", _H),
             ("“Hundreds the same? Look at the tens.”", _S), ("“Hundreds the same? Look at the tens.”", _T)],
    "youdo": [(None, _H), (None, _T), (None, None), (None, _H), (None, _H), (None, "Reteach the prerequisite: 300 + 90 + 2 is 392. Build it with base 10."),
              (None, _H), (None, _H), (None, _T)],
    "exit": [("“Read it yourself. Hundreds first.”", _T), ("“Read it yourself. Check the hundreds, then the tens.”", _H)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write <, > or =" problems
