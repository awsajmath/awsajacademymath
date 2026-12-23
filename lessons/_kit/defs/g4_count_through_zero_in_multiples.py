"""Grade 4 · Count through zero in multiples (G4 W37).
Sources: WRM Year 5 Summer Block 4 (Negative numbers) Step 3 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). A count in 2s, 3s, 4s or 5s keeps the same step as it
crosses 0 into the negative numbers; the negatives mirror the positives about 0. Find the step (range ÷ gaps),
decide the direction (decreasing = count back), partition the step to land on 0 (back in 5s from 2: 2, then 3 more).
Numbers use a true minus sign (−4). Pictures: horizontal number lines with jump arcs and write-in boxes.
 Test formats practised: 4-option multiple choice, circle all that apply, True / False,
Explain why, a 2-step word problem with its own working grid. Year build yb70."""
from lessons import lines
from defs._yb70 import N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices
from defs._yb70_nl import nline, NL_T

NLN = lambda lo, hi, step, **k: nline(lo, hi, step, w=700, fs=30, **k)
SEQ = lambda *v: fr(", ".join(v) + ", {B}, {B}, {B}")

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    calc("653 − 248 =", "405", "Subtract", "last week"),
    Wm(big("Round 347 to the nearest 10. {B}"), "350", "Round 347 to the nearest 10.", "Rounding", "last month"),
    Wm(wq("A rectangle is 6 cm long and 4 cm wide. Find the area.", None, "{B} square cm"), "24", "Area of a 6 cm by 4 cm rectangle", "Area", "last term"),
]

L = dict(
    id="G4_Count_through_zero_in_multiples", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "multchart", "grid"],
    grade="Grade 4",
    title="Count through zero in multiples",
    ican="I can count forwards and backwards in multiples through zero.",
    ccss="6.NS.C.6",
    wrm="WRM Year 5 · Summer Block 4 · Step 3",
    prereq=[
        dict(q=big("2, 1, 0, {B}"), a="−1", slide="2, 1, 0, ___"),
        dict(q=big("0, 3, 6, {B}"), a="9", slide="Count in 3s: 0, 3, 6, ___"),
        dict(q=big("20 ÷ 4 = {B}"), a="5", slide="20 ÷ 4 = ___"),
    ],
    intro=dict(
        vocab=[("negative number", "a number less than 0: −4"), ("multiple", "a number in a times table: 2, 4, 6"),
               ("interval", "the gap between 2 marks")],
        svg=NLN(-10, 10, 2, jumps=(10, -2, 9)),
        rule="Keep the same jump through 0. Decreasing: count back. Increasing: count on.",
        stem="The numbers are decreasing, so I count back in ___s: ___, 0, −___.",
    ),
    ido=[
        dict(wide=True, prompt="Count back in 2s. Write the missing numbers.", svg=NLN(-8, 8, 2, boxes=(-2, -4, -6, -8), jumps=(6, -2, 3)),
             a="−2, −4, −6, −8", notes="6, 4, 2, 0: then keep the same jump of 2: −2, −4, −6, −8. The negatives mirror 2, 4, 6, 8."),
        dict(wide=True, prompt="Find the step. Write the missing numbers.", svg=NLN(-10, 20, 5, label_list=[0, 20], boxes=(-5, -10), hl=(0, 20)),
             work=fr("20 ÷ 4 = {B}"), a="5; −5, −10", notes="0 to 20 has 4 equal gaps: 20 ÷ 4 = 5. Count back in 5s past 0: −5, −10."),
        dict(wide=True, prompt="Count back in 5s from 2.", svg=NLN(-15, 5, 1, label_every=5, jumps=(2, -5, 3)), work=fr("2, {B}, {B}, {B}"),
             a="−3, −8, −13", notes="Split 5 into 2 and 3: 2 back to 0, 3 more to −3. Then −8, −13."),
    ],
    wedo=[
        dict(prompt="Count back in 3s. Write the missing numbers.", wide=True, svg=NLN(-12, 6, 3, boxes=(-3, -6, -9, -12)), a="−3, −6, −9, −12"),
        dict(prompt="Write the next 3 numbers. Circle forwards or backwards.", work=SEQ("−22", "−24", "−26") + fr(pick("forwards", "backwards")),
             a="−28, −30, −32; backwards (decreasing)"),
        dict(prompt="Circle True or False. “−7, −4, −1, 2, 5 counts forwards in 3s.”", work=TF, a="True: +3 each time, through 0."),
        dict(prompt="A diver is at −15 m. She goes up 3 m every minute. How many minutes until she reaches 0 m?", svg=nline(-15, 0, 3, w=380, fs=30, arrows=[(-15, "diver")]),
             work=fr("{B} minutes"), a="5 minutes (−15, −12, −9, −6, −3, 0)", multistep=True),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count back in 2s. Write the missing numbers.", svg=NLN(-8, 6, 2, boxes=(0, -2, -4, -6)), a="0, −2, −4, −6"),
        dict(stars=1, wide=True, prompt="Count on in 4s. Write the missing numbers.", svg=NLN(-16, 8, 4, boxes=(-8, -4, 4)), a="−8, −4, 4"),
        dict(stars=1, prompt="Write the next 3 numbers.", work=SEQ("−16", "−14", "−12"), a="−10, −8, −6"),
        dict(stars=2, prompt="Write the next 3 numbers.", work=SEQ("24", "18", "12"), a="6, 0, −6"),
        dict(stars=2, prompt="9, 5, 1, ___. Which number comes next? Circle 1.", work=mc(["−1", "−3", "3", "−4"]), a="b) −3"),
        dict(stars=2, prompt="Count back in 5s from 15. Circle all the numbers you say.", work=choices(["10", "−5", "−3", "−10", "1"]),
             a="10, −5, −10"),
        dict(stars=3, prompt="Tariq counts back in 4s from 9: “9, 5, 1, −1, −5.” Explain Tariq's mistake. Write the correct count.",
             work=fr("9, 5, 1, {B}, {B}") + fr("because") + lines(1), a="−3, −7. 1 − 4 = −3: Tariq copied the positives (−1) instead of jumping 4.",
             multistep=True),
        dict(stars=3, prompt="Jassim counts back in 5s from 2. He splits 5 into 2 and 3. Explain why. Write the next 2 numbers.",
             work=fr("2, {B}, {B}") + fr("because") + lines(1), a="−3, −8. 2 takes him to 0, then 3 more takes him to −3.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Count back in 4s. Write the missing numbers.", svg=NLN(-12, 8, 4, boxes=(0, -4, -8, -12)), a="0, −4, −8, −12"),
        dict(wide=True, prompt="Write the next 3 numbers.", work=SEQ("−20", "−15", "−10"), a="−5, 0, 5"),
    ],
)
L["student_intro"] = "In this lesson we will count in 2s, 3s, 4s and 5s through 0. We keep the same jump into the negative numbers."

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 4 · Step 3 · Count through zero in multiples"
L["guide_url"] = "https://drive.google.com/file/d/1dRsW6nst_HOaJ0PVlEoxBzwucEmqg1B1/view"
L["guide"] = guide(
    one="A count in a multiple keeps the same step as it crosses 0, and the negatives mirror the positives: “The numbers are decreasing, so I count back the same step: ___, 0, −___, −___.”",
    dnm="the step stays the same through 0 (1, −3 in 4s, not 1, −1). 6 to −6 is a jump of 12: 6 to 0, then 0 to −6.",
    model="A number line through 0 with equal jumps of the multiple; partition the step to land on 0 when the count misses 0.",
    avoid="Saying “minus four” for −4 (say “negative four”). Comparing, ordering and finding differences of negatives (later steps).",
    strands=["multiply (fluency)", "subtract (last week)", "rounding (last month)", "area (last term)"],
    checks=["2, 1, 0, −1.", "0, 3, 6, 9.", "20 ÷ 4 = 5."],
    gate="if counting through 0 in 1s is not secure (3, 2, 1, 0, −1), practice on a number line with 0 in the middle first.",
    vocab=[("negative number", "a number less than 0: −4"), ("multiple", "a number in a times table: 2, 4, 6"), ("interval", "the gap between 2 marks")],
    words=["“What are we counting in? How do you know?”", "“Are the numbers getting bigger or smaller?”",
           "“What do you notice about the negative numbers?”", "“Can you split the step to land on 0?”"],
    routine="Find the step, decide the direction, jump to 0 (split the step if needed), keep the same jump, read the negatives.",
    route=["Count back in 2s from 10 through 0.", "See the mirror: −2, −4 and 2, 4 are the same distance from 0.",
           "Find the step: 20 ÷ 4 gaps = 5.", "Increasing or decreasing: which way?", "Split 5 into 2 and 3 to cross 0 from 2.", "Tariq's mistake: 1, −1."],
    ido_watch=["<b>Says −1 after 1 counting in 4s:</b> “Keep jumping 4: 1 − 4 = −3.”", "<b>Jumps 4 instead of 5 across 0:</b> “Split 5: 2 to 0, then 3.”"],
    talk="Partner A says the step and the direction. Partner B counts on the number line, out loud, through 0.",
    wedo_watch=["<b>Counts up instead of back:</b> “Are the numbers getting smaller?”", "<b>Diver answer 15:</b> “Each minute is 3 m. How many jumps of 3?”"],
    stuck="Use a counting stick with 0 in the middle. Count in 1s through 0 first, then in the multiple.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines through 0 on the tables.",
    skip="Protect: the number lines (★) and the sequences (★★). Leave the Explain items (★★★) until the step is secure.",
    exits=["0, −4, −8, −12. Shows: same step through 0.", "−5, 0, 5. Shows: counts forwards through 0."],
    show="“9, 5, 1, −1.” Is that counting back in 4s? (No: 1 − 4 = −3.)",
    stems="“The step is ___.” “The numbers are decreasing, so I count back.” “I split ___ into ___ and ___ to land on 0.” “−___ is as far from 0 as ___.”",
    support="Number lines through 0 (−20 to 20), a counting stick, a thermometer, grid paper.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, column method on grid paper for box 2, a number line 340 to 350 for box 3 and a grid for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: negative number, multiple, interval.",
                      point="Each jump is 2, before and after 0: 10, 8, 6, 4, 2, 0, −2, −4. −4 is as far from 0 as 4.",
                      ell="Say “negative four”, not “minus four”. Point left of 0: “negative”. Students echo.",
                      student="“I count back in 2s: 2, 0, −2, −4.” Rehearse: choral, partner, on your own.",
                      tier2="Count through 0 in 1s first, then in 2s, on a number line with 0 in the middle.",
                      watch="Students who count −2, −1 after 0. Response: “Same jump every time: 2.”")

attach(L, {
    "prereq": [
        N("In this problem we count back through 0 in 1s.", "Past 0 we keep counting back: −1.", ["Say 2, 1, 0.", "1 less: −1."],
          "Frame: “After 0 comes negative 1.”", "A number line with 0 in the middle.", "Writing 1, 2. Response: “Count back, past 0.”",
          stuck="Gate: if this is not secure, count through 0 in 1s first.", tools=[NL_T(-5, 5)]),
        N("In this problem we count in 3s.", "Add 3 each time: 6 + 3 = 9.", ["Find the step: 3.", "6 + 3 = 9."], "Frame: “I count in 3s.”",
          "A hundred square.", "Writing 7. Response: “Jump 3 each time.”", tools=[NL_T(0, 15, 3)]),
        N("In this problem we share 20 into 4 equal parts.", "20 ÷ 4 = 5: 4 equal gaps of 5 make 20.", ["Think 4 × ? = 20.", "4 × 5 = 20."],
          "Frame: “20 ÷ 4 = 5.”", "A multiplication chart.", "Writing 4. Response: “4 × 4 = 16, not 20.”", tools=[{"k": "multchart", "row": 4, "hit": [4, 5]}]),
    ],
    "ido": [
        N("In this problem we count back in 2s through 0.", "The jump stays 2 after 0, so the negatives mirror the positives: −2, −4, −6, −8.",
          ["Read 6, 4, 2, 0.", "Jump 2 back: −2.", "Keep jumping: −4, −6, −8."], "Say “negative 2”. Frame: “I count back in 2s.”",
          "Count through 0 in 1s first.", "Writing −1 after 0. Response: “Same jump: 2.”", say="“What do you notice about −2 and 2?”",
          tools=[NL_T(-8, 8, 2, hide=(-2, -4, -6, -8), jumps=[[6, 4, "−2"], [4, 2, "−2"], [2, 0, "−2"], [0, -2, "−2"]])]),
        N("In this problem we find the step.", "0 to 20 is 4 equal gaps, and 20 ÷ 4 = 5, so each mark is 5 more. Back from 0: −5, −10.",
          ["Count the gaps from 0 to 20: 4.", "20 ÷ 4 = 5.", "Count back in 5s: −5, −10."], "Pre-teach “interval”. Frame: “The step is 5.”",
          "Mark each gap with a finger.", "Guessing a step of 1 or 4. Response: “Range ÷ gaps.”", tools=[NL_T(-10, 20, 5, hide=(-5, -10, 5, 10, 15))]),
        N("In this problem we split the step to land on 0.", "5 = 2 + 3: 2 takes us to 0, 3 more to −3. Then the jumps stay 5: −8, −13.",
          ["Split 5 into 2 and 3.", "2 back to 0, 3 more: −3.", "Jump 5: −8, −13."], "Frame: “I split 5 into 2 and 3.”",
          "Draw the 2 small jumps inside the first jump.", "Writing −5 (jumped from 0). Response: “Start at 2, not 0.”",
          tools=[NL_T(-15, 5, 1, labels=[-15, -10, -5, 0, 5], jumps=[[2, -3, "−5"], [-3, -8, "−5"], [-8, -13, "−5"]])]),
    ],
    "wedo": [
        N("In this problem we count back in 3s through 0.", "Left is less. 6, 3, 0, then −3, −6, −9, −12.",
          ["Read 6, 3, 0.", "Jump 3 back: −3.", "Keep going."], "Frame: “Left of 0 is negative.”", "A number line with 0 in the middle.", "Writing 3 again below 0. Response: “Below 0 is negative.”",
          tools=[NL_T(-12, 6, 3, hide=(-3, -6, -9, -12))]),
        N("In this problem we continue a sequence.", "The numbers are decreasing by 2, so we count back: −28, −30, −32.",
          ["Find the step: 2.", "Decreasing: count back.", "−28, −30, −32."], "Frame: “The numbers are decreasing, so I count backwards.”",
          "A number line −40 to 0.", "Writing −24, −22 (wrong way). Response: “−28 is less than −26.”", tools=[NL_T(-40, 0, 2)]),
        N("In this problem we check a statement.", "−7 + 3 = −4, −4 + 3 = −1, −1 + 3 = 2, 2 + 3 = 5. Jumps of 3 forwards. True.",
          ["Jump from −7 to −4: 3.", "Check each jump.", "Circle True."], "Frame: “It is true because ___.”", "Draw the jumps on a line.",
          "Thinks −1 to 2 is 1. Response: “−1 to 0 is 1, 0 to 2 is 2.”", tools=[NL_T(-7, 5, 1, jumps=[[-7, -4, "+3"], [-4, -1, "+3"], [-1, 2, "+3"], [2, 5, "+3"]])]),
        N("In this problem the diver goes up 3 m a minute.", "−15 to 0 is 15 m. 15 ÷ 3 = 5, so 5 minutes.",
          ["Count on in 3s: −12, −9, −6, −3, 0.", "Count the jumps: 5.", "Write 5 minutes."], "Pre-teach “diver”, “goes up”. Frame: “It takes ___ minutes.”",
          "Draw the jumps: 1 jump = 1 minute.", "Answer 15. Response: “Each jump is 3 m.”", tools=[NL_T(-15, 0, 3, jumps=[[-15, -12, "+3"], [-12, -9, "+3"], [-9, -6, "+3"], [-6, -3, "+3"], [-3, 0, "+3"]])]),
    ],
    "youdo": [
        N("In this problem we count back in 2s.", "6, 4, 2, then 0, −2, −4, −6.", ["Read 6, 4, 2.", "Jump 2 back each box."], "Frame: “I count back in 2s.”",
          "Count through 0 in 1s first.", "Skipping 0. Response: “0 is a number on the count.”", tell="“Do not skip 0.”", tools=[NL_T(-8, 6, 2, hide=(0, -2, -4, -6))]),
        N("In this problem we count on in 4s.", "−16, −12, −8, −4, 0, 4, 8: up 4 each time.", ["Read −16, −12.", "Add 4: −8, −4.", "Then 0, 4."],
          "Frame: “I count on in 4s.”", "Jump with a finger.", "Writing −20 (wrong way). Response: “Count on: towards 0.”", tell="“Count on: the numbers go up.”",
          tools=[NL_T(-16, 8, 4, hide=(-8, -4, 4))]),
        N("In this problem we continue a sequence.", "−16, −14, −12 go up by 2: −10, −8, −6.", ["Find the step: 2.", "Increasing: count on.", "Write 3 numbers."],
          "Frame: “The numbers are increasing.”", "A number line −20 to 0.", "Writing −14, −16. Response: “−12 is greater than −14.”", tell="“Bigger or smaller?”",
          tools=[NL_T(-20, 0, 2)]),
        N("In this problem we count back in 6s through 0.", "24, 18, 12 go down 6: 6, 0, −6.", ["Find the step: 6.", "Count back: 6, 0.", "Past 0: −6."],
          "Frame: “I count back in 6s.”", "A number line −12 to 24.", "Writing 6, 0, 6. Response: “Below 0 is negative.”", tell="“Keep going past 0.”",
          tools=[NL_T(-12, 24, 6)]),
        N("In this problem we choose the next number.", "9, 5, 1 go down 4. 1 − 4 = −3.", ["Step: 4.", "1 back 4: −3.", "Circle b)."],
          "Frame: “1 − 4 = −3.”", "Count 4 jumps back from 1.", "Circling −1 (mirror). Response: “Jump 4, not 2.”", tell="“Same jump through 0.”",
          tools=[NL_T(-5, 10, 1, jumps=[[9, 5, "−4"], [5, 1, "−4"], [1, -3, "−4"]])]),
        N("In this problem we circle all the numbers in a count.", "15, 10, 5, 0, −5, −10: so 10, −5 and −10.", ["Count back in 5s from 15.", "Circle each one you say."],
          "Pre-teach “circle all”. Frame: “I say ___.”", "Write the count first.", "Circling only 1 number. Response: “Circle all that apply.”",
          tell="“There is more than 1 answer.”", tools=[NL_T(-15, 15, 5)]),
        N("In this problem we explain Tariq's mistake.", "The step is 4 every time: 1 − 4 = −3, −3 − 4 = −7. Tariq copied the positives (−1) instead of jumping 4.",
          ["Check each jump.", "1 to −1 is only 2.", "Correct: −3, −7."], "Frame: “Tariq's mistake is ___ because ___.”", "Draw the jumps of 4.",
          "Agreeing with Tariq. Response: “Count the gap from 1 to −1.”", tell="“Check every jump.”", reveals="Keeps the step through 0. Skip if overloaded.",
          tools=[NL_T(-8, 10, 1, jumps=[[9, 5, "4"], [5, 1, "4"], [1, -3, "4"], [-3, -7, "4"]])]),
        N("In this problem we explain Jassim's split.", "2 is the distance to 0, so 5 = 2 + 3 lands on 0 first, then 3 more is −3. Next −8.",
          ["2 back: 0.", "3 more: −3.", "Jump 5: −8."], "Frame: “Jassim splits 5 because ___.”", "Draw 2 small jumps inside 1 jump.",
          "Writing −5. Response: “Start at 2.”", tell="“How far is 2 from 0?”", reveals="Partitions the step at 0. Skip if overloaded.",
          tools=[NL_T(-10, 5, 1, jumps=[[2, 0, "2"], [0, -3, "3"], [-3, -8, "5"]])]),
    ],
    "exit": [
        N("In this problem we count back in 4s.", "8, 4, 0, −4, −8, −12: the jump stays 4 through 0.", ["Step 4, back through 0."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing −1 or −2 after 0. Note it.", reveals="Same step through 0.", tools=[NL_T(-12, 8, 4, hide=(0, -4, -8, -12))]),
        N("In this problem we continue a sequence.", "−20, −15, −10 go up 5: −5, 0, 5.", ["Step 5, count on through 0."], "Read the question aloud.", "Read aloud.",
          "Writing −15 (wrong way). Note it.", reveals="Counts forwards through 0.", tools=[NL_T(-20, 10, 5)]),
    ],
})


from lessons import _gd


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


FLOOR = "Lay a floor number line with 0 in the middle; a student walks it."
SUP = {
    "prereq": [
        sup(["Floor number line −5 to 5.", "Stand on 2 and step back: 1, 0, −1."], ["Draw a line through 0 and 3 jumps back from 2."], "“After 0 we keep going: −1.”", [NL_T(-5, 5, jumps=[[2, 1, "−1"], [1, 0, "−1"], [0, -1, "−1"]])]),
        sup(["Make towers of 3 cubes; add one tower at a time: 3, 6, 9."], ["Draw jumps of 3 on a line from 0."], "“Each jump is 3 more.”", [NL_T(0, 15, 3, jumps=[[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]])]),
        sup(["Share 20 counters into 4 equal groups.", "Count one group: 5."], ["Draw a bar of 20 split into 4 equal parts."], "“4 equal groups of 5 make 20.”", [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}]),
    ],
    "ido": [
        sup([FLOOR, "Start on 6 and take 2 small steps each jump, saying 4, 2, 0, −2, −4, −6, −8."], ["Draw the jumps of 2 on the line.", "Fold the line at 0: −2 meets 2, −4 meets 4."], "“The jump is 2 on both sides of 0.”", [NL_T(-8, 8, 2, hide=(-2, -4, -6, -8))]),
        sup(["Put 4 equal rods (5 cubes each) from 0 to 20.", "Copy a rod to the left of 0: −5, then −10."], ["Draw 4 equal gaps from 0 to 20 and label each 5."], "“Equal gaps: 20 shared into 4 is 5 each.”", [NL_T(-10, 20, 5, hide=(-5, -10, 5, 10, 15))]),
        sup([FLOOR, "Stand on 2. Take 2 steps to 0 and 3 more steps: −3. That is 5 steps.", "Keep taking 5 steps: −8, −13."], ["Draw one jump of 5 split into a jump of 2 and a jump of 3."], "“5 is 2 and 3. 2 gets us to 0.”", [NL_T(-15, 5, 1, labels=[-15, -10, -5, 0, 5], jumps=[[2, 0, "2"], [0, -3, "3"], [-3, -8, "5"], [-8, -13, "5"]])]),
    ],
    "wedo": [
        sup([FLOOR, "Start on 6 and step back 3 each jump."], ["Draw the jumps of 3 left past 0."], "“The jump is 3 every time, past 0 too.”", [NL_T(-12, 6, 3, hide=(-3, -6, -9, -12))]),
        sup(["Number cards −34 to −20 in a row; step back 2 cards each time."], ["Draw −26 on a line and jumps of 2 to the left."], "“The numbers get smaller, so we count backwards.”", [NL_T(-34, -20, 2, jumps=[[-26, -28, "−2"], [-28, -30, "−2"], [-30, -32, "−2"]])]),
        sup([FLOOR, "Stand on −7 and step 3 at a time: −4, −1, 2, 5."], ["Draw jumps of 3 from −7 to 5 and count each jump."], "“−1 to 2 is 1 to 0 and 2 more: 3.”", [NL_T(-7, 5, 1, jumps=[[-7, -4, "+3"], [-4, -1, "+3"], [-1, 2, "+3"], [2, 5, "+3"]])]),
        sup(["Hold a ruler upright: the diver clip at −15.", "Move it up 3 at a time, one cube for each minute."], ["Draw a vertical line −15 to 0 with jumps of 3; count the jumps."], "“1 jump is 1 minute. 5 jumps is 5 minutes.”", [NL_T(-15, 0, 3, jumps=[[-15, -12, "1"], [-12, -9, "2"], [-9, -6, "3"], [-6, -3, "4"], [-3, 0, "5"]])]),
    ],
    "youdo": [
        sup([FLOOR, "Start on 6 and step back 2 each time."], ["Draw jumps of 2 from 6 to −6."], "“0 is a stop on the count.”", [NL_T(-8, 6, 2, hide=(0, -2, -4, -6))]),
        sup([FLOOR, "Start on −16 and step forward 4 each time."], ["Draw jumps of 4 from −16 to 8."], "“Counting on, the numbers get greater.”", [NL_T(-16, 8, 4, hide=(-8, -4, 4))]),
        sup(["Number cards −20 to 0; step forward 2 cards from −12."], ["Draw jumps of 2 to the right from −12."], "“−10 is greater than −12: it is closer to 0.”", [NL_T(-20, 0, 2, jumps=[[-12, -10, "+2"], [-10, -8, "+2"], [-8, -6, "+2"]])]),
        sup(["Rods of 6 cubes: lay them back from 24 past 0."], ["Draw jumps of 6 from 24 to −6."], "“Keep the jump 6 past 0.”", [NL_T(-12, 24, 6, jumps=[[12, 6, "−6"], [6, 0, "−6"], [0, -6, "−6"]])]),
        sup([FLOOR, "Step back 4 from 9, from 5, from 1."], ["Draw the jump of 4 from 1: 1 to 0, then 3 more."], "“4 is 1 and 3.”", [NL_T(-5, 10, 1, jumps=[[9, 5, "−4"], [5, 1, "−4"], [1, -3, "−4"]])]),
        sup([FLOOR, "Start on 15, step back 5 and say each number; put a counter on it."], ["Draw jumps of 5 from 15 to −10 and ring each landing."], "“We only land on multiples of 5.”", [NL_T(-15, 15, 5)]),
        sup([FLOOR, "Act out Tariq's count: from 1 to −1 is only 2 steps."], ["Draw Tariq's jumps and measure each one."], "“Every jump must be 4.”", [NL_T(-8, 10, 1, jumps=[[9, 5, "4"], [5, 1, "4"], [1, -3, "4"], [-3, -7, "4"]])]),
        sup([FLOOR, "Stand on 2: 2 steps to 0, 3 more to −3. Then 5 more: −8."], ["Draw a jump of 5 split into 2 and 3."], "“2 gets us to 0. The rest of the 5 goes past 0.”", [NL_T(-10, 5, 1, jumps=[[2, 0, "2"], [0, -3, "3"], [-3, -8, "5"]])]),
    ],
    "exit": [
        sup([FLOOR, "Start on 8 and step back 4 each time."], ["Draw jumps of 4 from 8 to −12."], "“The jump stays 4 through 0.”", [NL_T(-12, 8, 4, hide=(0, -4, -8, -12))]),
        sup(["Number cards −20 to 5; step forward 5 cards from −10."], ["Draw jumps of 5 from −10 to 5."], "“The numbers get greater: count on.”", [NL_T(-20, 10, 5, jumps=[[-10, -5, "+5"], [-5, 0, "+5"], [0, 5, "+5"]])]),
    ],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]), (sec, len(lst))
    for p, sp in zip(L[sec], lst):
        p["guide"] = gd(**{**p["guide"].kw, "support": sp})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 8.", steps=["Think 8 groups of 7.", "7 × 4 = 28.", "Double it: 56."],
        point="7 × 8 is double 7 × 4, because 8 groups is 2 lots of 4 groups.", ell="Frame: “7 times 8 is 56.”", tier2="Multiplication chart: row 7, column 8.",
        watch="Writing 54. Response: “Double 28.”", tools=[{"k": "multchart", "hit": [7, 8]}],
        support=sup(["Make 7 rows of 8 counters; split after 4 columns: 28 and 28."], ["Draw a 7 by 8 array split in half."], "“Two 28s make 56.”", [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd(intro="In this box we subtract 653 − 248.", steps=["Line up ones under ones.", "Ones: 3 − 8: exchange 1 ten. 13 − 8 = 5.", "Tens: 4 − 4 = 0.", "Hundreds: 6 − 2 = 4. Answer 405."],
        point="We exchange 1 ten for 10 ones so there are enough ones; the number is still 653.", ell="Frame: “653 minus 248 is 405.”", tier2="Place value counters on a chart.",
        watch="Writing 415 (8 − 3 in the ones). Response: “Top minus bottom: exchange.”", tools=[{"k": "column", "op": "-", "a": 653, "b": 248}],
        support=sup(["Show 653 with place value counters.", "Exchange 1 ten for 10 ones, then take away 248."], ["Bar model: 653 whole, 248 one part."], "“We need more ones, so we exchange a ten.”", [{"k": "pvchart", "digits": 653}, {"k": "barmodel", "mode": "partwhole", "whole": 653, "parts": [248, "?"], "answer": 405}])),
    _gd(intro="In this box we round 347 to the nearest 10.", steps=["347 is between 340 and 350.", "The halfway number is 345.", "347 is past 345, so it rounds to 350."],
        point="We round to the nearer ten: 347 is 3 away from 350 and 7 away from 340.", ell="Frame: “347 rounds to 350.”", tier2="Number line 340 to 350.",
        watch="Writing 340. Response: “Which ten is closer?”", tools=[{"k": "numberline", "from": 340, "to": 350, "marks": [347, 345]}],
        support=sup(["Show 347 with base 10: 3 hundreds, 4 tens, 7 ones.", "Is it nearer to 34 tens or 35 tens?"], ["Draw 340 to 350; mark 345 and 347."], "“347 is closer to 350.”", [{"k": "numberline", "from": 340, "to": 350, "marks": [347, 345]}])),
    _gd(intro="In this box we find the area of a rectangle.", steps=["6 cm long, 4 cm wide.", "4 rows of 6 squares.", "4 × 6 = 24 square cm."],
        point="Area counts the squares that cover the shape: 4 rows of 6 squares is 4 × 6.", ell="Frame: “The area is 24 square cm.”", tier2="Count the squares on grid paper.",
        watch="Writing 20 (perimeter). Response: “Count the squares inside.”", tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
        support=sup(["Cover a 6 cm by 4 cm rectangle with 1 cm squares.", "Count them in rows of 6."], ["Draw it on cm grid paper: 4 rows of 6."], "“Area is how many squares cover it.”", [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Negative numbers are Grade 6 (6.NS.C.6)."
